"""Mazo de 16 crisis reales de AWS y reglas de puntaje para CloudBurn."""

from datetime import datetime, timezone
import random

INITIAL_STAT = 75
DAYS_PER_RUN = 8

# Mazo organizado en 4 pilares (4 crisis cada uno) para garantizar partidas equilibradas.
SCENARIOS = [
    # --- PILAR 1: SEGURIDAD E IDENTIDADES ---
    {
        "id": "sec-01",
        "pillar": "security",
        "title": "Llaves de AWS filtradas en GitHub público",
        "category": "FUGA DE CLAVES",
        "node": "ai_security",
        "sender": "DIEGO · BECARIO",
        "prompt": (
            "\"Subí el código al repositorio público para pedir ayuda y olvidé quitar "
            "las llaves de AWS. Ya nos llegaron alertas de máquinas desconocidas minando cripto.\""
        ),
        "options": [
            {
                "id": "opt_1",
                "label": "Revocar las llaves ahora mismo y cambiar a sesiones temporales con roles IAM",
                "quality": "best",
                "effects": {"budget": -5, "security": 15, "stability": 5},
                "outcomeStatus": "CONTENIDO",
                "reaction": "Cortaste el acceso en minutos y evitaste una factura de pesadilla.",
                "awsServices": ["AWS IAM", "aws login"],
                "awsLesson": (
                    "Nunca guardes access keys en repositorios ni archivos locales. "
                    "Usa roles con credenciales temporales que expiran solas y audita en CloudTrail."
                ),
            },
            {
                "id": "opt_2",
                "label": "Borrar el último commit en GitHub y esperar que nadie haya copiado las claves",
                "quality": "risky",
                "effects": {"budget": -25, "security": -30, "stability": -10},
                "outcomeStatus": "IMPACTO CRÍTICO",
                "reaction": "Los bots escanean GitHub en segundos; borrar el commit no sirvió de nada.",
                "awsServices": ["AWS IAM", "CloudTrail"],
                "awsLesson": (
                    "Una llave publicada se considera comprometida para siempre. "
                    "Debe desactivarse de inmediato y reemplazarse por credenciales temporales."
                ),
            },
            {
                "id": "opt_3",
                "label": "Poner el repositorio en privado y rotar las llaves hasta el lunes",
                "quality": "tradeoff",
                "effects": {"budget": -15, "security": -10, "stability": 0},
                "outcomeStatus": "PARCHE TEMPORAL",
                "reaction": "Frenaste nuevos curiosos, pero quien ya tenía la clave siguió consumiendo saldo.",
                "awsServices": ["AWS IAM", "AWS Budgets"],
                "awsLesson": (
                    "Ocultar el repositorio no revoca credenciales robadas. "
                    "La rotación inmediata y el uso de roles temporales eliminan el riesgo."
                ),
            },
        ],
    },
    {
        "id": "sec-02",
        "pillar": "security",
        "title": "Bucket de archivos de clientes abierto al público",
        "category": "DATOS EXPUESTOS",
        "node": "data",
        "sender": "VALERIA · SOPORTE",
        "prompt": (
            "\"Un cliente descubrió que cambiando el número en el enlace de su factura "
            "puede descargar las facturas de todos los demás usuarios sin iniciar sesión.\""
        ),
        "options": [
            {
                "id": "opt_1",
                "label": "Bloquear el acceso público del bucket y entregar solo archivos estáticos vía CDN",
                "quality": "best",
                "effects": {"budget": 0, "security": 15, "stability": 5},
                "outcomeStatus": "CONTENIDO",
                "reaction": "Cerraste la fuga sin tirar la página y las facturas quedaron protegidas.",
                "awsServices": ["Amazon S3", "Amazon CloudFront"],
                "awsLesson": (
                    "Mantén tus buckets de S3 privados con Block Public Access activado. "
                    "Usa CloudFront con OAC para web pública y URLs firmadas para archivos privados."
                ),
            },
            {
                "id": "opt_2",
                "label": "Cambiar los nombres de archivo a códigos largos para que sean difíciles de adivinar",
                "quality": "tradeoff",
                "effects": {"budget": 0, "security": -15, "stability": 5},
                "outcomeStatus": "PARCHE TEMPORAL",
                "reaction": "Redujiste el problema a simple vista, pero el almacenamiento sigue abierto.",
                "awsServices": ["Amazon S3"],
                "awsLesson": (
                    "Ocultar nombres no equivale a seguridad. "
                    "Los datos sensibles siempre deben protegerse con políticas IAM y acceso privado."
                ),
            },
            {
                "id": "opt_3",
                "label": "Desactivar por completo las descargas de facturas durante una semana",
                "quality": "risky",
                "effects": {"budget": -5, "security": 10, "stability": -25},
                "outcomeStatus": "IMPACTO CRÍTICO",
                "reaction": "Nadie robó archivos, pero soporte se inundó de quejas por falta de servicio.",
                "awsServices": ["Amazon S3", "AWS Lambda"],
                "awsLesson": (
                    "Bloquear toda una función daña la experiencia del usuario. "
                    "S3 permite restringir el acceso y generar enlaces temporales en minutos."
                ),
            },
        ],
    },
    {
        "id": "sec-03",
        "pillar": "security",
        "title": "Permisos totales para un colaborador temporal",
        "category": "PERMISOS IAM",
        "node": "ai_security",
        "sender": "SOFÍA · CEO",
        "prompt": (
            "\"Contratamos a un diseñador externo por tres días para subir banners. "
            "Me pide acceso administrador a toda la cuenta de AWS para avanzar más rápido.\""
        ),
        "options": [
            {
                "id": "opt_1",
                "label": "Crear un rol limitado que solo permita subir imágenes en la carpeta de banners",
                "quality": "best",
                "effects": {"budget": 0, "security": 15, "stability": 5},
                "outcomeStatus": "CONTENIDO",
                "reaction": "El diseñador trabajó sin trabas y tu base de datos siguió intacta.",
                "awsServices": ["AWS IAM", "Amazon S3"],
                "awsLesson": (
                    "Aplica siempre el principio de mínimo privilegio: otorga solo las acciones "
                    "exactas sobre los recursos necesarios y durante el tiempo necesario."
                ),
            },
            {
                "id": "opt_2",
                "label": "Darle acceso de administrador por tres días confiando en que no toque lo demás",
                "quality": "risky",
                "effects": {"budget": -15, "security": -30, "stability": -10},
                "outcomeStatus": "IMPACTO CRÍTICO",
                "reaction": "Por accidente borró una tabla de pruebas que compartía ambiente con producción.",
                "awsServices": ["AWS IAM", "Proyectos AWS"],
                "awsLesson": (
                    "El exceso de permisos convierte cualquier error humano en un incidente grave. "
                    "Separa proyectos y limita roles desde el primer día."
                ),
            },
            {
                "id": "opt_3",
                "label": "Pedirle que te mande todo por correo y subir cada imagen tú manualmente",
                "quality": "tradeoff",
                "effects": {"budget": 0, "security": 5, "stability": -10},
                "outcomeStatus": "PARCHE TEMPORAL",
                "reaction": "La cuenta quedó segura, pero te convertiste en cuello de botella del equipo.",
                "awsServices": ["AWS IAM"],
                "awsLesson": (
                    "La seguridad no debe frenar al equipo. "
                    "Los roles acotados permiten delegar tareas con riesgo controlado."
                ),
            },
        ],
    },
    {
        "id": "sec-04",
        "pillar": "security",
        "title": "Intento de acceso sospechoso sin segundo factor",
        "category": "ACCESO CRÍTICO",
        "node": "ai_security",
        "sender": "ALERTA · SEGURIDAD",
        "prompt": (
            "\"Detectamos tres intentos fallidos de inicio de sesión desde otro continente "
            "en la cuenta principal del proyecto, y nadie activó la verificación en dos pasos.\""
        ),
        "options": [
            {
                "id": "opt_1",
                "label": "Activar MFA con dos dispositivos registrados y revisar la actividad reciente",
                "quality": "best",
                "effects": {"budget": 0, "security": 15, "stability": 5},
                "outcomeStatus": "CONTENIDO",
                "reaction": "Blíndaste la puerta principal y confirmaste que no hubo cambios no autorizados.",
                "awsServices": ["AWS Builder ID", "MFA", "CloudTrail"],
                "awsLesson": (
                    "Activa MFA en tu cuenta desde el día uno y registra un segundo dispositivo "
                    "de respaldo para evitar quedar fuera si pierdes tu teléfono."
                ),
            },
            {
                "id": "opt_2",
                "label": "Cambiar únicamente la contraseña por una frase más larga",
                "quality": "tradeoff",
                "effects": {"budget": 0, "security": -10, "stability": 0},
                "outcomeStatus": "PARCHE TEMPORAL",
                "reaction": "Mejoraste la contraseña, pero si alguien logra robarla volverá a entrar.",
                "awsServices": ["MFA", "AWS IAM"],
                "awsLesson": (
                    "Una contraseña sola nunca es suficiente para cuentas en la nube. "
                    "El segundo factor bloquea la mayoría de ataques de credenciales."
                ),
            },
            {
                "id": "opt_3",
                "label": "Ignorar el aviso porque al final no lograron iniciar sesión",
                "quality": "risky",
                "effects": {"budget": -15, "security": -30, "stability": -10},
                "outcomeStatus": "IMPACTO CRÍTICO",
                "reaction": "Dos horas después lograron entrar por relleno de credenciales y alteraron rutas.",
                "awsServices": ["MFA", "CloudTrail"],
                "awsLesson": (
                    "Los intentos repetidos son la señal previa a una intrusión. "
                    "Configurar MFA y monitorear eventos evita perder el control del proyecto."
                ),
            },
        ],
    },
    # --- PILAR 2: COSTOS Y FINOPS ---
    {
        "id": "fin-01",
        "pillar": "finops",
        "title": "Función Lambda atrapada en un bucle infinito",
        "category": "COSTO DISPARADO",
        "node": "compute",
        "sender": "ALERTA · BILLING",
        "prompt": (
            "\"Una función que procesa archivos subidos guarda el resultado en el mismo bucket "
            "y vuelve a dispararse sola. Lleva 80,000 ejecuciones en veinte minutos.\""
        ),
        "options": [
            {
                "id": "opt_1",
                "label": "Separar carpetas de entrada y salida, poner tope de concurrencia y crear alerta de gasto",
                "quality": "best",
                "effects": {"budget": 10, "security": 5, "stability": 10},
                "outcomeStatus": "CONTENIDO",
                "reaction": "Detuviste el bucle de raíz y protegiste el presupuesto para el resto del mes.",
                "awsServices": ["AWS Lambda", "Amazon S3", "AWS Budgets"],
                "awsLesson": (
                    "Un evento recursivo en serverless dispara costos rápido. "
                    "Usa prefijos separados, alertas en AWS Budgets y detección de bucles."
                ),
            },
            {
                "id": "opt_2",
                "label": "Borrar la función por completo sin revisar qué disparó el evento",
                "quality": "tradeoff",
                "effects": {"budget": 5, "security": 0, "stability": -20},
                "outcomeStatus": "PARCHE TEMPORAL",
                "reaction": "Frenaste el gasto al instante, pero dejaste sin procesar todos los archivos nuevos.",
                "awsServices": ["AWS Lambda", "CloudWatch"],
                "awsLesson": (
                    "Desactivar sin corregir la causa interrumpe el servicio. "
                    "Revisar los logs en CloudWatch permite arreglar el disparador en minutos."
                ),
            },
            {
                "id": "opt_3",
                "label": "Subir la memoria de la función para que termine más rápido el trabajo acumulado",
                "quality": "risky",
                "effects": {"budget": -35, "security": 0, "stability": -10},
                "outcomeStatus": "IMPACTO CRÍTICO",
                "reaction": "Solo lograste que el bucle infinito quemara saldo el doble de rápido.",
                "awsServices": ["AWS Lambda", "AWS Budgets"],
                "awsLesson": (
                    "Más recursos sobre un proceso en bucle multiplican el costo. "
                    "Configura presupuestos con alertas tempranas al 50%, 80% y 100%."
                ),
            },
        ],
    },
    {
        "id": "fin-02",
        "pillar": "finops",
        "title": "Servidores grandes encendidos las 24 horas",
        "category": "PRESUPUESTO",
        "node": "compute",
        "sender": "SOFÍA · CEO",
        "prompt": (
            "\"Nuestra app interna de reportes solo se usa dos horas al día, pero estamos "
            "pagando dos servidores grandes encendidos toda la madrugada y fines de semana.\""
        ),
        "options": [
            {
                "id": "opt_1",
                "label": "Migrar los reportes a funciones serverless para pagar únicamente por cada ejecución",
                "quality": "best",
                "effects": {"budget": 15, "security": 5, "stability": 5},
                "outcomeStatus": "CONTENIDO",
                "reaction": "La factura mensual bajó más de 80% sin que nadie notara cambios negativos.",
                "awsServices": ["AWS Lambda", "API Gateway"],
                "awsLesson": (
                    "En cargas esporádicas, el modelo serverless evita pagar capacidad ociosa "
                    "y escala de forma automática cuando llegan solicitudes."
                ),
            },
            {
                "id": "opt_2",
                "label": "Apagar manualmente los servidores cada tarde y prenderlos al llegar a la oficina",
                "quality": "tradeoff",
                "effects": {"budget": 5, "security": 0, "stability": -10},
                "outcomeStatus": "PARCHE TEMPORAL",
                "reaction": "Ahorraste dinero, hasta que un día te olvidaste prenderlos antes de una junta.",
                "awsServices": ["Amazon EC2", "AWS Lambda"],
                "awsLesson": (
                    "Apagar servidores ahorra costos, pero depender de pasos manuales genera olvidos. "
                    "Automatizar horarios o usar serverless es mucho más confiable."
                ),
            },
            {
                "id": "opt_3",
                "label": "Dejarlos encendidos todo el mes por si algún directivo entra a las tres de la mañana",
                "quality": "risky",
                "effects": {"budget": -25, "security": 0, "stability": 5},
                "outcomeStatus": "IMPACTO CRÍTICO",
                "reaction": "Nadie entró de madrugada, pero el presupuesto mensual quedó gravemente golpeado.",
                "awsServices": ["AWS Lambda", "Cost Explorer"],
                "awsLesson": (
                    "El cómputo ocioso es uno de los mayores desperdicios en la nube. "
                    "Revisa Cost Explorer y paga solo por el uso real."
                ),
            },
        ],
    },
    {
        "id": "fin-03",
        "pillar": "finops",
        "title": "Modelo de IA gigante para clasificar mensajes cortos",
        "category": "COSTO DE IA",
        "node": "ai_security",
        "sender": "MATEO · PRODUCTO",
        "prompt": (
            "\"Pusimos el modelo de IA más caro y grande del catálogo solo para etiquetar si "
            "un comentario es positivo o negativo, sin límite de respuesta. El saldo cae en picada.\""
        ),
        "options": [
            {
                "id": "opt_1",
                "label": "Cambiar a un modelo ligero y fijar un tope estricto de tokens de salida",
                "quality": "best",
                "effects": {"budget": 15, "security": 0, "stability": 10},
                "outcomeStatus": "CONTENIDO",
                "reaction": "Las respuestas salieron tres veces más rápido y costaron una fracción mínima.",
                "awsServices": ["Amazon Bedrock", "Amazon Nova Lite"],
                "awsLesson": (
                    "Empieza siempre por el modelo más pequeño que cumpla la calidad buscada "
                    "y define maxTokens en cada invocación con la Converse API."
                ),
            },
            {
                "id": "opt_2",
                "label": "Mantener el modelo gigante pero pedirle en el prompt que responda breve",
                "quality": "tradeoff",
                "effects": {"budget": -15, "security": 0, "stability": 0},
                "outcomeStatus": "PARCHE TEMPORAL",
                "reaction": "Escribió menos texto, pero cada llamada siguió costando cincuenta veces más.",
                "awsServices": ["Amazon Bedrock"],
                "awsLesson": (
                    "Un prompt corto ayuda, pero elegir un modelo de frontera para tareas simples "
                    "sigue multiplicando innecesariamente el costo por millón de tokens."
                ),
            },
            {
                "id": "opt_3",
                "label": "Quitar la función de clasificación sin avisar a los clientes",
                "quality": "risky",
                "effects": {"budget": 10, "security": 0, "stability": -25},
                "outcomeStatus": "IMPACTO CRÍTICO",
                "reaction": "Frenaste el gasto, pero el panel de clientes empezó a fallar por campos vacíos.",
                "awsServices": ["Amazon Bedrock", "Amazon Nova Lite"],
                "awsLesson": (
                    "No hace falta eliminar IA para ahorrar: cambiar el modelId en Bedrock "
                    "permite reducir costos drásticamente sin reescribir tu aplicación."
                ),
            },
        ],
    },
    {
        "id": "fin-04",
        "pillar": "finops",
        "title": "Mil llamadas repetidas de IA sobre la misma imagen",
        "category": "OPTIMIZACIÓN",
        "node": "data",
        "sender": "ALERTA · BILLING",
        "prompt": (
            "\"Cada vez que un usuario recarga la portada, la aplicación vuelve a enviar las "
            "mismas diez fotos de productos a analizar con IA desde cero.\""
        ),
        "options": [
            {
                "id": "opt_1",
                "label": "Guardar cada resultado en caché dentro de la base de datos y reutilizarlo",
                "quality": "best",
                "effects": {"budget": 15, "security": 0, "stability": 10},
                "outcomeStatus": "CONTENIDO",
                "reaction": "La segunda carga costó cero dólares y la portada abrió al instante.",
                "awsServices": ["Amazon DynamoDB", "Amazon Bedrock"],
                "awsLesson": (
                    "La llamada más barata a un modelo de IA es la que no repites. "
                    "Cachear respuestas por hash en DynamoDB ahorra dinero y latencia."
                ),
            },
            {
                "id": "opt_2",
                "label": "Bajar la resolución de las fotos pero seguir llamando a la IA en cada recarga",
                "quality": "tradeoff",
                "effects": {"budget": -10, "security": 0, "stability": 0},
                "outcomeStatus": "PARCHE TEMPORAL",
                "reaction": "Cada llamada pesó menos, pero sigues pagando por calcular lo mismo mil veces.",
                "awsServices": ["Amazon Bedrock", "Amazon DynamoDB"],
                "awsLesson": (
                    "Reducir entrada ayuda en la primera llamada, pero sin persistencia de resultados "
                    "el gasto crece de forma lineal con cada visita."
                ),
            },
            {
                "id": "opt_3",
                "label": "Bloquear el botón de recargar página y limitar visitas por minuto",
                "quality": "risky",
                "effects": {"budget": 0, "security": 0, "stability": -25},
                "outcomeStatus": "IMPACTO CRÍTICO",
                "reaction": "Los usuarios pensaron que el sitio estaba roto y cerraron la pestaña.",
                "awsServices": ["Amazon DynamoDB", "Amazon CloudFront"],
                "awsLesson": (
                    "La solución correcta ante tráfico repetitivo es almacenar en caché los resultados, "
                    "no degradar la experiencia de navegación."
                ),
            },
        ],
    },
    # --- PILAR 3: CÓMPUTO, TRÁFICO Y REDES ---
    {
        "id": "cmp-01",
        "pillar": "compute",
        "title": "Pico viral multiplica las visitas x100 en 5 minutos",
        "category": "PICO DE TRÁFICO",
        "node": "compute",
        "sender": "SOFÍA · CEO",
        "prompt": (
            "\"Un video nuestro se hizo viral y el tráfico se multiplicó x100 en cinco minutos. "
            "Nuestro servidor único está echando humo y los usuarios no pueden entrar.\""
        ),
        "options": [
            {
                "id": "opt_1",
                "label": "Activar escalado automático con funciones sin servidor y entrega en caché global",
                "quality": "best",
                "effects": {"budget": -5, "security": 5, "stability": 15},
                "outcomeStatus": "CONTENIDO",
                "reaction": "La app aguantó el golpe viral y sumaste miles de registros sin caerte.",
                "awsServices": ["AWS Lambda", "Amazon CloudFront", "API Gateway"],
                "awsLesson": (
                    "Combinar AWS Lambda con CloudFront absorbe picos repentinos de demanda "
                    "sin pagar servidores vacíos cuando baja el tráfico."
                ),
            },
            {
                "id": "opt_2",
                "label": "Alquilar cuatro servidores gigantes fijos las 24 horas para soportar cualquier pico",
                "quality": "tradeoff",
                "effects": {"budget": -25, "security": 0, "stability": 10},
                "outcomeStatus": "PARCHE TEMPORAL",
                "reaction": "El sitio volvió a responder, pero tu caja mensual sufrió un recorte fuerte.",
                "awsServices": ["Amazon EC2", "AWS Lambda"],
                "awsLesson": (
                    "Sobreprovisionar máquinas fijas resuelve un pico pero dispara costos fijos. "
                    "Prefiere arquitecturas elásticas que crecen y se encogen solas."
                ),
            },
            {
                "id": "opt_3",
                "label": "Reiniciar el servidor actual y publicar un aviso pidiendo volver mañana",
                "quality": "risky",
                "effects": {"budget": 0, "security": 0, "stability": -30},
                "outcomeStatus": "IMPACTO CRÍTICO",
                "reaction": "Perdiste la mayor oportunidad viral del año mientras la web mostraba error 503.",
                "awsServices": ["AWS Lambda", "Amazon CloudFront"],
                "awsLesson": (
                    "Reiniciar un servidor saturado no aumenta capacidad. "
                    "Desacoplar estáticos en CDN y escalar cómputo evita perder picos de negocio."
                ),
            },
        ],
    },
    {
        "id": "cmp-02",
        "pillar": "compute",
        "title": "Carga lenta para usuarios en Latinoamérica",
        "category": "LATENCIA WEB",
        "node": "web",
        "sender": "VALERIA · SOPORTE",
        "prompt": (
            "\"La web tarda ocho segundos en cargar imágenes desde México, Colombia y Chile "
            "porque todos los archivos viajan cada vez desde un solo origen lejano.\""
        ),
        "options": [
            {
                "id": "opt_1",
                "label": "Distribuir los archivos estáticos a través de una red CDN con puntos cercanos",
                "quality": "best",
                "effects": {"budget": -5, "security": 10, "stability": 15},
                "outcomeStatus": "CONTENIDO",
                "reaction": "El tiempo de carga bajó a menos de un segundo y sumaste HTTPS automático.",
                "awsServices": ["Amazon CloudFront", "Amazon S3"],
                "awsLesson": (
                    "CloudFront acerca tu contenido estático a los usuarios mediante ubicaciones "
                    "Edge en todo el mundo, reduciendo latencia y protegiendo tu bucket S3."
                ),
            },
            {
                "id": "opt_2",
                "label": "Duplicar todos los servidores y bases de datos en cinco países distintos",
                "quality": "tradeoff",
                "effects": {"budget": -25, "security": -5, "stability": 10},
                "outcomeStatus": "PARCHE TEMPORAL",
                "reaction": "Cargó más rápido, pero ahora mantienes cinco copias caras y desincronizadas.",
                "awsServices": ["Amazon CloudFront"],
                "awsLesson": (
                    "Antes de replicar toda tu infraestructura en varias regiones, "
                    "una CDN resuelve la latencia de contenido estático por una fracción del costo."
                ),
            },
            {
                "id": "opt_3",
                "label": "Quitar todas las imágenes de la aplicación para que pese menos",
                "quality": "risky",
                "effects": {"budget": 0, "security": 0, "stability": -20},
                "outcomeStatus": "IMPACTO CRÍTICO",
                "reaction": "La página abrió rápido, pero parecía un documento vacío y bajaron las ventas.",
                "awsServices": ["Amazon CloudFront", "Amazon S3"],
                "awsLesson": (
                    "Optimizar entrega con CDN y compresión mantiene la experiencia visual "
                    "sin sacrificar velocidad."
                ),
            },
        ],
    },
    {
        "id": "cmp-03",
        "pillar": "compute",
        "title": "Falla eléctrica en un centro de datos",
        "category": "ALTA DISPONIBILIDAD",
        "node": "web",
        "sender": "ALERTA · MONITOREO",
        "prompt": (
            "\"Reportan una falla en una zona de disponibilidad de la región. "
            "Varias apps vecinas se cayeron y el CEO pregunta si aguantamos el golpe.\""
        ),
        "options": [
            {
                "id": "opt_1",
                "label": "Usar servicios administrados distribuidos automáticamente en múltiples zonas",
                "quality": "best",
                "effects": {"budget": -5, "security": 5, "stability": 15},
                "outcomeStatus": "CONTENIDO",
                "reaction": "Tu app ni parpadeó mientras la competencia buscaba explicaciones.",
                "awsServices": ["Zonas de Disponibilidad", "Amazon DynamoDB", "AWS Lambda"],
                "awsLesson": (
                    "Las regiones de AWS agrupan varias Zonas de Disponibilidad aisladas. "
                    "Servicios como DynamoDB, S3 y Lambda operan en múltiples zonas por defecto."
                ),
            },
            {
                "id": "opt_2",
                "label": "Confiar en un respaldo manual que guardaste en tu laptop la semana pasada",
                "quality": "risky",
                "effects": {"budget": -10, "security": -10, "stability": -30},
                "outcomeStatus": "IMPACTO CRÍTICO",
                "reaction": "Tardaste horas en restaurar datos viejos y se perdieron pedidos del día.",
                "awsServices": ["Zonas de Disponibilidad", "Amazon S3"],
                "awsLesson": (
                    "La alta disponibilidad se diseña en la arquitectura, no con copias locales. "
                    "Desplegar en al menos dos zonas protege contra fallas de un centro de datos."
                ),
            },
            {
                "id": "opt_3",
                "label": "Avisar por redes sociales que el servicio volverá cuando regrese la luz",
                "quality": "tradeoff",
                "effects": {"budget": 0, "security": 0, "stability": -15},
                "outcomeStatus": "PARCHE TEMPORAL",
                "reaction": "Al menos fuiste transparente, pero los usuarios migraron a otra opción.",
                "awsServices": ["Zonas de Disponibilidad"],
                "awsLesson": (
                    "Aislar fallas mediante redundancia Multi-AZ permite mantener continuidad "
                    "operativa ante incidentes físicos."
                ),
            },
        ],
    },
    {
        "id": "cmp-04",
        "pillar": "compute",
        "title": "Cambios manuales en consola sin rastro ni historial",
        "category": "DESPLIEGUE",
        "node": "compute",
        "sender": "MATEO · PRODUCTO",
        "prompt": (
            "\"Alguien cambió una ruta directo haciendo clics en la consola a medianoche. "
            "Ahora falla el cobro y nadie recuerda exactamente qué configuración se tocó.\""
        ),
        "options": [
            {
                "id": "opt_1",
                "label": "Definir la infraestructura como código y revisar diferencias antes de desplegar",
                "quality": "best",
                "effects": {"budget": 0, "security": 10, "stability": 15},
                "outcomeStatus": "CONTENIDO",
                "reaction": "Restauraste el estado exacto en minutos y cada cambio futuro quedó versionado.",
                "awsServices": ["AWS CDK", "CloudTrail"],
                "awsLesson": (
                    "Con AWS CDK toda tu infraestructura vive en Git. "
                    "Revisar cdk diff antes de desplegar evita cambios sorpresa y facilita revertir."
                ),
            },
            {
                "id": "opt_2",
                "label": "Crear un documento compartido donde cada persona anote los clics que hace",
                "quality": "tradeoff",
                "effects": {"budget": 0, "security": 0, "stability": -10},
                "outcomeStatus": "PARCHE TEMPORAL",
                "reaction": "Funcionó dos días hasta que en la siguiente urgencia nadie actualizó la lista.",
                "awsServices": ["AWS CDK", "CloudFormation"],
                "awsLesson": (
                    "La documentación manual se desactualiza rápido. "
                    "La infraestructura como código garantiza entornos reproducibles y auditables."
                ),
            },
            {
                "id": "opt_3",
                "label": "Probar tocar opciones en la consola hasta que vuelva a funcionar",
                "quality": "risky",
                "effects": {"budget": -10, "security": -15, "stability": -25},
                "outcomeStatus": "IMPACTO CRÍTICO",
                "reaction": "Arreglaste el cobro, pero sin querer dejaste abierto un permiso crítico.",
                "awsServices": ["AWS CDK", "CloudTrail"],
                "awsLesson": (
                    "Hacer pruebas a ciegas en producción introduce fallas ocultas. "
                    "Audita cambios con CloudTrail y automatiza despliegues con IaC."
                ),
            },
        ],
    },
    # --- PILAR 4: DATOS, ALMACENAMIENTO E IA APLICADA ---
    {
        "id": "dat-01",
        "pillar": "data_ai",
        "title": "Miles de fotos pesadas dentro de la base de datos",
        "category": "ARQUITECTURA DATOS",
        "node": "data",
        "sender": "ALERTA · BASE DE DATOS",
        "prompt": (
            "\"La tabla principal de usuarios ya pesa decenas de gigabytes y va lentísima "
            "porque están guardando las fotos completas en texto codificado dentro de cada fila.\""
        ),
        "options": [
            {
                "id": "opt_1",
                "label": "Mover las imágenes a almacenamiento de objetos y guardar solo su ruta en la tabla",
                "quality": "best",
                "effects": {"budget": 10, "security": 5, "stability": 15},
                "outcomeStatus": "CONTENIDO",
                "reaction": "Las consultas volvieron a responder en milisegundos y bajó el costo de espacio.",
                "awsServices": ["Amazon S3", "Amazon DynamoDB"],
                "awsLesson": (
                    "Cada servicio cumple un propósito: usa S3 para archivos binarios grandes "
                    "y DynamoDB para metadatos ligeros y búsquedas veloces."
                ),
            },
            {
                "id": "opt_2",
                "label": "Pagar más capacidad de lectura y escritura en la base de datos sin mover las fotos",
                "quality": "tradeoff",
                "effects": {"budget": -25, "security": 0, "stability": 5},
                "outcomeStatus": "PARCHE TEMPORAL",
                "reaction": "Respiraste un par de días, pero almacenar imágenes así sale carísimo.",
                "awsServices": ["Amazon DynamoDB", "Amazon S3"],
                "awsLesson": (
                    "Escalar capacidad no corrige un mal diseño de datos. "
                    "Separar objetos pesados en S3 reduce costos y evita límites por registro."
                ),
            },
            {
                "id": "opt_3",
                "label": "Borrar automáticamente las fotos antiguas cada veinticuatro horas",
                "quality": "risky",
                "effects": {"budget": 5, "security": 0, "stability": -25},
                "outcomeStatus": "IMPACTO CRÍTICO",
                "reaction": "Los usuarios perdieron sus perfiles y soporte se llenó de reclamos.",
                "awsServices": ["Amazon S3"],
                "awsLesson": (
                    "El almacenamiento de objetos en S3 es económico y duradero; "
                    "no hace falta sacrificar datos útiles de los usuarios."
                ),
            },
        ],
    },
    {
        "id": "dat-02",
        "pillar": "data_ai",
        "title": "Clasificar y describir fotos de productos en un día",
        "category": "IA MULTIMODAL",
        "node": "ai_security",
        "sender": "SOFÍA · CEO",
        "prompt": (
            "\"Necesitamos que la app detecte qué objetos hay en las fotos que suben los "
            "vendedores y redacte una descripción clara en español antes del lanzamiento mañana.\""
        ),
        "options": [
            {
                "id": "opt_1",
                "label": "Combinar detección visual administrada con un modelo generativo ligero por API",
                "quality": "best",
                "effects": {"budget": -5, "security": 5, "stability": 15},
                "outcomeStatus": "CONTENIDO",
                "reaction": "Lanzaste a tiempo con descripciones precisas basadas en etiquetas verificables.",
                "awsServices": ["Amazon Rekognition", "Amazon Bedrock"],
                "awsLesson": (
                    "Rekognition aporta etiquetas estructuradas con nivel de confianza y Bedrock "
                    "redacta descripciones naturales con menos invención y bajo costo."
                ),
            },
            {
                "id": "opt_2",
                "label": "Entrenar una red neuronal propia desde cero comprando máquinas con GPU",
                "quality": "risky",
                "effects": {"budget": -35, "security": 0, "stability": -15},
                "outcomeStatus": "IMPACTO CRÍTICO",
                "reaction": "Se acabó el presupuesto en GPU y ni siquiera terminaste de limpiar los datos.",
                "awsServices": ["Amazon Bedrock", "Amazon Rekognition"],
                "awsLesson": (
                    "Antes de entrenar modelos propios costosos, evalúa servicios administrados "
                    "que resuelven visión y generación de texto mediante una sola API."
                ),
            },
            {
                "id": "opt_3",
                "label": "Dejar un campo obligatorio para que cada vendedor escriba diez etiquetas a mano",
                "quality": "tradeoff",
                "effects": {"budget": 5, "security": 0, "stability": -10},
                "outcomeStatus": "PARCHE TEMPORAL",
                "reaction": "No gastaste nada, pero la mitad de vendedores abandonó la publicación.",
                "awsServices": ["Amazon Bedrock"],
                "awsLesson": (
                    "Integrar IA ligera donde reduce fricción mejora la experiencia "
                    "con costos de apenas centavos por cientos de solicitudes."
                ),
            },
        ],
    },
    {
        "id": "dat-03",
        "pillar": "data_ai",
        "title": "API de lectura con permiso para borrar la base de datos",
        "category": "POLÍTICA IAM",
        "node": "data",
        "sender": "ALERTA · AUDITORÍA",
        "prompt": (
            "\"La función que solo muestra el ranking público tiene asignado un permiso comodín "
            "que le permite modificar o eliminar cualquier tabla de la cuenta.\""
        ),
        "options": [
            {
                "id": "opt_1",
                "label": "Restringir el rol de la función únicamente a consultas de lectura en esa tabla",
                "quality": "best",
                "effects": {"budget": 0, "security": 15, "stability": 5},
                "outcomeStatus": "CONTENIDO",
                "reaction": "El ranking siguió rápido y el radio de impacto ante cualquier fallo quedó sellado.",
                "awsServices": ["AWS IAM", "Amazon DynamoDB"],
                "awsLesson": (
                    "Evita Action: '*' y Resource: '*'. Con CDK, métodos como grantReadData "
                    "generan automáticamente políticas mínimas sobre una tabla específica."
                ),
            },
            {
                "id": "opt_2",
                "label": "Dejarlo así porque el código de esa función todavía no llama a ningún borrado",
                "quality": "risky",
                "effects": {"budget": -10, "security": -25, "stability": -10},
                "outcomeStatus": "IMPACTO CRÍTICO",
                "reaction": "Un error en una dependencia permitió sobrescribir registros críticos de la tabla.",
                "awsServices": ["AWS IAM", "AWS Lambda"],
                "awsLesson": (
                    "Nunca confíes la seguridad solo a la buena intención del código actual. "
                    "El permiso IAM es tu barrera real de defensa en profundidad."
                ),
            },
            {
                "id": "opt_3",
                "label": "Cambiar el nombre de la tabla para esconderla sin ajustar los permisos",
                "quality": "tradeoff",
                "effects": {"budget": 0, "security": -10, "stability": -10},
                "outcomeStatus": "PARCHE TEMPORAL",
                "reaction": "Rompiste temporalmente las consultas y el comodín siguió dando acceso total.",
                "awsServices": ["AWS IAM"],
                "awsLesson": (
                    "Un permiso con comodín cubre cualquier recurso nuevo. "
                    "La única corrección válida es acotar acciones y ARNs exactos."
                ),
            },
        ],
    },
    {
        "id": "dat-04",
        "pillar": "data_ai",
        "title": "Agente de IA propone limpiar producción sin revisión",
        "category": "AGENTES IA",
        "node": "ai_security",
        "sender": "DIEGO · BECARIO",
        "prompt": (
            "\"Conecté un agente de IA a nuestra cuenta con mis permisos y me ofrece ejecutar "
            "automáticamente una limpieza de buckets y tablas viejas para ahorrar espacio.\""
        ),
        "options": [
            {
                "id": "opt_1",
                "label": "Exigir primero el plan, negar borrados al agente y aprobar cada cambio tras revisar",
                "quality": "best",
                "effects": {"budget": 5, "security": 15, "stability": 10},
                "outcomeStatus": "CONTENIDO",
                "reaction": "Detectaste que iba a borrar el bucket activo y solo limpiaste recursos huérfanos.",
                "awsServices": ["Agent Toolkit for AWS", "AWS IAM", "CloudTrail"],
                "awsLesson": (
                    "Tus permisos son los permisos del agente. Aplica guardarraíles IAM contra "
                    "borrados destructivos, revisa siempre el plan y audita en CloudTrail."
                ),
            },
            {
                "id": "opt_2",
                "label": "Dejar que ejecute la limpieza automática porque los agentes suelen acertar",
                "quality": "risky",
                "effects": {"budget": -15, "security": -25, "stability": -30},
                "outcomeStatus": "IMPACTO CRÍTICO",
                "reaction": "El agente ejecutó rápido, incluido el borrado del almacenamiento de producción.",
                "awsServices": ["AWS IAM", "CloudTrail"],
                "awsLesson": (
                    "En el modelo de responsabilidad compartida, tú respondes por todo lo que "
                    "ejecute tu agente. La revisión humana antes de desplegar no se delega."
                ),
            },
            {
                "id": "opt_3",
                "label": "Prohibir para siempre el uso de agentes y automatización en el equipo",
                "quality": "tradeoff",
                "effects": {"budget": 0, "security": 5, "stability": -10},
                "outcomeStatus": "PARCHE TEMPORAL",
                "reaction": "Evitaste el accidente, pero el equipo perdió velocidad en tareas repetitivas.",
                "awsServices": ["Agent Toolkit for AWS", "AWS CDK"],
                "awsLesson": (
                    "La clave no es evitar agentes, sino darles un proyecto aislado, "
                    "credenciales temporales y aprobación explícita sobre el plan."
                ),
            },
        ],
    },
]

