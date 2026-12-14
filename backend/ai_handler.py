"""Lambda de Post-Mortem IA: Amazon Bedrock (Converse API) + cache en DynamoDB + respaldo resiliente."""

from datetime import datetime, timezone
import hashlib
import json
import os

import boto3
from botocore.config import Config
from botocore.exceptions import ClientError

from scenarios import SCENARIOS_BY_ID

AWS_REGION = os.environ.get("AWS_REGION", "us-east-2")
AI_CACHE_TABLE_NAME = os.environ.get("AI_CACHE_TABLE_NAME", "")
BEDROCK_MODEL_ID = os.environ.get("BEDROCK_MODEL_ID", "amazon.nova-lite-v1:0")
MAX_OUTPUT_TOKENS = 350

_dynamodb = boto3.resource("dynamodb", region_name=AWS_REGION) if AI_CACHE_TABLE_NAME else None
_cache_table = _dynamodb.Table(AI_CACHE_TABLE_NAME) if _dynamodb else None

# Un solo intento rapido para degradar sin demora si la cuenta aun tiene cuota 0.
_bedrock_config = Config(
    retries={"total_max_attempts": 1},
    connect_timeout=4,
    read_timeout=10,
)
_bedrock = None


def get_bedrock_client():
    global _bedrock
    if _bedrock is None:
        _bedrock = boto3.client("bedrock-runtime", region_name=AWS_REGION, config=_bedrock_config)
    return _bedrock


def json_response(status_code: int, payload: dict) -> dict:
    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json; charset=utf-8",
            "Cache-Control": "no-store",
        },
        "body": json.dumps(payload, ensure_ascii=False),
    }


def build_cache_key(mode: str, survived: bool, failed_metric: str | None, decisions: list[dict]) -> str:
    """Genera una clave determinista segun la secuencia exacta de decisiones."""
    pairs = [f"{d.get('scenarioId')}:{d.get('optionId')}" for d in decisions]
    signature = f"{mode}|{survived}|{failed_metric or 'none'}|{'|'.join(pairs)}"
    return hashlib.sha256(signature.encode("utf-8")).hexdigest()[:24]


def enrich_decisions(decisions: list[dict]) -> list[dict]:
    enriched = []
    for idx, item in enumerate(decisions, start=1):
        scenario = SCENARIOS_BY_ID.get(item.get("scenarioId", ""))
        if not scenario:
            continue
        option = next(
            (opt for opt in scenario["options"] if opt["id"] == item.get("optionId")),
            None,
        )
        if not option:
            continue
        enriched.append(
            {
                "index": idx,
                "dayName": item.get("dayName") or f"Día {item.get('day', idx)}",
                "title": scenario["title"],
                "pillar": scenario["pillar"],
                "quality": option["quality"],
                "optionLabel": option["label"],
                "awsServices": option["awsServices"],
                "awsLesson": option["awsLesson"],
            }
        )
    return enriched


def build_fallback_analysis(
    survived: bool,
    failed_metric: str | None,
    final_stats: dict,
    enriched: list[dict],
) -> dict:
    """Diagnostico tactico en Python cuando Bedrock no esta disponible o tiene cuota en 0."""
    best = next((d for d in enriched if d["quality"] == "best"), None)
    risky = next((d for d in enriched if d["quality"] == "risky"), None)
    tradeoff = next((d for d in enriched if d["quality"] == "tradeoff"), None)

    if best:
        services = ", ".join(best["awsServices"][:2])
        best_move = (
            f"En {best['dayName']} resolviste \"{best['title']}\" aplicando buenas prácticas "
            f"con {services}, protegiendo la operación sin comprometer tus barras."
        )
    else:
        best_move = (
            "Lograste reaccionar ante las alertas iniciales, aunque conviene priorizar "
            "soluciones administradas de AWS en lugar de parches manuales."
        )

    weak_case = risky or tradeoff
    if weak_case:
        services = ", ".join(weak_case["awsServices"][:2])
        biggest_risk = (
            f"En {weak_case['dayName']} (\"{weak_case['title']}\") elegiste una salida "
            f"costosa o frágil. En producción, apoyarte en {services} evita ese riesgo."
        )
    else:
        biggest_risk = (
            "No tomaste decisiones de alto riesgo durante el turno; mantuviste un criterio "
            "equilibrado entre presupuesto, seguridad y estabilidad."
        )

    weakest_metric = failed_metric or min(
        ("budget", "security", "stability"),
        key=lambda m: int(final_stats.get(m, 50)),
    )
    if weakest_metric == "budget":
        aws_tip = (
            "Configura alertas tempranas en AWS Budgets, prefiere AWS Lambda frente a servidores "
            "ociosos 24/7 y usa caché en Amazon DynamoDB con maxTokens en Amazon Bedrock."
        )
    elif weakest_metric == "security":
        aws_tip = (
            "Activa MFA en tu AWS Builder ID, evita access keys en repositorios usando roles "
            "temporales con aws login y mantén tus buckets de Amazon S3 privados detrás de CloudFront."
        )
    else:
        aws_tip = (
            "Combina Amazon CloudFront con servicios Multi-AZ como AWS Lambda y Amazon DynamoDB, "
            "y despliega siempre cambios revisados con AWS CDK (cdk diff)."
        )

    return {
        "bestMove": best_move,
        "biggestRisk": biggest_risk,
        "awsTip": aws_tip,
        "source": "fallback",
        "modelId": BEDROCK_MODEL_ID,
        "usage": {"inputTokens": 0, "outputTokens": 0},
    }


