# CloudBurn: 8 Días en Producción

Videojuego web educativo tipo simulador de decisiones en la nube, desarrollado para el **Hackathon AWS desde Cero** (Código Facilito × AWS · Reto 4: Videojuegos).

## ¿De qué trata?
Te pones al mando de la infraestructura en la nube de una startup durante **8 días de crisis reales** (picos de tráfico, seguridad IAM, control de costos y uso de IA). Cada decisión impacta tus 3 indicadores vitales: **Presupuesto**, **Seguridad** y **Estabilidad**.

- **Reto del Día:** 8 crisis diarias compartidas (ranking justo) con orden y opciones mezclados.
- **Práctica Libre:** 8 crisis al azar del mazo de 16 escenarios reales de AWS.
- **Post-Mortem IA:** Diagnóstico personalizado al final de la partida impulsado por **Amazon Bedrock** (con caché en DynamoDB).
- **Ranking y Telemetría:** Tabla de posiciones diaria y estadísticas agregadas de la comunidad.

## Arquitectura AWS (100% Serverless · Free Plan)
- **Frontend:** React + Vite + Tailwind CSS alojado en **Amazon S3 (privado) + Amazon CloudFront (OAC)**.
- **API:** **Amazon API Gateway (HTTP API)** + **AWS Lambda (Python 3.12)**.
- **Base de datos y caché:** **Amazon DynamoDB (On-Demand)**.
- **IA Generativa:** **Amazon Bedrock (`amazon.nova-lite-v1:0`)** vía Converse API.
- **Infraestructura como Código:** **AWS CDK**.
- **Observabilidad y control de costos:** **Amazon CloudWatch Logs** + **AWS Budgets**.

## Estructura del proyecto
```text
cloudburn-project/
├── infra/      # Infraestructura como código (AWS CDK)
├── backend/    # Funciones AWS Lambda en Python 3.12
└── frontend/   # Aplicación web React + Vite + Tailwind CSS
```

> *Proyecto en desarrollo activo para el Hackathon AWS desde Cero (diciembre 2026).*
