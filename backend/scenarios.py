"""Mazo de 16 crisis reales de AWS, pistas de Beto y modos Rutina (6 dias) / Practica Previa (3 alertas)."""

from datetime import datetime, timezone
import random

INITIAL_STAT = 75
TOTAL_DAYS = 6
DAILY_INCIDENTS = 8
FREE_INCIDENTS = 3

# Agenda laboral de Lunes a Sabado (6 dias con 8 alertas; algunos dias tienen doble susto).
WEEK_SCHEDULE = [
    {
        "dayNumber": 1,
        "dayName": "LUNES",
        "betoIntro": (
            "¡Hoy es nuestro primer día! Todo parece perfecto... espera, ¿qué está parpadeando ahí? "
            "¡Tenemos un 3312! ¡3312! ¡Aaaahhh! Mira el monitor."
        ),
    },
    {
        "dayNumber": 2,
        "dayName": "MARTES",
        "betoIntro": (
            "Sobrevivimos al lunes, qué alivio... aunque acaba de entrar un mensaje urgente "
            "por el chat de la empresa. ¡Échale un ojo antes de que escale!"
        ),
    },
    {
        "dayNumber": 3,
        "dayName": "MIÉRCOLES",
        "betoIntro": (
            "Mitad de semana y mi café apenas está tibio... oye, saltó una alerta fea en la consola. "
            "¿Qué hacemos?"
        ),
    },
    {
        "dayNumber": 3,
        "dayName": "MIÉRCOLES",
        "betoIntro": (
            "¡¿Otra vez?! No hemos terminado el miércoles y ya sonó otra alarma en el tablero. "
            "Dime que tienes un plan..."
        ),
    },
    {
        "dayNumber": 4,
        "dayName": "JUEVES",
        "betoIntro": (
            "Hoy el equipo de finanzas y seguridad se puso a revisar toda la cuenta de AWS. "
            "Mira lo que acaban de reportarnos."
        ),
    },
    {
        "dayNumber": 5,
        "dayName": "VIERNES",
        "betoIntro": (
            "¡Viernes de despliegue! Juré que hoy salíamos temprano, pero producción nunca perdona. "
            "Llegó esta alerta."
        ),
    },
    {
        "dayNumber": 5,
        "dayName": "VIERNES",
        "betoIntro": (
            "Ya estaba apagando mi monitor para irme y cayó un segundo susto de viernes... "
            "¡aguantemos juntos este golpe!"
        ),
    },
    {
        "dayNumber": 6,
        "dayName": "SÁBADO",
        "betoIntro": (
            "Último día de guardia antes de la reunión con los inversores. "
            "Si resolvemos esto bien, cerramos la semana con broche de oro."
        ),
    },
]

PRACTICE_INTROS = [
    "¡Bienvenido al calentamiento! Probemos con una alerta real para que te familiarices con la consola.",
    "¡Bien! Vamos con la segunda alerta de práctica. Recuerda que puedes pedirme una pista si dudas.",
    "Última alerta de práctica previa. Después de esto ya estás listo para iniciar la rutina de 6 días.",
]

