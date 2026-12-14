import { Activity, Flame, ShieldCheck, Timer, Wallet } from "lucide-react";
import SegmentedBar, { getMetricPalette } from "./SegmentedBar.jsx";

function formatClock(totalSeconds) {
  const mins = Math.floor(totalSeconds / 60);
  const secs = totalSeconds % 60;
  return `${String(mins).padStart(2, "0")}:${String(secs).padStart(2, "0")}`;
}

export default function GameHud({
  dayNumber,
  totalDays,
  dayName,
  incidentNumber,
  totalIncidents,
  mode,
  stats,
  score,
  turnSeconds,
}) {
  const budgetPalette = getMetricPalette(stats.budget, "dark");
  const securityPalette = getMetricPalette(stats.security, "dark");
  const stabilityPalette = getMetricPalette(stats.stability, "dark");

  const isDaily = mode === "daily";

  return (
    <header className="w-full shrink-0 border-b-2 border-[#11100F] bg-[#1E1C1A] px-4 py-3 text-[#F6F3EC] lg:px-6">
      <div className="mx-auto flex max-w-[1440px] flex-wrap items-center justify-between gap-3 lg:flex-nowrap">
        {/* Izquierda: Marca + Dia limpio sin manana/tarde */}
        <div className="flex items-center gap-3">
          <div className="flex items-center gap-2">
            <div className="flex h-8 w-8 items-center justify-center rounded border border-[#11100F] bg-[#E85D2A]">
              <Flame className="h-5 w-5 text-white" />
            </div>
            <span className="text-lg font-bold tracking-tight">CLOUDBURN</span>
          </div>
          <div className="hidden h-6 w-px bg-[#332F2B] sm:block" />
          <div className="flex flex-wrap items-center gap-2">
            <span className="rounded border border-[#332F2B] bg-[#2A2724] px-2.5 py-1 font-mono text-xs font-bold tracking-wider text-[#F5A623]">
              {isDaily
                ? `DÍA ${String(dayNumber).padStart(2, "0")} / ${String(totalDays).padStart(2, "0")} · ${dayName}`
                : `PRÁCTICA PREVIA · ALERTA ${incidentNumber} / ${totalIncidents}`}
            </span>
          </div>
        </div>

        {/* Centro: 3 barras vitales segmentadas */}
        <div className="order-3 flex w-full flex-wrap items-center justify-between gap-3 border-t border-[#332F2B] pt-2.5 lg:order-2 lg:w-auto lg:flex-nowrap lg:gap-5 lg:border-t-0 lg:pt-0">
          <div className="flex flex-col gap-1">
            <div className="flex items-center justify-between gap-2">
              <div className="flex items-center gap-1.5 text-[#D6D0C4]">
                <Wallet className={`h-3.5 w-3.5 ${budgetPalette.text}`} />
                <span className="font-mono text-[11px] tracking-wider">PRESUPUESTO</span>
              </div>
              <span className={`font-mono text-xs font-bold ${budgetPalette.text}`}>
                {stats.budget}/100
              </span>
            </div>
            <SegmentedBar value={stats.budget} theme="dark" size="sm" />
          </div>

          <div className="hidden h-7 w-px bg-[#332F2B] lg:block" />

          <div className="flex flex-col gap-1">
            <div className="flex items-center justify-between gap-2">
              <div className="flex items-center gap-1.5 text-[#D6D0C4]">
                <ShieldCheck className={`h-3.5 w-3.5 ${securityPalette.text}`} />
                <span className="font-mono text-[11px] tracking-wider">SEGURIDAD</span>
              </div>
              <span className={`font-mono text-xs font-bold ${securityPalette.text}`}>
                {stats.security}/100
              </span>
            </div>
            <SegmentedBar value={stats.security} theme="dark" size="sm" />
          </div>

          <div className="hidden h-7 w-px bg-[#332F2B] lg:block" />

          <div className="flex flex-col gap-1">
            <div className="flex items-center justify-between gap-2">
              <div className="flex items-center gap-1.5 text-[#D6D0C4]">
                <Activity className={`h-3.5 w-3.5 ${stabilityPalette.text}`} />
                <span className="font-mono text-[11px] tracking-wider">ESTABILIDAD</span>
              </div>
              <span className={`font-mono text-xs font-bold ${stabilityPalette.text}`}>
                {stats.stability}/100
              </span>
            </div>
            <SegmentedBar value={stats.stability} theme="dark" size="sm" />
          </div>
        </div>

        {/* Derecha: Puntaje + Reloj de turno */}
        <div className="order-2 flex items-center gap-2.5 lg:order-3">
          {isDaily && (
            <div className="rounded border border-[#332F2B] bg-[#2A2724] px-3 py-1.5">
              <span className="font-mono text-sm font-bold tracking-wider text-[#F6F3EC]">
                {String(score).padStart(4, "0")} PTS
              </span>
            </div>
          )}
          <div className="flex items-center gap-2 rounded border border-[#332F2B] bg-[#141311] px-2.5 py-1">
            <Timer className="h-4 w-4 text-[#F5A623]" />
            <div className="flex flex-col leading-none">
              <span className="font-mono text-sm font-bold tracking-wider text-[#F6F3EC]">
                {formatClock(turnSeconds)}
              </span>
              <span className="font-mono text-[9px] tracking-widest text-[#9E978E]">
                TURNO
              </span>
            </div>
          </div>
        </div>
      </div>
    </header>
  );
}
