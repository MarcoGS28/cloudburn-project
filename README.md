# CloudBurn: 6 Días en Producción

Aplicación web interactiva de simulación enfocada en la toma de decisiones sobre infraestructura, seguridad y control de costos en la nube.

## Descripción general

Quienes inician en el desarrollo sobre servicios en la nube suelen enfrentar riesgos concretos al configurar recursos en producción, como gastos inesperados, permisos excesivos o caídas por picos de demanda. **CloudBurn: 6 Días en Producción** plantea un entorno controlado de entrenamiento en formato de juego por turnos.

El usuario asume la administración técnica de una empresa emergente durante una semana laboral de seis días (lunes a sábado, con jornadas de doble alerta en momentos clave). En cada incidente debe elegir entre tres alternativas con consecuencias directas sobre tres indicadores principales: **Presupuesto**, **Seguridad** y **Estabilidad**, contando además con pistas y comentarios en tiempo real de su compañero de guardia.

### Funcionalidades principales

- **Reto del Día:** Selección diaria determinista de ocho escenarios a partir de un conjunto de dieciséis casos reales, lo que permite comparar resultados en una tabla de posiciones justa mientras se varía el orden de los eventos y opciones.
- **Práctica Libre:** Partidas con ocho escenarios seleccionados al azar para entrenar sin afectar la clasificación diaria.
- **Monitor de estado del sistema:** Representación visual de cuatro componentes clave de la aplicación (entrada web, cómputo, almacenamiento de datos y seguridad/IA) que cambian de estado según cada decisión.
- **Diagnóstico final y telemetría:** Al concluir la partida, el sistema presenta una evaluación personalizada de las decisiones tomadas junto con estadísticas agregadas de la comunidad.

## Arquitectura en AWS

El proyecto sigue una arquitectura sin servidores (*serverless*) desplegada en la región `us-east-2`, orientada a minimizar costos operativos y facilitar su mantenimiento:

- **Interfaz web:** Desarrollada en React, Vite y Tailwind CSS, alojada en un bucket privado de **Amazon S3** y distribuida de forma segura mediante **Amazon CloudFront**.
- **Lógica de aplicación:** API expuesta con **Amazon API Gateway (HTTP API)** respaldada por funciones en **AWS Lambda** escritas en Python 3.12.
- **Persistencia y caché:** Tablas bajo demanda en **Amazon DynamoDB** para almacenar partidas, clasificación diaria y respuestas en caché.
- **Análisis automatizado:** Integración con **Amazon Bedrock** (modelo `amazon.nova-lite-v1:0`) con límite estricto de tokens y mecanismo de respaldo local.
- **Infraestructura como código y control:** Definición declarativa mediante **AWS CDK**, registro de eventos en **Amazon CloudWatch Logs** y alertas preventivas con **AWS Budgets**.

## Estructura del repositorio

```text
cloudburn-project/
├── infra/      # Definición de infraestructura en AWS CDK
├── backend/    # Funciones AWS Lambda y lógica del simulador en Python
└── frontend/   # Interfaz web en React, Vite y Tailwind CSS
```
