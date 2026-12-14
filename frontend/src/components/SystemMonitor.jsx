import { Cpu, Database, Globe, ShieldAlert } from "lucide-react";

const NODES = [
  { id: "web", label: "WEB / ENTRADA", shortLabel: "WEB", icon: Globe },
  { id: "compute", label: "CÓMPUTO / LÓGICA", shortLabel: "CÓMPUTO", icon: Cpu },
  { id: "data", label: "DATOS / ARCHIVOS", shortLabel: "DATOS", icon: Database },
  { id: "ai_security", label: "IA Y SEGURIDAD", shortLabel: "IA / SEC", icon: ShieldAlert },
];

const STATUS_STYLES = {
  ok: {
    label: "OK",
    dot: "bg-[#2EBD6B]",
    text: "text-[#2EBD6B]",
    card: "bg-[#262320] border border-[#332F2B]",
    iconBox: "border-[#332F2B] text-[#D6D0C4]",
  },
  stabilized: {
    label: "OK",
    badge: "ESTABILIZADO",
    badgeClass: "bg-[#2EBD6B] text-[#11100F]",
    dot: "bg-[#2EBD6B]",
    text: "text-[#2EBD6B]",
    card: "bg-[#1B2B22] border-2 border-[#2EBD6B] shadow-[0_0_12px_rgba(46,189,107,0.18)]",
    iconBox: "border-[#2EBD6B] text-[#2EBD6B]",
  },
  warning: {
    label: "ALERTA",
    dot: "bg-[#F5A623]",
    text: "text-[#F5A623]",
    card: "bg-[#262320] border border-[#F5A623]/70",
    iconBox: "border-[#332F2B] text-[#F5A623]",
  },
  critical: {
    label: "CRÍTICO",
    badge: "INCIDENTE ACTIVO",
    badgeClass: "bg-[#E5484D] text-white",
    dot: "bg-[#E5484D] led-pulse",
    text: "text-[#E5484D]",
    card: "bg-[#2B1D1B] border-2 border-[#E5484D] shadow-[0_0_12px_rgba(229,72,77,0.2)]",
    iconBox: "border-[#E5484D] text-[#E5484D]",
  },
  damaged: {
    label: "CRÍTICO",
    badge: "IMPACTO REGISTRADO",
    badgeClass: "bg-[#E5484D] text-white",
    dot: "bg-[#E5484D]",
    text: "text-[#E5484D]",
    card: "bg-[#2B1D1B] border-2 border-[#E5484D]",
    iconBox: "border-[#E5484D] text-[#E5484D]",
  },
};

export default function SystemMonitor({ nodeStates, stats }) {
  const latencyMs = Math.max(42, Math.round(480 - stats.stability * 4.2));

  return (
    <>
      {/* Version compacta movil: barra LED horizontal */}
      <div className="flex items-center justify-between gap-2 rounded-lg border-2 border-[#11100F] bg-[#1E1C1A] px-3 py-2.5 lg:hidden">
        {NODES.map((node) => {
          const stateKey = nodeStates[node.id] || "ok";
          const style = STATUS_STYLES[stateKey] || STATUS_STYLES.ok;
          return (
            <div key={node.id} className="flex items-center gap-1.5">
              <span className={`h-2.5 w-2.5 rounded-full ${style.dot}`} />
              <span className="font-mono text-[10px] font-bold text-[#F6F3EC]">
                {node.shortLabel}
              </span>
            </div>
          );
        })}
      </div>

      {/* Version escritorio: monitor de circuito vertical */}
      <section className="hidden flex-col justify-between rounded-lg border-2 border-[#11100F] bg-[#1E1C1A] p-5 shadow-inner lg:col-span-4 lg:flex">
        <div className="flex items-center justify-between border-b border-[#332F2B] pb-3">
          <div className="flex items-center gap-2">
            <span className="h-2.5 w-2.5 rounded-full bg-[#2EBD6B] led-pulse" />
            <h2 className="font-mono text-xs font-bold tracking-wider text-[#D6D0C4]">
              SYS_MONITOR // ESTADO DE TU STARTUP
            </h2>
          </div>
        </div>

        <div className="relative flex flex-1 flex-col justify-center py-4">
          <div className="pointer-events-none absolute top-12 bottom-12 left-7 w-px border-l-2 border-dashed border-[#332F2B]" />

          <div className="relative z-10 flex flex-col gap-3.5">
            {NODES.map((node) => {
              const Icon = node.icon;
              const stateKey = nodeStates[node.id] || "ok";
              const style = STATUS_STYLES[stateKey] || STATUS_STYLES.ok;

              return (
                <div
                  key={node.id}
                  className={`flex flex-col gap-2 rounded px-4 py-3 transition-all duration-200 ${style.card}`}
                >
                  <div className="flex items-center justify-between">
                    <div className="flex items-center gap-3">
                      <div
                        className={`flex h-8 w-8 items-center justify-center rounded border bg-[#1E1C1A] ${style.iconBox}`}
                      >
                        <Icon className="h-4 w-4" />
                      </div>
                      <span className="font-mono text-xs font-bold tracking-wide text-[#F6F3EC]">
                        {node.label}
                      </span>
                    </div>
                    <div className="flex items-center gap-2">
                      <span className={`font-mono text-[11px] font-bold ${style.text}`}>
                        {style.label}
                      </span>
                      <span className={`h-2.5 w-2.5 rounded-full ${style.dot}`} />
                    </div>
                  </div>
                  {style.badge && (
                    <div className="pl-11">
                      <span
                        className={`inline-block rounded px-2 py-0.5 font-mono text-[10px] font-bold tracking-widest ${style.badgeClass}`}
                      >
                        {style.badge}
                      </span>
                    </div>
                  )}
                </div>
              );
            })}
          </div>
        </div>

        <div className="flex items-center justify-between border-t border-[#332F2B] pt-3 font-mono text-[10px] text-[#9E978E]">
          <span>NODOS: 4 ACTIVOS</span>
          <span>LATENCIA: {latencyMs}ms</span>
        </div>
      </section>
    </>
  );
}
