import os
import logging
import json
import random
from flask import Flask, render_template

# Configure logging for debugging
logging.basicConfig(level=logging.DEBUG)

# Create the Flask app
app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "dev-secret-key-change-in-production")

# Lesson data for reading comprehension with randomized texts (10 lessons, 3 variants each)
COMPRENSION_LESSONS = {
    1: {
        "id": 1,
        "title": "Comprensión de Lectura 1",
        "subtitle": "Nivel Básico - Ciencia",
        "variants": [
            {
                "text": """La fotosíntesis es el proceso mediante el cual las plantas convierten la luz solar en energía química. Este proceso fundamental ocurre en los cloroplastos, orgánulos especializados que contienen clorofila, el pigmento verde que absorbe la luz. Durante la fotosíntesis, las plantas toman dióxido de carbono del aire y agua del suelo para producir glucosa y oxígeno. La ecuación química simplificada es: 6CO2 + 6H2O + energía lumínica → C6H12O6 + 6O2. Este proceso no solo proporciona energía a la planta, sino que también produce el oxígeno que respiramos los animales. La fotosíntesis se divide en dos fases principales: las reacciones dependientes de la luz, que ocurren en los tilacoides, y el ciclo de Calvin, que se lleva a cabo en el estroma del cloroplasto. Sin la fotosíntesis, la vida en la Tierra tal como la conocemos no sería posible.""",
                "questions": [
                    {
                        "question": "¿Dónde ocurre principalmente la fotosíntesis en las plantas?",
                        "options": ["En las raíces", "En los cloroplastos", "En el núcleo celular", "En la membrana celular"],
                        "correct_answer": 1,
                        "explanation": "La fotosíntesis ocurre en los cloroplastos, que son orgánulos especializados que contienen clorofila para absorber la luz solar."
                    },
                    {
                        "question": "¿Cuáles son los productos principales de la fotosíntesis?",
                        "options": ["Dióxido de carbono y agua", "Glucosa y oxígeno", "Clorofila y energía", "Agua y luz solar"],
                        "correct_answer": 1,
                        "explanation": "Los productos principales de la fotosíntesis son la glucosa (que almacena energía) y el oxígeno (que liberan las plantas al ambiente)."
                    },
                    {
                        "question": "¿Cuáles son las dos fases principales de la fotosíntesis mencionadas en el texto?",
                        "options": ["Absorción y liberación", "Día y noche", "Reacciones dependientes de la luz y ciclo de Calvin", "Entrada y salida de gases"],
                        "correct_answer": 2,
                        "explanation": "Las dos fases principales son las reacciones dependientes de la luz (en los tilacoides) y el ciclo de Calvin (en el estroma)."
                    }
                ]
            },
            {
                "text": """La respiración celular es el proceso por el cual las células descomponen la glucosa para obtener energía utilizable en forma de ATP. Este proceso es fundamental para la supervivencia de todos los organismos vivos. La respiración celular ocurre en tres etapas principales: la glucólisis, que se lleva a cabo en el citoplasma; el ciclo de Krebs, que ocurre en la matriz mitocondrial; y la cadena de transporte de electrones, que se realiza en las crestas mitocondriales. Durante la glucólisis, una molécula de glucosa se divide en dos moléculas de piruvato, generando ATP y NADH. El ciclo de Krebs procesa el piruvato para producir más NADH, FADH2 y CO2. Finalmente, la cadena de transporte de electrones utiliza el NADH y FADH2 para generar grandes cantidades de ATP. En presencia de oxígeno, la respiración celular es muy eficiente, produciendo hasta 38 moléculas de ATP por cada molécula de glucosa.""",
                "questions": [
                    {
                        "question": "¿Cuál es la función principal de la respiración celular?",
                        "options": ["Producir oxígeno", "Descomponer glucosa para obtener ATP", "Crear clorofila", "Absorber luz solar"],
                        "correct_answer": 1,
                        "explanation": "La respiración celular descompone la glucosa para obtener energía utilizable en forma de ATP para las células."
                    },
                    {
                        "question": "¿Dónde ocurre la glucólisis?",
                        "options": ["En las mitocondrias", "En el citoplasma", "En los cloroplastos", "En el núcleo"],
                        "correct_answer": 1,
                        "explanation": "La glucólisis es la primera etapa de la respiración celular y se lleva a cabo en el citoplasma de la célula."
                    },
                    {
                        "question": "¿Cuántas moléculas de ATP puede producir la respiración celular por cada molécula de glucosa?",
                        "options": ["12 moléculas", "24 moléculas", "38 moléculas", "42 moléculas"],
                        "correct_answer": 2,
                        "explanation": "En condiciones aeróbicas, la respiración celular puede producir hasta 38 moléculas de ATP por cada molécula de glucosa."
                    }
                ]
            },
            {
                "text": """El ADN (ácido desoxirribonucleico) es la molécula que contiene las instrucciones genéticas de todos los seres vivos. Su estructura de doble hélice fue descubierta por Watson y Crick en 1953, basándose en los trabajos de Rosalind Franklin. El ADN está compuesto por cuatro bases nitrogenadas: adenina (A), timina (T), guanina (G) y citosina (C). Estas bases se emparejan de manera específica: la adenina siempre se une con la timina, y la guanina con la citosina. Esta complementariedad de bases es crucial para la replicación del ADN y la síntesis de proteínas. Los genes son segmentos específicos de ADN que codifican para proteínas particulares. Durante la transcripción, la información del ADN se copia al ARN mensajero, que luego se traduce en proteínas en los ribosomas. Este proceso de flujo de información genética, conocido como el dogma central de la biología molecular, es fundamental para el funcionamiento de todas las células.""",
                "questions": [
                    {
                        "question": "¿Quiénes descubrieron la estructura de doble hélice del ADN?",
                        "options": ["Darwin y Mendel", "Watson y Crick", "Fleming y Pasteur", "Curie y Einstein"],
                        "correct_answer": 1,
                        "explanation": "James Watson y Francis Crick descubrieron la estructura de doble hélice del ADN en 1953."
                    },
                    {
                        "question": "¿Con qué base se empareja la adenina en el ADN?",
                        "options": ["Guanina", "Timina", "Citosina", "Uracilo"],
                        "correct_answer": 1,
                        "explanation": "En el ADN, la adenina siempre se empareja con la timina a través de puentes de hidrógeno."
                    },
                    {
                        "question": "¿Qué es un gen según el texto?",
                        "options": ["Una proteína específica", "Un segmento de ADN que codifica proteínas", "Un tipo de célula", "Un organismo microscópico"],
                        "correct_answer": 1,
                        "explanation": "Un gen es un segmento específico de ADN que contiene la información para codificar una proteína particular."
                    }
                ]
            }
        ]
    },
    2: {
        "id": 2,
        "title": "Comprensión de Lectura 2",
        "subtitle": "Nivel Básico - Historia",
        "variants": [
            {
                "text": """La Revolución Industrial fue un período de transformación económica y social que comenzó en Inglaterra a mediados del siglo XVIII y se extendió por Europa y América del Norte durante los siglos XVIII y XIX. Este cambio radical marcó la transición de una economía agrícola y artesanal a una economía mecanizada y manufacturera. La invención de la máquina de vapor por James Watt en 1769 fue crucial para este desarrollo, ya que proporcionó una fuente de energía confiable que no dependía de la fuerza humana, animal o natural como el agua y el viento. Las fábricas comenzaron a concentrar la producción en edificios especializados, reemplazando el sistema doméstico de manufactura. Esto llevó a la urbanización masiva, ya que las personas se trasladaron del campo a las ciudades en busca de trabajo. La Revolución Industrial también trajo cambios sociales significativos, incluyendo el surgimiento de la clase trabajadora industrial y nuevas condiciones laborales que eventualmente llevaron al desarrollo de movimientos sindicales.""",
                "questions": [
                    {
                        "question": "¿Cuándo y dónde comenzó la Revolución Industrial?",
                        "options": ["Francia, siglo XVII", "Inglaterra, mediados del siglo XVIII", "Alemania, siglo XIX", "Estados Unidos, finales del siglo XVIII"],
                        "correct_answer": 1,
                        "explanation": "La Revolución Industrial comenzó en Inglaterra a mediados del siglo XVIII, específicamente alrededor de 1760-1780."
                    },
                    {
                        "question": "¿Qué invención fue crucial para el desarrollo de la Revolución Industrial?",
                        "options": ["La imprenta", "La máquina de vapor", "El telégrafo", "La brújula"],
                        "correct_answer": 1,
                        "explanation": "La máquina de vapor inventada por James Watt en 1769 fue crucial porque proporcionó energía confiable e independiente de fuerzas naturales."
                    },
                    {
                        "question": "¿Qué cambio social importante trajo la Revolución Industrial?",
                        "options": ["La abolición de la esclavitud", "El surgimiento de la clase trabajadora industrial", "La democratización política", "La educación universal"],
                        "correct_answer": 1,
                        "explanation": "La Revolución Industrial llevó al surgimiento de una nueva clase trabajadora industrial y cambios en las condiciones laborales."
                    }
                ]
            },
            {
                "text": """El Renacimiento fue un movimiento cultural y artístico que surgió en Italia durante el siglo XIV y se extendió por Europa hasta el siglo XVI. Este período marcó la transición de la Edad Media a la Edad Moderna, caracterizándose por un renovado interés en la cultura clásica grecorromana, el humanismo y el desarrollo de las artes y ciencias. Figuras destacadas como Leonardo da Vinci, Miguel Ángel y Rafael revolucionaron el arte con técnicas innovadoras como la perspectiva lineal y el claroscuro. En literatura, autores como Dante, Petrarca y Boccaccio sentaron las bases de la literatura moderna. El Renacimiento también vio avances significativos en ciencia y tecnología, con personajes como Copérnico, quien propuso el modelo heliocéntrico del sistema solar, desafiando las creencias medievales. La invención de la imprenta por Gutenberg alrededor de 1440 facilitó la difusión del conocimiento y las ideas humanistas. Este período se caracterizó por el mecenazgo, donde familias adineradas como los Médici apoyaron económicamente a artistas y eruditos.""",
                "questions": [
                    {
                        "question": "¿En qué siglo y lugar surgió el Renacimiento?",
                        "options": ["Siglo XIII en Francia", "Siglo XIV en Italia", "Siglo XV en España", "Siglo XVI en Alemania"],
                        "correct_answer": 1,
                        "explanation": "El Renacimiento surgió en Italia durante el siglo XIV y se extendió por Europa hasta el siglo XVI."
                    },
                    {
                        "question": "¿Qué técnica artística fue innovadora durante el Renacimiento?",
                        "options": ["El pointillismo", "La perspectiva lineal", "El arte abstracto", "El impresionismo"],
                        "correct_answer": 1,
                        "explanation": "La perspectiva lineal fue una de las técnicas innovadoras desarrolladas durante el Renacimiento junto con el claroscuro."
                    },
                    {
                        "question": "¿Qué invención facilitó la difusión del conocimiento durante el Renacimiento?",
                        "options": ["El telescopio", "La imprenta", "La brújula", "El reloj mecánico"],
                        "correct_answer": 1,
                        "explanation": "La invención de la imprenta por Gutenberg alrededor de 1440 facilitó enormemente la difusión del conocimiento y las ideas humanistas."
                    }
                ]
            },
            {
                "text": """La caída del Imperio Romano de Occidente en el año 476 d.C. marcó el final de una era y el comienzo de lo que tradicionalmente se conoce como la Edad Media. El último emperador romano de Occidente, Rómulo Augusto, fue depuesto por Odoacro, un líder germánico. Esta caída no fue un evento súbito, sino el resultado de un largo proceso de declive que incluyó crisis económicas, presión de pueblos bárbaros, divisiones internas y la pérdida de control militar. Los problemas económicos incluyeron devaluación de la moneda, altos impuestos y disminución del comercio. Las invasiones bárbaras, especialmente de visigodos, vándalos y hunos, ejercieron presión constante en las fronteras del imperio. Internamente, el imperio sufrió guerras civiles frecuentes y crisis de liderazgo. Paradójicamente, el Imperio Romano de Oriente, también conocido como Imperio Bizantino, continuó existiendo durante casi mil años más, hasta 1453, conservando muchas tradiciones romanas y llegando a ser un importante centro de cultura y comercio.""",
                "questions": [
                    {
                        "question": "¿En qué año cayó el Imperio Romano de Occidente?",
                        "options": ["456 d.C.", "476 d.C.", "496 d.C.", "516 d.C."],
                        "correct_answer": 1,
                        "explanation": "El Imperio Romano de Occidente cayó en el año 476 d.C. cuando Rómulo Augusto fue depuesto por Odoacro."
                    },
                    {
                        "question": "¿Quién fue el último emperador romano de Occidente?",
                        "options": ["Julio César", "Rómulo Augusto", "Constantino", "Odoacro"],
                        "correct_answer": 1,
                        "explanation": "Rómulo Augusto fue el último emperador romano de Occidente antes de ser depuesto en 476 d.C."
                    },
                    {
                        "question": "¿Hasta cuándo existió el Imperio Romano de Oriente?",
                        "options": ["1204", "1453", "1492", "1517"],
                        "correct_answer": 1,
                        "explanation": "El Imperio Romano de Oriente o Bizantino continuó existiendo hasta 1453, casi mil años después de la caída de Occidente."
                    }
                ]
            }
        ]
    },
    3: {
        "id": 3,
        "title": "Comprensión de Lectura 3",
        "subtitle": "Nivel Intermedio - Tecnología",
        "variants": [
            {
                "text": """La inteligencia artificial (IA) ha revolucionado múltiples aspectos de nuestra vida cotidiana sin que muchas personas se den cuenta. Desde los algoritmos de recomendación en plataformas de streaming hasta los sistemas de navegación GPS, la IA está presente en numerosas aplicaciones. El aprendizaje automático, una rama de la IA, permite a las máquinas aprender patrones a partir de grandes cantidades de datos sin ser programadas explícitamente para cada tarea específica. Los algoritmos de redes neuronales artificiales, inspirados en el funcionamiento del cerebro humano, han demostrado ser especialmente efectivos en tareas como reconocimiento de imágenes, procesamiento de lenguaje natural y diagnóstico médico. Sin embargo, el desarrollo de la IA también plantea desafíos éticos importantes, incluyendo preocupaciones sobre privacidad, sesgo algorítmico y el impacto en el empleo. Es crucial que el desarrollo de estas tecnologías se realice de manera responsable, considerando tanto los beneficios como los riesgos potenciales para la sociedad.""",
                "questions": [
                    {
                        "question": "¿Qué característica principal tiene el aprendizaje automático?",
                        "options": ["Requiere programación específica para cada tarea", "Aprende patrones de datos sin programación explícita", "Solo funciona con pequeñas cantidades de datos", "Está limitado al reconocimiento de imágenes"],
                        "correct_answer": 1,
                        "explanation": "El aprendizaje automático permite a las máquinas aprender patrones a partir de datos sin ser programadas explícitamente para cada tarea."
                    },
                    {
                        "question": "¿En qué se inspiran las redes neuronales artificiales?",
                        "options": ["En los sistemas de navegación", "En el funcionamiento del cerebro humano", "En los algoritmos de recomendación", "En las plataformas de streaming"],
                        "correct_answer": 1,
                        "explanation": "Las redes neuronales artificiales están inspiradas en el funcionamiento del cerebro humano y han sido efectivas en múltiples tareas."
                    },
                    {
                        "question": "¿Cuál es una preocupación ética mencionada sobre el desarrollo de la IA?",
                        "options": ["La velocidad de procesamiento", "El sesgo algorítmico", "El consumo de energía", "La compatibilidad de software"],
                        "correct_answer": 1,
                        "explanation": "El texto menciona el sesgo algorítmico como una de las preocupaciones éticas importantes del desarrollo de la IA."
                    }
                ]
            },
            {
                "text": """La computación cuántica representa un paradigma completamente nuevo en el procesamiento de información, fundamentalmente diferente de la computación clásica. Mientras que las computadoras tradicionales utilizan bits que pueden estar en estado 0 o 1, las computadoras cuánticas emplean qubits que pueden existir en superposición, estando simultáneamente en ambos estados hasta que se mide. Esta propiedad, junto con el entrelazamiento cuántico, permite a las computadoras cuánticas procesar información de manera exponencialmente más rápida para ciertos tipos de problemas. Las aplicaciones potenciales incluyen criptografía, simulación molecular para el desarrollo de medicamentos, optimización de rutas logísticas y inteligencia artificial avanzada. Sin embargo, la computación cuántica enfrenta desafíos técnicos significativos, incluida la decoherencia cuántica, que requiere mantener los qubits en condiciones extremadamente controladas, generalmente a temperaturas cercanas al cero absoluto. Empresas como IBM, Google y startups especializadas están compitiendo para lograr la "supremacía cuántica", el punto donde una computadora cuántica puede resolver problemas que serían impracticables para computadoras clásicas.""",
                "questions": [
                    {
                        "question": "¿Qué diferencia fundamental existe entre bits y qubits?",
                        "options": ["Los bits son más rápidos", "Los qubits pueden estar en superposición", "Los bits requieren menos energía", "Los qubits son más baratos"],
                        "correct_answer": 1,
                        "explanation": "Los qubits pueden existir en superposición, estando simultáneamente en ambos estados 0 y 1, a diferencia de los bits clásicos."
                    },
                    {
                        "question": "¿Qué condiciones extremas requieren las computadoras cuánticas?",
                        "options": ["Alta presión", "Temperaturas cercanas al cero absoluto", "Campos magnéticos intensos", "Radiación controlada"],
                        "correct_answer": 1,
                        "explanation": "Las computadoras cuánticas requieren mantener los qubits a temperaturas cercanas al cero absoluto para evitar la decoherencia cuántica."
                    },
                    {
                        "question": "¿Qué es la 'supremacía cuántica'?",
                        "options": ["El control total de la computación", "Cuando una computadora cuántica supera a las clásicas en problemas específicos", "La producción masiva de computadoras cuánticas", "El monopolio tecnológico cuántico"],
                        "correct_answer": 1,
                        "explanation": "La supremacía cuántica es el punto donde una computadora cuántica puede resolver problemas impracticables para computadoras clásicas."
                    }
                ]
            },
            {
                "text": """La realidad virtual (RV) y la realidad aumentada (RA) están transformando la manera en que interactuamos con la información digital y el entorno físico. La RV crea un entorno completamente inmersivo donde los usuarios pueden interactuar con mundos virtuales a través de dispositivos como cascos especializados y controladores de movimiento. Por otro lado, la RA superpone información digital sobre el mundo real, permitiendo a los usuarios ver objetos virtuales integrados en su entorno físico a través de smartphones, tabletas o gafas especiales. Estas tecnologías tienen aplicaciones diversas: en educación, permiten experiencias de aprendizaje inmersivas como visitas virtuales a sitios históricos; en medicina, facilitan cirugías asistidas y entrenamiento médico; en entretenimiento, ofrecen experiencias de gaming revolucionarias; y en industria, mejoran el diseño de productos y la capacitación laboral. El desarrollo de estas tecnologías enfrenta desafíos como la reducción de costos, mejora de la resolución visual, disminución del mareo por movimiento y creación de contenido de alta calidad. El futuro promete la convergencia de RV y RA en una experiencia de "realidad mixta" más fluida e integrada.""",
                "questions": [
                    {
                        "question": "¿Cuál es la principal diferencia entre RV y RA?",
                        "options": ["RV es más cara que RA", "RV crea entornos inmersivos, RA superpone información digital", "RV usa cascos, RA usa smartphones", "RV es para gaming, RA para educación"],
                        "correct_answer": 1,
                        "explanation": "La RV crea entornos completamente inmersivos mientras que la RA superpone información digital sobre el mundo real."
                    },
                    {
                        "question": "¿Cuál es una aplicación de la RV en educación mencionada en el texto?",
                        "options": ["Exámenes digitales", "Visitas virtuales a sitios históricos", "Libros electrónicos", "Videoconferencias"],
                        "correct_answer": 1,
                        "explanation": "El texto menciona las visitas virtuales a sitios históricos como una aplicación educativa de la realidad virtual."
                    },
                    {
                        "question": "¿Qué promete el futuro según el texto?",
                        "options": ["Eliminación de la tecnología tradicional", "Convergencia de RV y RA en realidad mixta", "Reemplazo total de la realidad física", "Computadoras sin pantallas"],
                        "correct_answer": 1,
                        "explanation": "El texto indica que el futuro promete la convergencia de RV y RA en una experiencia de 'realidad mixta' más fluida."
                    }
                ]
            }
        ]
    },
    4: {
        "id": 4,
        "title": "Comprensión de Lectura 4",
        "subtitle": "Nivel Intermedio - Medio Ambiente",
        "variants": [
            {
                "text": """El cambio climático representa uno de los desafíos más urgentes de nuestro tiempo. Las actividades humanas, especialmente la quema de combustibles fósiles, han aumentado significativamente las concentraciones de gases de efecto invernadero en la atmósfera. El dióxido de carbono, el metano y el óxido nitroso son los principales contribuyentes al calentamiento global. Las consecuencias ya son visibles: aumento de las temperaturas promedio, derretimiento de glaciares, elevación del nivel del mar y cambios en los patrones de precipitación. Los ecosistemas están experimentando alteraciones drásticas, con muchas especies de plantas y animales enfrentando riesgos de extinción debido a la pérdida de hábitat. Las soluciones requieren un enfoque multifacético que incluye la transición a energías renovables, mejoras en la eficiencia energética, cambios en prácticas agrícolas e industriales, y modificaciones en los patrones de consumo individual. La cooperación internacional es esencial, ya que el cambio climático es un problema global que requiere respuestas coordinadas a nivel mundial.""",
                "questions": [
                    {
                        "question": "¿Cuál es la principal causa del aumento de gases de efecto invernadero?",
                        "options": ["La actividad volcánica", "La quema de combustibles fósiles", "La deforestación únicamente", "Los ciclos naturales del planeta"],
                        "correct_answer": 1,
                        "explanation": "El texto indica que las actividades humanas, especialmente la quema de combustibles fósiles, son la principal causa."
                    },
                    {
                        "question": "¿Qué gases son mencionados como principales contribuyentes al calentamiento global?",
                        "options": ["Oxígeno, nitrógeno y argón", "Dióxido de carbono, metano y óxido nitroso", "Helio, neón y criptón", "Solo dióxido de carbono"],
                        "correct_answer": 1,
                        "explanation": "El texto específicamente menciona el dióxido de carbono, metano y óxido nitroso como los principales contribuyentes."
                    },
                    {
                        "question": "¿Por qué se requiere cooperación internacional para abordar el cambio climático?",
                        "options": ["Porque es muy costoso para un solo país", "Porque es un problema global que requiere respuestas coordinadas", "Porque solo afecta a países desarrollados", "Porque las tecnologías están concentradas en pocos países"],
                        "correct_answer": 1,
                        "explanation": "El texto establece que la cooperación internacional es esencial porque el cambio climático es un problema global."
                    }
                ]
            },
            {
                "text": """La biodiversidad, que engloba la variedad de vida en todas sus formas y niveles de organización, está experimentando una crisis sin precedentes. Los científicos estiman que la tasa actual de extinción de especies es entre 100 y 1,000 veces mayor que la tasa natural, lo que ha llevado a denominar esta época como la "sexta extinción masiva". Las principales amenazas incluyen la destrucción de hábitats debido a la urbanización y agricultura intensiva, la contaminación de ecosistemas terrestres y acuáticos, el cambio climático que altera los patrones ambientales, y la introducción de especies invasoras que compiten con las especies nativas. La pérdida de biodiversidad tiene consecuencias graves para los ecosistemas y los servicios que proporcionan, como la polinización, la purificación del agua, la regulación del clima y la medicina natural. Los esfuerzos de conservación incluyen la creación de áreas protegidas, programas de reproducción en cautividad, restauración de hábitats degradados y la implementación de prácticas agrícolas sostenibles. La conservación efectiva requiere un enfoque integral que combine ciencia, política, economía y participación comunitaria para proteger la diversidad biológica para las futuras generaciones.""",
                "questions": [
                    {
                        "question": "¿Cuántas veces mayor es la tasa actual de extinción comparada con la natural?",
                        "options": ["10 a 50 veces", "100 a 1,000 veces", "50 a 100 veces", "1,000 a 10,000 veces"],
                        "correct_answer": 1,
                        "explanation": "El texto indica que la tasa actual de extinción es entre 100 y 1,000 veces mayor que la tasa natural."
                    },
                    {
                        "question": "¿Cuál es una de las principales amenazas a la biodiversidad mencionada?",
                        "options": ["La energía solar", "La destrucción de hábitats", "Las reservas naturales", "La medicina natural"],
                        "correct_answer": 1,
                        "explanation": "La destrucción de hábitats debido a urbanización y agricultura intensiva es una de las principales amenazas mencionadas."
                    },
                    {
                        "question": "¿Qué servicios ecosistémicos se mencionan en el texto?",
                        "options": ["Solo purificación del agua", "Polinización, purificación del agua, regulación del clima", "Únicamente medicina natural", "Solo regulación del clima"],
                        "correct_answer": 1,
                        "explanation": "El texto menciona la polinización, purificación del agua, regulación del clima y medicina natural como servicios ecosistémicos."
                    }
                ]
            },
            {
                "text": """La economía circular representa un paradigma económico alternativo al modelo lineal tradicional de "tomar, hacer y desechar". Este enfoque busca mantener los recursos en uso durante el mayor tiempo posible, extraer el máximo valor de ellos mientras están en uso, y recuperar y regenerar productos y materiales al final de su vida útil. Los principios fundamentales incluyen el diseño sin residuos, donde los productos se crean pensando en su reutilización y reciclaje; mantener productos y materiales en uso a través de la reparación, reutilización y refabricación; y regenerar sistemas naturales devolviendo nutrientes valiosos a la biosfera. Las ventajas de la economía circular incluyen la reducción de la dependencia de recursos naturales finitos, la disminución de residuos y contaminación, la creación de empleos en nuevos sectores como el reciclaje avanzado y la reparación, y el desarrollo de innovaciones tecnológicas. Empresas pioneras están implementando modelos de negocio circulares como el producto como servicio, donde los consumidores pagan por el uso en lugar de la propiedad, incentivando a las empresas a crear productos más duraderos y eficientes.""",
                "questions": [
                    {
                        "question": "¿Cuál es el objetivo principal de la economía circular?",
                        "options": ["Aumentar la producción masiva", "Mantener los recursos en uso el mayor tiempo posible", "Reducir los precios de productos", "Acelerar el consumo"],
                        "correct_answer": 1,
                        "explanation": "La economía circular busca mantener los recursos en uso durante el mayor tiempo posible y extraer el máximo valor de ellos."
                    },
                    {
                        "question": "¿Qué es el modelo 'producto como servicio'?",
                        "options": ["Vender productos más baratos", "Los consumidores pagan por el uso en lugar de la propiedad", "Regalar productos a los consumidores", "Hacer productos desechables"],
                        "correct_answer": 1,
                        "explanation": "En el modelo 'producto como servicio', los consumidores pagan por el uso en lugar de la propiedad del producto."
                    },
                    {
                        "question": "¿Cuál es una ventaja de la economía circular mencionada en el texto?",
                        "options": ["Aumento del consumo", "Reducción de la dependencia de recursos naturales finitos", "Mayor uso de combustibles fósiles", "Eliminación total de la tecnología"],
                        "correct_answer": 1,
                        "explanation": "Una ventaja clave es la reducción de la dependencia de recursos naturales finitos, además de otros beneficios ambientales."
                    }
                ]
            }
        ]
    },
    5: {
        "id": 5,
        "title": "Comprensión de Lectura 5",
        "subtitle": "Nivel Avanzado - Filosofía",
        "variants": [
            {
                "text": """El conocimiento proposicional, también conocido como "saber que", es uno de los tipos fundamentales de conocimiento en epistemología. Tradicionalmente, los filósofos han definido el conocimiento proposicional como "creencia verdadera justificada". Esto significa que para que alguien posea conocimiento sobre una proposición específica, deben cumplirse tres condiciones: la persona debe creer en la proposición, la proposición debe ser verdadera, y la persona debe tener justificación adecuada para creer en ella. Sin embargo, esta definición ha enfrentado desafíos significativos, especialmente desde el famoso contraejemplo de Gettier en 1963. Edmund Gettier presentó casos donde una persona tiene una creencia verdadera justificada, pero intuitivamente no diríamos que posee conocimiento genuino. Estos casos han llevado a los epistemólogos a buscar condiciones adicionales o enfoques alternativos para definir el conocimiento. Algunas propuestas incluyen teorías causales del conocimiento, teorías de la confiabilidad, y enfoques contextuales que consideran el entorno social y cultural en el que se forma el conocimiento.""",
                "questions": [
                    {
                        "question": "¿Cuáles son las tres condiciones tradicionales del conocimiento proposicional?",
                        "options": ["Verdad, certeza y universalidad", "Creencia, verdad y justificación", "Lógica, evidencia y consenso", "Intuición, razonamiento y experiencia"],
                        "correct_answer": 1,
                        "explanation": "La definición tradicional requiere que la persona crea en la proposición, que sea verdadera, y que tenga justificación adecuada."
                    },
                    {
                        "question": "¿Qué problema planteó Edmund Gettier a la definición tradicional de conocimiento?",
                        "options": ["Que la justificación no es necesaria", "Que la verdad es relativa", "Que se puede tener creencia verdadera justificada sin conocimiento genuino", "Que las creencias no pueden ser verdaderas"],
                        "correct_answer": 2,
                        "explanation": "Gettier mostró casos donde una persona tiene creencia verdadera justificada pero intuitivamente no posee conocimiento genuino."
                    },
                    {
                        "question": "¿Cuál de las siguientes es una respuesta a los problemas de Gettier mencionada en el texto?",
                        "options": ["Eliminar la condición de justificación", "Teorías de la confiabilidad", "Aceptar que el conocimiento es imposible", "Reducir el conocimiento solo a la creencia"],
                        "correct_answer": 1,
                        "explanation": "El texto menciona las teorías de la confiabilidad como una de las propuestas para abordar los problemas planteados por Gettier."
                    }
                ]
            },
            {
                "text": """El libre albedrío ha sido uno de los problemas más debatidos en la filosofía durante milenios. La cuestión central gira en torno a si los seres humanos poseen la capacidad genuina de elegir entre diferentes cursos de acción, o si nuestras decisiones están completamente determinadas por factores previos como las leyes de la naturaleza, la genética y las experiencias pasadas. Los deterministas argumentan que el universo opera según leyes causales estrictas, lo que implica que cada evento, incluyendo nuestras decisiones, es el resultado inevitable de causas anteriores. Por el contrario, los libertarios sostienen que los humanos poseen libre albedrío genuino y que somos los autores últimos de nuestras acciones moralmente significativas. Una tercera posición, el compatibilismo, intenta reconciliar el determinismo con la responsabilidad moral, argumentando que el libre albedrío es compatible con el determinismo si nuestras acciones fluyen de nuestros propios deseos y razonamientos, incluso si estos están determinados. Los avances en neurociencia han añadido nuevas dimensiones al debate, con experimentos que sugieren que las decisiones conscientes pueden estar precedidas por actividad neuronal inconsciente, planteando preguntas sobre la naturaleza de la agencia humana.""",
                "questions": [
                    {
                        "question": "¿Qué sostienen los deterministas sobre las decisiones humanas?",
                        "options": ["Que son completamente libres", "Que son resultado inevitable de causas anteriores", "Que no existen", "Que son impredecibles"],
                        "correct_answer": 1,
                        "explanation": "Los deterministas argumentan que nuestras decisiones son el resultado inevitable de causas anteriores según leyes causales estrictas."
                    },
                    {
                        "question": "¿Qué posición intenta reconciliar el determinismo con la responsabilidad moral?",
                        "options": ["El libertarismo", "El compatibilismo", "El naturalismo", "El escepticismo"],
                        "correct_answer": 1,
                        "explanation": "El compatibilismo intenta reconciliar el determinismo con la responsabilidad moral argumentando que ambos pueden coexistir."
                    },
                    {
                        "question": "¿Qué han aportado los avances en neurociencia al debate?",
                        "options": ["Han resuelto completamente el problema", "Han demostrado que el libre albedrío no existe", "Han añadido nuevas dimensiones mostrando actividad neuronal inconsciente", "Han confirmado el determinismo absoluto"],
                        "correct_answer": 2,
                        "explanation": "Los experimentos neurocientíficos han añadido nuevas dimensiones al mostrar que las decisiones conscientes pueden estar precedidas por actividad neuronal inconsciente."
                    }
                ]
            },
            {
                "text": """La ética de la virtud, originada en la filosofía de Aristóteles, se centra en el carácter moral del agente más que en las acciones o sus consecuencias. Según esta perspectiva, una persona virtuosa es aquella que ha desarrollado disposiciones estables hacia el bien, actuando de manera excelente de forma habitual. Aristóteles identificó virtudes como el coraje, la templanza, la justicia y la generosidad como el término medio entre extremos viciosos: el coraje está entre la cobardía y la temeridad, la generosidad entre la tacañería y el derroche. El concepto de 'eudaimonia' o florecimiento humano es central en esta teoría, entendido no como felicidad momentánea sino como una vida bien vivida en su totalidad. La ética de la virtud ha experimentado un resurgimiento en la filosofía moral contemporánea como alternativa a las teorías deontológicas que se enfocan en deberes y reglas, y a las teorías consecuencialistas que evalúan acciones únicamente por sus resultados. Los críticos señalan la dificultad de determinar qué constituye una virtud en diferentes contextos culturales y la aparente falta de guía práctica específica para tomar decisiones morales. Sin embargo, los defensores argumentan que la ética de la virtud ofrece un enfoque más holístico y realista del comportamiento moral humano.""",
                "questions": [
                    {
                        "question": "¿En qué se centra principalmente la ética de la virtud?",
                        "options": ["En las consecuencias de las acciones", "En el carácter moral del agente", "En las reglas y deberes", "En los resultados cuantificables"],
                        "correct_answer": 1,
                        "explanation": "La ética de la virtud se centra en el carácter moral del agente más que en las acciones o sus consecuencias."
                    },
                    {
                        "question": "¿Qué es la 'eudaimonia' según Aristóteles?",
                        "options": ["Felicidad momentánea", "Florecimiento humano o vida bien vivida", "Ausencia de dolor", "Placer sensorial"],
                        "correct_answer": 1,
                        "explanation": "La eudaimonia es el florecimiento humano, entendido como una vida bien vivida en su totalidad, no como felicidad momentánea."
                    },
                    {
                        "question": "¿Cómo define Aristóteles las virtudes en relación con los extremos?",
                        "options": ["Como extremos necesarios", "Como términos medios entre extremos viciosos", "Como opuestos absolutos", "Como conceptos independientes"],
                        "correct_answer": 1,
                        "explanation": "Aristóteles define las virtudes como el término medio entre extremos viciosos, como el coraje entre la cobardía y la temeridad."
                    }
                ]
            }
        ]
    },
    6: {
        "id": 6,
        "title": "Comprensión de Lectura 6",
        "subtitle": "Nivel Intermedio - Psicología",
        "variants": [
            {
                "text": """La memoria humana es un sistema complejo compuesto por múltiples componentes que trabajan en conjunto para codificar, almacenar y recuperar información. El modelo más aceptado distingue entre memoria sensorial, memoria a corto plazo y memoria a largo plazo. La memoria sensorial retiene información de nuestros sentidos por fracciones de segundo, actuando como un buffer inicial. La memoria a corto plazo, también conocida como memoria de trabajo, puede mantener información limitada (aproximadamente 7±2 elementos) durante 15-30 segundos. La memoria a largo plazo tiene capacidad prácticamente ilimitada y se subdivide en memoria declarativa (consciente) y procedimental (inconsciente). La memoria declarativa incluye memoria episódica (eventos personales) y memoria semántica (conocimiento general). Los procesos de consolidación fortalecen las memorias durante el sueño, mientras que factores como el estrés, la edad y las emociones influyen significativamente en la formación y recuperación de recuerdos. Las técnicas mnemotécnicas, como la asociación y la repetición espaciada, pueden mejorar considerablemente la retención de información.""",
                "questions": [
                    {
                        "question": "¿Cuántos elementos puede mantener aproximadamente la memoria a corto plazo?",
                        "options": ["5±2 elementos", "7±2 elementos", "9±2 elementos", "11±2 elementos"],
                        "correct_answer": 1,
                        "explanation": "La memoria a corto plazo puede mantener aproximadamente 7±2 elementos durante 15-30 segundos."
                    },
                    {
                        "question": "¿Qué incluye la memoria declarativa?",
                        "options": ["Solo conocimiento general", "Memoria episódica y semántica", "Solo eventos personales", "Únicamente habilidades motoras"],
                        "correct_answer": 1,
                        "explanation": "La memoria declarativa incluye memoria episódica (eventos personales) y memoria semántica (conocimiento general)."
                    },
                    {
                        "question": "¿Cuándo ocurre principalmente la consolidación de memorias?",
                        "options": ["Durante el ejercicio", "Durante el sueño", "Durante la comida", "Durante la lectura"],
                        "correct_answer": 1,
                        "explanation": "Los procesos de consolidación que fortalecen las memorias ocurren principalmente durante el sueño."
                    }
                ]
            },
            {
                "text": """El desarrollo cognitivo durante la infancia ha sido extensamente estudiado por psicólogos del desarrollo como Jean Piaget. Según la teoría de Piaget, los niños pasan por cuatro etapas principales de desarrollo cognitivo: sensoriomotora (0-2 años), preoperacional (2-7 años), operaciones concretas (7-11 años) y operaciones formales (11+ años). Durante la etapa sensoriomotora, los bebés aprenden a través de sus sentidos y movimientos, desarrollando la permanencia del objeto. En la etapa preoperacional, emerge el pensamiento simbólico pero persiste el egocentrismo cognitivo. La etapa de operaciones concretas se caracteriza por el pensamiento lógico sobre objetos concretos y la comprensión de la conservación. Finalmente, las operaciones formales permiten el pensamiento abstracto e hipotético. Aunque la teoría de Piaget ha sido influyente, investigaciones posteriores han mostrado que el desarrollo cognitivo es más variable y que los niños pueden mostrar capacidades más tempranas de lo que Piaget propuso. Factores socioculturales, como sugiere Vygotsky, también juegan un papel crucial en el desarrollo cognitivo.""",
                "questions": [
                    {
                        "question": "¿En qué etapa se desarrolla la permanencia del objeto según Piaget?",
                        "options": ["Preoperacional", "Sensoriomotora", "Operaciones concretas", "Operaciones formales"],
                        "correct_answer": 1,
                        "explanation": "Durante la etapa sensoriomotora (0-2 años), los bebés desarrollan la comprensión de la permanencia del objeto."
                    },
                    {
                        "question": "¿Qué caracteriza la etapa de operaciones formales?",
                        "options": ["Pensamiento simbólico", "Egocentrismo cognitivo", "Pensamiento abstracto e hipotético", "Solo pensamiento concreto"],
                        "correct_answer": 2,
                        "explanation": "La etapa de operaciones formales (11+ años) se caracteriza por la capacidad de pensamiento abstracto e hipotético."
                    },
                    {
                        "question": "¿Qué han mostrado las investigaciones posteriores sobre la teoría de Piaget?",
                        "options": ["Que es completamente incorrecta", "Que el desarrollo es más variable y los niños pueden ser más capaces", "Que solo es válida para adultos", "Que no considera factores biológicos"],
                        "correct_answer": 1,
                        "explanation": "Las investigaciones posteriores han mostrado que el desarrollo cognitivo es más variable y que los niños pueden mostrar capacidades más tempranas."
                    }
                ]
            },
            {
                "text": """Los trastornos de ansiedad representan uno de los grupos más comunes de condiciones de salud mental, afectando a millones de personas mundialmente. Estos trastornos incluyen el trastorno de ansiedad generalizada, fobias específicas, trastorno de pánico, agorafobia y trastorno de ansiedad social. Los síntomas físicos pueden incluir taquicardia, sudoración, temblores y dificultad para respirar, mientras que los síntomas psicológicos abarcan preocupación excesiva, miedo irracional y evitación de situaciones específicas. Las causas son multifactoriales, incluyendo predisposición genética, desequilibrios neuroquímicos, experiencias traumáticas y factores ambientales estresantes. El tratamiento efectivo generalmente combina terapia psicológica y, en algunos casos, medicación. La terapia cognitivo-conductual (TCC) ha demostrado ser particularmente efectiva, ayudando a las personas a identificar y modificar patrones de pensamiento negativos. Las técnicas de relajación, mindfulness y ejercicio regular también pueden ser beneficiosas. Es importante buscar ayuda profesional cuando la ansiedad interfiere significativamente con el funcionamiento diario.""",
                "questions": [
                    {
                        "question": "¿Cuáles son algunos síntomas físicos de los trastornos de ansiedad?",
                        "options": ["Solo problemas digestivos", "Taquicardia, sudoración y temblores", "Únicamente dolor de cabeza", "Solo problemas de sueño"],
                        "correct_answer": 1,
                        "explanation": "Los síntomas físicos incluyen taquicardia, sudoración, temblores y dificultad para respirar, entre otros."
                    },
                    {
                        "question": "¿Qué terapia ha demostrado ser particularmente efectiva para los trastornos de ansiedad?",
                        "options": ["Terapia de arte", "Terapia cognitivo-conductual", "Hipnoterapia", "Terapia de masajes"],
                        "correct_answer": 1,
                        "explanation": "La terapia cognitivo-conductual (TCC) ha demostrado ser particularmente efectiva para tratar trastornos de ansiedad."
                    },
                    {
                        "question": "¿Cuándo es importante buscar ayuda profesional según el texto?",
                        "options": ["Solo en casos extremos", "Cuando la ansiedad interfiere significativamente con el funcionamiento diario", "Únicamente si hay síntomas físicos", "Solo si duran más de un año"],
                        "correct_answer": 1,
                        "explanation": "Es importante buscar ayuda profesional cuando la ansiedad interfiere significativamente con el funcionamiento diario."
                    }
                ]
            }
        ]
    },
    7: {
        "id": 7,
        "title": "Comprensión de Lectura 7",
        "subtitle": "Nivel Avanzado - Economía",
        "variants": [
            {
                "text": """La globalización económica ha transformado fundamentalmente la estructura del comercio mundial y las relaciones económicas internacionales. Este proceso se caracteriza por la creciente integración de las economías nacionales a través del comercio internacional, los flujos de capital, la migración laboral y la transferencia tecnológica. Las empresas multinacionales han jugado un papel central, estableciendo cadenas de suministro globales que distribuyen la producción a través de múltiples países para optimizar costos y eficiencia. Los beneficios incluyen mayor eficiencia económica, acceso a mercados más amplios, transferencia de tecnología y reducción de costos para los consumidores. Sin embargo, la globalización también ha generado desafíos significativos como el aumento de la desigualdad económica, la vulnerabilidad a crisis financieras internacionales, la pérdida de empleos en industrias no competitivas y tensiones sobre la soberanía nacional. Los acuerdos comerciales como el TLCAN y la OMC han facilitado este proceso, aunque también han enfrentado críticas por favorecer intereses corporativos sobre consideraciones sociales y ambientales. El futuro de la globalización enfrenta incertidumbres debido al resurgimiento del proteccionismo, tensiones geopolíticas y la necesidad de abordar problemas globales como el cambio climático.""",
                "questions": [
                    {
                        "question": "¿Qué papel han jugado las empresas multinacionales en la globalización?",
                        "options": ["Han reducido el comercio internacional", "Han establecido cadenas de suministro globales", "Han limitado la transferencia tecnológica", "Han promovido únicamente el comercio local"],
                        "correct_answer": 1,
                        "explanation": "Las empresas multinacionales han establecido cadenas de suministro globales distribuyendo la producción para optimizar costos."
                    },
                    {
                        "question": "¿Cuál es un desafío de la globalización mencionado en el texto?",
                        "options": ["Reducción de la eficiencia económica", "Aumento de la desigualdad económica", "Disminución del acceso a mercados", "Eliminación de la tecnología"],
                        "correct_answer": 1,
                        "explanation": "El aumento de la desigualdad económica es uno de los desafíos significativos generados por la globalización."
                    },
                    {
                        "question": "¿Qué factores crean incertidumbre sobre el futuro de la globalización?",
                        "options": ["Solo el cambio climático", "Resurgimiento del proteccionismo, tensiones geopolíticas y problemas globales", "Únicamente los acuerdos comerciales", "Solo la transferencia tecnológica"],
                        "correct_answer": 1,
                        "explanation": "El resurgimiento del proteccionismo, tensiones geopolíticas y la necesidad de abordar problemas globales crean incertidumbre."
                    }
                ]
            }
        ]
    },
    8: {
        "id": 8,
        "title": "Comprensión de Lectura 8",
        "subtitle": "Nivel Avanzado - Neurociencia",
        "variants": [
            {
                "text": """La neuroplasticidad, o plasticidad neuronal, se refiere a la capacidad del cerebro para reorganizarse y formar nuevas conexiones sinápticas a lo largo de la vida. Este descubrimiento ha revolucionado nuestra comprensión del cerebro, que anteriormente se consideraba inmutable después del desarrollo inicial. La neuroplasticidad opera a múltiples niveles: molecular, sináptico, celular y de redes neuronales. A nivel sináptico, las conexiones entre neuronas pueden fortalecerse o debilitarse basándose en la actividad, siguiendo el principio "las neuronas que se activan juntas, se conectan juntas" propuesto por Donald Hebb. La neurogénesis, o formación de nuevas neuronas, también ocurre en ciertas regiones cerebrales como el hipocampo durante toda la vida adulta. Los factores que promueven la neuroplasticidad incluyen el ejercicio físico, el aprendizaje de nuevas habilidades, la meditación y un sueño adecuado. Esta capacidad tiene implicaciones profundas para la rehabilitación después de lesiones cerebrales, el tratamiento de trastornos neurológicos y el mantenimiento de la función cognitiva durante el envejecimiento. Sin embargo, la neuroplasticidad también puede ser maladaptativa, contribuyendo a condiciones como el dolor crónico y la adicción.""",
                "questions": [
                    {
                        "question": "¿Qué principio propuso Donald Hebb sobre las conexiones neuronales?",
                        "options": ["Las neuronas nuevas son más importantes", "Las neuronas que se activan juntas, se conectan juntas", "Solo las neuronas viejas pueden cambiar", "Las conexiones son siempre permanentes"],
                        "correct_answer": 1,
                        "explanation": "Donald Hebb propuso que 'las neuronas que se activan juntas, se conectan juntas', explicando cómo se fortalecen las conexiones."
                    },
                    {
                        "question": "¿En qué región cerebral ocurre neurogénesis durante la vida adulta?",
                        "options": ["Corteza frontal", "Hipocampo", "Cerebelo", "Tallo cerebral"],
                        "correct_answer": 1,
                        "explanation": "La neurogénesis o formación de nuevas neuronas ocurre en el hipocampo durante toda la vida adulta."
                    },
                    {
                        "question": "¿Cuál es un ejemplo de neuroplasticidad maladaptativa mencionado?",
                        "options": ["Aprendizaje de idiomas", "Dolor crónico", "Memoria mejorada", "Coordinación motora"],
                        "correct_answer": 1,
                        "explanation": "El texto menciona el dolor crónico y la adicción como ejemplos de neuroplasticidad maladaptativa."
                    }
                ]
            }
        ]
    },
    9: {
        "id": 9,
        "title": "Comprensión de Lectura 9",
        "subtitle": "Nivel Avanzado - Antropología",
        "variants": [
            {
                "text": """La evolución cultural humana ha sido un proceso extraordinario que distingue a nuestra especie de otros primates y ha permitido el desarrollo de sociedades complejas. A diferencia de la evolución biológica, que depende de cambios genéticos, la evolución cultural se basa en la transmisión de información adquirida entre individuos y generaciones a través del aprendizaje social. Los mecanismos clave incluyen la imitación, la enseñanza directa y el lenguaje simbólico. La acumulación cultural, o "efecto trinquete", permite que las innovaciones se construyan unas sobre otras, generando un crecimiento exponencial del conocimiento y la tecnología. Este proceso ha resultado en la diversidad cultural extraordinaria observada en las sociedades humanas: desde sistemas de creencias y rituales hasta tecnologías y organizaciones sociales. La coevolución gen-cultura sugiere que la cultura también ha influenciado la evolución biológica humana, como en el caso de la persistencia de la lactasa en poblaciones con tradiciones pastorales. Los anthropólogos estudian cómo diferentes culturas resuelven problemas universales como la organización social, la distribución de recursos, la educación de los jóvenes y el manejo de conflictos, revelando tanto la universalidad como la diversidad de la experiencia humana.""",
                "questions": [
                    {
                        "question": "¿Qué distingue la evolución cultural de la evolución biológica?",
                        "options": ["Es más lenta", "Se basa en transmisión de información por aprendizaje social", "Solo ocurre en humanos", "Requiere más tiempo"],
                        "correct_answer": 1,
                        "explanation": "La evolución cultural se basa en la transmisión de información adquirida a través del aprendizaje social, no en cambios genéticos."
                    },
                    {
                        "question": "¿Qué es el 'efecto trinquete' en la evolución cultural?",
                        "options": ["La pérdida de conocimiento", "La acumulación cultural donde innovaciones se construyen unas sobre otras", "La competencia entre culturas", "La simplificación tecnológica"],
                        "correct_answer": 1,
                        "explanation": "El 'efecto trinquete' o acumulación cultural permite que las innovaciones se construyan unas sobre otras, generando crecimiento exponencial."
                    },
                    {
                        "question": "¿Qué sugiere la coevolución gen-cultura?",
                        "options": ["Que la cultura y los genes son independientes", "Que la cultura ha influenciado la evolución biológica humana", "Que solo importa la genética", "Que la cultura es innata"],
                        "correct_answer": 1,
                        "explanation": "La coevolución gen-cultura sugiere que la cultura también ha influenciado la evolución biológica humana."
                    }
                ]
            }
        ]
    },
    10: {
        "id": 10,
        "title": "Comprensión de Lectura 10",
        "subtitle": "Nivel Experto - Física Cuántica",
        "variants": [
            {
                "text": """El principio de incertidumbre de Heisenberg establece una limitación fundamental en la precisión con que pueden medirse simultáneamente ciertos pares de propiedades cuánticas conjugadas, como posición y momento, o energía y tiempo. Matemáticamente expresado como Δx·Δp ≥ ℏ/2, donde ℏ es la constante de Planck reducida, este principio no surge de limitaciones experimentales sino de la naturaleza ondulatoria fundamental de la materia. Las implicaciones son profundas: a nivel cuántico, las partículas no poseen valores definidos de todas sus propiedades simultáneamente, cuestionando conceptos clásicos de realidad objetiva. Este principio permite fenómenos como las fluctuaciones cuánticas del vacío, donde pares de partículas virtuales emergen espontáneamente del "vacío" antes de aniquilarse mutuamente. El efecto Casimir, una fuerza atractiva medible entre placas conductoras en el vacío, proporciona evidencia experimental de estas fluctuaciones. En cosmología, las fluctuaciones cuánticas primordiales se consideran la semilla de la estructura a gran escala del universo. El principio también establece límites teóricos para tecnologías cuánticas como la computación cuántica y la criptografía cuántica, donde la medición necesariamente perturba el sistema.""",
                "questions": [
                    {
                        "question": "¿Qué establece el principio de incertidumbre de Heisenberg?",
                        "options": ["Que las mediciones son siempre perfectas", "Una limitación fundamental en la medición simultánea de propiedades conjugadas", "Que las partículas son siempre visibles", "Que el tiempo es absoluto"],
                        "correct_answer": 1,
                        "explanation": "El principio establece una limitación fundamental en la precisión con que pueden medirse simultáneamente propiedades cuánticas conjugadas."
                    },
                    {
                        "question": "¿Qué es el efecto Casimir?",
                        "options": ["Una teoría sobre el tiempo", "Una fuerza atractiva entre placas conductoras en el vacío", "Un tipo de radiación", "Una partícula cuántica"],
                        "correct_answer": 1,
                        "explanation": "El efecto Casimir es una fuerza atractiva medible entre placas conductoras en el vacío que evidencia las fluctuaciones cuánticas."
                    },
                    {
                        "question": "¿De dónde surge el principio de incertidumbre según el texto?",
                        "options": ["De limitaciones experimentales", "De la naturaleza ondulatoria fundamental de la materia", "De errores de medición", "De problemas técnicos"],
                        "correct_answer": 1,
                        "explanation": "El principio surge de la naturaleza ondulatoria fundamental de la materia, no de limitaciones experimentales."
                    }
                ]
            }
        ]
    }
}