SCENARIOS_BY_ID = {item["id"]: item for item in SCENARIOS}

GAME_OVER_HEADLINES = {
    "budget": "ÚLTIMA HORA: Startup quema todo su presupuesto en la nube antes de terminar la semana",
    "security": "ÚLTIMA HORA: Brecha crítica obliga a suspender operaciones de la startup",
    "stability": "ÚLTIMA HORA: Caída prolongada deja la aplicación sin usuarios activos",
}


def utc_today_str() -> str:
    """Devuelve la fecha UTC actual en formato YYYY-MM-DD."""
    return datetime.now(timezone.utc).strftime("%Y-%m-%d")


def select_scenarios(mode: str, date_str: str) -> list[dict]:
    """Selecciona 8 crisis (2 por pilar) y mezcla orden de turnos y opciones."""
    by_pillar: dict[str, list[dict]] = {}
    for scenario in SCENARIOS:
        by_pillar.setdefault(scenario["pillar"], []).append(scenario)

    # Semilla diaria fija para que el Reto del Dia sea igual y justo para todos.
    selector_rng = random.Random(f"cloudburn-{date_str}") if mode == "daily" else random.Random()
    chosen: list[dict] = []
    for pillar in ("security", "finops", "compute", "data_ai"):
        pool = list(by_pillar[pillar])
        chosen.extend(selector_rng.sample(pool, 2))

    # Mezcla independiente por jugador para evitar memorizar posiciones A/B/C.
    shuffle_rng = random.Random()
    shuffle_rng.shuffle(chosen)

    prepared = []
    for scenario in chosen:
        options_copy = [dict(opt) for opt in scenario["options"]]
        shuffle_rng.shuffle(options_copy)
        prepared.append({**scenario, "options": options_copy})
    return prepared


