"""Lambda principal de CloudBurn: escenarios, registro de partidas, ranking y telemetria."""

from datetime import datetime, timezone
from decimal import Decimal
import json
import os
import re
import uuid

import boto3
from boto3.dynamodb.conditions import Key
from botocore.exceptions import ClientError

from scenarios import (
    DAYS_PER_RUN,
    INITIAL_STAT,
    SCENARIOS_BY_ID,
    evaluate_run,
    select_scenarios,
    utc_today_str,
)

AWS_REGION = os.environ.get("AWS_REGION", "us-east-2")
RUNS_TABLE_NAME = os.environ.get("RUNS_TABLE_NAME", "")

# Instancia unica del recurso DynamoDB para reutilizar conexiones entre invocaciones.
_dynamodb = boto3.resource("dynamodb", region_name=AWS_REGION) if RUNS_TABLE_NAME else None
_runs_table = _dynamodb.Table(RUNS_TABLE_NAME) if _dynamodb else None

ALIAS_PATTERN = re.compile(r"^[A-Za-z0-9_.\- ]{2,20}$")


def decimal_to_native(obj):
    """Convierte valores Decimal de DynamoDB a int o float para serializar JSON."""
    if isinstance(obj, list):
        return [decimal_to_native(item) for item in obj]
    if isinstance(obj, dict):
        return {k: decimal_to_native(v) for k, v in obj.items()}
    if isinstance(obj, Decimal):
        return int(obj) if obj % 1 == 0 else float(obj)
    return obj


def json_response(status_code: int, payload: dict) -> dict:
    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json; charset=utf-8",
            "Cache-Control": "no-store",
        },
        "body": json.dumps(decimal_to_native(payload), ensure_ascii=False),
    }


def sanitize_alias(raw_alias: str) -> str:
    cleaned = " ".join(str(raw_alias or "").strip().split())
    if not cleaned:
        return "operador_anon"
    if not ALIAS_PATTERN.match(cleaned):
        cleaned = re.sub(r"[^A-Za-z0-9_.\- ]", "", cleaned).strip()[:20]
    return cleaned if len(cleaned) >= 2 else "operador_anon"


def handle_health() -> dict:
    return json_response(
        200,
        {
            "ok": True,
            "service": "cloudburn-api",
            "region": AWS_REGION,
            "date": utc_today_str(),
        },
    )


def handle_get_scenarios(query_params: dict) -> dict:
    mode = query_params.get("mode", "daily")
    if mode not in ("daily", "free"):
        return json_response(400, {"error": "El parametro mode debe ser 'daily' o 'free'."})

    date_str = utc_today_str()
    selected = select_scenarios(mode, date_str)
    return json_response(
        200,
        {
            "mode": mode,
            "date": date_str,
            "days": DAYS_PER_RUN,
            "initialStats": {
                "budget": INITIAL_STAT,
                "security": INITIAL_STAT,
                "stability": INITIAL_STAT,
            },
            "scenarios": selected,
        },
    )


def update_telemetry(survived: bool, verified_decisions: list[dict]) -> None:
    """Actualiza contadores globales y de fallos por crisis sin escanear la tabla."""
    _runs_table.update_item(
        Key={"pk": "META#STATS", "sk": "GLOBAL"},
        UpdateExpression="ADD totalRuns :one, totalSurvived :surv",
        ExpressionAttributeValues={
            ":one": 1,
            ":surv": 1 if survived else 0,
        },
    )

    for decision in verified_decisions:
        is_fail = 1 if decision["quality"] == "risky" else 0
        _runs_table.update_item(
            Key={"pk": "META#SCENARIO", "sk": decision["scenarioId"]},
            UpdateExpression="ADD attempts :one, fails :fail",
            ExpressionAttributeValues={
                ":one": 1,
                ":fail": is_fail,
            },
        )


def compute_daily_position(date_str: str, run_id: str) -> int | None:
    """Calcula la posicion del jugador dentro del ranking del Reto del Dia."""
    response = _runs_table.query(
        KeyConditionExpression=Key("pk").eq(f"DAILY#{date_str}"),
        ScanIndexForward=False,
        ProjectionExpression="runId",
        Limit=100,
    )
    for idx, item in enumerate(response.get("Items", []), start=1):
        if item.get("runId") == run_id:
            return idx
    return None


