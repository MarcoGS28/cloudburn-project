import {
  Activity,
  AlertTriangle,
  Award,
  BarChart3,
  CheckCircle2,
  Cloud,
  Flame,
  Home,
  OctagonAlert,
  ShieldCheck,
  Sparkles,
  Trophy,
  Wallet,
} from "lucide-react";
import SegmentedBar, { getMetricPalette } from "./SegmentedBar.jsx";

const METRIC_LABELS = {
  budget: "PRESUPUESTO",
  security: "SEGURIDAD",
  stability: "ESTABILIDAD",
};

function buildTacticalPostMortem(runResult) {
  const decisions = runResult.verifiedDecisions || [];
  const best = decisions.find((d) => d.quality === "best") || decisions[0];
  const risky =
    decisions.find((d) => d.quality === "risky") ||
    decisions.find((d) => d.quality === "tradeoff");

  const bestMove = best
    ? `El ${best.dayName || `Día ${best.day}`} resolviste "${best.title}" aplicando buenas prácticas con ${(best.awsServices || ["AWS"]).slice(0, 2).join(" y ")}.`
    : "Mantuviste la operación activa frente a las primeras alertas del turno.";

  const biggestRisk = risky
    ? `El ${risky.dayName || `Día ${risky.day}`} ("${risky.title}") elegiste una salida que puso presión sobre tus indicadores.`
    : "No tomaste decisiones de alto riesgo; mantuviste un criterio consistente de lunes a sábado.";

  const awsTip =
    "Combina AWS Budgets con alertas tempranas, permisos mínimos en IAM y servicios serverless (Lambda, DynamoDB y CloudFront) para operar con control.";

  return { bestMove, biggestRisk, awsTip };
}

function postMortemBadgeText(source) {
  if (source === "bedrock") return "AMAZON BEDROCK · NOVA LITE";
  if (source === "bedrock-cache") return "AMAZON BEDROCK · CACHÉ DYNAMODB";
  return "AWS LAMBDA · RESPALDO BEDROCK";
}

