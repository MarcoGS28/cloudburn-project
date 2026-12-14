import { useEffect, useState } from "react";
import {
  Activity,
  AlertTriangle,
  ArrowRight,
  CheckCircle2,
  Flame,
  Loader2,
  OctagonAlert,
  ShieldCheck,
  Terminal,
  Trophy,
  Wallet,
} from "lucide-react";
import BetoCompanion from "./BetoCompanion.jsx";
import GameHud from "./GameHud.jsx";
import SystemMonitor from "./SystemMonitor.jsx";

const OPTION_KEYS = ["A", "B", "C"];

function formatDelta(value) {
  if (value > 0) return `+${String(value).padStart(2, "0")}`;
  if (value < 0) return `-${String(Math.abs(value)).padStart(2, "0")}`;
  return "00";
}

function deltaChipStyle(value) {
  if (value > 0) return "bg-[#DCFCE7] text-[#166534]";
  if (value < 0) return "bg-[#FEF3C7] text-[#92400E]";
  return "bg-[#E8E2D5] text-[#59413A]";
}

function outcomeBadgeStyle(status) {
  if (status === "CONTENIDO") {
    return {
      className: "bg-[#DCFCE7] text-[#166534]",
      icon: CheckCircle2,
    };
  }
  if (status === "PARCHE TEMPORAL") {
    return {
      className: "bg-[#FEF3C7] text-[#92400E]",
      icon: AlertTriangle,
    };
  }
  return {
    className: "bg-[#FEE2E2] text-[#991B1B]",
    icon: OctagonAlert,
  };
}

function RetroAvatar() {
  return (
    <div className="flex h-8 w-8 shrink-0 items-center justify-center rounded-sm bg-[#23201D]">
      <svg className="h-6 w-6" fill="none" viewBox="0 0 24 24">
        <rect fill="#FFB59D" height="10" width="12" x="6" y="4" />
        <rect fill="#23201D" height="2" width="2" x="8" y="8" />
        <rect fill="#23201D" height="2" width="2" x="14" y="8" />
        <rect fill="#23201D" height="1.5" width="6" x="9" y="11" />
        <path
          d="M4 20C4 16.6863 6.68629 14 10 14H14C17.3137 14 20 16.6863 20 20V21H4V20Z"
          fill="#CC4916"
        />
      </svg>
    </div>
  );
}