def handle_post_run(body_str: str) -> dict:
    if not _runs_table:
        return json_response(500, {"error": "Tabla DynamoDB no configurada."})

    try:
        payload = json.loads(body_str or "{}")
    except json.JSONDecodeError:
        return json_response(400, {"error": "Cuerpo JSON invalido."})

    mode = payload.get("mode", "daily")
    if mode not in ("daily", "free"):
        return json_response(400, {"error": "Modo invalido. Usa 'daily' o 'free'."})

    decisions = payload.get("decisions")
    if not isinstance(decisions, list) or not decisions:
        return json_response(400, {"error": "Se requiere al menos una decision registrada."})

    alias = sanitize_alias(payload.get("alias", ""))
    elapsed_seconds = payload.get("elapsedSeconds", 180)
    try:
        elapsed_seconds = int(elapsed_seconds)
    except (TypeError, ValueError):
        elapsed_seconds = 180

    try:
        result = evaluate_run(decisions, elapsed_seconds)
    except ValueError as err:
        return json_response(400, {"error": str(err)})

    date_str = utc_today_str()
    run_id = uuid.uuid4().hex[:12]
    created_at = datetime.now(timezone.utc).isoformat()
    partition_prefix = "DAILY" if mode == "daily" else "FREE"

    item = {
        "pk": f"{partition_prefix}#{date_str}",
        "sk": f"SCORE#{result['score']:05d}#{run_id}",
        "runId": run_id,
        "alias": alias,
        "mode": mode,
        "date": date_str,
        "score": result["score"],
        "baseScore": result["baseScore"],
        "balanceBonus": result["balanceBonus"],
        "speedBonus": result["speedBonus"],
        "survived": result["survived"],
        "daysCompleted": result["daysCompleted"],
        "failedDay": result["failedDay"],
        "failedMetric": result["failedMetric"],
        "rankTitle": result["rankTitle"],
        "rankShort": result["rankShort"],
        "finalStats": result["finalStats"],
        "elapsedSeconds": elapsed_seconds,
        "decisions": result["verifiedDecisions"],
        "createdAt": created_at,
    }

    _runs_table.put_item(Item=item)
    update_telemetry(result["survived"], result["verifiedDecisions"])
    position = compute_daily_position(date_str, run_id) if mode == "daily" else None

    return json_response(
        201,
        {
            "runId": run_id,
            "alias": alias,
            "mode": mode,
            "date": date_str,
            "position": position,
            **result,
        },
    )


def handle_get_leaderboard(query_params: dict) -> dict:
    if not _runs_table:
        return json_response(500, {"error": "Tabla DynamoDB no configurada."})

    date_str = query_params.get("date") or utc_today_str()
    try:
        limit = max(1, min(50, int(query_params.get("limit", 20))))
    except ValueError:
        limit = 20

    response = _runs_table.query(
        KeyConditionExpression=Key("pk").eq(f"DAILY#{date_str}"),
        ScanIndexForward=False,
        Limit=limit,
    )

    entries = []
    for idx, item in enumerate(response.get("Items", []), start=1):
        entries.append(
            {
                "pos": idx,
                "runId": item.get("runId"),
                "alias": item.get("alias"),
                "rankTitle": item.get("rankTitle"),
                "rankShort": item.get("rankShort"),
                "score": item.get("score", 0),
                "survived": item.get("survived", False),
                "createdAt": item.get("createdAt"),
            }
        )

    return json_response(200, {"date": date_str, "entries": entries})


def handle_get_stats() -> dict:
    if not _runs_table:
        return json_response(500, {"error": "Tabla DynamoDB no configurada."})

    date_str = utc_today_str()
    global_item = (
        _runs_table.get_item(Key={"pk": "META#STATS", "sk": "GLOBAL"}).get("Item") or {}
    )
    total_runs = int(global_item.get("totalRuns", 0))
    total_survived = int(global_item.get("totalSurvived", 0))
    survival_rate = round((total_survived / total_runs) * 100) if total_runs > 0 else 0

    today_daily = _runs_table.query(
        KeyConditionExpression=Key("pk").eq(f"DAILY#{date_str}"),
        Select="COUNT",
    ).get("Count", 0)
    today_free = _runs_table.query(
        KeyConditionExpression=Key("pk").eq(f"FREE#{date_str}"),
        Select="COUNT",
    ).get("Count", 0)

    scenario_items = _runs_table.query(
        KeyConditionExpression=Key("pk").eq("META#SCENARIO")
    ).get("Items", [])

    scenario_stats = []
    for item in scenario_items:
        scenario_id = item.get("sk")
        attempts = int(item.get("attempts", 0))
        fails = int(item.get("fails", 0))
        if attempts <= 0 or scenario_id not in SCENARIOS_BY_ID:
            continue
        fail_rate = round((fails / attempts) * 100)
        scenario_stats.append(
            {
                "id": scenario_id,
                "title": SCENARIOS_BY_ID[scenario_id]["title"],
                "attempts": attempts,
                "fails": fails,
                "failRate": fail_rate,
            }
        )

    scenario_stats.sort(key=lambda s: (s["failRate"], s["fails"]), reverse=True)
    most_failed = scenario_stats[0] if scenario_stats else None

    return json_response(
        200,
        {
            "date": date_str,
            "totalRuns": total_runs,
            "todayRuns": today_daily + today_free,
            "survivalRate": survival_rate,
            "mostFailedScenario": most_failed,
            "topFailedScenarios": scenario_stats[:5],
        },
    )


def lambda_handler(event: dict, context) -> dict:
    """Punto de entrada para Amazon API Gateway HTTP API (formato v2)."""
    http_info = event.get("requestContext", {}).get("http", {})
    method = http_info.get("method", "GET").upper()
    path = event.get("rawPath", "/health").rstrip("/") or "/"
    query_params = event.get("queryStringParameters") or {}

    try:
        if method == "GET" and path == "/health":
            return handle_health()
        if method == "GET" and path == "/scenarios":
            return handle_get_scenarios(query_params)
        if method == "POST" and path == "/runs":
            return handle_post_run(event.get("body", ""))
        if method == "GET" and path == "/leaderboard":
            return handle_get_leaderboard(query_params)
        if method == "GET" and path == "/stats":
            return handle_get_stats()
        return json_response(404, {"error": f"Ruta no encontrada: {method} {path}"})
    except ClientError as err:
        print(f"DynamoDB ClientError: {err}")
        return json_response(500, {"error": "Error interno al consultar datos en AWS."})
