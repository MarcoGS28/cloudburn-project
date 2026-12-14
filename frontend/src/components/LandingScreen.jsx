import {
  Activity,
  ArrowRight,
  CalendarDays,
  Flame,
  HelpCircle,
  ShieldCheck,
  Wallet,
} from "lucide-react";

export default function LandingScreen({ onGoToLobby, onOpenInfo }) {
  return (
    <div className="flex min-h-screen flex-col justify-between bg-[#E8E2D5] text-[#1E1C14]">
      <main className="flex flex-1 items-center justify-center px-4 py-8 sm:px-6">
        <div className="relative w-full max-w-4xl rounded-lg border-2 border-[#1E1C14] bg-[#F4EDE0] p-6 hardware-shadow md:p-8">
          <div className="screw-head absolute top-3 left-3 flex h-3 w-3 items-center justify-center rounded-full border border-[#1E1C14]">
            <div className="h-[1px] w-2 rotate-45 bg-[#1E1C14]" />
          </div>
          <div className="screw-head absolute top-3 right-3 flex h-3 w-3 items-center justify-center rounded-full border border-[#1E1C14]">
            <div className="h-[1px] w-2 -rotate-12 bg-[#1E1C14]" />
          </div>
          <div className="screw-head absolute bottom-3 left-3 flex h-3 w-3 items-center justify-center rounded-full border border-[#1E1C14]">
            <div className="h-[1px] w-2 rotate-90 bg-[#1E1C14]" />
          </div>
          <div className="screw-head absolute bottom-3 right-3 flex h-3 w-3 items-center justify-center rounded-full border border-[#1E1C14]">
            <div className="h-[1px] w-2 rotate-12 bg-[#1E1C14]" />
          </div>

          <div className="grid grid-cols-1 items-center gap-6 border-b-2 border-[#1E1C14] pb-6 md:grid-cols-12">
            <div className="space-y-4 md:col-span-8">
              <div className="flex items-center gap-3">
                <div className="flex h-11 w-11 items-center justify-center rounded border-2 border-[#1E1C14] bg-[#CC4916] hardware-shadow-sm">
                  <Flame className="h-6 w-6 text-white" />
                </div>
                <div>
                  <h1 className="text-3xl leading-none font-bold tracking-tight text-[#1E1C14]">
                    CLOUDBURN
                  </h1>
                  <span className="mt-1 inline-block rounded border border-[#1E1C14] bg-[#E8E2D5] px-2 py-0.5 font-mono text-[11px] font-bold tracking-wider">
                    // 6 DÍAS EN PRODUCCIÓN
                  </span>
                </div>
              </div>

              <h2 className="text-xl leading-snug font-bold text-[#1E1C14] sm:text-2xl">
                Tu primera semana manejando la nube en nuestra startup...
              </h2>

              <p className="text-sm leading-relaxed text-[#59413A] sm:text-base">
                En <strong>NovaCloud</strong> enfrentamos todos los días incidentes reales
                de tráfico, seguridad, costos e IA en AWS. Junto a <strong>Beto</strong>, el
                practicante de guardia, tu misión es mantener en pie nuestra startup.
                Recuerda que en producción equivocarse cuesta mucho dinero... o tu empleo.
              </p>
            </div>

            <div className="flex flex-col items-center rounded-lg border-2 border-[#1E1C14] bg-[#F6F3EC] p-4 text-center hardware-shadow-sm md:col-span-4">
              <img
                src="/beto/beto-welcome.jpg"
                alt="Beto, el practicante de guardia"
                className="h-36 w-36 rounded border-2 border-[#23201D] object-cover"
              />
              <span className="mt-2.5 rounded bg-[#1E1C14] px-2.5 py-0.5 font-mono text-[11px] font-bold text-[#F6F3EC]">
                BETO · PRACTICANTE
              </span>
              <p className="mt-1.5 text-xs leading-snug text-[#59413A]">
                &ldquo;¡Qué bueno que llegaste! Entre los dos sacamos esta semana adelante.&rdquo;
              </p>
            </div>
          </div>

          <div className="mt-6">
            <h3 className="mb-3 font-mono text-xs font-bold tracking-widest text-[#59413A]">
              ANTES DE ENTRAR AL TURNO
            </h3>
            <div className="grid grid-cols-1 gap-3.5 sm:grid-cols-3">
              <div className="rounded-lg border-2 border-[#1E1C14] bg-[#FFF9EC] p-4">
                <div className="mb-1.5 flex items-center gap-2 font-mono text-xs font-bold text-[#CC4916]">
                  <CalendarDays className="h-4 w-4" />
                  <span>SEMANA LABORAL</span>
                </div>
                <p className="text-xs leading-relaxed text-[#59413A]">
                  6 días de trabajo con incidentes reales. Algunos días traen doble turno,
                  como los viernes de despliegue...
                </p>
              </div>

              <div className="rounded-lg border-2 border-[#1E1C14] bg-[#FFF9EC] p-4">
                <div className="mb-1.5 flex items-center gap-2 font-mono text-xs font-bold text-[#006D38]">
                  <ShieldCheck className="h-4 w-4" />
                  <span>3 BARRAS VITALES</span>
                </div>
                <p className="text-xs leading-relaxed text-[#59413A]">
                  Cuida <strong>Presupuesto</strong>, <strong>Seguridad</strong> y{" "}
                  <strong>Estabilidad</strong>. Si cualquiera llega a cero, la startup cae.
                </p>
              </div>

              <div className="rounded-lg border-2 border-[#1E1C14] bg-[#FFF9EC] p-4">
                <div className="mb-1.5 flex items-center gap-2 font-mono text-xs font-bold text-[#1D3B66]">
                  <HelpCircle className="h-4 w-4" />
                  <span>APRENDE CON BETO</span>
                </div>
                <p className="text-xs leading-relaxed text-[#59413A]">
                  Pide pistas en cualquier turno, observa reaccionar el monitor y revisa
                  el manual de campo AWS tras cada decisión.
                </p>
              </div>
            </div>
          </div>

          <div className="mt-6 flex flex-col items-center justify-between gap-4 rounded-lg border-2 border-[#1E1C14] bg-[#1E1C1A] p-4 text-[#F6F3EC] sm:flex-row sm:px-6">
            <div className="flex flex-wrap items-center justify-center gap-4 font-mono text-xs text-[#D6D0C4]">
              <span className="inline-flex items-center gap-1.5">
                <Wallet className="h-4 w-4 text-[#2EBD6B]" /> Presupuesto
              </span>
              <span className="inline-flex items-center gap-1.5">
                <ShieldCheck className="h-4 w-4 text-[#F5A623]" /> Seguridad
              </span>
              <span className="inline-flex items-center gap-1.5">
                <Activity className="h-4 w-4 text-[#76FCA3]" /> Estabilidad
              </span>
            </div>

            <button
              type="button"
              onClick={onGoToLobby}
              className="flex w-full cursor-pointer items-center justify-center gap-2.5 rounded-lg border-2 border-[#11100F] border-b-4 border-b-[#9A3412] bg-[#E85D2A] px-7 py-3 font-mono text-sm font-bold tracking-wider text-white transition-all hover:bg-[#CC4916] active:translate-y-0.5 sm:w-auto"
            >
              <span>IR A JUGAR</span>
              <ArrowRight className="h-5 w-5" />
            </button>
          </div>
        </div>
      </main>

      <footer className="w-full border-t border-[#E1BFB5] bg-[#FFF9EC]">
        <div className="mx-auto flex w-full max-w-5xl flex-col items-center justify-between gap-3 px-6 py-4 sm:flex-row">
          <div className="text-base font-bold text-[#1E1C14]">
            CloudBurn: 6 Días en Producción
          </div>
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