def clamp_stat(value: int) -> int:
    return max(0, min(100, int(value)))


def rank_for_score(score: int, survived: bool) -> tuple[str, str]:
    if not survived:
        return "NOVATO EN LLAMAS", "NOVATO LLAMAS"
    if score >= 850:
        return "ARQUITECTO LEGENDARIO", "ARQ. LEGENDARIO"
    if score >= 700:
        return "ARQUITECTO SÓLIDO", "ARQ. SÓLIDO"
    if score >= 520:
        return "BOMBERO CLOUD", "BOMBERO CLOUD"
    return "SOBREVIVIENTE DE GUARDIA", "SOBREVIVIENTE"


def evaluate_run(decisions: list[dict], elapsed_seconds: int) -> dict:
    """Recalcula barras, supervivencia y puntaje en el servidor para evitar trampas."""
    stats = {
        "budget": INITIAL_STAT,
        "security": INITIAL_STAT,
        "stability": INITIAL_STAT,
    }
    quality_points = 0
    survived = True
    failed_day = None
    failed_metric = None
    verified_decisions = []

    for index, decision in enumerate(decisions[:DAYS_PER_RUN], start=1):
        scenario = SCENARIOS_BY_ID.get(decision.get("scenarioId", ""))
        if not scenario:
            raise ValueError(f"Escenario desconocido: {decision.get('scenarioId')}")

        option = next(
            (opt for opt in scenario["options"] if opt["id"] == decision.get("optionId")),
            None,
        )
        if not option:
            raise ValueError(f"Opción desconocida en {scenario['id']}")

        effects = option["effects"]
        for metric in ("budget", "security", "stability"):
            stats[metric] = clamp_stat(stats[metric] + effects[metric])

        if option["quality"] == "best":
            quality_points += 55
        elif option["quality"] == "tradeoff":
            quality_points += 25
        else:
            quality_points += 5

        verified_decisions.append(
            {
                "day": index,
                "scenarioId": scenario["id"],
                "title": scenario["title"],
                "optionId": option["id"],
                "quality": option["quality"],
                "awsServices": option["awsServices"],
            }
        )

        # Verifica derrota inmediata si alguna barra llega a cero.
        for metric in ("budget", "security", "stability"):
            if stats[metric] <= 0:
                survived = False
                failed_day = index
                failed_metric = metric
                break
        if not survived:
            break

    if len(verified_decisions) < DAYS_PER_RUN and survived:
        survived = False
        failed_day = len(verified_decisions)
        failed_metric = min(stats, key=stats.get)

    avg_stat = round((stats["budget"] + stats["security"] + stats["stability"]) / 3)
    base_score = quality_points + (avg_stat * 3)

    balance_bonus = 0
    speed_bonus = 0
    if survived:
        min_stat = min(stats.values())
        if min_stat >= 65:
            balance_bonus = 120
        elif min_stat >= 50:
            balance_bonus = 80
        elif min_stat >= 35:
            balance_bonus = 40

        safe_seconds = max(15, int(elapsed_seconds))
        if safe_seconds <= 150:
            speed_bonus = 90
        elif safe_seconds <= 240:
            speed_bonus = 60
        elif safe_seconds <= 360:
            speed_bonus = 30

    total_score = base_score + balance_bonus + speed_bonus
    rank_title, rank_short = rank_for_score(total_score, survived)

    return {
        "survived": survived,
        "daysCompleted": len(verified_decisions),
        "failedDay": failed_day,
        "failedMetric": failed_metric,
        "gameOverHeadline": GAME_OVER_HEADLINES.get(failed_metric) if not survived else None,
        "finalStats": stats,
        "baseScore": base_score,
        "balanceBonus": balance_bonus,
        "speedBonus": speed_bonus,
        "score": total_score,
        "rankTitle": rank_title,
        "rankShort": rank_short,
        "verifiedDecisions": verified_decisions,
    }