export default function FinalReportScreen({
  runResult,
  postMortem: remotePostMortem,
  leaderboard,
  stats,
  hintsUsed,
  onPlayAgain,
  onOpenInfo,
}) {
  const isDaily = runResult.mode === "daily";
  const survived = runResult.survived;
  const totalDays = runResult.totalDays || 6;
  const finalStats = runResult.finalStats || { budget: 0, security: 0, stability: 0 };
  const postMortem = remotePostMortem || buildTacticalPostMortem(runResult);
  const sourceBadge = postMortemBadgeText(remotePostMortem?.source);

  const budgetPalette = getMetricPalette(finalStats.budget, "light");
  const securityPalette = getMetricPalette(finalStats.security, "light");
  const stabilityPalette = getMetricPalette(finalStats.stability, "light");

  const topEntries = leaderboard.slice(0, 10);
  const mostFailed = stats?.mostFailedScenario;
  const betoImg = survived ? "/beto/beto-happy.jpg" : "/beto/beto-panic.jpg";

  return (
    <div className="flex min-h-screen flex-col bg-[#E8E2D5] text-[#1E1C14]">
      <header className="w-full border-b-2 border-[#1E1C14] bg-[#1E1C14] text-[#F6F0E3]">
        <div className="mx-auto flex w-full max-w-5xl flex-wrap items-center justify-between gap-3 px-6 py-3">
          <div className="flex items-center gap-2.5">
            <Flame className="h-5 w-5 text-[#CC4916]" />
            <span className="text-lg font-bold tracking-tight">CLOUDBURN</span>
          </div>
          <div className="flex items-center gap-2.5">
            <span className="rounded border border-[#8D7168] bg-[#333028] px-2.5 py-1 font-mono text-[11px]">
              {isDaily
                ? `REPORTE FINAL // DÍA ${String(runResult.daysCompleted || totalDays).padStart(2, "0")} / ${String(totalDays).padStart(2, "0")}`
                : `PRÁCTICA COMPLETADA // ${runResult.incidentsCompleted || 3} ALERTAS`}
            </span>
            <span className="rounded bg-[#CC4916] px-2.5 py-1 font-mono text-[11px] font-bold text-white">
              {isDaily ? "RUTINA OFICIAL" : "PRÁCTICA PREVIA"}
            </span>
          </div>
        </div>
      </header>

      <main className="mx-auto flex w-full max-w-5xl flex-1 flex-col gap-6 px-4 py-6 sm:px-6">
        {/* 1. Hero de cierre (diferenciado entre Reto del Dia y Practica Libre) */}
        <section
          className={`rounded-lg border-2 border-[#1E1C14] p-6 hardware-shadow ${
            survived ? "bg-[#F9F3E6]" : "bg-[#FFF5F5]"
          }`}
        >
          <div className="flex flex-col justify-between gap-6 lg:flex-row lg:items-start">
            <div className="flex flex-1 flex-col gap-3 sm:flex-row sm:items-start sm:gap-4">
              <img
                src={betoImg}
                alt="Reacción final de Beto"
                className="h-24 w-24 shrink-0 rounded-lg border-2 border-[#1E1C14] object-cover hardware-shadow-sm"
              />
              <div className="flex flex-1 flex-col gap-2.5">
                <div className="flex flex-wrap items-center gap-2.5">
                  {survived ? (
                    <span className="inline-flex items-center gap-1.5 rounded border-2 border-[#1E1C14] bg-[#76FCA3] px-3 py-1 font-mono text-xs font-bold text-[#005229]">
                      {isDaily
                        ? `SEMANA COMPLETADA · ${totalDays} DÍAS SOBREVIVIDOS`
                        : "PRÁCTICA COMPLETADA · LISTO PARA PRODUCCIÓN"}
                    </span>
                  ) : (
                    <span className="inline-flex items-center gap-1.5 rounded border-2 border-[#1E1C14] bg-[#FEE2E2] px-3 py-1 font-mono text-xs font-bold text-[#991B1B]">
                      <OctagonAlert className="h-4 w-4" />
                      {isDaily ? "SISTEMA CAÍDO" : "PRÁCTICA INTERRUMPIDA"} · DÍA{" "}
                      {String(runResult.failedDay || 1).padStart(2, "0")} (
                      {METRIC_LABELS[runResult.failedMetric] || "COLAPSO"} EN 0)
                    </span>
                  )}
                </div>

                {!survived && runResult.gameOverHeadline && (
                  <p className="rounded border-2 border-[#991B1B] bg-[#FEE2E2] px-3 py-2 text-sm font-bold text-[#991B1B]">
                    {runResult.gameOverHeadline}
                  </p>
                )}

                <p className="text-sm leading-relaxed text-[#332F2B]">
                  <strong>Beto:</strong>{" "}
                  {survived
                    ? isDaily
                      ? `"¡Lo logramos, ${runResult.alias}! Sobrevivimos de lunes a sábado y los inversores quedaron felices."`
                      : `"¡Buen calentamiento, ${runResult.alias}! Ya le agarraste el pulso a la consola; ahora sí vamos por la rutina oficial de 6 días."`
                    : `"¡Qué turno tan duro, ${runResult.alias}! Pero mejor equivocarse aquí que recibir un sudo rm real."`}
                </p>

                <div className="flex flex-wrap items-center gap-2.5">
                  {isDaily && (
                    <div className="inline-flex items-center gap-2 rounded border-2 border-[#1E1C14] bg-[#F4EDE0] px-3 py-1">
                      <Award className="h-4 w-4 text-[#CC4916]" />
                      <span className="text-base font-bold text-[#1E1C14]">
                        {runResult.rankTitle}
                      </span>
                    </div>
                  )}
                  <span className="font-mono text-xs text-[#59413A]">
                    OPERADOR: <strong className="text-[#1E1C14]">{runResult.alias}</strong> ·
                    PISTAS USADAS: <strong className="text-[#1E1C14]">{hintsUsed}</strong>
                  </span>
                  {isDaily && runResult.position ? (
                    <span className="rounded bg-[#1E1C14] px-2 py-0.5 font-mono text-xs text-[#76FCA3]">
                      POSICIÓN HOY #{String(runResult.position).padStart(2, "0")}
                    </span>
                  ) : null}
                </div>
              </div>
            </div>

            {isDaily && (
              <div className="flex min-w-[250px] flex-col items-start justify-center rounded border-2 border-[#1E1C14] bg-[#1E1C14] p-4 text-[#F6F0E3] lg:items-end">
                <span className="font-mono text-[11px] tracking-wider text-[#E1BFB5]">
                  PUNTAJE FINAL
                </span>
                <div className="my-0.5 font-mono text-3xl font-bold tracking-tight text-[#FFF9EC]">
                  {String(runResult.score).padStart(4, "0")} PTS
                </div>
                <span className="font-mono text-[11px] text-[#76FCA3]">
                  EQUILIBRIO +{runResult.balanceBonus || 0} · VELOCIDAD +
                  {runResult.speedBonus || 0}
                </span>
              </div>
            )}
          </div>

          {/* 3 barras finales */}
          <div className="mt-6 grid grid-cols-1 gap-4 border-t-2 border-[#1E1C14] pt-5 md:grid-cols-3">
            <div className="flex flex-col gap-2 rounded border-2 border-[#1E1C14] bg-[#F4EDE0] p-3">
              <div className="flex items-center justify-between font-mono text-xs font-bold">
                <div className="flex items-center gap-1.5">
                  <Wallet className="h-4 w-4" />
                  <span>PRESUPUESTO</span>
                </div>
                <span className={budgetPalette.text}>{finalStats.budget}/100</span>
              </div>
              <SegmentedBar value={finalStats.budget} theme="light" />
            </div>

            <div className="flex flex-col gap-2 rounded border-2 border-[#1E1C14] bg-[#F4EDE0] p-3">
              <div className="flex items-center justify-between font-mono text-xs font-bold">
                <div className="flex items-center gap-1.5">
                  <ShieldCheck className="h-4 w-4" />
                  <span>SEGURIDAD</span>
                </div>
                <span className={securityPalette.text}>{finalStats.security}/100</span>
              </div>
              <SegmentedBar value={finalStats.security} theme="light" />
            </div>

            <div className="flex flex-col gap-2 rounded border-2 border-[#1E1C14] bg-[#F4EDE0] p-3">
              <div className="flex items-center justify-between font-mono text-xs font-bold">
                <div className="flex items-center gap-1.5">
                  <Activity className="h-4 w-4" />
                  <span>ESTABILIDAD</span>
                </div>
                <span className={stabilityPalette.text}>{finalStats.stability}/100</span>
              </div>
              <SegmentedBar value={finalStats.stability} theme="light" />
            </div>
          </div>

          <div className="mt-6 flex justify-end">
            <button
              type="button"
              onClick={onPlayAgain}
              className="hardware-btn inline-flex cursor-pointer items-center gap-2 rounded border-2 border-[#1E1C14] border-b-4 bg-[#CC4916] px-6 py-3 font-mono text-sm font-bold text-white hover:bg-[#A83300]"
            >
              <Home className="h-4 w-4" />
              <span>IR AL MENÚ PRINCIPAL</span>
            </button>
          </div>
        </section>

        {/* 2. Post-Mortem del Arquitecto IA (util tanto en Reto como en Practica) */}
        <section className="rounded-lg border-2 border-[#1E1C14] bg-[#D6E3FF] p-6 text-[#2A4773] hardware-shadow">
          <div className="mb-5 flex flex-wrap items-center justify-between gap-3">
            <div className="flex items-center gap-2.5">
              <Sparkles className="h-5 w-5 text-[#2A4773]" />
              <h2 className="text-xl font-bold text-[#001B3D]">
                POST-MORTEM DEL ARQUITECTO IA
              </h2>
            </div>
            <span className="rounded bg-[#1E1C14] px-2.5 py-1 font-mono text-[11px] font-bold text-[#F6F0E3]">
              {sourceBadge}
            </span>
          </div>

          <div className="grid grid-cols-1 gap-4 md:grid-cols-3">
            <article className="flex flex-col gap-2 rounded border-2 border-[#1E1C14] bg-[#F9F3E6] p-4 text-[#1E1C14]">
              <div className="flex items-center gap-2 font-mono text-xs font-bold text-[#006D38]">
                <CheckCircle2 className="h-4 w-4 shrink-0" />
                <span>TU MEJOR JUGADA</span>
              </div>
              <p className="text-sm leading-relaxed">{postMortem.bestMove}</p>
            </article>

            <article className="flex flex-col gap-2 rounded border-2 border-[#1E1C14] bg-[#F9F3E6] p-4 text-[#1E1C14]">
              <div className="flex items-center gap-2 font-mono text-xs font-bold text-[#A83300]">
                <AlertTriangle className="h-4 w-4 shrink-0" />
                <span>TU MAYOR RIESGO</span>
              </div>
              <p className="text-sm leading-relaxed">{postMortem.biggestRisk}</p>
            </article>

            <article className="flex flex-col gap-2 rounded border-2 border-[#1E1C14] bg-[#F9F3E6] p-4 text-[#1E1C14]">
              <div className="flex items-center gap-2 font-mono text-xs font-bold text-[#415C89]">
                <Cloud className="h-4 w-4 shrink-0" />
                <span>CONSEJO PARA PRODUCCIÓN REAL</span>
              </div>
              <p className="text-sm leading-relaxed">{postMortem.awsTip}</p>
            </article>
          </div>
        </section>

        {/* 3. Ranking Oficial y Telemetria: solo visibles en el modo competitivo Reto del Dia */}
        {isDaily && (
          <section className="grid grid-cols-1 gap-6 lg:grid-cols-2">
            <div className="flex flex-col gap-4 rounded-lg border-2 border-[#1E1C14] bg-[#1E1C14] p-5 text-[#F6F0E3]">
              <div className="flex items-center gap-2 border-b border-[#8D7168] pb-3">
                <Trophy className="h-5 w-5 text-[#CC4916]" />
                <h3 className="font-mono text-sm font-bold tracking-wide">
                  RANKING // RUTINA DEL DÍA
                </h3>
              </div>

              {topEntries.length === 0 ? (
                <p className="py-4 font-mono text-xs text-[#D6D0C4]">
                  No hay entradas registradas hoy.
                </p>
              ) : (
                <div className="overflow-x-auto">
                  <table className="w-full border-collapse text-left font-mono text-xs">
                    <thead>
                      <tr className="border-b border-[#8D7168] text-[#E1BFB5]">
                        <th className="py-2 pr-2 font-medium">POS</th>
                        <th className="px-2 py-2 font-medium">ALIAS</th>
                        <th className="px-2 py-2 font-medium">RANGO</th>
                        <th className="py-2 pl-2 text-right font-medium">PTS</th>
                      </tr>
                    </thead>
                    <tbody className="divide-y divide-[#333028]">
                      {topEntries.map((entry) => {
                        const isCurrent =
                          entry.alias?.toLowerCase() === runResult.alias?.toLowerCase();
                        return (
                          <tr
                            key={entry.runId}
                            className={
                              isCurrent
                                ? "border-l-4 border-[#CC4916] bg-[#CC4916]/20"
                                : ""
                            }
                          >
                            <td
                              className={`py-2.5 pr-2 font-bold ${
                                isCurrent
                                  ? "pl-2 text-[#FFDBD0]"
                                  : entry.pos === 1
                                  ? "text-[#FFB59D]"
                                  : "text-[#E1BFB5]"
                              }`}
                            >
                              #{String(entry.pos).padStart(2, "0")}
                            </td>
                            <td className="px-2 py-2.5">
                              <div className="flex items-center gap-2">
                                <span className={isCurrent ? "font-bold text-white" : ""}>
                                  {entry.alias}
                                </span>
                                {isCurrent && (
                                  <span className="rounded bg-[#CC4916] px-1.5 py-0.5 text-[10px] font-bold text-white">
                                    TÚ
                                  </span>
                                )}
                              </div>
                            </td>
                            <td
                              className={`px-2 py-2.5 ${
                                isCurrent ? "text-[#FFDBD0]" : "text-[#E1BFB5]"
                              }`}
                            >
                              {entry.rankShort || entry.rankTitle}
                            </td>
                            <td
                              className={`py-2.5 pl-2 text-right font-bold ${
                                isCurrent ? "text-white" : ""
                              }`}
                            >
                              {String(entry.score).padStart(4, "0")} PTS
                            </td>
                          </tr>
                        );
                      })}
                    </tbody>
                  </table>
                </div>
              )}
            </div>

            <div className="flex flex-col gap-4 rounded-lg border-2 border-[#1E1C14] bg-[#F9F3E6] p-5 hardware-shadow">
              <div className="flex items-center gap-2 border-b-2 border-[#1E1C14] pb-3">
                <BarChart3 className="h-5 w-5 text-[#1E1C14]" />
                <h3 className="text-lg font-bold text-[#1E1C14]">
                  TELEMETRÍA DE LA COMUNIDAD
                </h3>
              </div>

              <div className="flex flex-col gap-4">
                <div className="flex items-center justify-between rounded border-2 border-[#1E1C14] bg-[#F4EDE0] p-3">
                  <span className="text-sm font-medium text-[#59413A]">
                    Total de partidas hoy
                  </span>
                  <span className="font-mono text-2xl font-bold text-[#1E1C14]">
                    {stats?.todayRuns ?? 0}
                  </span>
                </div>

                <div className="flex flex-col gap-2 rounded border-2 border-[#1E1C14] bg-[#F4EDE0] p-3">
                  <div className="flex items-center justify-between">
                    <span className="text-sm font-medium text-[#59413A]">
                      Tasa de supervivencia global
                    </span>
                    <span className="font-mono text-sm font-bold text-[#006D38]">
                      {stats?.survivalRate ?? 0}%
                    </span>
                  </div>
                  <SegmentedBar
                    value={stats?.survivalRate ?? 0}
                    theme="light"
                    forceColor="bg-[#58DF89]"
                  />
                </div>

                <div className="flex flex-col gap-2 rounded border-2 border-[#1E1C14] bg-[#F4EDE0] p-3">
                  <div className="flex items-start justify-between gap-2">
                    <div className="flex flex-col">
                      <span className="text-xs text-[#59413A]">
                        Crisis donde más falla la gente
                      </span>
                      <span className="text-sm font-bold text-[#1E1C14]">
                        {mostFailed
                          ? mostFailed.title
                          : "Recopilando datos de partidas"}
                      </span>
                    </div>
                    <span className="shrink-0 font-mono text-xs font-bold text-[#BA1A1A]">
                      {mostFailed ? `${mostFailed.failRate}% FALLA` : "--"}
                    </span>
                  </div>
                  <SegmentedBar
                    value={mostFailed ? mostFailed.failRate : 0}
                    theme="light"
                    forceColor="bg-[#BA1A1A]"
                  />
                </div>
              </div>
            </div>
          </section>
        )}
      </main>

      <footer className="mt-auto w-full border-t border-[#E1BFB5] bg-[#FFF9EC]">
        <div className="mx-auto flex w-full max-w-5xl flex-col items-center justify-between gap-3 px-6 py-4 sm:flex-row">
          <span className="text-base font-bold text-[#1E1C14]">
            CloudBurn: 6 Días en Producción
          </span>
          <nav className="flex items-center gap-6 font-mono text-xs">
            <button
              type="button"
              onClick={() => onOpenInfo("rules")}
              className="cursor-pointer text-[#59413A] transition-colors hover:text-[#1E1C14]"
            >
              Reglas
            </button>
            <button
              type="button"
              onClick={() => onOpenInfo("about")}
              className="cursor-pointer text-[#59413A] transition-colors hover:text-[#1E1C14]"
            >
              Acerca de
            </button>
          </nav>
        </div>
      </footer>
    </div>
  );
}
