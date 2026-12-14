import {
  Activity,
  ArrowLeft,
  Flame,
  Loader2,
  Play,
  ShieldCheck,
  Shuffle,
  Trophy,
  Wallet,
} from "lucide-react";

export default function LobbyScreen({
  alias,
  onAliasChange,
  mode,
  onModeChange,
  onStart,
  onBackToLanding,
  isLoading,
  error,
  leaderboard,
  leaderboardLoading,
  onOpenInfo,
}) {
  const topFive = leaderboard.slice(0, 5);

  function handleSubmit(event) {
    event.preventDefault();
    if (!isLoading) {
      onStart();
    }
  }

  return (
    <div className="flex min-h-screen flex-col justify-between bg-[#E8E2D5] text-[#1E1C14]">
      <main className="flex flex-1 items-center justify-center px-4 py-8 sm:px-6">
        <div className="relative w-full max-w-3xl rounded-lg border-2 border-[#1E1C14] bg-[#F4EDE0] p-6 hardware-shadow md:p-8">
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

          <div className="mb-3 flex items-center justify-between">
            <button
              type="button"
              onClick={onBackToLanding}
              className="inline-flex cursor-pointer items-center gap-1.5 rounded border border-[#1E1C14] bg-[#E8E2D5] px-2.5 py-1 font-mono text-xs font-medium text-[#1E1C14] hover:bg-[#FFF9EC]"
            >
              <ArrowLeft className="h-3.5 w-3.5" />
              <span>PORTADA</span>
            </button>
            <span className="font-mono text-[11px] font-medium text-[#59413A]">
              CONSOLA DE ARRANQUE
            </span>
          </div>

          <header className="flex flex-col items-center border-b-2 border-[#1E1C14] pb-5 text-center">
            <div className="mb-2 flex items-center gap-3">
              <div className="flex h-10 w-10 items-center justify-center rounded border-2 border-[#1E1C14] bg-[#CC4916] hardware-shadow-sm">
                <Flame className="h-5 w-5 text-white" strokeWidth={2} />
              </div>
              <h1 className="text-3xl font-bold tracking-tight text-[#1E1C14]">
                CLOUDBURN
              </h1>
            </div>
            <div className="inline-flex items-center gap-2 rounded border border-[#1E1C14] bg-[#E8E2D5] px-3 py-1">
              <span className="font-mono text-xs font-medium tracking-wider text-[#1E1C14]">
                // 6 DÍAS EN PRODUCCIÓN · REGISTRO DE OPERADOR
              </span>
            </div>
          </header>

          <form
            onSubmit={handleSubmit}
            className="mt-6 rounded-lg border-2 border-[#1E1C14] bg-[#FFF9EC] p-5 hardware-shadow md:p-6"
          >
            <div className="mb-6">
              <label
                htmlFor="operator-alias"
                className="mb-2 block font-mono text-xs font-medium tracking-wide text-[#59413A]"
              >
                OPERADOR // ELIGE TU ALIAS O APODO
              </label>
              <div className="relative">
                <input
                  id="operator-alias"
                  type="text"
                  maxLength={20}
                  value={alias}
                  onChange={(e) => onAliasChange(e.target.value)}
                  placeholder="tu_alias"
                  className="w-full rounded border-2 border-[#1E1C14] bg-white px-4 py-2.5 pr-20 font-mono text-sm font-medium text-[#1E1C14] placeholder:text-[#8D7168] transition-colors focus:border-[#CC4916] focus:outline-none"
                />
                <span className="absolute top-1/2 right-3 -translate-y-1/2 rounded border border-[#E1BFB5] bg-[#F4EDE0] px-2 py-0.5 font-mono text-[11px] font-medium text-[#59413A]">
                  ID_REG
                </span>
              </div>
            </div>

            <div className="mb-6 grid grid-cols-1 gap-4 md:grid-cols-2">
              <button
                type="button"
                onClick={() => onModeChange("daily")}
                className={`cursor-pointer rounded-lg border-2 p-4 text-left transition-all duration-150 active:translate-y-0.5 ${
                  mode === "daily"
                    ? "border-[#1E1C14] bg-[#FFF9EC] hardware-shadow"
                    : "border-[#C4B8A5] bg-[#F9F3E6] hover:border-[#1E1C14]"
                }`}
              >
                <div className="mb-2 flex items-center justify-between gap-2">
                  <div className="flex items-center gap-2">
                    <Trophy
                      className={`h-5 w-5 ${
                        mode === "daily" ? "text-[#CC4916]" : "text-[#59413A]"
                      }`}
                    />
                    <span className="text-lg font-semibold text-[#1E1C14]">
                      Iniciar Rutina
                    </span>
                  </div>
                  {mode === "daily" ? (
                    <span className="inline-flex items-center gap-1.5 font-mono text-[11px] font-bold text-[#006D38]">
                      <span className="h-2.5 w-2.5 rounded-full border border-[#1E1C14] bg-[#006D38]" />
                      SELECCIONADO
                    </span>
                  ) : (
                    <span className="font-mono text-[11px] font-medium text-[#59413A]">
                      ELEGIR
                    </span>
                  )}
                </div>
                <div className="mb-2">
                  <span
                    className={`inline-block rounded border px-2 py-0.5 font-mono text-[11px] font-medium ${
                      mode === "daily"
                        ? "border-[#1E1C14] bg-[#CC4916] text-white"
                        : "border-[#C4B8A5] bg-[#E8E2D5] text-[#59413A]"
                    }`}
                  >
                    RANKING OFICIAL · 6 DÍAS
                  </span>
                </div>
                <p className="text-xs leading-relaxed text-[#59413A]">
                  Semana completa de lunes a sábado con las crisis del día. Compite por el primer lugar.
                </p>
              </button>

              <button
                type="button"
                onClick={() => onModeChange("free")}
                className={`cursor-pointer rounded-lg border-2 p-4 text-left transition-all duration-150 active:translate-y-0.5 ${
                  mode === "free"
                    ? "border-[#1E1C14] bg-[#FFF9EC] hardware-shadow"
                    : "border-[#C4B8A5] bg-[#F9F3E6] hover:border-[#1E1C14]"
                }`}
              >
                <div className="mb-2 flex items-center justify-between gap-2">
                  <div className="flex items-center gap-2">
                    <Shuffle
                      className={`h-5 w-5 ${
                        mode === "free" ? "text-[#CC4916]" : "text-[#59413A]"
                      }`}
                    />
                    <span className="text-lg font-semibold text-[#1E1C14]">
                      Práctica Previa
                    </span>
                  </div>
                  {mode === "free" ? (
                    <span className="inline-flex items-center gap-1.5 font-mono text-[11px] font-bold text-[#006D38]">
                      <span className="h-2.5 w-2.5 rounded-full border border-[#1E1C14] bg-[#006D38]" />
                      SELECCIONADO
                    </span>
                  ) : (
                    <span className="font-mono text-[11px] font-medium text-[#59413A]">
                      ELEGIR
                    </span>
                  )}
                </div>
                <div className="mb-2">
                  <span
                    className={`inline-block rounded border px-2 py-0.5 font-mono text-[11px] font-medium ${
                      mode === "free"
                        ? "border-[#1E1C14] bg-[#CC4916] text-white"
                        : "border-[#C4B8A5] bg-[#E8E2D5] text-[#59413A]"
                    }`}
                  >
                    INDUCCIÓN RÁPIDA · 3 ALERTAS
                  </span>
                </div>
                <p className="text-xs leading-relaxed text-[#59413A]">
                  Calentamiento corto de 3 alertas al azar con Beto antes de entrar a la semana oficial.
                </p>
              </button>
            </div>

            {error && (
              <div className="mb-4 rounded border-2 border-[#991B1B] bg-[#FEE2E2] px-3 py-2 font-mono text-xs text-[#991B1B]">
                {error}
              </div>
            )}

            <button
              type="submit"
              disabled={isLoading}
              className="flex w-full cursor-pointer items-center justify-center gap-3 rounded-lg border-2 border-[#1E1C14] border-b-4 bg-[#CC4916] px-6 py-3.5 text-lg font-semibold tracking-wide text-white transition-all duration-150 hover:bg-[#A83300] active:translate-y-0.5 active:border-b-2 disabled:opacity-70"
            >
              {isLoading ? (
                <>
                  <Loader2 className="h-5 w-5 animate-spin" />
                  <span>PREPARANDO TURNO...</span>
                </>
              ) : (
                <>
                  <Play className="h-5 w-5" />
                  <span>ENTRAR A LA OFICINA</span>
                </>
              )}
            </button>
          </form>

          <section className="mt-6 space-y-4">
            <div className="rounded-lg border-2 border-[#1E1C14] bg-[#333028] p-4 text-[#F6F0E3]">
              <div className="mb-2.5 flex items-center justify-between border-b border-[#59413A] pb-2.5">
                <span className="font-mono text-xs font-medium tracking-wider">
                  TOP 5 // RUTINA DEL DÍA
                </span>
                <span className="font-mono text-[11px] font-medium text-[#76FCA3]">
                  {leaderboardLoading ? "SYNC..." : "SYNC_OK"}
                </span>
              </div>

              {topFive.length === 0 ? (
                <p className="py-2 font-mono text-xs text-[#D6D0C4]">
                  {leaderboardLoading
                    ? "Consultando tabla de posiciones en DynamoDB..."
                    : "Aún no hay partidas registradas hoy. Sé el primero en liderar."}
                </p>
              ) : (
                <div className="space-y-1.5 font-mono text-xs">
                  {topFive.map((entry) => (
                    <div
                      key={entry.runId}
                      className="flex items-center justify-between border-b border-[#59413A]/40 py-1 last:border-b-0"
                    >
                      <div className="flex items-center gap-3">
                        <span
                          className={
                            entry.pos <= 3 ? "text-[#FFDBD0]" : "text-[#9E978E]"
                          }
                        >
                          #{String(entry.pos).padStart(2, "0")}
                        </span>
                        <span>{entry.alias}</span>
                      </div>
                      <span
                        className={
                          entry.pos === 1
                            ? "font-bold text-[#76FCA3]"
                            : "text-[#F6F0E3]"
                        }
                      >
                        {String(entry.score).padStart(4, "0")} PTS
                      </span>
                    </div>
                  ))}
                </div>
              )}
            </div>

            <div className="flex flex-wrap items-center justify-center gap-5 rounded border border-[#1E1C14] bg-[#F9F3E6] px-4 py-2">
              <div className="flex items-center gap-2">
                <Wallet className="h-4 w-4 text-[#CC4916]" />
                <span className="font-mono text-xs text-[#1E1C14]">Presupuesto</span>
              </div>
              <span className="hidden text-[#E1BFB5] sm:inline">·</span>
              <div className="flex items-center gap-2">
                <ShieldCheck className="h-4 w-4 text-[#006D38]" />
                <span className="font-mono text-xs text-[#1E1C14]">Seguridad</span>
              </div>
              <span className="hidden text-[#E1BFB5] sm:inline">·</span>
              <div className="flex items-center gap-2">
                <Activity className="h-4 w-4 text-[#415C89]" />
                <span className="font-mono text-xs text-[#1E1C14]">Estabilidad</span>
              </div>
            </div>
          </section>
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
