import { ArrowRight, Coffee, HelpCircle, ShieldCheck } from "lucide-react";

export default function WelcomeBriefing({ alias, mode, onBeginShift, onBack }) {
  const operatorName = alias.trim() || "operador";
  const isPractice = mode === "free";

  return (
    <div className="flex min-h-screen items-center justify-center bg-[#E8E2D5] px-4 py-8 text-[#1E1C14]">
      <div className="w-full max-w-3xl rounded-lg border-2 border-[#23201D] bg-[#F6F3EC] p-6 hardware-shadow md:p-8">
        <div className="mb-5 flex flex-wrap items-center justify-between gap-3 border-b-2 border-[#23201D] pb-4">
          <div className="inline-flex items-center gap-2 rounded border-2 border-[#23201D] bg-[#DCE6F2] px-3 py-1 font-mono text-xs font-bold text-[#1D3B66]">
            <Coffee className="h-4 w-4" />
            <span>
              {isPractice
                ? "INDUCCIÓN RÁPIDA · 3 ALERTAS DE CALENTAMIENTO"
                : "BIENVENIDA · DÍA 01 · LUNES"}
            </span>
          </div>
          <span className="rounded bg-[#1E1C1A] px-2.5 py-1 font-mono text-[11px] font-bold text-[#F5A623]">
            {isPractice ? "PRÁCTICA PREVIA" : "RUTINA OFICIAL"}
          </span>
        </div>

        <div className="grid grid-cols-1 items-center gap-6 md:grid-cols-12">
          <div className="flex flex-col items-center md:col-span-4">
            <img
              src="/beto/beto-welcome.jpg"
              alt="Beto saludando con su taza de café"
              className="h-48 w-48 rounded-lg border-2 border-[#23201D] object-cover hardware-shadow-sm"
            />
            <span className="mt-3 rounded border border-[#23201D] bg-[#1E1C1A] px-3 py-1 font-mono text-xs font-bold text-[#F6F3EC]">
              BETO · PRACTICANTE
            </span>
          </div>

          <div className="space-y-3.5 md:col-span-8">
            <h1 className="text-2xl font-bold leading-snug text-[#1E1C14]">
              &ldquo;¡Por fin llegaste, {operatorName}! Bienvenido a tu primer día en NovaCloud.&rdquo;
            </h1>

            {isPractice ? (
              <p className="text-sm leading-relaxed text-[#332F2B] sm:text-base">
                Soy <strong>Beto</strong>, el practicante de guardia. Antes de lanzarnos a
                la semana oficial, hagamos un calentamiento rápido de{" "}
                <strong>3 alertas reales en AWS</strong> para que le agarres el pulso a la
                consola sin presión.
              </p>
            ) : (
              <p className="text-sm leading-relaxed text-[#332F2B] sm:text-base">
                Soy <strong>Beto</strong>, el practicante de guardia. Qué alivio tenerte al
                mando de la nube: esta semana de <strong>lunes a sábado</strong> tendrá días
                tranquilos y otros con doble susto. Estaremos preparados para cualquier
                situación... o eso espero.
              </p>
            )}

            <p className="text-sm leading-relaxed text-[#332F2B] sm:text-base">
              Aquí inicia tu recorrido: en cada alerta eliges cómo responder cuidando{" "}
              <strong>Presupuesto</strong>, <strong>Seguridad</strong> y{" "}
              <strong>Estabilidad</strong>. Si alguna barra cae a cero, nos hacen{" "}
              <code className="rounded bg-[#E8E2D5] px-1.5 py-0.5 font-mono text-xs italic text-[#1E1C14]">
                sudo rm
              </code>
              .
            </p>

            <div className="flex items-start gap-2.5 rounded border-2 border-[#23201D] bg-[#FFF9EC] p-3 text-xs text-[#332F2B]">
              <HelpCircle className="mt-0.5 h-4 w-4 shrink-0 text-[#CC4916]" />
              <span>
                <strong>Tip de Beto:</strong> Si en algún turno no estás seguro, presiona{" "}
                <span className="font-mono font-bold text-[#1E1C14]">PEDIR PISTA</span> y
                te paso lo que recuerdo antes de decidir.
              </span>
            </div>
          </div>
        </div>

        <div className="mt-6 flex flex-col-reverse items-center justify-between gap-3 border-t-2 border-[#E8E2D5] pt-5 sm:flex-row">
          <button
            type="button"
            onClick={onBack}
            className="w-full cursor-pointer rounded border-2 border-[#23201D] bg-[#E8E2D5] px-4 py-2.5 font-mono text-xs font-bold text-[#23201D] hover:bg-[#FFF9EC] sm:w-auto"
          >
            CAMBIAR ALIAS O MODO
          </button>

          <button
            type="button"
            onClick={onBeginShift}
            className="flex w-full cursor-pointer items-center justify-center gap-2.5 rounded-lg border-2 border-[#23201D] border-b-4 border-b-[#9A3412] bg-[#E85D2A] px-6 py-3 font-mono text-sm font-bold tracking-wider text-white transition-all hover:bg-[#CC4916] active:translate-y-0.5 sm:w-auto"
          >
            <ShieldCheck className="h-5 w-5" />
            <span>
              {isPractice ? "INICIAR PRÁCTICA PREVIA" : "EMPEZAR LUNES · DÍA 1"}
            </span>
            <ArrowRight className="h-5 w-5" />
          </button>
        </div>
      </div>
    </div>
  );
}