# Speed reading lessons with randomized texts
VELOCIDAD_LESSONS = {
    1: {
        "id": 1,
        "title": "Velocidad de Lectura 1",
        "subtitle": "100 palabras por minuto",
        "speed_wpm": 100,
        "variants": [
            {
                "text": """Los océanos cubren aproximadamente el 71% de la superficie de la Tierra y contienen el 97% de toda el agua del planeta. Estos vastos cuerpos de agua desempeñan un papel crucial en la regulación del clima global, absorbiendo grandes cantidades de dióxido de carbono de la atmósfera y liberando oxígeno. Los océanos albergan una increíble diversidad de vida marina, desde microscópicas especies de plancton hasta las ballenas azules, los animales más grandes del planeta. Las corrientes oceánicas actúan como cintas transportadoras globales, distribuyendo calor desde el ecuador hacia los polos y nutrientes desde las profundidades hacia la superficie. Sin embargo, los océanos enfrentan amenazas sin precedentes debido al cambio climático, la acidificación, la contaminación por plásticos y la sobrepesca. La conservación marina es esencial para mantener el equilibrio ecológico."""
            },
            {
                "text": """Los bosques tropicales son algunos de los ecosistemas más diversos y productivos del planeta, albergando más de la mitad de todas las especies conocidas de plantas y animales terrestres. Estos bosques se caracterizan por su alta temperatura constante, abundante precipitación y múltiples capas de vegetación. La capa del dosel forma un ecosistema aéreo completo, donde muchas especies pasan toda su vida sin tocar el suelo del bosque. Los bosques tropicales desempeñan un papel vital en la regulación del clima global, almacenando grandes cantidades de carbono y produciendo oxígeno. También proporcionan recursos invaluables para la medicina moderna, ya que muchos medicamentos derivados de plantas provienen de estas regiones. Desafortunadamente, la deforestación está destruyendo estos ecosistemas a una velocidad alarmante, causando pérdida de biodiversidad y contribuyendo al cambio climático. La protección de los bosques tropicales es crucial para la salud del planeta."""
            },
            {
                "text": """El sistema inmunológico humano es una red compleja de células, tejidos y órganos que trabajan juntos para defender el cuerpo contra infecciones y enfermedades. Este sistema se divide en dos componentes principales: la inmunidad innata y la inmunidad adaptativa. La inmunidad innata proporciona la primera línea de defensa a través de barreras físicas como la piel y las mucosas, así como células especializadas como los neutrófilos y macrófagos. La inmunidad adaptativa involucra células T y B que pueden reconocer específicamente patógenos y desarrollar memoria inmunológica para futuras exposiciones. Las vacunas funcionan estimulando el sistema inmunológico para crear inmunidad sin causar la enfermedad. Los trastornos autoinmunes ocurren cuando el sistema inmunológico ataca erróneamente los propios tejidos del cuerpo, mientras que las inmunodeficiencias resultan en una capacidad reducida para combatir infecciones. Mantener un sistema inmunológico saludable es fundamental para el bienestar general."""
            }
        ]
    },
    2: {
        "id": 2,
        "title": "Velocidad de Lectura 2",
        "subtitle": "120 palabras por minuto",
        "speed_wpm": 120,
        "variants": [
            {
                "text": """La arqueología es la ciencia que estudia las civilizaciones del pasado a través del análisis de sus restos materiales. Los arqueólogos utilizan técnicas sofisticadas para excavar, documentar y analizar artefactos, estructuras y otros vestigios de culturas antiguas. El trabajo de campo requiere precisión meticulosa, ya que la información contextual es tan importante como los objetos mismos. Las técnicas modernas incluyen el uso de tecnología avanzada como el radar de penetración terrestre, la datación por radiocarbono y el análisis de ADN antiguo. Los descubrimientos arqueológicos han revolucionado nuestra comprensión de la historia humana, revelando información sobre las primeras civilizaciones, rutas comerciales antiguas, prácticas religiosas y desarrollos tecnológicos. Sitios como Pompeya, Machu Picchu y las pirámides de Egipto proporcionan ventanas únicas al pasado. La arqueología también desempeña un papel importante en la preservación del patrimonio cultural y ayuda a las comunidades modernas a conectar con sus raíces históricas."""
            },
            {
                "text": """La neuroplasticidad es la capacidad extraordinaria del cerebro para reorganizarse y formar nuevas conexiones neuronales a lo largo de toda la vida. Este descubrimiento ha revolucionado nuestra comprensión del cerebro, que anteriormente se consideraba inmutable después del desarrollo temprano. Los científicos han demostrado que el cerebro puede crear nuevas vías neuronales en respuesta al aprendizaje, la experiencia y incluso las lesiones. Esta capacidad permite la recuperación funcional después de accidentes cerebrovasculares, lesiones traumáticas y otros daños neurológicos. Factores como el ejercicio regular, el aprendizaje de nuevas habilidades, la meditación y las interacciones sociales pueden promover la neuroplasticidad. La investigación ha mostrado que los músicos, por ejemplo, desarrollan áreas cerebrales especializadas más grandes relacionadas con el control motor fino y el procesamiento auditivo. Este conocimiento ha llevado al desarrollo de terapias de rehabilitación más efectivas y programas de entrenamiento cognitivo. La neuroplasticidad ofrece esperanza para el tratamiento de trastornos neurológicos y el mantenimiento de la función cerebral durante el envejecimiento."""
            },
            {
                "text": """El fenómeno del cambio climático está alterando fundamentalmente los patrones meteorológicos globales y los ecosistemas naturales. Las temperaturas promedio globales han aumentado significativamente desde la Revolución Industrial debido al incremento en las concentraciones atmosféricas de gases de efecto invernadero como el dióxido de carbono, metano y óxido nitroso. Los efectos son visibles en todo el mundo: el derretimiento acelerado de glaciares y casquetes polares, el aumento del nivel del mar, eventos climáticos extremos más frecuentes e intensos, y cambios en los patrones de precipitación. Los ecosistemas están respondiendo con alteraciones en los ciclos de migración animal, floración de plantas y distribución de especies. Las actividades humanas como la quema de combustibles fósiles, la deforestación y la agricultura industrial son las principales causas de estas emisiones. Las soluciones requieren una transición hacia fuentes de energía renovable, mejores prácticas de conservación, políticas climáticas efectivas y cambios en los patrones de consumo individual y corporativo."""
            }
        ]
    },
    3: {
        "id": 3,
        "title": "Velocidad de Lectura 3",
        "subtitle": "140 palabras por minuto",
        "speed_wpm": 140,
        "variants": [
            {
                "text": """La inteligencia artificial se ha convertido en una fuerza transformadora en múltiples sectores de la economía global. Desde el reconocimiento de voz hasta los vehículos autónomos, la IA está redefiniendo cómo interactuamos con la tecnología. Los algoritmos de machine learning pueden procesar cantidades masivas de datos y identificar patrones que serían imposibles de detectar para los humanos. En medicina, los sistemas de IA ayudan en el diagnóstico temprano de enfermedades, analizando imágenes médicas con precisión superior a la de especialistas humanos. En finanzas, se utilizan para detectar fraudes, evaluar riesgos crediticios y optimizar carteras de inversión. Sin embargo, el desarrollo de la IA también plantea desafíos éticos significativos, incluyendo preocupaciones sobre el desplazamiento laboral, la privacidad de datos y la necesidad de transparencia en los algoritmos de toma de decisiones."""
            },
            {
                "text": """Los océanos cubren más del 70% de la superficie terrestre y contienen el 97% del agua del planeta, pero aún conocemos menos sobre sus profundidades que sobre la superficie de Marte. Estos vastos ecosistemas acuáticos son fundamentales para la regulación del clima global, absorbiendo enormes cantidades de dióxido de carbono y produciendo más del 50% del oxígeno que respiramos. Las corrientes oceánicas actúan como un sistema circulatorio planetario, transportando calor, nutrientes y organismos alrededor del globo. La biodiversidad marina es extraordinaria, con especies que van desde microscópicos organismos hasta las ballenas azules, los animales más grandes que han existido en la Tierra. Sin embargo, los océanos enfrentan amenazas sin precedentes: acidificación por exceso de CO2, contaminación plástica, sobrepesca y calentamiento global que está alterando las corrientes marinas y los ecosistemas."""
            },
            {
                "text": """La exploración espacial ha entrado en una nueva era dorada con la participación tanto de agencias gubernamentales como de empresas privadas. Las misiones robóticas han revolucionado nuestro entendimiento del sistema solar, desde los rovers en Marte hasta las sondas que han visitado los confines del sistema solar. El telescopio espacial James Webb está proporcionando imágenes sin precedentes del universo primitivo, permitiendo a los científicos estudiar la formación de las primeras galaxias. Paralelamente, el sector privado está democratizando el acceso al espacio con cohetes reutilizables que han reducido drásticamente los costos de lanzamiento. Proyectos ambiciosos incluyen la colonización de Marte, la minería de asteroides y la construcción de hábitats espaciales. Estos desarrollos no solo amplían nuestro conocimiento científico, sino que también impulsan innovaciones tecnológicas que benefician la vida en la Tierra."""
            }
        ]
    },
    4: {
        "id": 4,
        "title": "Velocidad de Lectura 4",
        "subtitle": "160 palabras por minuto",
        "speed_wpm": 160,
        "variants": [
            {
                "text": """La biotecnología moderna está revolucionando la medicina, la agricultura y la industria alimentaria a través de técnicas como la edición genética CRISPR-Cas9. Esta tecnología permite modificar genes con precisión sin precedentes, abriendo posibilidades para tratar enfermedades genéticas que antes se consideraban incurables. En agricultura, los cultivos modificados genéticamente pueden resistir plagas, tolerar sequías y tener mayor valor nutricional, potencialmente solucionando problemas de seguridad alimentaria global. La medicina personalizada utiliza información genética individual para desarrollar tratamientos específicos para cada paciente. Los órganos artificiales creados mediante bioingeniería prometen revolucionar los trasplantes. Sin embargo, estas tecnologías plantean dilemas éticos complejos sobre la modificación de la naturaleza humana, la propiedad intelectual de secuencias genéticas y los posibles riesgos ambientales de organismos modificados."""
            },
            {
                "text": """La energía renovable ha alcanzado un punto de inflexión histórico donde ya es más económica que los combustibles fósiles en la mayoría de mercados mundiales. La energía solar fotovoltaica y eólica han experimentado reducciones de costos del 80% en la última década. Las baterías de ion-litio han mejorado su densidad energética mientras reducen costos, haciendo viable el almacenamiento de energía a gran escala. Los vehículos eléctricos están aproximándose a la paridad de precios con los de combustión interna. Smart grids permiten la integración eficiente de fuentes renovables intermitentes. El hidrógeno verde, producido mediante electrólisis con energía renovable, promete descarbonizar industrias pesadas como la siderurgia y la producción de cemento. Esta transición energética no solo es crucial para combatir el cambio climático, sino que también está creando millones de empleos y nuevas oportunidades económicas."""
            },
            {
                "text": """La computación cuántica promete resolver problemas computacionales que son intratables para las computadoras clásicas, desde la simulación molecular hasta la criptografía. Mientras que los bits clásicos solo pueden estar en estado 0 o 1, los qubits pueden existir en superposición cuántica, procesando múltiples posibilidades simultáneamente. El entrelazamiento cuántico permite correlaciones instantáneas entre qubits separados espacialmente. Empresas como IBM, Google y startups especializadas están desarrollando computadoras cuánticas cada vez más poderosas. Las aplicaciones incluyen el descubrimiento de nuevos medicamentos mediante simulación molecular, optimización de cadenas de suministro, mejora de inteligencia artificial y desarrollo de materiales revolucionarios. Sin embargo, la computación cuántica también amenaza la criptografía actual, requiriendo el desarrollo de métodos de encriptación resistentes a ataques cuánticos para proteger la seguridad digital futura."""
            }
        ]
    },
    5: {
        "id": 5,
        "title": "Velocidad de Lectura 5",
        "subtitle": "180 palabras por minuto",
        "speed_wpm": 180,
        "variants": [
            {
                "text": """El microbioma humano, compuesto por trillones de microorganismos que habitan nuestro cuerpo, está emergiendo como un factor crucial en la salud y enfermedad. Estas comunidades microbianas influyen en la digestión, el sistema inmunológico, el metabolismo e incluso el estado de ánimo a través del eje intestino-cerebro. La diversidad del microbioma se asocia con mejor salud, mientras que los desequilibrios (disbiosis) se vinculan con enfermedades autoinmunes, obesidad, diabetes y trastornos mentales. Los antibióticos, aunque vitales para combatir infecciones, pueden alterar permanentemente el microbioma. La investigación sugiere que los trasplantes de microbiota fecal pueden tratar infecciones resistentes y potencialmente otras condiciones. Los probióticos y prebióticos buscan restaurar el equilibrio microbiano. La medicina personalizada del futuro considerará el perfil microbiano individual para desarrollar tratamientos específicos. Este campo emergente está redefiniendo nuestra comprensión de qué significa estar saludable."""
            },
            {
                "text": """Las ciudades inteligentes integran tecnología digital en infraestructura urbana para mejorar la calidad de vida, eficiencia operativa y sostenibilidad ambiental. Sensores IoT monitorizan todo desde calidad del aire hasta flujo de tráfico en tiempo real. Big data y analytics optimizan servicios públicos, reduciendo consumo energético y mejorando respuestas de emergencia. Sistemas de transporte inteligente coordinan semáforos, transporte público y servicios de ride-sharing para minimizar congestión. Redes eléctricas inteligentes integran fuentes renovables y optimizan distribución energética. Aplicaciones móviles conectan ciudadanos con servicios municipales, permitiendo reportar problemas y acceder información en tiempo real. Sin embargo, las ciudades inteligentes plantean preocupaciones sobre privacidad, vigilancia masiva y brechas digitales que podrían excluir a poblaciones vulnerables. El diseño inclusivo y la gobernanza transparente son esenciales para que estos desarrollos beneficien a todos los residentes urbanos."""
            },
            {
                "text": """La psicología del aprendizaje ha identificado principios fundamentales que optimizan la adquisición y retención de conocimiento. La práctica distribuida, espaciando sesiones de estudio a lo largo del tiempo, es más efectiva que el estudio intensivo concentrado. El testing effect demuestra que recuperar información de la memoria fortalece el aprendizaje más que la relectura pasiva. La interleaving, alternando entre diferentes tipos de problemas, mejora la transferencia de habilidades a nuevas situaciones. La elaboración, conectando nueva información con conocimiento previo, crea redes de memoria más robustas. El feedback inmediato y específico acelera la corrección de errores. Las técnicas de visualización y mapas mentales aprovechan el procesamiento visual del cerebro. La gamificación puede aumentar la motivación y engagement, especialmente en estudiantes jóvenes. Estos hallazgos están transformando metodologías educativas, desde la educación primaria hasta el entrenamiento corporativo, hacia enfoques más científicamente fundamentados."""
            }
        ]
    },
    6: {
        "id": 6,
        "title": "Velocidad de Lectura 6",
        "subtitle": "200 palabras por minuto",
        "speed_wpm": 200,
        "variants": [
            {
                "text": """El cambio climático está acelerando transformaciones ecosistémicas globales a una velocidad sin precedentes. Los glaciares se derriten más rápido de lo previsto, elevando niveles oceánicos y alterando corrientes marinas que regulan patrones climáticos regionales. Especies animales y vegetales migran hacia polos terrestres y acuáticos, modificando cadenas alimentarias establecidas durante milenios. Fenómenos meteorológicos extremos aumentan en frecuencia e intensidad: huracanes más destructivos, sequías prolongadas, inundaciones catastróficas y olas de calor letales. La acidificación oceánica por absorción excesiva de CO2 amenaza ecosistemas marinos, especialmente arrecifes coralinos que sustentan 25% de especies marinas. Agricultura enfrenta desafíos mayores con cambios precipitación, temperaturas extremas y proliferación de plagas. Ciudades costeras planifican adaptaciones costosas: diques, edificios flotantes, reubicación poblacional. Tecnologías emergentes como captura carbónica, geoingeniería solar y agricultura vertical ofrecen soluciones potenciales pero requieren implementación masiva coordinada internacionalmente."""
            },
            {
                "text": """La medicina regenerativa está desarrollando terapias revolucionarias que restauran, reemplazan, regeneran tejidos dañados mediante células madre, ingeniería tejidos, modulación molecular. Células madre pluripotentes inducidas derivan células especializadas: neuronas, cardiomiocitos, hepatocitos para reparar órganos dañados sin rechazo inmunológico. Organoides laboratorio recrean arquitectura, función órganos humanos permitiendo modelado enfermedades, pruebas farmacológicas personalizadas, comprensión desarrollo patologías. Impresión 3D biocompatible utiliza biotintas celulares construyendo estructuras vasculares complejas, parches cardíacos funcionales, cartílago articular personalizado. Terapia génica corrige defectos genéticos hereditarios mediante vectores virales modificados, sistemas entrega precisos dirigidos células objetivo específicas. Edición genética CRISPR elimina mutaciones causantes enfermedades directamente células paciente, potencialmente curando condiciones genéticas consideradas incurables."""
            },
            {
                "text": """Sostenibilidad ambiental requiere transición sistémica hacia economía circular que minimiza residuos, maximiza eficiencia recursos, regenera ecosistemas naturales mediante innovación tecnológica, política coordinada. Energías renovables alcanzaron paridad costos combustibles fósiles en la mayoría mercados globales, acelerando adopción masiva solar, eólica, hidroeléctrica. Almacenamiento energía a gran escala mediante baterías avanzadas, hidrógeno verde, almacenamiento mecánico permite integración fuentes intermitentes manteniendo estabilidad red eléctrica. Captura carbono atmosférico utiliza tecnologías directas, forestación masiva, agricultura regenerativa para revertir acumulación gases efecto invernadero. Manufactura sostenible implementa procesos producción limpia, materiales reciclables, eficiencia energética reduciendo huella ambiental industrial significativamente."""
            }
        ]
    },
    7: {
        "id": 7,
        "title": "Velocidad de Lectura 7",
        "subtitle": "220 palabras por minuto",
        "speed_wpm": 220,
        "variants": [
            {
                "text": """Nanotecnología está revolucionando medicina mediante dispositivos moleculares que operan a escala celular. Nanopartículas dirigidas transportan medicamentos directamente a células cancerosas, minimizando efectos secundarios sistémicos. Nanosensores implantados monitorean biomarcadores continuamente, detectando enfermedades antes de manifestar síntomas. Nanomateriales como grafeno y nanotubos carbono crean implantes biocompatibles más resistentes que materiales tradicionales. Nanorobots teóricos podrían reparar tejidos dañados a nivel molecular, eliminar coágulos sanguíneos, combatir infecciones localizadas. Medicina regenerativa utiliza nanofibras para crear andamios que guían crecimiento celular en órganos artificiales. Diagnósticos nanométricos detectan biomoléculas específicas con sensibilidad extraordinaria mediante cambios ópticos, eléctricos o magnéticos."""
            },
            {
                "text": """Inteligencia artificial está transformando educación mediante personalización masiva de experiencias aprendizaje. Sistemas adaptativos analizan patrones estudio individuales, identificando fortalezas, debilidades y estilos cognitivos únicos. Tutores virtuales proporcionan instrucción personalizada disponible continuamente, ajustando dificultad, ritmo y metodología según progreso estudiantil. Realidad virtual inmersiva crea entornos educativos imposibles físicamente: exploración histórica, simulaciones científicas, práctica habilidades peligrosas sin riesgos. Procesamiento lenguaje natural facilita interacciones conversacionales naturales con sistemas educativos, respondiendo preguntas complejas y proporcionando explicaciones detalladas."""
            },
            {
                "text": """Computación cuántica promete resolver problemas computacionales intratables para supercomputadoras clásicas. Qubits explotan superposición cuántica y entrelazamiento para procesar información exponencialmente más rápido que bits tradicionales. Aplicaciones incluyen criptografía cuántica inquebrantable, simulación molecular para descubrimiento farmacéutico, optimización logística compleja, inteligencia artificial avanzada. Algoritmos cuánticos como Shor factorización números grandes amenaza criptografía actual, requiriendo desarrollo urgente criptografía post-cuántica. Simulación cuántica podría revolucionar ciencia materiales, diseño catalizadores, comprensión superconductividad."""
            }
        ]
    },
    8: {
        "id": 8,
        "title": "Velocidad de Lectura 8",
        "subtitle": "250 palabras por minuto",
        "speed_wpm": 250,
        "variants": [
            {
                "text": """Biotecnología marina explora vastos recursos oceánicos para desarrollar medicamentos, materiales y procesos industriales innovadores. Organismos marinos extremófilos sobreviven condiciones imposibles: presión extrema, temperaturas bajo cero, salinidad elevada, ausencia luz solar, produciendo compuestos bioactivos únicos. Esponjas marinas sintetizan moléculas anticancerígenas potentes, corales desarrollan compuestos antiinflamatorios, bacterias abisales producen enzimas estables temperaturas extremas. Algas microbianas generan biocombustibles renovables, proteínas alternativas, pigmentos naturales, suplementos nutricionales. Acuicultura sostenible utiliza ingeniería genética para crear especies resistentes enfermedades, crecimiento rápido, adaptación climática. Biomimética estudia adaptaciones marinas: adhesivos inspirados mejillones, materiales autoregenerativos como estrellas mar, sistemas propulsión eficientes medusas. Biorremediación marina emplea microorganismos para degradar contaminantes, limpiar derrames petróleo, neutralizar metales pesados. Sin embargo, sobreexplotación recursos, contaminación oceánica, cambio climático, regulaciones internacionales complejas amenazan sostenibilidad biotecnología marina. Conservación biodiversidad marina, desarrollo sustentable, colaboración internacional son esenciales para mantener estos recursos biológicos únicos para generaciones futuras."""
            }
        ]
    },
    9: {
        "id": 9,
        "title": "Velocidad de Lectura 9",
        "subtitle": "280 palabras por minuto",
        "speed_wpm": 280,
        "variants": [
            {
                "text": """Física cuántica está revelando fenómenos fundamentales que desafían comprensión clásica realidad. Entrelazamiento cuántico permite correlaciones instantáneas partículas separadas distancias cosmológicas, violando límites relativistas información. Superposición cuántica permite partículas existir múltiples estados simultáneamente hasta medición colapsa función onda. Tunelamiento cuántico permite partículas atravesar barreras energéticas clásicamente imposibles, explicando fusión nuclear estelar, funcionamiento transistores modernos. Interpretación muchos mundos sugiere ramificación universos paralelos cada evento cuántico, implicaciones profundas para determinismo, libre albedrío, naturaleza realidad. Experimentos interferencia demuestran dualidad onda-partícula: electrones, fotones, moléculas complejas exhiben comportamiento ondulatorio cuando no observados directamente. Mecánica cuántica relativista predice antimateria, confirmada experimentalmente y utilizada medicina nuclear, tomografía PET. Cromodinámica cuántica describe fuerzas nucleares fuertes mediante quarks, gluones, confinamiento color. Teoría campo cuántico unifica mecánica cuántica relatividad especial, prediciendo creación aniquilación partículas. Sin embargo, incompatibilidad gravedad cuántica, problema medición, interpretaciones múltiples permanecen misterios fundamentales. Investigación busca teoría unificada que reconcilie cuántica y relatividad general, potencialmente revolucionando comprensión universo."""
            }
        ]
    },
    10: {
        "id": 10,
        "title": "Velocidad de Lectura 10",
        "subtitle": "300 palabras por minuto",
        "speed_wpm": 300,
        "variants": [
            {
                "text": """Transformación digital está redefiniendo fundamentalmente operaciones empresariales mediante automatización inteligente, analítica predictiva avanzada, ecosistemas digitales integrados. Inteligencia artificial procesa volúmenes datos masivos identificando patrones sutiles, tendencias emergentes, oportunidades optimización previamente indetectables análisis humano tradicional. Machine learning personaliza experiencias cliente tiempo real, adaptando recomendaciones productos, pricing dinámico, interfaces usuario según preferencias individuales. Internet cosas conecta dispositivos industriales generando telemetría continua para mantenimiento predictivo, optimización energética, calidad control automatizada. Blockchain garantiza transparencia cadenas suministro complejas, trazabilidad productos desde origen hasta consumidor final, reduciendo fraudes, errores, intermediarios costosos. Robótica colaborativa trabaja junto humanos en manufactura, almacenes, servicios, aumentando productividad manteniendo flexibilidad, creatividad humana. Computación nube proporciona escalabilidad elástica, reduciendo inversiones infraestructura tecnológica mientras mejorando colaboración global distribuida. Analítica tiempo real permite decisiones informadas basadas datos actualizados continuamente en lugar proyecciones históricas obsoletas. Sin embargo, ciberseguridad, privacidad datos, brecha habilidades digitales, resistencia cambio organizacional, inversiones tecnológicas significativas plantean obstáculos adopción exitosa transformación digital empresarial."""
            }
        ]
    }
}