# Mazo de 16 crisis reales de AWS (4 por pilar), con opciones de longitud equilibrada.
SCENARIOS = [
    # --- PILAR 1: SEGURIDAD E IDENTIDADES ---
    {
        "id": "sec-01",
        "pillar": "security",
        "title": "Llaves de AWS IAM filtradas en GitHub público",
        "category": "FUGA DE CLAVES",
        "node": "ai_security",
        "sender": "DIEGO · BECARIO",
        "prompt": (
            "\"Hoy en la mañana subí el código del backend a un repositorio público en GitHub "
            "para pedir ayuda y olvidé quitar nuestras access keys de AWS IAM. Ya detectaron "
            "instancias Amazon EC2 desconocidas minando criptomonedas en nuestra cuenta.\""
        ),
        "hint": (
            "Recuerda que una llave expuesta en internet la copian bots en segundos, aunque "
            "borres el archivo después... yo la cortaría de inmediato y usaría accesos temporales, o eso creo yo."
        ),
        "options": [
            {
                "id": "opt_1",
                "label": "Revocar las llaves en AWS IAM ahora y pasar a roles con aws login",
                "quality": "best",
                "effects": {"budget": -5, "security": 15, "stability": 5},
                "outcomeStatus": "CONTENIDO",
                "reaction": "Cortaste el acceso en minutos y detuviste la minería antes de vaciar la cuenta.",
                "awsServices": ["AWS IAM", "aws login", "AWS CloudTrail"],
                "awsLesson": (
                    "En AWS nunca se guardan access keys permanentes en código ni repositorios. "
                    "Los roles de AWS IAM y aws login entregan credenciales temporales que expiran solas, "
                    "y AWS CloudTrail te permite auditar qué instancias se crearon sin permiso."
                ),
            },
            {
                "id": "opt_2",
                "label": "Borrar el último commit en GitHub y limpiar el historial esperando que nadie copiara las claves de IAM",
                "quality": "risky",
                "effects": {"budget": -25, "security": -30, "stability": -10},
                "outcomeStatus": "IMPACTO CRÍTICO",
                "reaction": "Los bots escanean GitHub en menos de un minuto; las máquinas EC2 siguieron cobrando.",
                "awsServices": ["AWS IAM", "Amazon EC2", "AWS CloudTrail"],
                "awsLesson": (
                    "Una llave publicada queda comprometida para siempre, incluso tras borrar el commit. "
                    "Siempre debes desactivarla de inmediato en AWS IAM y revisar AWS CloudTrail "
                    "para eliminar recursos no autorizados."
                ),
            },
            {
                "id": "opt_3",
                "label": "Cambiar el repositorio a privado hoy mismo y programar la rotación de llaves en IAM el lunes",
                "quality": "tradeoff",
                "effects": {"budget": -15, "security": -10, "stability": 0},
                "outcomeStatus": "PARCHE TEMPORAL",
                "reaction": "Frenaste a nuevos curiosos, pero quien ya tenía la llave siguió gastando saldo.",
                "awsServices": ["AWS IAM", "AWS Budgets"],
                "awsLesson": (
                    "Hacer privado el repositorio no invalida una clave ya robada. "
                    "La respuesta segura es revocarla al instante en AWS IAM y mantener alertas en AWS Budgets."
                ),
            },
        ],
    },
    {
        "id": "sec-02",
        "pillar": "security",
        "title": "Bucket de Amazon S3 con facturas abierto al público",
        "category": "DATOS EXPUESTOS",
        "node": "data",
        "sender": "VALERIA · SOPORTE",
        "prompt": (
            "\"Un cliente nos escribió alarmado: guardamos las facturas PDF en un bucket de "
            "Amazon S3 con acceso público y, cambiando un número en el enlace, cualquiera puede "
            "descargar las facturas de otros clientes.\""
        ),
        "hint": (
            "Recuerda que en S3 lo primero es bloquear el acceso público directo; esconder nombres "
            "no sirve de mucho y cerrar descargas molesta a los clientes... al menos eso recuerdo del curso."
        ),
        "options": [
            {
                "id": "opt_1",
                "label": "Bloquear acceso público en Amazon S3 y servir la web con Amazon CloudFront (OAC)",
                "quality": "best",
                "effects": {"budget": 0, "security": 15, "stability": 5},
                "outcomeStatus": "CONTENIDO",
                "reaction": "Cerraste la fuga sin tirar la app y los archivos privados quedaron protegidos.",
                "awsServices": ["Amazon S3", "Amazon CloudFront"],
                "awsLesson": (
                    "Los buckets de Amazon S3 deben permanecer privados con Block Public Access activado. "
                    "Usa Amazon CloudFront con OAC para archivos públicos de la web y URLs prefirmadas "
                    "temporales para documentos privados como facturas."
                ),
            },
            {
                "id": "opt_2",
                "label": "Renombrar todos los PDF en Amazon S3 con códigos aleatorios largos para que nadie los adivine",
                "quality": "tradeoff",
                "effects": {"budget": 0, "security": -15, "stability": 5},
                "outcomeStatus": "PARCHE TEMPORAL",
                "reaction": "Lo hiciste menos obvio, pero el bucket S3 sigue expuesto en internet.",
                "awsServices": ["Amazon S3", "AWS IAM"],
                "awsLesson": (
                    "Ocultar nombres no es seguridad real. En Amazon S3 el control de acceso "
                    "debe aplicarse con Block Public Access y políticas explícitas de AWS IAM."
                ),
            },
            {
                "id": "opt_3",
                "label": "Borrar el bucket de Amazon S3 y pausar las facturas esta semana",
                "quality": "risky",
                "effects": {"budget": -5, "security": 10, "stability": -25},
                "outcomeStatus": "IMPACTO CRÍTICO",
                "reaction": "Nadie vio facturas ajenas, pero el soporte colapsó con clientes reclamando.",
                "awsServices": ["Amazon S3", "AWS Lambda"],
                "awsLesson": (
                    "No necesitas apagar el servicio para corregir permisos. Amazon S3 permite "
                    "bloquear acceso público en segundos y entregar enlaces temporales con AWS Lambda."
                ),
            },
        ],
    },
    {
        "id": "sec-03",
        "pillar": "security",
        "title": "Acceso administrador total en AWS para un colaborador temporal",
        "category": "PERMISOS IAM",
        "node": "ai_security",
        "sender": "SOFÍA · CEO",
        "prompt": (
            "\"Contratamos a un diseñador externo por tres días para subir banners a Amazon S3. "
            "Me pidió acceso de administrador completo a toda la cuenta de AWS para no depender de nadie.\""
        ),
        "hint": (
            "Recuerda el principio de mínimo privilegio en IAM: dale solo permiso sobre esa carpeta "
            "de banners, ni más ni menos... o eso creo yo."
        ),
        "options": [
            {
                "id": "opt_1",
                "label": "Asignarle un rol en AWS IAM limitado solo a subir archivos en la carpeta de banners de S3",
                "quality": "best",
                "effects": {"budget": 0, "security": 15, "stability": 5},
                "outcomeStatus": "CONTENIDO",
                "reaction": "El diseñador subió todo sin trabas y tus bases de datos quedaron blindadas.",
                "awsServices": ["AWS IAM", "Amazon S3"],
                "awsLesson": (
                    "El principio de mínimo privilegio en AWS IAM consiste en otorgar únicamente "
                    "las acciones exactas (como s3:PutObject) sobre un recurso específico, "
                    "evitando que un error humano afecte el resto del proyecto."
                ),
            },
            {
                "id": "opt_2",
                "label": "Darle permiso administrador por tres días confiando en que solo abra S3",
                "quality": "risky",
                "effects": {"budget": -15, "security": -30, "stability": -10},
                "outcomeStatus": "IMPACTO CRÍTICO",
                "reaction": "Al explorar la consola borró por accidente una tabla de DynamoDB de pruebas.",
                "awsServices": ["AWS IAM", "Proyectos AWS"],
                "awsLesson": (
                    "Entregar permisos totales convierte cualquier clic equivocado en una pérdida grave. "
                    "Aísla aplicaciones en proyectos de AWS y limita los roles desde el primer minuto."
                ),
            },
            {
                "id": "opt_3",
                "label": "Evitar darle acceso a la cuenta AWS y pedirle que envíe cada imagen por correo para subirla tú",
                "quality": "tradeoff",
                "effects": {"budget": 0, "security": 5, "stability": -10},
                "outcomeStatus": "PARCHE TEMPORAL",
                "reaction": "La cuenta estuvo a salvo, pero perdiste medio día haciendo entregas manuales.",
                "awsServices": ["AWS IAM", "Amazon S3"],
                "awsLesson": (
                    "Una buena configuración de AWS IAM protege la cuenta sin frenar al equipo. "
                    "Los roles acotados permiten delegar tareas con seguridad."
                ),
            },
        ],
    },
    {
        "id": "sec-04",
        "pillar": "security",
        "title": "Intentos de acceso sospechosos sin MFA activado",
        "category": "ACCESO CRÍTICO",
        "node": "ai_security",
        "sender": "ALERTA · SEGURIDAD",
        "prompt": (
            "\"Esta madrugada se registraron varios intentos fallidos de inicio de sesión desde "
            "otro país en nuestro AWS Builder ID principal, y todavía no tenemos MFA activado.\""
        ),
        "hint": (
            "Recuerda que una sola contraseña se puede filtrar... en la clase insistieron en activar "
            "el segundo factor y registrar dos dispositivos por si pierdes el celular, creo."
        ),
        "options": [
            {
                "id": "opt_1",
                "label": "Activar MFA en AWS Builder ID con dos dispositivos de respaldo y auditar en AWS CloudTrail",
                "quality": "best",
                "effects": {"budget": 0, "security": 15, "stability": 5},
                "outcomeStatus": "CONTENIDO",
                "reaction": "Cerraste el acceso con doble factor y verificaste que no hubo cambios en la cuenta.",
                "awsServices": ["AWS Builder ID", "MFA", "AWS CloudTrail"],
                "awsLesson": (
                    "La autenticación multifactor (MFA) protege tu AWS Builder ID combinando "
                    "contraseña con una app autenticadora o llave física. Registrar dos dispositivos "
                    "evita perder acceso si extravías el principal."
                ),
            },
            {
                "id": "opt_2",
                "label": "Cambiar la contraseña del correo y del AWS Builder ID por una frase más larga sin activar MFA",
                "quality": "tradeoff",
                "effects": {"budget": 0, "security": -10, "stability": 0},
                "outcomeStatus": "PARCHE TEMPORAL",
                "reaction": "Ganaste tiempo, pero ante cualquier phishing volverán a entrar directo.",
                "awsServices": ["MFA", "AWS IAM"],
                "awsLesson": (
                    "Una contraseña sola nunca es suficiente para administrar infraestructura en AWS. "
                    "Activar MFA bloquea la gran mayoría de ataques de credenciales."
                ),
            },
            {
                "id": "opt_3",
                "label": "Ignorar el aviso porque al final no lograron entrar",
                "quality": "risky",
                "effects": {"budget": -15, "security": -30, "stability": -10},
                "outcomeStatus": "IMPACTO CRÍTICO",
                "reaction": "Horas después lograron entrar por relleno de contraseñas y modificaron rutas.",
                "awsServices": ["MFA", "AWS CloudTrail"],
                "awsLesson": (
                    "Los intentos fallidos repetidos suelen anticipar una intrusión real. "
                    "Activar MFA de inmediato y revisar AWS CloudTrail previene pérdidas mayores."
                ),
            },
        ],
    },
    # --- PILAR 2: COSTOS Y FINOPS ---
    {
        "id": "fin-01",
        "pillar": "finops",
        "title": "AWS Lambda disparándose en bucle infinito sobre Amazon S3",
        "category": "COSTO DISPARADO",
        "node": "compute",
        "sender": "ALERTA · BILLING",
        "prompt": (
            "\"Al revisar la consola vimos que una función AWS Lambda que procesa imágenes "
            "guarda el resultado en el mismo bucket de Amazon S3 que la activa. Se volvió a llamar "
            "80,000 veces en veinte minutos.\""
        ),
        "hint": (
            "Si Lambda escucha cambios en S3 y escribe en la misma carpeta, nunca para de ejecutarse... "
            "separar entrada y salida más poner alertas de gasto suena lógico, ¿no?"
        ),
        "options": [
            {
                "id": "opt_1",
                "label": "Separar carpetas en Amazon S3, limitar concurrencia en Lambda y activar AWS Budgets",
                "quality": "best",
                "effects": {"budget": 10, "security": 5, "stability": 10},
                "outcomeStatus": "CONTENIDO",
                "reaction": "Cortaste el bucle de raíz y dejaste alertas de gasto cuidando tus créditos.",
                "awsServices": ["AWS Lambda", "Amazon S3", "AWS Budgets"],
                "awsLesson": (
                    "Un disparador recursivo entre Amazon S3 y AWS Lambda puede multiplicar costos en minutos. "
                    "Separa carpetas de entrada/salida, usa límites de concurrencia y configura "
                    "alertas preventivas en AWS Budgets."
                ),
            },
            {
                "id": "opt_2",
                "label": "Eliminar la función de AWS Lambda de inmediato sin revisar CloudWatch ni arreglar el disparador",
                "quality": "tradeoff",
                "effects": {"budget": 5, "security": 0, "stability": -20},
                "outcomeStatus": "PARCHE TEMPORAL",
                "reaction": "Frenaste el gasto al instante, pero dejaron de procesarse las fotos de clientes.",
                "awsServices": ["AWS Lambda", "Amazon CloudWatch"],
                "awsLesson": (
                    "Eliminar el servicio sin diagnosticar deja la app rota. "
                    "Revisar Amazon CloudWatch Logs permite identificar el bucle y corregirlo sin perder funcionalidad."
                ),
            },
            {
                "id": "opt_3",
                "label": "Subir la memoria de AWS Lambda al máximo para que procese más rápido toda la cola acumulada",
                "quality": "risky",
                "effects": {"budget": -35, "security": 0, "stability": -10},
                "outcomeStatus": "IMPACTO CRÍTICO",
                "reaction": "Solo conseguiste que el bucle infinito quemara saldo el doble de rápido.",
                "awsServices": ["AWS Lambda", "AWS Budgets"],
                "awsLesson": (
                    "AWS Lambda cobra por tiempo multiplicado por memoria. Darle más memoria a un bucle "
                    "infinito dispara el gasto; siempre corrige el disparador y vigila tu saldo en AWS Budgets."
                ),
            },
        ],
    },
    {
        "id": "fin-02",
        "pillar": "finops",
        "title": "Instancias Amazon EC2 grandes encendidas 24/7 sin tráfico",
        "category": "PRESUPUESTO",
        "node": "compute",
        "sender": "SOFÍA · CEO",
        "prompt": (
            "\"Hoy en la mañana revisamos el gasto del mes: nuestra herramienta de reportes "
            "solo se usa dos horas al día, pero tenemos dos instancias grandes de Amazon EC2 "
            "encendidas toda la madrugada y fines de semana.\""
        ),
        "hint": (
            "Recuerda que EC2 cobra por cada hora que está prendida aunque nadie entre... "
            "para algo que se usa poquito al día, creo que serverless salía mucho más barato."
        ),
        "options": [
            {
                "id": "opt_1",
                "label": "Migrar los reportes a AWS Lambda + Amazon API Gateway para pagar únicamente por cada ejecución real",
                "quality": "best",
                "effects": {"budget": 15, "security": 5, "stability": 5},
                "outcomeStatus": "CONTENIDO",
                "reaction": "Bajaste el gasto de cómputo en más de 80% y los reportes siguen saliendo al instante.",
                "awsServices": ["AWS Lambda", "Amazon API Gateway"],
                "awsLesson": (
                    "Amazon EC2 cobra por hora encendida incluso si el servidor está ocioso. "
                    "Para cargas esporádicas, AWS Lambda detrás de Amazon API Gateway cuesta $0 "
                    "cuando nadie lo usa y entra en la capa gratuita mensual."
                ),
            },
            {
                "id": "opt_2",
                "label": "Apagar las instancias EC2 manualmente cada tarde en consola",
                "quality": "tradeoff",
                "effects": {"budget": 5, "security": 0, "stability": -10},
                "outcomeStatus": "PARCHE TEMPORAL",
                "reaction": "Ahorraste algo, hasta que un martes te olvidaste prenderlas antes de la junta.",
                "awsServices": ["Amazon EC2", "AWS Lambda"],
                "awsLesson": (
                    "Apagar instancias Amazon EC2 ahorra costos, pero hacerlo a mano depende de la memoria. "
                    "Migrar a AWS Lambda o automatizar horarios evita olvidos y caídas."
                ),
            },
            {
                "id": "opt_3",
                "label": "Mantener las instancias Amazon EC2 prendidas 24/7 por si algún directivo entra en la madrugada",
                "quality": "risky",
                "effects": {"budget": -25, "security": 0, "stability": 5},
                "outcomeStatus": "IMPACTO CRÍTICO",
                "reaction": "Nadie entró a las 3 AM, pero el presupuesto mensual recibió un golpe fuerte.",
                "awsServices": ["Amazon EC2", "AWS Cost Explorer"],
                "awsLesson": (
                    "El cómputo ocioso es uno de los mayores desperdicios en la nube. "
                    "Usa AWS Cost Explorer para detectar recursos infrautilizados y elegir el modelo adecuado."
                ),
            },
        ],
    },
    {
        "id": "fin-03",
        "pillar": "finops",
        "title": "Modelo gigante en Amazon Bedrock para clasificar comentarios cortos",
        "category": "COSTO DE IA",
        "node": "ai_security",
        "sender": "MATEO · PRODUCTO",
        "prompt": (
            "\"Conectamos el modelo de frontera más caro en Amazon Bedrock solo para etiquetar "
            "si un comentario es positivo o negativo, y sin tope de maxTokens. El consumo de "
            "créditos se disparó en una tarde.\""
        ),
        "hint": (
            "En Amazon Bedrock cambiar de modelo es solo cambiar un nombre en el código... "
            "para tareas simples conviene el modelo más pequeño con límite de salida, eso creo yo."
        ),
        "options": [
            {
                "id": "opt_1",
                "label": "Cambiar el modelId a Amazon Nova Lite en Bedrock y fijar un tope de maxTokens",
                "quality": "best",
                "effects": {"budget": 15, "security": 0, "stability": 10},
                "outcomeStatus": "CONTENIDO",
                "reaction": "Las respuestas salieron tres veces más rápido y costaron una fracción mínima.",
                "awsServices": ["Amazon Bedrock", "Amazon Nova Lite"],
                "awsLesson": (
                    "Amazon Bedrock cobra por tokens de entrada y salida (siendo la salida más cara). "
                    "Usar modelos ligeros como Amazon Nova Lite con la Converse API y definir maxTokens "
                    "mantiene calidad alta gastando centavos."
                ),
            },
            {
                "id": "opt_2",
                "label": "Conservar el modelo más caro en Amazon Bedrock pero pedirle en el prompt que responda breve",
                "quality": "tradeoff",
                "effects": {"budget": -15, "security": 0, "stability": 0},
                "outcomeStatus": "PARCHE TEMPORAL",
                "reaction": "Escribió menos palabras, pero cada llamada siguió costando decenas de veces más.",
                "awsServices": ["Amazon Bedrock"],
                "awsLesson": (
                    "Acortar el prompt ayuda, pero un modelo de frontera tiene un precio por millón de tokens "
                    "mucho más alto. Comienza siempre con el modelo más pequeño que resuelva la tarea."
                ),
            },
            {
                "id": "opt_3",
                "label": "Desconectar Amazon Bedrock sin avisar al equipo y dejar sin etiquetas el panel de clientes",
                "quality": "risky",
                "effects": {"budget": 10, "security": 0, "stability": -25},
                "outcomeStatus": "IMPACTO CRÍTICO",
                "reaction": "Frenaste el consumo, pero la pantalla de clientes empezó a mostrar errores.",
                "awsServices": ["Amazon Bedrock", "Amazon Nova Lite"],
                "awsLesson": (
                    "No hace falta quitar la IA para controlar costos: con la Converse API de Amazon Bedrock "
                    "cambias de modelo modificando únicamente el parámetro modelId."
                ),
            },
        ],
    },
    {
        "id": "fin-04",
        "pillar": "finops",
        "title": "Llamadas repetidas a Amazon Bedrock en cada recarga de portada",
        "category": "OPTIMIZACIÓN",
        "node": "data",
        "sender": "ALERTA · BILLING",
        "prompt": (
            "\"Hoy notamos que cada vez que un usuario recarga la portada de la tienda, "
            "nuestro backend vuelve a enviar las mismas diez fotos de productos a Amazon Bedrock "
            "para generar su descripción desde cero.\""
        ),
        "hint": (
            "Si las fotos no cambian, volver a pagar por analizarlas cada vez que alguien presiona F5 "
            "suena fatal... guardar el resultado en DynamoDB ahorraría un montón, creo yo."
        ),
        "options": [
            {
                "id": "opt_1",
                "label": "Guardar cada descripción generada en caché dentro de Amazon DynamoDB y reutilizarla en futuras visitas",
                "quality": "best",
                "effects": {"budget": 15, "security": 0, "stability": 10},
                "outcomeStatus": "CONTENIDO",
                "reaction": "A partir de la segunda carga el costo de IA bajó a cero y la portada voló.",
                "awsServices": ["Amazon DynamoDB", "Amazon Bedrock"],
                "awsLesson": (
                    "La llamada más económica a Amazon Bedrock es la que no repites. "
                    "Almacenar las respuestas en Amazon DynamoDB por clave o hash elimina cobros duplicados "
                    "y reduce la latencia a milisegundos."
                ),
            },
            {
                "id": "opt_2",
                "label": "Comprimir las fotos antes de enviarlas pero seguir llamando a Amazon Bedrock en cada visita",
                "quality": "tradeoff",
                "effects": {"budget": -10, "security": 0, "stability": 0},
                "outcomeStatus": "PARCHE TEMPORAL",
                "reaction": "Cada envío pesó un poco menos, pero sigues pagando mil veces por el mismo texto.",
                "awsServices": ["Amazon Bedrock", "Amazon DynamoDB"],
                "awsLesson": (
                    "Optimizar el tamaño de entrada ayuda en la primera llamada, pero sin caché en "
                    "Amazon DynamoDB el costo escala innecesariamente con cada recarga de página."
                ),
            },
            {
                "id": "opt_3",
                "label": "Limitar cuántas veces por minuto puede recargar la tienda cada visitante para ahorrar saldo",
                "quality": "risky",
                "effects": {"budget": 0, "security": 0, "stability": -25},
                "outcomeStatus": "IMPACTO CRÍTICO",
                "reaction": "Los compradores pensaron que la página estaba caída y abandonaron el carrito.",
                "awsServices": ["Amazon DynamoDB", "Amazon CloudFront"],
                "awsLesson": (
                    "Ante tráfico repetitivo, la solución correcta es implementar caché en Amazon DynamoDB "
                    "o Amazon CloudFront, nunca restringir la navegación legítima."
                ),
            },
        ],
    },
    # --- PILAR 3: CÓMPUTO, TRÁFICO Y REDES ---
    {
        "id": "cmp-01",
        "pillar": "compute",
        "title": "Pico viral multiplica visitas x100 sobre un solo servidor EC2",
        "category": "PICO DE TRÁFICO",
        "node": "compute",
        "sender": "SOFÍA · CEO",
        "prompt": (
            "\"Un video de nuestra app se hizo viral hace cinco minutos y pasamos de 100 a 10,000 "
            "visitas simultáneas. Nuestra única instancia Amazon EC2 está al 100% de CPU y nadie puede entrar.\""
        ),
        "hint": (
            "Los picos virales suben en segundos y bajan al día siguiente... creo que algo sin servidor "
            "que escale solo y entregue los estáticos en caché nos salvaría sin pagar máquinas vacías."
        ),
        "options": [
            {
                "id": "opt_1",
                "label": "Usar AWS Lambda (escala sola por evento) y servir la web mediante Amazon CloudFront",
                "quality": "best",
                "effects": {"budget": -5, "security": 5, "stability": 15},
                "outcomeStatus": "CONTENIDO",
                "reaction": "La app absorbió el tráfico viral sin caerse y sumaste miles de usuarios nuevos.",
                "awsServices": ["AWS Lambda", "Amazon CloudFront", "Amazon API Gateway"],
                "awsLesson": (
                    "AWS Lambda escala automáticamente ante picos súbitos y cobra solo por ejecución, "
                    "mientras Amazon CloudFront absorbe el tráfico estático en el borde "
                    "sin saturar tu backend."
                ),
            },
            {
                "id": "opt_2",
                "label": "Alquilar cuatro instancias grandes de Amazon EC2 encendidas 24/7 para soportar cualquier pico",
                "quality": "tradeoff",
                "effects": {"budget": -25, "security": 0, "stability": 10},
                "outcomeStatus": "PARCHE TEMPORAL",
                "reaction": "Rescataste la página, pero dejaste un gasto fijo muy pesado para el resto del mes.",
                "awsServices": ["Amazon EC2", "AWS Lambda"],
                "awsLesson": (
                    "Comprar servidores fijos pensando en el pico máximo genera capacidad ociosa "
                    "cuando baja la demanda. Prefiere cómputo elástico o serverless como AWS Lambda."
                ),
            },
            {
                "id": "opt_3",
                "label": "Reiniciar la instancia Amazon EC2 y pedir volver mañana",
                "quality": "risky",
                "effects": {"budget": 0, "security": 0, "stability": -30},
                "outcomeStatus": "IMPACTO CRÍTICO",
                "reaction": "Perdiste la mayor ola de clientes del año mientras la web daba error 503.",
                "awsServices": ["AWS Lambda", "Amazon CloudFront"],
                "awsLesson": (
                    "Reiniciar un servidor saturado no resuelve la falta de capacidad. "
                    "Desacoplar archivos estáticos en Amazon CloudFront y escalar con AWS Lambda evita caídas."
                ),
            },
        ],
    },
    {
        "id": "cmp-02",
        "pillar": "compute",
        "title": "Carga lenta en Latinoamérica desde nuestro origen en us-east-2",
        "category": "LATENCIA WEB",
        "node": "web",
        "sender": "VALERIA · SOPORTE",
        "prompt": (
            "\"Usuarios de México, Perú, Colombia y Chile reportan que las imágenes y pantallas "
            "tardan ocho segundos en abrir porque cada archivo viaja directo desde nuestro bucket "
            "de Amazon S3 en Ohio (us-east-2).\""
        ),
        "hint": (
            "Recuerda que AWS tiene puntos de presencia cerca de los usuarios para entregar archivos "
            "rápido sin tener que duplicar toda la base de datos en varios países... eso creo yo."
        ),
        "options": [
            {
                "id": "opt_1",
                "label": "Activar Amazon CloudFront (CDN global) frente al bucket privado de Amazon S3",
                "quality": "best",
                "effects": {"budget": -5, "security": 10, "stability": 15},
                "outcomeStatus": "CONTENIDO",
                "reaction": "La web bajó a menos de un segundo de carga y quedó protegida con HTTPS.",
                "awsServices": ["Amazon CloudFront", "Amazon S3"],
                "awsLesson": (
                    "Amazon CloudFront guarda copias temporales en más de 750 ubicaciones Edge "
                    "cercanas a tus usuarios en Latinoamérica, reduciendo drásticamente la latencia "
                    "y manteniendo privado tu bucket de Amazon S3."
                ),
            },
            {
                "id": "opt_2",
                "label": "Clonar servidores, APIs y bases de datos completos en cinco regiones distintas de AWS",
                "quality": "tradeoff",
                "effects": {"budget": -25, "security": -5, "stability": 10},
                "outcomeStatus": "PARCHE TEMPORAL",
                "reaction": "Mejoró la velocidad, pero ahora mantienes cinco copias caras y complejas.",
                "awsServices": ["Amazon CloudFront"],
                "awsLesson": (
                    "Replicar toda la arquitectura en múltiples regiones multiplica costos y complejidad. "
                    "Para contenido web y estáticos, Amazon CloudFront resuelve el problema al instante."
                ),
            },
            {
                "id": "opt_3",
                "label": "Quitar las imágenes del frontend en S3 para que pese menos",
                "quality": "risky",
                "effects": {"budget": 0, "security": 0, "stability": -20},
                "outcomeStatus": "IMPACTO CRÍTICO",
                "reaction": "Abrió rápido, pero la tienda quedó vacía y cayeron las conversiones.",
                "awsServices": ["Amazon CloudFront", "Amazon S3"],
                "awsLesson": (
                    "Optimizar la red de entrega con Amazon CloudFront mejora el rendimiento "
                    "sin sacrificar la calidad visual del producto."
                ),
            },
        ],
    },
    {
        "id": "cmp-03",
        "pillar": "compute",
        "title": "Falla en una Zona de Disponibilidad (AZ) de la región",
        "category": "ALTA DISPONIBILIDAD",
        "node": "web",
        "sender": "ALERTA · MONITOREO",
        "prompt": (
            "\"Reportan una falla eléctrica en una Zona de Disponibilidad de la región. "
            "Varias startups con un solo servidor cayeron, y Sofía pregunta si nuestra app "
            "aguanta operativa.\""
        ),
        "hint": (
            "Recuerda que una región de AWS tiene varias Zonas de Disponibilidad aisladas... "
            "los servicios administrados como Lambda y DynamoDB ya se reparten en varias, creo."
        ),
        "options": [
            {
                "id": "opt_1",
                "label": "Desplegar sobre servicios administrados Multi-AZ como AWS Lambda, Amazon DynamoDB y Amazon S3",
                "quality": "best",
                "effects": {"budget": -5, "security": 5, "stability": 15},
                "outcomeStatus": "CONTENIDO",
                "reaction": "Tu aplicación ni parpadeó mientras la competencia daba disculpas en redes.",
                "awsServices": ["Zonas de Disponibilidad", "Amazon DynamoDB", "AWS Lambda"],
                "awsLesson": (
                    "Cada región de AWS agrupa varias Zonas de Disponibilidad con energía y red independientes. "
                    "Servicios administrados como AWS Lambda, Amazon DynamoDB y Amazon S3 replican "
                    "en múltiples zonas de forma nativa."
                ),
            },
            {
                "id": "opt_2",
                "label": "Restaurar todo a mano desde un respaldo local guardado en tu laptop la semana pasada",
                "quality": "risky",
                "effects": {"budget": -10, "security": -10, "stability": -30},
                "outcomeStatus": "IMPACTO CRÍTICO",
                "reaction": "Tardaste horas en restaurar datos desactualizados y se perdieron ventas del día.",
                "awsServices": ["Zonas de Disponibilidad", "Amazon S3"],
                "awsLesson": (
                    "La alta disponibilidad se diseña en la nube desde el inicio, no con copias locales. "
                    "Distribuir cargas en al menos dos Zonas de Disponibilidad evita caídas por fallas físicas."
                ),
            },
            {
                "id": "opt_3",
                "label": "Publicar un aviso en redes indicando que la app volverá cuando reparen ese centro de datos",
                "quality": "tradeoff",
                "effects": {"budget": 0, "security": 0, "stability": -15},
                "outcomeStatus": "PARCHE TEMPORAL",
                "reaction": "Agradecieron la honestidad, pero muchos clientes aprovecharon para probar otra app.",
                "awsServices": ["Zonas de Disponibilidad"],
                "awsLesson": (
                    "Comunicar incidentes es importante, pero apoyarte en redundancia Multi-AZ "
                    "en AWS te permite seguir operando incluso ante fallas de infraestructura."
                ),
            },
        ],
    },
    {
        "id": "cmp-04",
        "pillar": "compute",
        "title": "Cambios manuales en la consola AWS sin historial ni control",
        "category": "DESPLIEGUE",
        "node": "compute",
        "sender": "MATEO · PRODUCTO",
        "prompt": (
            "\"Anoche alguien editó rutas de API Gateway y permisos de Lambda haciendo clics "
            "a mano en la consola de AWS. Ahora fallan los pedidos y nadie sabe qué se modificó.\""
        ),
        "hint": (
            "Recuerda lo de la clase de infraestructura como código: si todo vive en un stack de CDK, "
            "puedes ver el diff antes de aplicar cambios... espero no estar confundiendo comandos."
        ),
        "options": [
            {
                "id": "opt_1",
                "label": "Gestionar todo el stack con AWS CDK, revisar cada cambio con cdk diff y auditar en CloudTrail",
                "quality": "best",
                "effects": {"budget": 0, "security": 10, "stability": 15},
                "outcomeStatus": "CONTENIDO",
                "reaction": "Recuperaste la configuración exacta y cada cambio futuro quedó auditado en Git.",
                "awsServices": ["AWS CDK", "AWS CloudTrail"],
                "awsLesson": (
                    "Con AWS CDK toda tu infraestructura (Lambda, DynamoDB, API Gateway, IAM) se "
                    "define como código reproducible. Ejecutar cdk diff antes de desplegar evita "
                    "sorpresas, y AWS CloudTrail registra quién modificó cada recurso."
                ),
            },
            {
                "id": "opt_2",
                "label": "Crear una hoja compartida para que el equipo anote a mano cada clic hecho en la consola AWS",
                "quality": "tradeoff",
                "effects": {"budget": 0, "security": 0, "stability": -10},
                "outcomeStatus": "PARCHE TEMPORAL",
                "reaction": "En la siguiente urgencia nadie anotó nada y volvieron los cambios misteriosos.",
                "awsServices": ["AWS CDK", "AWS CloudFormation"],
                "awsLesson": (
                    "Los registros manuales se desactualizan ante la primera emergencia. "
                    "La infraestructura como código con AWS CDK y CloudFormation mantiene el estado real bajo control."
                ),
            },
            {
                "id": "opt_3",
                "label": "Tocar rutas en la consola AWS al tanteo hasta que responda",
                "quality": "risky",
                "effects": {"budget": -10, "security": -15, "stability": -25},
                "outcomeStatus": "IMPACTO CRÍTICO",
                "reaction": "Arreglaste una ruta, pero sin querer abriste un permiso sensible en producción.",
                "awsServices": ["AWS CDK", "AWS CloudTrail"],
                "awsLesson": (
                    "Hacer ajustes a ciegas en producción introduce errores ocultos. "
                    "Usa AWS CloudTrail para rastrear el cambio original y AWS CDK para desplegar de forma segura."
                ),
            },
        ],
    },
    # --- PILAR 4: DATOS, ALMACENAMIENTO E IA APLICADA ---
    {
        "id": "dat-01",
        "pillar": "data_ai",
        "title": "Fotos pesadas guardadas dentro de Amazon DynamoDB",
        "category": "ARQUITECTURA DATOS",
        "node": "data",
        "sender": "ALERTA · BASE DE DATOS",
        "prompt": (
            "\"La tabla de perfiles en Amazon DynamoDB empezó a rechazar registros y se volvió "
            "cara porque el equipo está guardando las fotos de usuario completas en base64 dentro "
            "de cada ítem.\""
        ),
        "hint": (
            "Creo que DynamoDB tiene un límite pequeño por registro y está hecho para datos ligeros... "
            "las fotos pesadas deberían vivir en otro servicio de objetos, o eso creo yo."
        ),
        "options": [
            {
                "id": "opt_1",
                "label": "Mover las imágenes a Amazon S3 y dejar solo la ruta en Amazon DynamoDB",
                "quality": "best",
                "effects": {"budget": 10, "security": 5, "stability": 15},
                "outcomeStatus": "CONTENIDO",
                "reaction": "DynamoDB volvió a responder en milisegundos y bajaste el costo de almacenamiento.",
                "awsServices": ["Amazon S3", "Amazon DynamoDB"],
                "awsLesson": (
                    "Amazon DynamoDB tiene un límite de 400 KB por ítem y está diseñado para consultas "
                    "rápidas de metadatos. Guarda archivos binarios grandes en Amazon S3 y referencia "
                    "únicamente su ruta en la tabla."
                ),
            },
            {
                "id": "opt_2",
                "label": "Pagar más capacidad en Amazon DynamoDB y partir cada fotografía en varios ítems seguidos",
                "quality": "tradeoff",
                "effects": {"budget": -25, "security": 0, "stability": 5},
                "outcomeStatus": "PARCHE TEMPORAL",
                "reaction": "Evitaste el error hoy, pero guardar imágenes así sale carísimo y complica el código.",
                "awsServices": ["Amazon DynamoDB", "Amazon S3"],
                "awsLesson": (
                    "Escalar capacidad no corrige usar el servicio equivocado. "
                    "Combinar Amazon S3 para archivos con Amazon DynamoDB para metadatos es el patrón estándar."
                ),
            },
            {
                "id": "opt_3",
                "label": "Programar un borrado diario de todas las fotos de perfil para mantener liviana la tabla",
                "quality": "risky",
                "effects": {"budget": 5, "security": 0, "stability": -25},
                "outcomeStatus": "IMPACTO CRÍTICO",
                "reaction": "Los usuarios amanecieron sin foto de perfil y llovieron quejas en soporte.",
                "awsServices": ["Amazon S3"],
                "awsLesson": (
                    "Amazon S3 ofrece almacenamiento duradero y económico por gigabyte; "
                    "no necesitas borrar datos útiles de tus usuarios."
                ),
            },
        ],
    },
    {
        "id": "dat-02",
        "pillar": "data_ai",
        "title": "Etiquetar y describir fotos de productos antes de mañana",
        "category": "IA MULTIMODAL",
        "node": "ai_security",
        "sender": "SOFÍA · CEO",
        "prompt": (
            "\"Para el lanzamiento de mañana necesitamos que la app detecte qué objetos aparecen "
            "en las fotos que suben los vendedores y redacte una descripción clara en español.\""
        ),
        "hint": (
            "Recuerda la práctica de fotos con IA en AWS: un servicio detecta etiquetas confiables "
            "y otro redacta la descripción... entrenar modelos desde cero tomaría semanas, creo."
        ),
        "options": [
            {
                "id": "opt_1",
                "label": "Combinar Amazon Rekognition (etiquetas) y Amazon Bedrock Nova Lite (texto) por API",
                "quality": "best",
                "effects": {"budget": -5, "security": 5, "stability": 15},
                "outcomeStatus": "CONTENIDO",
                "reaction": "Saliste a tiempo con descripciones claras respaldadas por etiquetas reales.",
                "awsServices": ["Amazon Rekognition", "Amazon Bedrock", "Amazon Nova Lite"],
                "awsLesson": (
                    "Amazon Rekognition extrae etiquetas verificables con porcentaje de confianza, "
                    "y pasarlas como contexto a Amazon Bedrock (Nova Lite) genera descripciones "
                    "naturales con menos invención y costo muy bajo."
                ),
            },
            {
                "id": "opt_2",
                "label": "Alquilar instancias con GPU en AWS para entrenar una red neuronal propia desde cero esta noche",
                "quality": "risky",
                "effects": {"budget": -35, "security": 0, "stability": -15},
                "outcomeStatus": "IMPACTO CRÍTICO",
                "reaction": "Quemaste gran parte del presupuesto en GPU y no llegaste al lanzamiento.",
                "awsServices": ["Amazon Bedrock", "Amazon Rekognition"],
                "awsLesson": (
                    "Antes de entrenar modelos propios costosos, aprovecha servicios administrados "
                    "de AWS como Amazon Rekognition y Amazon Bedrock listos para invocar por API."
                ),
            },
            {
                "id": "opt_3",
                "label": "Pedir a cada vendedor escribir diez etiquetas a mano",
                "quality": "tradeoff",
                "effects": {"budget": 5, "security": 0, "stability": -10},
                "outcomeStatus": "PARCHE TEMPORAL",
                "reaction": "No gastaste saldo, pero la mitad de vendedores abandonó la publicación.",
                "awsServices": ["Amazon Bedrock"],
                "awsLesson": (
                    "Usar IA administrada donde reduce fricción mejora la experiencia del usuario "
                    "con costos de apenas centavos por decenas de imágenes."
                ),
            },
        ],
    },
    {
        "id": "dat-03",
        "pillar": "data_ai",
        "title": "Lambda de lectura con permiso comodín para borrar DynamoDB",
        "category": "POLÍTICA IAM",
        "node": "data",
        "sender": "ALERTA · AUDITORÍA",
        "prompt": (
            "\"Al revisar nuestro stack descubrimos que la función AWS Lambda que solo consulta "
            "el ranking público tiene una política IAM con dynamodb:* sobre *, capaz de borrar "
            "cualquier tabla de la cuenta.\""
        ),
        "hint": (
            "Recuerda que los asteriscos en IAM son peligrosos... si esa Lambda solo lee el ranking, "
            "debería tener permiso únicamente de lectura en esa tabla específica, ¿verdad?"
        ),
        "options": [
            {
                "id": "opt_1",
                "label": "Restringir el rol de AWS IAM únicamente a lectura (grantReadData) sobre la tabla del ranking público",
                "quality": "best",
                "effects": {"budget": 0, "security": 15, "stability": 5},
                "outcomeStatus": "CONTENIDO",
                "reaction": "El ranking siguió rápido y eliminaste el riesgo de borrados accidentales.",
                "awsServices": ["AWS IAM", "Amazon DynamoDB", "AWS CDK"],
                "awsLesson": (
                    "Evita comodines como Action: '*' o Resource: '*'. En AWS CDK, usar métodos "
                    "como grantReadData crea automáticamente políticas de mínimo privilegio "
                    "restringidas al ARN exacto de la tabla."
                ),
            },
            {
                "id": "opt_2",
                "label": "Mantener la política actual sin cambios porque el código Python de la Lambda hoy no borra nada",
                "quality": "risky",
                "effects": {"budget": -10, "security": -25, "stability": -10},
                "outcomeStatus": "IMPACTO CRÍTICO",
                "reaction": "Un fallo en una actualización terminó sobrescribiendo datos críticos de otra tabla.",
                "awsServices": ["AWS IAM", "AWS Lambda"],
                "awsLesson": (
                    "Nunca confíes la seguridad solo a lo que hace el código hoy. "
                    "La política de AWS IAM es el límite real que impide daños ante bugs o intrusiones."
                ),
            },
            {
                "id": "opt_3",
                "label": "Cambiar el nombre de las tablas en Amazon DynamoDB para ocultarlas sin tocar los permisos IAM",
                "quality": "tradeoff",
                "effects": {"budget": 0, "security": -10, "stability": -10},
                "outcomeStatus": "PARCHE TEMPORAL",
                "reaction": "Rompiste consultas por unos minutos y el comodín '*' siguió dando acceso a todo.",
                "awsServices": ["AWS IAM", "Amazon DynamoDB"],
                "awsLesson": (
                    "Un permiso con Resource: '*' abarca también cualquier tabla nueva. "
                    "La única corrección real es restringir acciones y recursos exactos en AWS IAM."
                ),
            },
        ],
    },
    {
        "id": "dat-04",
        "pillar": "data_ai",
        "title": "Agente de IA conectado con MCP propone limpiar recursos sin revisión",
        "category": "AGENTES IA",
        "node": "ai_security",
        "sender": "DIEGO · BECARIO",
        "prompt": (
            "\"Conecté mi agente de código a la cuenta usando el Agent Toolkit for AWS con "
            "mis permisos y me ofrece ejecutar ya mismo una limpieza automática de buckets S3 "
            "y tablas DynamoDB que parecen viejas.\""
        ),
        "hint": (
            "Recuerda la regla de oro con agentes de IA en AWS: tus permisos son sus permisos... "
            "yo pediría ver el plan primero y bloquearía borrados automáticos, al menos eso anoté."
        ),
        "options": [
            {
                "id": "opt_1",
                "label": "Exigir el plan primero, negar borrados en IAM al MCP y aprobar tras revisar",
                "quality": "best",
                "effects": {"budget": 5, "security": 15, "stability": 10},
                "outcomeStatus": "CONTENIDO",
                "reaction": "A tiempo viste que iba a borrar el bucket de producción y solo limpiaste restos de prueba.",
                "awsServices": ["Agent Toolkit for AWS", "AWS IAM", "AWS CloudTrail"],
                "awsLesson": (
                    "Un agente conectado al AWS MCP Server actúa con tu misma identidad. "
                    "Usa condiciones IAM como aws:ViaAWSMCPService para negar borrados, "
                    "revisa siempre el plan (cdk diff) y audita cada acción en AWS CloudTrail."
                ),
            },
            {
                "id": "opt_2",
                "label": "Autorizar que el agente ejecute la limpieza completa de inmediato para ahorrar tiempo hoy",
                "quality": "risky",
                "effects": {"budget": -15, "security": -25, "stability": -30},
                "outcomeStatus": "IMPACTO CRÍTICO",
                "reaction": "El agente ejecutó a toda velocidad, incluido el borrado del almacenamiento activo.",
                "awsServices": ["AWS IAM", "AWS CloudTrail"],
                "awsLesson": (
                    "Bajo el modelo de responsabilidad compartida, tú respondes por todo lo que haga "
                    "tu agente en tus proyectos AWS. El paso de revisión humana nunca se delega."
                ),
            },
            {
                "id": "opt_3",
                "label": "Desinstalar el Agent Toolkit y prohibir el uso de cualquier agente de IA en toda la startup",
                "quality": "tradeoff",
                "effects": {"budget": 0, "security": 5, "stability": -10},
                "outcomeStatus": "PARCHE TEMPORAL",
                "reaction": "Evitaste el susto hoy, pero el equipo perdió mucha velocidad al construir en AWS.",
                "awsServices": ["Agent Toolkit for AWS", "AWS CDK"],
                "awsLesson": (
                    "Los agentes de IA son seguros cuando trabajan en un proyecto aislado, "
                    "con credenciales temporales, guardarraíles IAM y aprobación explícita del plan."
                ),
            },
        ],
    },
]

