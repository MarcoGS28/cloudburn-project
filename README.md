<div align="center">

<img src="assets/logo.svg" alt="CloudBurn" width="320" />

---

*Sobrevive 6 días de guardia en producción tomando decisiones reales de arquitectura, seguridad y costos en AWS.*

[![Jugar en vivo](https://img.shields.io/badge/demo-en%20vivo-CC4916?style=flat)](https://d1ekxxww247jay.cloudfront.net)
[![AWS Serverless](https://img.shields.io/badge/AWS-Serverless-23201D?style=flat)](https://aws.amazon.com/serverless/)
[![Region](https://img.shields.io/badge/region-us--east--2-2EBD6B?style=flat)](#arquitectura-en-aws)
[![IaC](https://img.shields.io/badge/IaC-AWS%20CDK-59413A?style=flat)](#despliegue-y-limpieza)
[![Frontend](https://img.shields.io/badge/React-Vite%20%2B%20Tailwind-1E1C14?style=flat)](#estructura)

<br/>

<a href="https://d1ekxxww247jay.cloudfront.net">
  <img src="assets/banner.svg" alt="CloudBurn: 6 Días en Producción" width="100%" />
</a>

<br/><br/>

<a href="https://d1ekxxww247jay.cloudfront.net">
  <img src="https://img.shields.io/badge/ABRIR%20SIMULADOR-JUGAR%20EN%20VIVO-CC4916?style=for-the-badge&labelColor=1E1C14" alt="Abrir simulador en vivo" />
</a>

</div>

---

## Qué es CloudBurn

**CloudBurn: 6 Días en Producción** es un simulador web por turnos sobre operación diaria en AWS. Te pone al mando de la consola técnica de una startup (*NovaCloud*) donde estarás enfrentando incidentes reales: buckets expuestos, credenciales filtradas, servidores sobredimensionados o llamadas a modelos de IA sin límite de consumo.

Cada decisión mueve tres barras: **Presupuesto**, **Seguridad** y **Estabilidad**. Si cualquiera cae a cero, producción se detiene.

> **Simulador en vivo:** [d1ekxxww247jay.cloudfront.net](https://d1ekxxww247jay.cloudfront.net)

---

## Cómo funciona

- **Rutina Diaria (6 días · 8 incidentes):** Toma 8 escenarios de un mazo de 16 casos reales (seguridad/IAM, control de costos, cómputo/redes y datos/IA) usando la fecha del día como semilla. Todos enfrentan las mismas crisis del día, pero con orden y opciones mezcladas.
- **Práctica Previa (3 incidentes):** Modo corto para conocer la consola y los atajos de teclado (`A`, `B`, `C`) antes de entrar a la clasificación.
- **Monitor en tiempo real:** Cuatro módulos de infraestructura (web, cómputo, datos e IA/seguridad) cambian de estado ante cada alerta y muestran el impacto inmediato de tu jugada.
- **Manual de Campo:** Después de cada turno aparece el fundamento técnico y los servicios reales de AWS que resuelven el incidente.
- **Ranking deduplicado y validación en servidor:** El backend recalcula el puntaje (incluyendo bonos por equilibrio y velocidad) y guarda solo el mejor intento diario por alias.
- **Post-Mortem y telemetría comunitaria:** Al terminar recibes un diagnóstico personalizado de aciertos y riesgos junto con estadísticas globales de supervivencia y los escenarios donde más falla la comunidad.

---

## Arquitectura en AWS

Toda la plataforma corre de forma 100% *serverless* en `us-east-2` (Ohio), declarada con **AWS CDK** para desplegar o limpiar recursos sin dejar infraestructura huérfana.

```mermaid
flowchart LR
    User["Navegador"] -->|HTTPS| CF["Amazon CloudFront (OAC)"]
    CF -->|Acceso privado| S3["Amazon S3 (React)"]
    User -->|HTTPS JSON| APIGW["API Gateway (HTTP API)"]
    APIGW -->|/health /scenarios /runs /leaderboard /stats| LGame["Lambda Python 3.12<br/>GameApiFunction"]
    APIGW -->|/postmortem| LAi["Lambda Python 3.12<br/>AiPostMortemFunction"]
    LGame -->|Lectura/Escritura| DDBRuns[("DynamoDB<br/>CloudBurnRuns")]
    LAi -->|Cache| DDBCache[("DynamoDB<br/>CloudBurnAiCache")]
    LAi -->|Converse API · maxTokens 350| Bedrock["Amazon Bedrock<br/>nova-lite-v1:0"]
    LGame -.-> CW["CloudWatch Logs (7 dias)"]
    LAi -.-> CW
```

### Servicios y decisiones técnicas

| Servicio | Rol | Seguridad y costos |
| --- | --- | --- |
| **Amazon S3** | Aloja el build estático del frontend. | Bucket privado (`BlockPublicAccess.BLOCK_ALL`), cifrado administrado y SSL obligatorio. |
| **Amazon CloudFront** | Entrega HTTPS global del sitio. | Conecta a S3 únicamente por Origin Access Control (OAC); dentro de capa gratuita. |
| **API Gateway (HTTP API)** | Expone los 6 endpoints REST de la API. | Menor latencia y costo que REST API clásico; CORS habilitado para `GET`, `POST` y `OPTIONS`. |
| **AWS Lambda (Python 3.12, arm64)** | Dos funciones desacopladas de `128 MB`. | Sin servidores ociosos; usa el `boto3` nativo del runtime. |
| **Amazon DynamoDB** | Dos tablas On-Demand (`CloudBurnRuns` y `CloudBurnAiCache`). | Sin capacidad fija por hora; métricas globales con contadores atómicos sin `Scan`. |
| **Amazon Bedrock** | Diagnóstico final vía `Converse API` (`amazon.nova-lite-v1:0`). | IAM acotado al ARN exacto del modelo, `maxTokens: 350`, caché en DynamoDB y respaldo automático en Lambda ante `ThrottlingException`. |
| **CloudWatch Logs + CDK + Budgets** | Observabilidad, IaC y control preventivo de gasto. | Retención de logs a 7 días, permisos IAM de mínimo privilegio y `RemovalPolicy.DESTROY`. |

**Optimización de costos:** Al prescindir de instancias dedicadas y capacidad aprovisionada, el stack no genera cargos fijos en reposo. Las llamadas a Amazon Bedrock se acotan mediante caché en DynamoDB y un límite estricto de `350` tokens por respuesta.

---

## API

| Método | Ruta | Descripción |
| --- | --- | --- |
| `GET` | `/health` | Estado del servicio, región activa y fecha UTC. |
| `GET` | `/scenarios?mode=daily\|free` | Devuelve 8 crisis diarias (`daily`) o 3 de práctica (`free`) con orden y opciones mezcladas. |
| `POST` | `/runs` | Valida las decisiones en servidor, calcula puntaje/rango y actualiza ranking y telemetría. |
| `GET` | `/leaderboard?limit=10` | Clasificación diaria ordenada por puntaje (mejor intento por alias). |
| `GET` | `/stats` | Partidas registradas, tasa de supervivencia y crisis con mayor tasa de fallo. |
| `POST` | `/postmortem` | Genera el diagnóstico final (caché DynamoDB -> Bedrock Nova Lite -> respaldo Lambda). |

---

## Estructura

```text
cloudburn-project/
├── assets/                  # Identidad visual del repositorio (logo y banner SVG)
├── backend/
│   ├── scenarios.py         # Mazo de 16 crisis reales, pistas y motor de evaluacion
│   ├── game_handler.py      # Lambda principal: escenarios, partidas, ranking y telemetria
│   └── ai_handler.py        # Lambda de Post-Mortem: cache DynamoDB, Bedrock y respaldo
├── frontend/
│   └── src/
│       ├── components/      # Portada, consola, HUD, monitor de estado y reporte final
│       ├── services/api.js  # Cliente HTTP hacia API Gateway
│       └── App.jsx          # Flujo de pantallas y estado de partida
└── infra/
    ├── bin/cloudburn.ts     # Punto de entrada AWS CDK
    └── lib/cloudburn-stack.ts # Stack completo de recursos y permisos IAM
```

---

## Despliegue y limpieza

**Requisitos:** Node.js 20+ y AWS CLI v2 (`2.35+`) autenticado con credenciales temporales (`aws login`) en `us-east-2`.

```bash
# 1. Compilar frontend
cd frontend
npm install
npm run build

# 2. Revisar cambios de infraestructura y desplegar
cd ../infra
npm install
npx cdk diff
npx cdk deploy
```

Para eliminar por completo todos los recursos creados en la cuenta:

```bash
cd infra
npx cdk destroy
```