# Mixed lessons combining speed reading and comprehension
MIXTAS_LESSONS = {
    1: {
        "id": 1,
        "title": "Lección Mixta 1",
        "subtitle": "150 WPM - Exploración Espacial",
        "speed_wpm": 150,
        "variants": [
            {
                "text": """La exploración espacial ha transformado nuestra comprensión del universo y nuestro lugar en él. Desde el lanzamiento del Sputnik 1 en 1957, la humanidad ha enviado sondas a todos los planetas del sistema solar, colocado telescopios en órbita y establecido una presencia permanente en la Estación Espacial Internacional. Los rovers marcianos han descubierto evidencia de que Marte una vez tuvo agua líquida en su superficie, aumentando la posibilidad de que haya existido vida. Las misiones Voyager, lanzadas en 1977, ahora viajan por el espacio interestelar llevando un disco de oro con saludos de la humanidad. Los telescopios espaciales como el Hubble y el James Webb han capturado imágenes de galaxias formadas poco después del Big Bang, revelando los secretos del universo temprano. La exploración espacial también ha generado innumerables avances tecnológicos que usamos diariamente, desde sistemas GPS hasta materiales resistentes al calor. Las misiones futuras planean establecer bases lunares permanentes y enviar humanos a Marte en las próximas décadas.""",
                "questions": [
                    {
                        "question": "¿Cuál fue el primer satélite artificial lanzado al espacio?",
                        "options": ["Apollo 11", "Sputnik 1", "Voyager 1", "Hubble"],
                        "correct_answer": 1,
                        "explanation": "El Sputnik 1 fue lanzado por la Unión Soviética en 1957, marcando el inicio de la era espacial."
                    },
                    {
                        "question": "¿Qué han descubierto los rovers en Marte?",
                        "options": ["Vida actual", "Evidencia de agua líquida pasada", "Civilizaciones antiguas", "Petróleo"],
                        "correct_answer": 1,
                        "explanation": "Los rovers marcianos han encontrado evidencia de que Marte tuvo agua líquida en el pasado."
                    },
                    {
                        "question": "¿Qué llevan las sondas Voyager en su viaje interestelar?",
                        "options": ["Robots", "Un disco de oro", "Semillas", "Banderas"],
                        "correct_answer": 1,
                        "explanation": "Las Voyager llevan un disco de oro con saludos y muestras de la cultura humana."
                    }
                ]
            }
        ]
    },
    2: {
        "id": 2,
        "title": "Lección Mixta 2",
        "subtitle": "170 WPM - Energías Renovables",
        "speed_wpm": 170,
        "variants": [
            {
                "text": """Las energías renovables están revolucionando la forma en que generamos y consumimos electricidad. La energía solar fotovoltaica ha experimentado una reducción de costos del 90% en la última década, convirtiéndose en la fuente de energía más económica en muchas regiones del mundo. Los parques eólicos, tanto terrestres como marinos, aprovechan la fuerza del viento para generar electricidad limpia y constante. La energía hidroeléctrica sigue siendo la mayor fuente de electricidad renovable a nivel mundial, mientras que tecnologías emergentes como las mareas y las olas prometen aprovechar la energía oceánica. El almacenamiento de energía mediante baterías de ion-litio y otras tecnologías está resolviendo el problema de la intermitencia de las renovables. Los edificios inteligentes integran paneles solares, sistemas de gestión energética y vehículos eléctricos para crear microrredes autosuficientes. El hidrógeno verde, producido mediante electrólisis con energía renovable, podría descarbonizar sectores difíciles como la industria pesada y el transporte marítimo. La transición hacia un sistema energético 100% renovable es técnicamente posible y económicamente viable.""",
                "questions": [
                    {
                        "question": "¿Cuánto han bajado los costos de la energía solar en la última década?",
                        "options": ["50%", "70%", "90%", "30%"],
                        "correct_answer": 2,
                        "explanation": "La energía solar fotovoltaica ha reducido sus costos en un 90% en la última década."
                    },
                    {
                        "question": "¿Cuál es actualmente la mayor fuente de electricidad renovable mundial?",
                        "options": ["Solar", "Eólica", "Hidroeléctrica", "Geotérmica"],
                        "correct_answer": 2,
                        "explanation": "La energía hidroeléctrica sigue siendo la mayor fuente de electricidad renovable globalmente."
                    },
                    {
                        "question": "¿Cómo se produce el hidrógeno verde?",
                        "options": ["Con petróleo", "Por electrólisis con energía renovable", "Con gas natural", "Por fisión nuclear"],
                        "correct_answer": 1,
                        "explanation": "El hidrógeno verde se produce mediante electrólisis del agua usando energía renovable."
                    }
                ]
            }
        ]
    },
    3: {
        "id": 3,
        "title": "Lección Mixta 3",
        "subtitle": "190 WPM - Neurociencia del Aprendizaje",
        "speed_wpm": 190,
        "variants": [
            {
                "text": """La neurociencia moderna ha revelado cómo el cerebro aprende y retiene información de manera más efectiva. La neuroplasticidad, capacidad del cerebro para reorganizarse y crear nuevas conexiones neuronales, funciona óptimamente cuando combinamos práctica espaciada con recuperación activa. El sueño juega un papel crucial en la consolidación de memorias, trasladando información del hipocampo a la corteza para almacenamiento a largo plazo. Estudios con resonancia magnética funcional muestran que el ejercicio físico aumenta el flujo sanguíneo cerebral y estimula la producción de factor neurotrófico derivado del cerebro, promoviendo el crecimiento de nuevas neuronas. La repetición espaciada, basada en la curva del olvido de Ebbinghaus, optimiza la retención al revisar material justo antes de olvidarlo. La enseñanza activa, donde los estudiantes explican conceptos a otros, activa más regiones cerebrales que el aprendizaje pasivo. La multitarea divide la atención y reduce la profundidad del procesamiento, mientras que el enfoque sostenido activa la red de modo por defecto que integra nueva información con conocimientos previos. Comprender estos mecanismos cerebrales permite diseñar estrategias de aprendizaje más efectivas y personalizadas.""",
                "questions": [
                    {
                        "question": "¿Qué papel juega el sueño en el aprendizaje?",
                        "options": ["Ninguno importante", "Consolida memorias trasladándolas al almacenamiento largo plazo", "Solo descansa el cerebro", "Borra información innecesaria"],
                        "correct_answer": 1,
                        "explanation": "El sueño consolida memorias trasladando información del hipocampo a la corteza para almacenamiento permanente."
                    },
                    {
                        "question": "¿Qué es la neuroplasticidad?",
                        "options": ["Una enfermedad cerebral", "La capacidad del cerebro de crear nuevas conexiones neuronales", "Un tipo de cirugía", "Una vitamina"],
                        "correct_answer": 1,
                        "explanation": "La neuroplasticidad es la capacidad del cerebro para reorganizarse y formar nuevas conexiones."
                    },
                    {
                        "question": "¿Cómo afecta la multitarea al aprendizaje?",
                        "options": ["Lo mejora", "No tiene efecto", "Divide la atención y reduce la profundidad del procesamiento", "Aumenta la memoria"],
                        "correct_answer": 2,
                        "explanation": "La multitarea divide la atención y reduce la profundidad con la que procesamos información."
                    }
                ]
            }
        ]
    },
    4: {
        "id": 4,
        "title": "Lección Mixta 4",
        "subtitle": "210 WPM - Economía Circular",
        "speed_wpm": 210,
        "variants": [
            {
                "text": """La economía circular propone un modelo económico regenerativo que elimina el concepto de desperdicio mediante diseño intencional. A diferencia del modelo lineal tradicional de extraer-producir-desechar, la economía circular mantiene productos, componentes y materiales en su máximo valor y utilidad constantemente. Las estrategias incluyen diseño para durabilidad y reparabilidad, modelos de negocio basados en servicios en lugar de propiedad, y sistemas de logística inversa para recuperar productos al final de su vida útil. Empresas innovadoras están implementando programas de remanufactura donde productos usados se desmontan, renuevan y vuelven a vender con garantía completa. La simbiosis industrial crea redes donde los residuos de una empresa se convierten en recursos para otra, cerrando ciclos materiales a nivel regional. Plataformas digitales facilitan mercados de segunda mano, economía colaborativa y optimización de recursos compartidos. Biomateriales y plásticos biodegradables ofrecen alternativas que regresan nutrientes al ciclo biológico. La economía circular no solo reduce impacto ambiental sino que crea nuevas oportunidades económicas, empleos locales y resiliencia ante escasez de recursos. La transición requiere colaboración entre gobiernos, empresas y consumidores para rediseñar sistemas completos.""",
                "questions": [
                    {
                        "question": "¿En qué se diferencia la economía circular del modelo lineal?",
                        "options": ["Es más rápida", "Elimina el desperdicio manteniendo materiales en uso continuo", "Es más cara", "Usa más recursos"],
                        "correct_answer": 1,
                        "explanation": "La economía circular mantiene materiales en uso constantemente, eliminando el desperdicio por diseño."
                    },
                    {
                        "question": "¿Qué es la simbiosis industrial?",
                        "options": ["Fusión de empresas", "Redes donde residuos de una empresa son recursos de otra", "Trabajo en equipo", "Competencia industrial"],
                        "correct_answer": 1,
                        "explanation": "La simbiosis industrial crea redes donde los residuos de una empresa se convierten en recursos para otra."
                    },
                    {
                        "question": "¿Qué beneficios ofrece la economía circular además de reducir impacto ambiental?",
                        "options": ["Solo beneficios ambientales", "Nuevas oportunidades económicas y empleos locales", "Reduce la calidad de productos", "Aumenta costos"],
                        "correct_answer": 1,
                        "explanation": "La economía circular crea nuevas oportunidades económicas, empleos locales y mayor resiliencia."
                    }
                ]
            }
        ]
    },
    5: {
        "id": 5,
        "title": "Lección Mixta 5",
        "subtitle": "230 WPM - Edición Genética CRISPR",
        "speed_wpm": 230,
        "variants": [
            {
                "text": """CRISPR-Cas9 ha revolucionado la edición genética al proporcionar una herramienta precisa, económica y accesible para modificar ADN. Esta tecnología, derivada del sistema inmune bacteriano, utiliza una molécula guía de ARN para dirigir la enzima Cas9 a secuencias específicas del genoma donde puede cortar y editar genes con precisión molecular. Las aplicaciones médicas incluyen terapias para enfermedades genéticas como anemia falciforme, distrofia muscular y ceguera hereditaria, con ensayos clínicos mostrando resultados prometedores. En agricultura, CRISPR desarrolla cultivos resistentes a sequías, plagas y enfermedades sin introducir genes externos, acelerando mejoramiento genético que tradicionalmente tomaba décadas. Científicos están creando órganos de cerdo humanizados para trasplantes, eliminando virus endógenos que podrían infectar receptores humanos. La edición de bases y edición prime ofrecen mayor precisión, permitiendo correcciones puntuales sin cortar la doble hélice. Sin embargo, surgen dilemas éticos sobre edición germinal hereditaria, equidad en acceso a terapias y potencial uso en mejora humana no terapéutica. Regulaciones internacionales buscan equilibrar innovación científica con salvaguardas éticas y sociales robustas.""",
                "questions": [
                    {
                        "question": "¿De dónde se deriva la tecnología CRISPR?",
                        "options": ["Sistema inmune humano", "Sistema inmune bacteriano", "Plantas", "Virus artificiales"],
                        "correct_answer": 1,
                        "explanation": "CRISPR deriva del sistema inmune bacteriano que las protege contra virus."
                    },
                    {
                        "question": "¿Qué ventaja ofrece CRISPR en agricultura?",
                        "options": ["Elimina todas las plagas", "Desarrolla cultivos resistentes sin genes externos", "Hace plantas más grandes", "Cambia el sabor"],
                        "correct_answer": 1,
                        "explanation": "CRISPR permite crear cultivos mejorados sin introducir genes de otras especies."
                    },
                    {
                        "question": "¿Qué dilemas éticos plantea CRISPR?",
                        "options": ["Ninguno", "Edición germinal hereditaria y equidad en acceso", "Solo costos económicos", "Problemas técnicos"],
                        "correct_answer": 1,
                        "explanation": "CRISPR genera debates sobre edición hereditaria, acceso equitativo y mejora humana no terapéutica."
                    }
                ]
            }
        ]
    },
    6: {
        "id": 6,
        "title": "Lección Mixta 6",
        "subtitle": "240 WPM - Psicología del Comportamiento",
        "speed_wpm": 240,
        "variants": [
            {
                "text": """La psicología del comportamiento estudia cómo factores externos e internos influyen en nuestras decisiones y acciones cotidianas. La arquitectura de elecciones, concepto popularizado por la economía conductual, demuestra que pequeños cambios en cómo se presentan opciones pueden influir significativamente en decisiones sin restringir libertad. Los sesgos cognitivos como anclaje, disponibilidad y confirmación sistemáticamente distorsionan nuestro procesamiento de información y toma de decisiones. El efecto de dotación nos hace sobrevalorar lo que poseemos, mientras que la aversión a pérdidas nos motiva más evitar pérdidas que obtener ganancias equivalentes. Hábitos se forman mediante bucles de señal-rutina-recompensa que el cerebro automatiza para eficiencia cognitiva, requiriendo esfuerzo consciente para modificarlos. La prueba social influye poderosamente: tendemos a adoptar comportamientos que percibimos como normales en nuestro grupo. Técnicas como compromiso previo, fragmentación de objetivos y refuerzo positivo inmediato aumentan probabilidad de mantener cambios conductuales deseados. Comprender estos mecanismos permite diseñar intervenciones efectivas en salud pública, educación y políticas organizacionales que promuevan comportamientos beneficiosos mientras respetan autonomía individual.""",
                "questions": [
                    {
                        "question": "¿Qué es la arquitectura de elecciones?",
                        "options": ["Diseño de edificios", "Cambios en presentación de opciones que influyen decisiones", "Estilo arquitectónico", "Software de diseño"],
                        "correct_answer": 1,
                        "explanation": "La arquitectura de elecciones usa la presentación de opciones para influir en decisiones sin restringir libertad."
                    },
                    {
                        "question": "¿Qué nos motiva más según la aversión a pérdidas?",
                        "options": ["Ganar dinero", "Evitar perder dinero", "Ambos por igual", "Ninguno"],
                        "correct_answer": 1,
                        "explanation": "La aversión a pérdidas nos hace más motivados por evitar pérdidas que por obtener ganancias equivalentes."
                    },
                    {
                        "question": "¿Cómo se forman los hábitos?",
                        "options": ["Por suerte", "Mediante bucles de señal-rutina-recompensa", "Instantáneamente", "Por genética"],
                        "correct_answer": 1,
                        "explanation": "Los hábitos se forman mediante bucles automáticos de señal-rutina-recompensa que el cerebro optimiza."
                    }
                ]
            }
        ]
    },
    7: {
        "id": 7,
        "title": "Lección Mixta 7",
        "subtitle": "250 WPM - Computación Cuántica",
        "speed_wpm": 250,
        "variants": [
            {
                "text": """Computación cuántica aprovecha principios mecánica cuántica para procesar información fundamentalmente diferente computadoras clásicas. Mientras bits clásicos almacenan cero o uno, qubits pueden existir superposición ambos estados simultáneamente, permitiendo paralelismo cuántico masivo. Entrelazamiento cuántico crea correlaciones donde estado un qubit instantáneamente afecta otro, independiente distancia, habilitando algoritmos imposibles clásicamente. Algoritmo Shor factoriza números grandes exponencialmente más rápido que mejores algoritmos clásicos, amenazando criptografía actual RSA. Algoritmo Grover acelera búsquedas bases datos no estructuradas cuadráticamente. Computadoras cuánticas podrían revolucionar descubrimiento fármacos simulando interacciones moleculares complejas, optimizar logística cadenas suministro globales, acelerar aprendizaje automático mediante clasificación cuántica. Principales desafíos incluyen decoherencia cuántica donde qubits pierden información interactuando ambiente, requiriendo temperaturas cercanas cero absoluto aislamiento extremo. Corrección errores cuánticos necesita múltiples qubits físicos por qubit lógico, limitando escalabilidad actual. IBM, Google, startups compiten desarrollar supremacía cuántica demostrando ventajas prácticas problemas reales. Algoritmos híbridos cuántico-clásicos ofrecen aplicaciones cercanas plazo mientras maduran tecnologías hardware.""",
                "questions": [
                    {
                        "question": "¿Qué diferencia fundamental tienen los qubits respecto a bits clásicos?",
                        "options": ["Son más grandes", "Pueden estar en superposición de estados", "Son más rápidos", "Usan menos energía"],
                        "correct_answer": 1,
                        "explanation": "Los qubits pueden existir en superposición de múltiples estados simultáneamente, a diferencia de bits clásicos."
                    },
                    {
                        "question": "¿Qué amenaza el algoritmo de Shor?",
                        "options": ["Redes sociales", "Criptografía RSA actual", "Videojuegos", "Navegadores web"],
                        "correct_answer": 1,
                        "explanation": "El algoritmo de Shor puede factorizar números grandes rápidamente, amenazando la seguridad de RSA."
                    },
                    {
                        "question": "¿Cuál es uno de los principales desafíos de la computación cuántica?",
                        "options": ["Alto costo", "Decoherencia cuántica que requiere temperaturas extremadamente bajas", "Falta de programadores", "Tamaño físico"],
                        "correct_answer": 1,
                        "explanation": "La decoherencia cuántica requiere mantener qubits a temperaturas cercanas al cero absoluto con aislamiento extremo."
                    }
                ]
            }
        ]
    },
    8: {
        "id": 8,
        "title": "Lección Mixta 8",
        "subtitle": "260 WPM - Microbioma Humano",
        "speed_wpm": 260,
        "variants": [
            {
                "text": """Microbioma humano comprende billones microorganismos habitando cuerpo, superando células humanas diez veces. Intestino alberga ecosistema microbiano complejo influenciando digestión, inmunidad, metabolismo, incluso comportamiento cognición. Bacterias intestinales sintetizan vitaminas esenciales, fermentan fibras produciendo ácidos grasos cadena corta que nutren células colon, modulan inflamación sistémica. Eje intestino-cerebro conecta microbiota con sistema nervioso central mediante nervio vago, neurotransmisores, moléculas señalización inmune. Disbiosis, desequilibrio microbiano, asocia enfermedades inflamatorias intestinales, obesidad, diabetes, trastornos autoinmunes, condiciones neuropsiquiátricas como depresión ansiedad. Trasplante microbiota fecal trata efectivamente infecciones Clostridium difficile refractarias, investigándose aplicaciones enfermedades metabólicas neurológicas. Dieta modula dramáticamente composición microbioma: fibras prebióticas alimentan bacterias beneficiosas, alimentos fermentados aportan probióticos vivos, dietas occidentales procesadas reducen diversidad microbiana. Antibióticos disrumpen ecosistemas microbianos requiriendo años recuperación completa, especialmente crítico desarrollo infantil. Medicina personalizada futura podría perfilar microbiomas individuales optimizar intervenciones dietéticas, probióticos diseñados, terapias dirigidas. Comprender microbioma revela humanos somos superorganismos simbióticos cuya salud depende equilibrio comunidades microbianas complejas.""",
                "questions": [
                    {
                        "question": "¿Qué es la disbiosis?",
                        "options": ["Una vitamina", "Desequilibrio en el microbioma", "Un antibiótico", "Una dieta"],
                        "correct_answer": 1,
                        "explanation": "La disbiosis es un desequilibrio en la composición del microbioma asociado con diversas enfermedades."
                    },
                    {
                        "question": "¿Cómo se conecta el microbioma intestinal con el cerebro?",
                        "options": ["No hay conexión", "Mediante el eje intestino-cerebro usando nervio vago y neurotransmisores", "Solo por la sangre", "Por ondas electromagnéticas"],
                        "correct_answer": 1,
                        "explanation": "El eje intestino-cerebro conecta microbiota con sistema nervioso mediante nervio vago y señalización química."
                    },
                    {
                        "question": "¿Qué tratamiento usa trasplante de microbiota fecal?",
                        "options": ["Gripe común", "Infecciones Clostridium difficile refractarias", "Dolor de cabeza", "Fracturas óseas"],
                        "correct_answer": 1,
                        "explanation": "El trasplante de microbiota fecal trata efectivamente infecciones de C. difficile resistentes a antibióticos."
                    }
                ]
            }
        ]
    },
    9: {
        "id": 9,
        "title": "Lección Mixta 9",
        "subtitle": "270 WPM - Arquitectura Sostenible",
        "speed_wpm": 270,
        "variants": [
            {
                "text": """Arquitectura sostenible integra principios ecológicos diseño construcción minimizando impacto ambiental maximizando eficiencia bienestar. Edificios pasivos aprovechan orientación solar, ventilación natural, masa térmica reduciendo demandas energéticas calefacción refrigeración hasta noventa por ciento. Materiales biológicos como madera laminada cruzada secuestran carbono atmosférico proporcionando alternativa baja emisiones concreto acero. Techos verdes aíslan térmicamente, gestionan aguas pluviales, mitigan islas calor urbanas, crean hábitats biodiversidad urbana. Fachadas adaptativas integran sistemas dinámicos sombreado, ventilación automatizada, células fotovoltaicas optimizando rendimiento estacional. Certificaciones LEED, BREEAM, Passivhaus establecen estándares verificables sostenibilidad abarcando energía, agua, materiales, calidad ambiental interior. Diseño regenerativo va más allá sostenibilidad buscando edificios que restauran ecosistemas, generan más energía consumen, purifican agua localmente. Biomimética aplica estrategias naturales: termiteros inspiran sistemas ventilación pasiva, hojas loto informan superficies autolimpiables, bosques guían estructuras eficientes materialmente. Prefabricación modular reduce desperdicios construcción, acorta tiempos obra, mejora control calidad. Urbanismo sostenible integra edificios eficientes con transporte público, espacios verdes, densidad apropiada, uso mixto reduciendo huella carbono ciudades globalmente.""",
                "questions": [
                    {
                        "question": "¿Cuánto pueden reducir el consumo energético los edificios pasivos?",
                        "options": ["20%", "50%", "Hasta 90%", "10%"],
                        "correct_answer": 2,
                        "explanation": "Los edificios pasivos pueden reducir las demandas energéticas hasta un 90% mediante diseño inteligente."
                    },
                    {
                        "question": "¿Qué es la biomimética en arquitectura?",
                        "options": ["Copiar edificios antiguos", "Aplicar estrategias de la naturaleza al diseño", "Usar materiales sintéticos", "Demoler edificios"],
                        "correct_answer": 1,
                        "explanation": "La biomimética aplica estrategias y principios naturales para resolver desafíos arquitectónicos."
                    },
                    {
                        "question": "¿Qué busca el diseño regenerativo?",
                        "options": ["Solo no contaminar", "Edificios que restauran ecosistemas y generan más energía de la que consumen", "Edificios más baratos", "Construcción más rápida"],
                        "correct_answer": 1,
                        "explanation": "El diseño regenerativo busca que los edificios mejoren activamente su entorno, yendo más allá de solo ser sostenibles."
                    }
                ]
            }
        ]
    },
    10: {
        "id": 10,
        "title": "Lección Mixta 10",
        "subtitle": "280 WPM - Inteligencia Artificial Ética",
        "speed_wpm": 280,
        "variants": [
            {
                "text": """Inteligencia artificial plantea desafíos éticos profundos requiriendo marcos robustos gobernanza responsable. Sesgo algorítmico perpetúa discriminaciones históricas cuando modelos entrenan datos reflejando prejuicios sociales existentes, afectando desproporcionadamente comunidades marginadas decisiones crédito, justicia criminal, contratación laboral. Transparencia explicabilidad exigen algoritmos interpretables especialmente aplicaciones alto impacto donde stakeholders merecen comprender decisiones automatizadas afectándoles. Privacidad enfrenta tensiones: sistemas requieren datos masivos entrenamiento mientras individuos demandan protección información personal, control uso datos. Autonomía decisional humana debe preservarse evitando dependencia excesiva sistemas automatizados, manteniendo humanos circuito decisiones críticas. Responsabilidad legal difusa cuando sistemas autónomos causan daños: ¿desarrolladores, usuarios, empresas, algoritmos mismos responden? Regulaciones emergentes como AI Act europeo establecen requisitos evaluación riesgo, auditorías algorítmicas, documentación técnica obligatoria. Desplazamiento laboral acelerado automatización inteligente requiere programas recapacitación, redes seguridad social robustas, posible renta básica universal. Aplicaciones militares autónomas plantean dilemas letales: armas autónomas seleccionando objetivos sin supervisión humana violan principios humanitarios. Gobernanza global AI necesita coordinación internacional estableciendo estándares éticos universales, compartiendo beneficios equitativamente, mitigando riesgos existenciales tecnologías superinteligentes futuras.""",
                "questions": [
                    {
                        "question": "¿Qué es el sesgo algorítmico?",
                        "options": ["Errores de programación", "Perpetuación de discriminaciones cuando modelos se entrenan con datos prejuiciados", "Velocidad de procesamiento", "Tipo de hardware"],
                        "correct_answer": 1,
                        "explanation": "El sesgo algorítmico perpetúa discriminaciones históricas presentes en los datos de entrenamiento."
                    },
                    {
                        "question": "¿Qué desafío presenta la responsabilidad legal en IA?",
                        "options": ["Alto costo", "Difusión de responsabilidad cuando sistemas autónomos causan daños", "Falta de programadores", "Complejidad técnica"],
                        "correct_answer": 1,
                        "explanation": "Es difícil determinar responsabilidad legal cuando sistemas autónomos causan daños."
                    },
                    {
                        "question": "¿Qué establece el AI Act europeo?",
                        "options": ["Prohibición total de IA", "Requisitos de evaluación de riesgo y auditorías algorítmicas", "Subsidios para empresas", "Impuestos a la tecnología"],
                        "correct_answer": 1,
                        "explanation": "El AI Act europeo establece requisitos de evaluación de riesgo, auditorías y documentación técnica."
                    }
                ]
            }
        ]
    }
}