SCENARIOS_BY_ID = {item["id"]: item for item in SCENARIOS}

GAME_OVER_HEADLINES = {
    "budget": "ÚLTIMA HORA: Startup quema todo su presupuesto en AWS antes de cerrar la semana",
    "security": "ÚLTIMA HORA: Brecha crítica obliga a suspender operaciones de NovaCloud",
    "stability": "ÚLTIMA HORA: Caída prolongada deja la aplicación sin usuarios activos",
}


def utc_today_str() -> str:
    """Devuelve la fecha UTC actual en formato YYYY-MM-DD."""
    return datetime.now(timezone.utc).strftime("%Y-%m-%d")


def select_scenarios(mode: str, date_str: str) -> list[dict]:
    """Devuelve 8 alertas (6 dias) en Rutina diaria o 3 alertas rapidas en Practica Previa."""
    by_pillar: dict[str, list[dict]] = {}
    for scenario in SCENARIOS:
        by_pillar.setdefault(scenario["pillar"], []).append(scenario)

    shuffle_rng = random.Random()

    if mode == "free":
        pillars = shuffle_rng.sample(["security", "finops", "compute", "data_ai"], FREE_INCIDENTS)
        chosen = [shuffle_rng.choice(by_pillar[pillar]) for pillar in pillars]
        prepared = []
        for idx, scenario in enumerate(chosen):
            options_copy = [dict(opt) for opt in scenario["options"]]
            shuffle_rng.shuffle(options_copy)
            prepared.append(
                {
                    **scenario,
                    "dayNumber": idx + 1,
                    "dayName": "PRÁCTICA",
                    "betoIntro": PRACTICE_INTROS[idx],
                    "options": options_copy,
                }
            )
        return prepared

    selector_rng = random.Random(f"cloudburn-{date_str}")
    chosen = []
    for pillar in ("security", "finops", "compute", "data_ai"):
        pool = list(by_pillar[pillar])
        chosen.extend(selector_rng.sample(pool, 2))

    shuffle_rng.shuffle(chosen)

    prepared = []
    for idx, scenario in enumerate(chosen):
        options_copy = [dict(opt) for opt in scenario["options"]]
        shuffle_rng.shuffle(options_copy)
        slot = WEEK_SCHEDULE[idx]
        prepared.append(
            {
                **scenario,
                "dayNumber": slot["dayNumber"],
                "dayName": slot["dayName"],
                "betoIntro": slot["betoIntro"],
                "options": options_copy,
            }
        )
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


