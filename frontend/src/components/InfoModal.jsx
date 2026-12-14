import { Cloud, ShieldCheck, X } from "lucide-react";

export default function InfoModal({ topic, onClose }) {
  if (!topic) return null;

  const isRules = topic === "rules";

  return (
    <div
      className="fixed inset-0 z-50 flex items-center justify-center bg-black/60 p-4"
      onClick={onClose}
    >
      <div
        className="w-full max-w-lg rounded-lg border-2 border-[#23201D] bg-[#F6F3EC] p-6 hardware-shadow"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="mb-4 flex items-center justify-between border-b-2 border-[#23201D] pb-3">
          <div className="flex items-center gap-2">
            {isRules ? (
              <ShieldCheck className="h-5 w-5 text-[#CC4916]" />
            ) : (
              <Cloud className="h-5 w-5 text-[#1D3B66]" />
            )}
            <h2 className="font-mono text-sm font-bold tracking-wider uppercase text-[#1E1C14]">
              {isRules ? "REGLAS DEL SIMULADOR" : "ACERCA DE CLOUDBURN"}
            </h2>
          </div>
          <button
            type="button"
            onClick={onClose}
            className="cursor-pointer rounded border-2 border-[#23201D] bg-[#E8E2D5] p-1 hover:bg-[#FFF9EC]"
            aria-label="Cerrar ventana"
          >
            <X className="h-4 w-4" />
          </button>
        </div>

        {isRules ? (
          <div className="space-y-3 text-sm leading-relaxed text-[#332F2B]">
            <p>
              En <strong>Iniciar Rutina</strong> debes completar una semana laboral de{" "}
              <strong className="text-[#1E1C14]">6 días (lunes a sábado)</strong> sin que
              ninguno de tus indicadores llegue a cero. Si prefieres entrenar primero,{" "}
              <strong>Práctica Previa</strong> ofrece un calentamiento rápido de 3 alertas.
            </p>
            <ul className="list-disc space-y-1.5 pl-5">
              <li>
                <strong>Inicio equilibrado:</strong> Presupuesto, Seguridad y Estabilidad
                comienzan en 75/100.
              </li>
              <li>
                <strong>Días movidos:</strong> Algunas jornadas traen doble alerta en la
                oficina para poner a prueba tus decisiones.
              </li>
              <li>
                <strong>Apoyo de Beto:</strong> Puedes presionar <em>Pedir pista</em> en
                cualquier turno para recibir una guía rápida antes de elegir.
              </li>
              <li>
                <strong>Atajos de teclado:</strong> Responde con{" "}
                <code className="rounded bg-[#E8E2D5] px-1 font-mono font-bold">A</code>,{" "}
                <code className="rounded bg-[#E8E2D5] px-1 font-mono font-bold">B</code> o{" "}
                <code className="rounded bg-[#E8E2D5] px-1 font-mono font-bold">C</code> y
                avanza con{" "}
                <code className="rounded bg-[#E8E2D5] px-1 font-mono font-bold">Enter</code>.
              </li>
            </ul>
          </div>
        ) : (
          <div className="space-y-3 text-sm leading-relaxed text-[#332F2B]">
            <p>
              <strong>CloudBurn: 6 Días en Producción</strong> es un simulador web
              educativo diseñado para practicar decisiones reales de arquitectura,
              seguridad y control de costos en la nube sin riesgo financiero.
            </p>
            <div className="rounded border-2 border-[#23201D] bg-[#DCE6F2] p-3 text-xs text-[#1D3B66]">
              <p className="mb-1 font-mono font-bold">ARQUITECTURA SERVERLESS EN AWS (us-east-2)</p>
              <p>
                Interfaz React distribuida con Amazon S3 y CloudFront; API HTTP en Amazon
                API Gateway respaldada por AWS Lambda (Python 3.12), persistencia bajo
                demanda en Amazon DynamoDB e infraestructura declarada con AWS CDK.
              </p>
            </div>
          </div>
        )}

        <div className="mt-5 flex justify-end">
          <button
            type="button"
            onClick={onClose}
            className="cursor-pointer rounded border-2 border-[#23201D] border-b-4 bg-[#E85D2A] px-4 py-2 font-mono text-xs font-bold tracking-wider text-white hover:bg-[#CC4916]"
          >
            ENTENDIDO
          </button>
        </div>
      </div>
    </div>
  );
}