def get_random_lesson_variant(lessons_dict, lesson_id):
    """Get a random text variant for a lesson"""
    if lesson_id in lessons_dict:
        lesson = lessons_dict[lesson_id]
        if 'variants' in lesson:
            variant = random.choice(lesson['variants'])
            # Create lesson data with the selected variant
            lesson_data = {
                'id': lesson['id'],
                'title': lesson['title'],
                'subtitle': lesson['subtitle'],
                'text': variant['text']
            }
            
            # Add questions if they exist (for comprehension lessons)
            if 'questions' in variant:
                lesson_data['questions'] = variant['questions']
            
            # Add speed data if it exists (for speed reading lessons)
            if 'speed_wpm' in lesson:
                lesson_data['words_per_minute'] = lesson['speed_wpm']
                # Calculate word count from text
                words = variant['text'].strip().split()
                lesson_data['word_count'] = len(words)
            
            return lesson_data
    return None

@app.route('/')
def index():
    """Main page with navigation options"""
    return render_template('index.html')

@app.route('/lecciones')
def lecciones():
    """Lessons overview page"""
    # Get basic lesson info without variants for display
    comprension_lessons = []
    for i in range(1, 11):  # Now we have 10 comprehension lessons
        if i in COMPRENSION_LESSONS:
            lesson = COMPRENSION_LESSONS[i]
            comprension_lessons.append({
                'id': lesson['id'],
                'title': lesson['title'],
                'subtitle': lesson['subtitle']
            })
    
    velocidad_lessons = []
    for i in range(1, 11):  # 10 speed reading lessons
        if i in VELOCIDAD_LESSONS:
            lesson = VELOCIDAD_LESSONS[i]
            velocidad_lessons.append({
                'id': lesson['id'],
                'title': lesson['title'],
                'subtitle': lesson['subtitle'],
                'speed_wpm': lesson['speed_wpm']
            })
    
    mixtas_lessons = []
    for i in range(1, 11):  # 10 mixed lessons
        if i in MIXTAS_LESSONS:
            lesson = MIXTAS_LESSONS[i]
            mixtas_lessons.append({
                'id': lesson['id'],
                'title': lesson['title'],
                'subtitle': lesson['subtitle'],
                'speed_wpm': lesson['speed_wpm']
            })
    
    return render_template('lecciones.html', 
                         comprension_lessons=comprension_lessons, 
                         velocidad_lessons=velocidad_lessons,
                         mixtas_lessons=mixtas_lessons)