def evaluate_run(decisions: list[dict], elapsed_seconds: int, mode: str = "daily") -> dict:
    """Recalcula barras, supervivencia y puntaje en el servidor segun el modo jugado."""
    expected_incidents = FREE_INCIDENTS if mode == "free" else DAILY_INCIDENTS
    total_days = FREE_INCIDENTS if mode == "free" else TOTAL_DAYS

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

    for index, decision in enumerate(decisions[:expected_incidents]):
        scenario = SCENARIOS_BY_ID.get(decision.get("scenarioId", ""))
        if not scenario:
            raise ValueError(f"Escenario desconocido: {decision.get('scenarioId')}")

        option = next(
            (opt for opt in scenario["options"] if opt["id"] == decision.get("optionId")),
            None,
        )
        if not option:
            raise ValueError(f"Opción desconocida en {scenario['id']}")

        if mode == "free":
            day_number = index + 1
            day_name = f"ALERTA {index + 1}"
        else:
            slot = WEEK_SCHEDULE[index]
            day_number = slot["dayNumber"]
            day_name = slot["dayName"]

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
                "incident": index + 1,
                "day": day_number,
                "dayName": day_name,
                "scenarioId": scenario["id"],
                "title": scenario["title"],
                "optionId": option["id"],
                "quality": option["quality"],
                "awsServices": option["awsServices"],
            }
        )

        for metric in ("budget", "security", "stability"):
            if stats[metric] <= 0:
                survived = False
                failed_day = day_number
                failed_metric = metric
                break
        if not survived:
            break

    if len(verified_decisions) < expected_incidents and survived:
        survived = False
        failed_day = verified_decisions[-1]["day"] if verified_decisions else 1
        failed_metric = min(stats, key=stats.get)

    days_completed = (
        total_days
        if survived
        else (failed_day or (verified_decisions[-1]["day"] if verified_decisions else 1))
    )

    avg_stat = round((stats["budget"] + stats["security"] + stats["stability"]) / 3)
    base_score = quality_points + (avg_stat * 3)

    balance_bonus = 0
    speed_bonus = 0
    if survived and mode == "daily":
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
        "totalDays": total_days,
        "daysCompleted": days_completed,
        "incidentsCompleted": len(verified_decisions),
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