def invoke_bedrock_postmortem(
    survived: bool,
    final_stats: dict,
    enriched: list[dict],
) -> dict | None:
    """Invoca Amazon Bedrock Converse API con Nova Lite y limite estricto de tokens."""
    lines = []
    for item in enriched:
        lines.append(
            f"- {item['dayName']} | {item['title']} | calidad={item['quality']} | "
            f"servicios={', '.join(item['awsServices'])}"
        )

    prompt = (
        "Eres un arquitecto cloud senior de AWS revisando una partida del simulador CloudBurn.\n"
        f"Resultado: {'Sobrevivio' if survived else 'Sistema caido'}.\n"
        f"Barras finales: Presupuesto={final_stats.get('budget', 0)}, "
        f"Seguridad={final_stats.get('security', 0)}, "
        f"Estabilidad={final_stats.get('stability', 0)}.\n"
        "Decisiones tomadas:\n"
        + "\n".join(lines)
        + "\n\nResponde UNICAMENTE en JSON valido sin bloques markdown con exactamente estas 3 claves "
        "en espanol claro (maximo 2 frases cortas por clave):\n"
        '{"bestMove": "...", "biggestRisk": "...", "awsTip": "..."}'
    )

    try:
        response = get_bedrock_client().converse(
            modelId=BEDROCK_MODEL_ID,
            messages=[{"role": "user", "content": [{"text": prompt}]}],
            inferenceConfig={"maxTokens": MAX_OUTPUT_TOKENS, "temperature": 0.4},
        )
        raw_text = response["output"]["message"]["content"][0]["text"].strip()
        if raw_text.startswith("```"):
            raw_text = raw_text.strip("`").replace("json", "", 1).strip()
        parsed = json.loads(raw_text)
        if not all(isinstance(parsed.get(k), str) and parsed[k].strip() for k in ("bestMove", "biggestRisk", "awsTip")):
            return None

        usage = response.get("usage", {})
        return {
            "bestMove": parsed["bestMove"].strip(),
            "biggestRisk": parsed["biggestRisk"].strip(),
            "awsTip": parsed["awsTip"].strip(),
            "source": "bedrock",
            "modelId": BEDROCK_MODEL_ID,
            "usage": {
                "inputTokens": int(usage.get("inputTokens", 0)),
                "outputTokens": int(usage.get("outputTokens", 0)),
            },
        }
    except (ClientError, KeyError, json.JSONDecodeError, ValueError) as err:
        print(f"Bedrock fallback activado: {err}")
        return None


def lambda_handler(event: dict, context) -> dict:
    """Endpoint POST /postmortem con consulta previa a cache DynamoDB y respaldo local."""
    try:
        payload = json.loads(event.get("body") or "{}")
    except json.JSONDecodeError:
        return json_response(400, {"error": "Cuerpo JSON invalido."})

    decisions = payload.get("decisions")
    if not isinstance(decisions, list) or not decisions:
        return json_response(400, {"error": "Se requieren las decisiones de la partida."})

    mode = payload.get("mode", "daily")
    survived = bool(payload.get("survived", True))
    failed_metric = payload.get("failedMetric")
    final_stats = payload.get("finalStats") or {"budget": 50, "security": 50, "stability": 50}

    cache_key = build_cache_key(mode, survived, failed_metric, decisions)

    # 1. Revisa primero cache en DynamoDB (costo $0 en patrones repetidos).
    if _cache_table:
        try:
            cached = _cache_table.get_item(Key={"cacheKey": cache_key}).get("Item")
            if cached and cached.get("source") == "bedrock":
                return json_response(
                    200,
                    {
                        "bestMove": cached["bestMove"],
                        "biggestRisk": cached["biggestRisk"],
                        "awsTip": cached["awsTip"],
                        "source": "bedrock-cache",
                        "modelId": cached.get("modelId", BEDROCK_MODEL_ID),
                        "usage": {"inputTokens": 0, "outputTokens": 0},
                    },
                )
        except ClientError as err:
            print(f"Error leyendo CloudBurnAiCache: {err}")

    enriched = enrich_decisions(decisions)

    # 2. Intenta invocar Amazon Bedrock Converse API (Nova Lite).
    bedrock_result = invoke_bedrock_postmortem(survived, final_stats, enriched)
    if bedrock_result:
        if _cache_table:
            try:
                _cache_table.put_item(
                    Item={
                        "cacheKey": cache_key,
                        "bestMove": bedrock_result["bestMove"],
                        "biggestRisk": bedrock_result["biggestRisk"],
                        "awsTip": bedrock_result["awsTip"],
                        "source": "bedrock",
                        "modelId": BEDROCK_MODEL_ID,
                        "createdAt": datetime.now(timezone.utc).isoformat(),
                    }
                )
            except ClientError as err:
                print(f"Error guardando CloudBurnAiCache: {err}")
        return json_response(200, bedrock_result)

    # 3. Respaldo resiliente si Bedrock esta limitado por cuota inicial.
    fallback_result = build_fallback_analysis(survived, failed_metric, final_stats, enriched)
    return json_response(200, fallback_result)