@app.route('/comprension/<int:lesson_id>')
def comprension_lesson(lesson_id):
    """Individual comprehension lesson with randomized text"""
    lesson = get_random_lesson_variant(COMPRENSION_LESSONS, lesson_id)
    if lesson:
        return render_template('comprension_lesson.html', lesson=lesson)
    return "Lección no encontrada", 404

@app.route('/velocidad/<int:lesson_id>')
def velocidad_lesson(lesson_id):
    """Individual speed reading lesson with randomized text"""
    lesson = get_random_lesson_variant(VELOCIDAD_LESSONS, lesson_id)
    if lesson:
        # Convert lesson data to JSON for JavaScript
        lesson_json = json.dumps(lesson)
        return render_template('velocidad_lesson.html', lesson=lesson, lesson_json=lesson_json)
    return "Lección no encontrada", 404

@app.route('/mixta/<int:lesson_id>')
def mixta_lesson(lesson_id):
    """Individual mixed lesson combining speed reading and comprehension"""
    lesson = get_random_lesson_variant(MIXTAS_LESSONS, lesson_id)
    if lesson:
        # Convert lesson data to JSON for JavaScript
        lesson_json = json.dumps(lesson)
        return render_template('mixta_lesson.html', lesson=lesson, lesson_json=lesson_json)
    return "Lección no encontrada", 404

@app.route('/bibliografias')
def bibliografias():
    """Bibliography and resources page"""
    return render_template('bibliografias.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)