export default function GameplayScreen({
  scenario,
  nextScenario,
  incidentNumber,
  totalIncidents,
  totalDays,
  mode,
  stats,
  score,
  nodeStates,
  turnSeconds,
  selectedOutcome,
  showHint,
  isGameOverPending,
  isSubmitting,
  onChooseOption,
  onRequestHint,
  onNextDay,
}) {
  const [pressedKey, setPressedKey] = useState(null);

  useEffect(() => {
    function handleKeyDown(event) {
      if (isSubmitting) return;
      const key = event.key.toUpperCase();

      if (!selectedOutcome) {
        const idx = OPTION_KEYS.indexOf(key);
        if (idx !== -1 && scenario?.options?.[idx]) {
          setPressedKey(key);
        }
      } else if (event.key === "Enter") {
        onNextDay();
      }
    }

    function handleKeyUp(event) {
      if (isSubmitting) return;
      const key = event.key.toUpperCase();
      setPressedKey(null);

      if (!selectedOutcome) {
        const idx = OPTION_KEYS.indexOf(key);
        if (idx !== -1 && scenario?.options?.[idx]) {
          onChooseOption(scenario.options[idx], key);
        }
      }
    }

    window.addEventListener("keydown", handleKeyDown);
    window.addEventListener("keyup", handleKeyUp);
    return () => {
      window.removeEventListener("keydown", handleKeyDown);
      window.removeEventListener("keyup", handleKeyUp);
    };
  }, [scenario, selectedOutcome, isSubmitting, onChooseOption, onNextDay]);

  const outcomeStyle = selectedOutcome
    ? outcomeBadgeStyle(selectedOutcome.option.outcomeStatus)
    : null;
  const OutcomeIcon = outcomeStyle?.icon;

  const isLastStep = isGameOverPending || incidentNumber >= totalIncidents;
  let nextLabel = "VER REPORTE FINAL";
  if (mode === "free") {
    nextLabel = `SIGUIENTE ALERTA (${incidentNumber + 1}/${totalIncidents})`;
  } else if (nextScenario) {
    nextLabel =
      nextScenario.dayNumber === scenario.dayNumber
        ? `OTRA ALERTA HOY · DÍA ${String(nextScenario.dayNumber).padStart(2, "0")} · ${nextScenario.dayName}`
        : `SIGUIENTE DÍA · DÍA ${String(nextScenario.dayNumber).padStart(2, "0")} · ${nextScenario.dayName}`;
  }

  return (
    <div className="flex min-h-screen flex-col bg-[#E8E2D5] text-[#1E1C14] select-none">
      <GameHud
        dayNumber={scenario.dayNumber}
        totalDays={totalDays}
        dayName={scenario.dayName}
        incidentNumber={incidentNumber}
        totalIncidents={totalIncidents}
        mode={mode}
        stats={stats}
        score={score}
        turnSeconds={turnSeconds}
      />

      <main className="mx-auto grid w-full max-w-[1440px] flex-1 grid-cols-1 gap-4 p-4 sm:p-6 lg:grid-cols-12 lg:gap-5">
        <SystemMonitor nodeStates={nodeStates} stats={stats} />

        <div className="flex flex-col gap-4 lg:col-span-8">
          <BetoCompanion
            scenario={scenario}
            selectedOutcome={selectedOutcome}
            stats={stats}
            showHint={showHint}
            isGameOverPending={isGameOverPending}
            onRequestHint={onRequestHint}
          />

          <section className="flex flex-1 flex-col justify-between rounded-lg border-2 border-[#23201D] bg-[#F6F3EC] p-5 hardware-shadow sm:p-6">
            {!selectedOutcome ? (
              <>
                <div className="flex flex-wrap items-center justify-between gap-3 border-b-2 border-[#E8E2D5] pb-4">
                  <div className="inline-flex items-center gap-2 rounded border-2 border-[#23201D] bg-[#FEE2E2] px-3 py-1.5 text-[#991B1B]">
                    <Flame className="h-4 w-4 shrink-0" />
                    <span className="font-mono text-xs font-bold tracking-wider">
                      {scenario.category}
                    </span>
                  </div>

                  <div className="flex items-center gap-3 rounded border-2 border-[#23201D] bg-[#E8E2D5] px-3 py-1.5">
                    <RetroAvatar />
                    <span className="font-mono text-xs font-bold tracking-wide text-[#23201D]">
                      {scenario.sender}
                    </span>
                  </div>
                </div>

                <div className="my-auto py-5">
                  <p className="text-lg leading-snug font-semibold text-[#23201D] sm:text-xl">
                    {scenario.prompt}
                  </p>
                </div>

                <div className="flex flex-col gap-3">
                  {scenario.options.map((option, index) => {
                    const keyLabel = OPTION_KEYS[index];
                    return (
                      <button
                        key={option.id}
                        type="button"
                        onClick={() => onChooseOption(option, keyLabel)}
                        className={`hardware-btn flex w-full cursor-pointer items-center gap-4 rounded-lg border-2 border-[#23201D] bg-white px-4 py-3.5 text-left ${
                          pressedKey === keyLabel ? "is-pressed" : ""
                        }`}
                      >
                        <span className="flex h-9 w-9 shrink-0 items-center justify-center rounded border-2 border-[#23201D] bg-[#E8E2D5] font-mono text-sm font-bold text-[#23201D]">
                          [{keyLabel}]
                        </span>
                        <span className="text-sm font-semibold text-[#23201D] sm:text-base">
                          {option.label}
                        </span>
                      </button>
                    );
                  })}
                </div>
              </>
            ) : (
              <>
                <div className="flex flex-wrap items-center justify-between gap-3 border-b-2 border-[#E8E2D5] pb-4">
                  <div
                    className={`inline-flex items-center gap-2 rounded border-2 border-[#23201D] px-3 py-1.5 ${outcomeStyle.className}`}
                  >
                    <OutcomeIcon className="h-4 w-4 shrink-0" />
                    <span className="font-mono text-xs font-bold tracking-wider">
                      {selectedOutcome.option.outcomeStatus}
                    </span>
                  </div>

                  <span className="font-mono text-xs font-bold tracking-wider text-[#59413A]">
                    DECISIÓN EJECUTADA: [{selectedOutcome.keyLabel}]
                  </span>
                </div>

                <div className="py-4">
                  <p className="text-lg leading-snug font-bold text-[#23201D] sm:text-2xl">
                    {selectedOutcome.option.reaction}
                  </p>
                </div>

                <div className="flex flex-wrap items-center gap-2.5 pb-4">
                  <div
                    className={`inline-flex items-center gap-2 rounded border-2 border-[#23201D] px-3 py-1.5 font-mono text-xs font-bold ${deltaChipStyle(
                      selectedOutcome.option.effects.budget
                    )}`}
                  >
                    <Wallet className="h-4 w-4 shrink-0" />
                    <span>{formatDelta(selectedOutcome.option.effects.budget)} PRESUPUESTO</span>
                  </div>

                  <div
                    className={`inline-flex items-center gap-2 rounded border-2 border-[#23201D] px-3 py-1.5 font-mono text-xs font-bold ${deltaChipStyle(
                      selectedOutcome.option.effects.security
                    )}`}
                  >
                    <ShieldCheck className="h-4 w-4 shrink-0" />
                    <span>{formatDelta(selectedOutcome.option.effects.security)} SEGURIDAD</span>
                  </div>

                  <div
                    className={`inline-flex items-center gap-2 rounded border-2 border-[#23201D] px-3 py-1.5 font-mono text-xs font-bold ${deltaChipStyle(
                      selectedOutcome.option.effects.stability
                    )}`}
                  >
                    <Activity className="h-4 w-4 shrink-0" />
                    <span>{formatDelta(selectedOutcome.option.effects.stability)} ESTABILIDAD</span>
                  </div>

                  {mode === "daily" && (
                    <div className="inline-flex items-center gap-2 rounded border-2 border-[#23201D] bg-[#1E1C1A] px-3 py-1.5 font-mono text-xs font-bold text-[#F3EFE6]">
                      <Trophy className="h-4 w-4 shrink-0 text-[#F5A623]" />
                      <span>+{selectedOutcome.turnPoints} PTS</span>
                    </div>
                  )}
                </div>

                <div className="mb-5 flex flex-col gap-2.5 rounded-lg border-2 border-[#23201D] bg-[#DCE6F2] p-4 text-[#1D3B66]">
                  <div className="flex flex-wrap items-center justify-between gap-2">
                    <div className="flex items-center gap-2 font-mono text-xs font-bold tracking-wider">
                      <Terminal className="h-4 w-4 shrink-0" />
                      <span>MANUAL DE CAMPO // EN LA VIDA REAL CON AWS</span>
                    </div>
                    <div className="flex flex-wrap gap-1.5">
                      {selectedOutcome.option.awsServices.map((service) => (
                        <span
                          key={service}
                          className="rounded bg-[#1E1C1A] px-2 py-0.5 font-mono text-[11px] font-bold text-[#F3EFE6]"
                        >
                          {service}
                        </span>
                      ))}
                    </div>
                  </div>
                  <p className="text-sm leading-relaxed sm:text-base">
                    {selectedOutcome.option.awsLesson}
                  </p>
                </div>

                <button
                  type="button"
                  disabled={isSubmitting}
                  onClick={onNextDay}
                  className="flex w-full cursor-pointer items-center justify-center gap-3 rounded-lg border-2 border-[#23201D] border-b-4 border-b-[#9A3412] bg-[#E85D2A] px-6 py-3.5 font-mono text-sm font-bold tracking-wider text-[#FFFDF9] transition-all hover:bg-[#D95322] active:translate-y-0.5 disabled:opacity-70"
                >
                  {isSubmitting ? (
                    <>
                      <Loader2 className="h-5 w-5 animate-spin" />
                      <span>GUARDANDO RESULTADO EN AWS...</span>
                    </>
                  ) : isLastStep ? (
                    <>
                      <span>
                        {isGameOverPending
                          ? "VER BOLETÍN DE INCIDENTE"
                          : mode === "daily"
                          ? "VER REPORTE FINAL"
                          : "TERMINAR PRÁCTICA PREVIA"}
                      </span>
                      <ArrowRight className="h-5 w-5" />
                    </>
                  ) : (
                    <>
                      <span>{nextLabel}</span>
                      <ArrowRight className="h-5 w-5" />
                    </>
                  )}
                </button>
              </>
            )}
          </section>
        </div>
      </main>
    </div>
  );
}
