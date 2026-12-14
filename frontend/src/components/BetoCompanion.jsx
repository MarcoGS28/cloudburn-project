import { HelpCircle } from "lucide-react";

const BETO_IMAGES = {
  welcome: "/beto/beto-welcome.jpg",
  nervous: "/beto/beto-nervous.jpg",
  happy: "/beto/beto-happy.jpg",
  panic: "/beto/beto-panic.jpg",
};

// Genera el dialogo de Beto en primera persona como compañero real de guardia.
function getBetoState({ scenario, selectedOutcome, stats, showHint, isGameOverPending }) {
  if (!selectedOutcome) {
    if (showHint) {
      return {
        mood: "nervous",
        tag: "PISTA DE BETO",
        bubbleBg: "bg-[#DCE6F2] text-[#1D3B66]",
        message: scenario.hint,
      };
    }
    const minStat = Math.min(stats.budget, stats.security, stats.stability);
    return {
      mood: minStat < 45 || scenario.dayNumber === 1 ? "nervous" : "welcome",
      tag: scenario.dayName === "PRÁCTICA" ? "CALENTAMIENTO" : `COMPAÑERO · ${scenario.dayName}`,
      bubbleBg: "bg-[#FFF9EC] text-[#23201D]",
      message: scenario.betoIntro,
    };
  }

  if (isGameOverPending) {
    return {
      mood: "panic",
      tag: "¡3312! ALERTA ROJA",
      bubbleBg: "bg-[#FEE2E2] text-[#991B1B]",
      message:
        "¡No puede ser! Una barra llegó a cero y el tablero está en llamas... creo que ahora sí nos hacen sudo rm.",
    };
  }

  const quality = selectedOutcome.option.quality;
  const { budget, security, stability } = stats;

  if (quality === "best") {
    if (security < 50 && budget >= 55) {
      return {
        mood: "happy",
        tag: "ALIVIADO",
        bubbleBg: "bg-[#DCFCE7] text-[#166534]",
        message:
          "¡Buen movimiento! Aún tenemos presupuesto, pero vigilemos seguridad en la próxima alerta.",
      };
    }
    if (budget < 50 && stability >= 55) {
      return {
        mood: "happy",
        tag: "ALIVIADO",
        bubbleBg: "bg-[#DCFCE7] text-[#166534]",
        message:
          "¡Bien resuelto! La app aguantó firme, aunque ahora toca cuidar la caja.",
      };
    }
    return {
      mood: "happy",
      tag: "¡BUENA JUGADA!",
      bubbleBg: "bg-[#DCFCE7] text-[#166534]",
      message:
        "¡Eso es! Así se apaga un incendio en AWS sin quemar la tarjeta de NovaCloud.",
    };
  }

  if (quality === "tradeoff") {
    if (budget >= 55 && security < 55) {
      return {
        mood: "nervous",
        tag: "CON CAUTELA",
        bubbleBg: "bg-[#FEF3C7] text-[#92400E]",
        message:
          "Uff... creo que aún tenemos presupuesto, pero sacrificamos demasiada seguridad.",
      };
    }
    if (budget < 55 && stability >= 55) {
      return {
        mood: "nervous",
        tag: "CON CAUTELA",
        bubbleBg: "bg-[#FEF3C7] text-[#92400E]",
        message:
          "Salimos del paso y la app sigue arriba, pero ese parche nos pegó duro en el presupuesto.",
      };
    }
    return {
      mood: "nervous",
      tag: "CON CAUTELA",
      bubbleBg: "bg-[#FEF3C7] text-[#92400E]",
      message:
        "Zafamos por ahora, pero ojo con acumular parches temporales si viene otro pico.",
    };
  }

  return {
    mood: "panic",
    tag: "EN PÁNICO",
    bubbleBg: "bg-[#FEE2E2] text-[#991B1B]",
    message:
      "¡Uy! Eso dolió en el monitor... respira hondo, dale un sorbo al café y recuperemos terreno ya.",
  };
}

export default function BetoCompanion({
  scenario,
  selectedOutcome,
  stats,
  showHint,
  isGameOverPending,
  onRequestHint,
}) {
  const beto = getBetoState({
    scenario,
    selectedOutcome,
    stats,
    showHint,
    isGameOverPending,
  });

  return (
    <section className="rounded-lg border-2 border-[#23201D] bg-[#F6F3EC] p-4 hardware-shadow">
      <div className="flex flex-col gap-4 sm:flex-row sm:items-center">
        {/* Retrato grande y protagonico de Beto */}
        <div className="flex shrink-0 items-center gap-3 sm:flex-col sm:gap-1.5">
          <img
            src={BETO_IMAGES[beto.mood]}
            alt="Beto, practicante de guardia"
            className="h-20 w-20 rounded-lg border-2 border-[#23201D] object-cover hardware-shadow-sm sm:h-24 sm:w-24"
          />
          <span className="rounded bg-[#1E1C1A] px-2.5 py-0.5 font-mono text-[10px] font-bold tracking-wider text-[#F6F3EC]">
            BETO · PRACTICANTE
          </span>
        </div>

        {/* Globo de dialogo de Beto + boton de pista */}
        <div className="flex flex-1 flex-col gap-3">
          <div className={`rounded-lg border-2 border-[#23201D] p-3.5 ${beto.bubbleBg}`}>
            <div className="mb-1 flex items-center justify-between gap-2">
              <span className="font-mono text-[11px] font-bold tracking-wider uppercase opacity-85">
                {beto.tag}
              </span>
            </div>
            <p className="text-sm leading-relaxed font-semibold sm:text-base">
              &ldquo;{beto.message}&rdquo;
            </p>
          </div>

          {!selectedOutcome && (
            <div className="flex items-center justify-between gap-3">
              <span className="font-mono text-[11px] text-[#59413A]">
                ¿Dudas con esta alerta? Consúltale a Beto antes de elegir.
              </span>
              <button
                type="button"
                onClick={onRequestHint}
                disabled={showHint}
                className={`inline-flex shrink-0 cursor-pointer items-center gap-1.5 rounded border-2 border-[#23201D] px-3.5 py-1.5 font-mono text-xs font-bold transition-colors ${
                  showHint
                    ? "cursor-default bg-[#DCE6F2] text-[#1D3B66]"
                    : "bg-[#E8E2D5] text-[#23201D] hover:bg-[#DCE6F2] hover:text-[#1D3B66]"
                }`}
              >
                <HelpCircle className="h-4 w-4 shrink-0" />
                <span>{showHint ? "PISTA ABIERTA" : "PEDIR PISTA"}</span>
              </button>
            </div>
          )}
        </div>
      </div>
    </section>
  );
}
