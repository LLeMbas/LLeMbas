"""Español (Spanish).

Keyed by the English source text, as `web/i18n/__init__.py` explains: a missing
entry renders the English. Made in 2.1.0 from the Slovak catalogue's set of
strings; `tests/test_translations.py` keeps it honest (no orphans, placeholders
kept, nothing empty).
"""

from __future__ import annotations

# What this language calls itself, as the language menus show it.
NAME = "Español"

# Dates: the month in the form a date with a day number wants, and the days, Monday first.
MONTHS = ("enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre")
DAYS = ("lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo")

MESSAGES: dict[str, str] = {
    "Currency": "Moneda",
    "Chat models": "Modelos de chat",
    "Embedding": "Embeddings",
    "Image review": "Revisión de imágenes",
    "connections": "conexiones",
    "Added to every reply, whatever its length.": "Se suma a cada respuesta, sea cual sea su longitud.",
    "Cached input": "Entrada en caché",
    "Input": "Entrada",
    "Output": "Salida",
    "Per million prompt tokens.": "Por millón de tokens de prompt.",
    "Per million the server had cached; the input price when empty.": "Por millón de tokens que el servidor tenía en caché; vacío = precio de entrada.",
    "Per million tokens of thinking; the output price when empty.": "Por millón de tokens de razonamiento; vacío = precio de salida.",
    "Per million tokens written.": "Por millón de tokens escritos.",
    "Per reply": "Por respuesta",
    "Backed up and requested. The service will restart in a moment.": "Copia de seguridad hecha y actualización solicitada. El servicio se reiniciará en un momento.",
    "It will be installed as soon as nothing is running and nobody is active.": "Se instalará en cuanto no haya nada en marcha y nadie esté activo.",
    "Approved. The device is signing in now; you can close this page.": "Aprobado. El dispositivo está iniciando sesión; puede cerrar esta página.",
    "Denied. The device was not signed in.": "Denegado. El dispositivo no ha iniciado sesión.",
    "The device did not answer.": "El dispositivo no ha respondido.",
    "This device is not linked right now.": "Este dispositivo no está vinculado en este momento.",
    "You may not sign devices in to this instance.": "No tiene permiso para conectar dispositivos a esta instancia.",
    "%H:%M on %A %-d %B": "%H:%M, %A %-d de %B",
    "Everything models remembered about you has been forgotten.": "Se ha olvidado todo lo que los modelos recordaban de usted.",
    "Nothing was deleted.": "No se ha eliminado nada.",
    "There is no such reset.": "No existe ese restablecimiento.",
    "There was nothing to delete.": "No había nada que eliminar.",
    "Type %(word)s to confirm a full reset. Nothing was deleted.": "Escriba %(word)s para confirmar un restablecimiento completo. No se ha eliminado nada.",
    "You have started over. Your account and settings are as they were.": "Ha empezado de cero. Su cuenta y sus ajustes siguen como estaban.",
    "Your chats and folders have been deleted.": "Sus chats y carpetas se han eliminado.",
    "Your password is not correct, so nothing was deleted.": "La contraseña no es correcta, así que no se ha eliminado nada.",
    "Choose at least one thing the token may do.": "Elija al menos una cosa que el token pueda hacer.",
    "Revoked.": "Revocado.",
    "Revoked. Anything using it is signed out now.": "Revocado. Todo lo que lo usaba ha cerrado sesión.",
    "You may not make API tokens.": "No tiene permiso para crear tokens de API.",
    "You may not read the audit log.": "No tiene permiso para leer el registro de auditoría.",
    "Accept work from this instance as a linked device": "Aceptar trabajo de esta instancia como dispositivo vinculado",
    "Read every account and its usage": "Leer todas las cuentas y su consumo",
    "Read the audit log": "Leer el registro de auditoría",
    "Use your models, and spend your usage": "Usar sus modelos y gastar su consumo",
    "%(n)s hours after the last message": "%(n)s horas después del último mensaje",
    "%(n)s minutes after the last message": "%(n)s minutos después del último mensaje",
    "1 hour after the last message": "1 hora después del último mensaje",
    "when you leave it": "cuando lo abandone",
    "API key": "Clave de API",
    "Base URL": "URL base",
    "Data group": "Grupo de datos",
    "Extra headers": "Cabeceras adicionales",
    "GET": "GET",
    "HTTP-Referer: https://example.org": "HTTP-Referer: https://example.org",
    "Holds one model at a time": "Mantiene un solo modelo a la vez",
    "How to ask it to unload": "Cómo pedirle que lo descargue",
    "Name": "Nombre",
    "No key set": "No hay clave configurada",
    "No unload call": "Sin llamada de descarga",
    "POST": "POST",
    "Save": "Guardar",
    'Tick this for llama-swap in front of one GPU, or anything else that unloads one model to serve another. A model here may then be its own subagent, but never send a subagent to another model on this connection: loading it would unload the model whose reply is waiting.': 'Marque esto para llama-swap delante de una sola GPU, o cualquier otra cosa que descargue un modelo para servir otro. Un modelo de aquí puede entonces ser su propio subagente, pero nunca envíe un subagente a otro modelo de esta conexión: cargarlo descargaría el modelo cuya respuesta está esperando.',
    "Unload URL": "URL de descarga",
    "disabled": "desactivada",
    "Administration": "Administración",
    "Agents": "Agentes",
    "Audio": "Audio",
    "Audit log": "Registro de auditoría",
    "Back to chats": "Volver a los chats",
    "Connections": "Conexiones",
    "Data groups": "Grupos de datos",
    "Extraction": "Extracción",
    "General": "General",
    "Image generation": "Generación de imágenes",
    "MCP servers": "Servidores MCP",
    "Models": "Modelos",
    "Prompts": "Prompts",
    "Scheduling": "Programación",
    "Suggestions": "Sugerencias",
    "Switch theme": "Cambiar tema",
    "Tools": "Herramientas",
    "Updated to %(version)s.": "Actualizado a %(version)s.",
    "Updates": "Actualizaciones",
    "Users": "Usuarios",
    "Web search": "Búsqueda web",
    "What changed": "Qué ha cambiado",
    "private network": "red privada",
    "restricted": "restringido",
    "Use default": "Usar el predeterminado",
    "edited": "editado",
    "with tools": "con herramientas",
    "Chat title request": "Solicitud de título del chat",
    "Empty, so no model is asked to name a chat. Chats are named from the first thing said in them.": "Vacío, así que no se pide a ningún modelo que ponga nombre a un chat. Los chats se nombran a partir de lo primero que se dice en ellos.",
    "Sent on its own after the first reply, not as part of any conversation.": "Se envía por separado tras la primera respuesta, no como parte de ninguna conversación.",
    "This is what the model would read back:": "Esto es lo que el modelo leería:",
    "A backstop, as it is above. The clock and the token ceiling are what normally end one.": "Una red de seguridad, como arriba. Lo que normalmente pone fin a una ejecución es el reloj y el límite de tokens.",
    "Allow agent chats": "Permitir chats de agente",
    "Allow the terminal panel": "Permitir el panel de terminal",
    "Ask another model": "Preguntar a otro modelo",
    "Asking you things": "Preguntarle a usted",
    "Auto": "Automático",
    "Close a shell after": "Cerrar un shell tras",
    'Delegate to a subagent': 'Delegar en un subagente',
    "Each is a whole generation against the same endpoint the reply that asked for it is waiting on. Past this a model is told to do the work itself rather than made to wait.": "Cada uno es una generación completa contra el mismo endpoint del que espera la respuesta que lo pidió. Por encima de este número, se indica al modelo que haga el trabajo él mismo en lugar de hacerle esperar.",
    "Fanning out across a handful of independent questions is what this is for. A reply that wants twenty has misread the tool. Questions put to other models count against this same number, so one reply cannot spend the allowance twice.": "Sirve para repartir el trabajo entre unas pocas preguntas independientes. Una respuesta que quiere veinte ha entendido mal la herramienta. Las preguntas planteadas a otros modelos cuentan contra este mismo número, así que una respuesta no puede gastar el límite dos veces.",
    'Subagents': 'Subagentes',
    "How long a question waits": "Cuánto espera una pregunta",
    'In tokens, across every round. A subagent answers one question, so this should run out well before the reply that asked does. Zero means no ceiling.': 'En tokens, en todas las rondas. Un subagente responde a una sola pregunta, así que esto debería agotarse mucho antes que la respuesta que preguntó. Cero significa sin límite.',
    "Keep a subagent's own chat afterwards": 'Conservar después el chat propio del subagente',
    "Let a model delegate": "Permitir que un modelo delegue",
    "Let people write their own answer": "Permitir que las personas escriban su propia respuesta",
    'Longest a subagent may take': 'Duración máxima de un subagente',
    'Most a subagent may write': 'Máximo que puede escribir un subagente',
    'Most subagents one reply may send': 'Máximo de subagentes por respuesta',
    "Most rounds of tool calls": "Máximo de rondas de llamadas a herramientas",
    "Most shells at once": "Máximo de shells a la vez",
    "Most shells per person": "Máximo de shells por persona",
    "Off means it is deleted once its answer has been handed over, which is what keeps this cheap to use. Turn it on to work out why one came back with something odd. Kept chats are temporary either way and are swept a day later, and neither appears in anybody's sidebar.": "Desactivado significa que se elimina en cuanto ha entregado su respuesta, que es lo que mantiene barato su uso. Actívelo para averiguar por qué alguno volvió con algo extraño. Los chats conservados son temporales en cualquier caso y se eliminan un día después, y ninguno aparece en la barra lateral de nadie.",
    "Off, nobody can start one, whatever permissions they hold.": "Desactivado, nadie puede iniciarlo, tenga los permisos que tenga.",
    "One per chat. Each keeps a shell open on the linked device, fed over its link.": "Uno por chat. Cada uno mantiene abierta una shell en el dispositivo vinculado, a través de su conexión.",
    "Open a terminal": "Abrir un terminal",
    "Run commands": "Ejecutar comandos",
    "Running at once, instance-wide": "En ejecución a la vez, en toda la instancia",
    "Save changes": "Guardar cambios",
    "Saved.": "Guardado.",
    "Seconds. After this the reply carries on without an answer and says so. At least a minute, whatever is typed here.": "Segundos. Pasado este tiempo, la respuesta continúa sin contestación y lo indica. Como mínimo un minuto, se escriba lo que se escriba aquí.",
    "Set per chat and switchable at any time. This is what each one means; the two lists below adjust them.": "Se configura por chat y se puede cambiar en cualquier momento. Esto es lo que significa cada uno; las dos listas de abajo los ajustan.",
    "Switch": "Activación",
    "The modes": "Los modos",
    "The terminal": "El terminal",
    "When a model asks a question it can offer answers to pick from, and by default a box to write something else. Turn this off if you would rather nobody typed free text into a prompt a model composed.": "Cuando un modelo hace una pregunta, puede ofrecer respuestas para elegir y, de forma predeterminada, un cuadro para escribir otra cosa. Desactívelo si prefiere que nadie escriba texto libre en un prompt redactado por un modelo.",
    "and": "y",
    "stopped": "detenido",
    "Default voice": "Voz predeterminada",
    "Encrypted at rest. Clear the field to remove it.": "Cifrada en reposo. Vacíe el campo para eliminarla.",
    "Language": "Idioma",
    "Model": "Modelo",
    "Save settings": "Guardar ajustes",
    "Speed": "Velocidad",
    "detect": "detectar",
    "off": "desactivado",
    "on": "activado",
    "%(total)s events · page %(page)s of %(pages)s": "%(total)s eventos · página %(page)s de %(pages)s",
    "A prefix: auth finds every sign-in.": "Un prefijo: auth encuentra todos los inicios de sesión.",
    "Action": "Acción",
    "Before": "Antes de",
    "Download CSV": "Descargar CSV",
    "Filter": "Filtrar",
    "From": "Desde",
    "Kept for %(days)s days.": "Se conserva %(days)s días.",
    "Kept for ever.": "Se conserva para siempre.",
    "Newer": "Más recientes",
    "Nothing matches.": "No hay coincidencias.",
    "Older": "Más antiguos",
    "Pages": "Páginas",
    "Part of an email, or an account id.": "Parte de un correo electrónico o un id de cuenta.",
    "Per page": "Por página",
    "Show": "Mostrar",
    "What": "Qué",
    "When": "Cuándo",
    "Who": "Quién",
    "Who did what, when and from where: sign-ins and failed ones, tokens and devices, every change an administrator makes, people starting over, updates. It names things and never quotes them — no chat, note or password is ever in it.": "Quién hizo qué, cuándo y desde dónde: inicios de sesión, también los fallidos, tokens y dispositivos, cada cambio que hace un administrador, personas que empiezan de cero, actualizaciones. Nombra las cosas y nunca las cita: no contiene ningún chat, nota ni contraseña.",
    "token": "token",
    "Encrypted before it is stored, and never sent back to the browser. Leave empty for endpoints that need no key.": "Se cifra antes de guardarse y nunca se devuelve al navegador. Déjelo vacío para endpoints que no necesitan clave.",
    "Local LM Studio": "LM Studio local",
    "http://localhost:1234/v1": "http://localhost:1234/v1",
    "sk-…": "sk-…",
    "Account": "Cuenta",
    "Delete": "Eliminar",
    "None": "Ninguno",
    "Plan": "Plan",
    "A connection leaves the default group by being put into another one.": "Una conexión sale del grupo predeterminado al ponerla en otro.",
    "A personal group of %(who)s.": "Un grupo personal de %(who)s.",
    "All data groups": "Todos los grupos de datos",
    "Changing it leaves this group's search keyword-only until the index is rebuilt on the Extraction page.": "Al cambiarlo, la búsqueda de este grupo será solo por palabras clave hasta que se reconstruya el índice en la página Extracción.",
    "Connections in this group": "Conexiones de este grupo",
    "Delete the data group “%(name)s”?": "¿Eliminar el grupo de datos «%(name)s»?",
    "Embedding model": "Modelo de embeddings",
    "Every provider this group's data is sent to, as the instance has it set. A person holding “Manage their own data groups” may have arranged their own differently. Speech to text and text to speech are not grouped: audio is sent and not kept.": "Cada proveedor al que se envían los datos de este grupo, tal como lo tiene configurado la instancia. Quien tenga el permiso «Gestionar sus propios grupos de datos» puede haber organizado los suyos de otra forma. La voz a texto y el texto a voz no se agrupan: el audio se envía y no se conserva.",
    "Holds": "Contiene",
    "Image reviewer": "Revisor de imágenes",
    "Nothing: no connection is in this group, and no service reads it.": "A ninguna parte: no hay ninguna conexión en este grupo y ningún servicio lo lee.",
    "Only models that can see images are listed.": "Solo se muestran los modelos que pueden ver imágenes.",
    "Services that read this group": "Servicios que leen este grupo",
    "Settings saved.": "Ajustes guardados.",
    "The embedding model is sent the full text of every document, note, skill and report it indexes, and the reviewer is sent every generated picture with its prompt. A group can name its own, so its data does not have to go to the instance's.": "Al modelo de embeddings se le envía el texto completo de cada documento, nota, habilidad e informe que indexa, y al revisor cada imagen generada junto con su prompt. Un grupo puede designar los suyos propios, para que sus datos no tengan que ir a los de la instancia.",
    "The instance's choice": "La elección de la instancia",
    "Their models read this group's data and nothing else. A connection taken out of a group goes back to the default one. Moving a connection moves no data: it starts reading the other group's.": "Sus modelos leen los datos de este grupo y nada más. Una conexión que se saca de un grupo vuelve al predeterminado. Mover una conexión no mueve ningún dato: empieza a leer los del otro grupo.",
    "There are no connections yet.": "Aún no hay conexiones.",
    "What it is for": "Para qué sirve",
    "Where this group's data goes": "Adónde van los datos de este grupo",
    "its connection is in %(group)s": "su conexión está en %(group)s",
    "%(n)s chats": "%(n)s chats",
    "%(n)s connections": "%(n)s conexiones",
    "A new group holds nothing and reads nothing until a connection is put into it. Nothing moves on its own.": "Un grupo nuevo no contiene nada ni lee nada hasta que se pone una conexión en él. Nada se mueve por sí solo.",
    "Create data group": "Crear grupo de datos",
    "Data group deleted.": "Grupo de datos eliminado.",
    "Instance groups": "Grupos de la instancia",
    "New data group name": "Nombre del nuevo grupo de datos",
    "Personal groups": "Grupos personales",
    "default": "predeterminado",
    "own embedding model": "modelo de embeddings propio",
    "own reviewer": "revisor propio",
    "Also treat as text": "Tratar también como texto",
    "Characters. Roughly four to a token, so 120,000 is about 30,000 tokens — already most of a small context window. The rest is cut and the model is told so.": "Caracteres. Aproximadamente cuatro por token, así que 120 000 son unos 30 000 tokens: ya la mayor parte de una ventana de contexto pequeña. El resto se corta y se informa al modelo.",
    "Every number here is a trade, and a large one usually breaks a request rather than being slow — the text of a whole book does not fit in a context window, and a model handed it fails the request outright rather than reading the first half.": "Cada número aquí es un compromiso, y uno grande suele hacer fallar una solicitud más que ralentizarla: el texto de un libro entero no cabe en una ventana de contexto, y un modelo que lo recibe rechaza la solicitud directamente en lugar de leer la primera mitad.",
    "Extraction is slow and happens once, at upload. Beyond this the file is still stored; only its text stops.": "La extracción es lenta y ocurre una sola vez, al subir el archivo. Por encima de esto el archivo se sigue guardando; solo se deja de extraer su texto.",
    "Hours. A file chosen in the composer and never sent is deleted once it is this old, the next time the server starts.": "Horas. Un archivo elegido en el editor de mensajes y nunca enviado se elimina, pasado este tiempo, la próxima vez que arranca el servidor.",
    "JPEG quality": "Calidad JPEG",
    "Keep abandoned uploads for": "Conservar las subidas abandonadas durante",
    "Largest upload": "Subida máxima",
    "Longest image edge": "Lado más largo de la imagen",
    "Lower this if the endpoint refuses large requests; raise it if a rebuild is slow and the far side has room.": "Redúzcalo si el endpoint rechaza solicitudes grandes; auméntelo si una reconstrucción es lenta y el otro lado tiene capacidad.",
    "Megabytes, before anything is done to it.": "Megabytes, antes de hacerle nada.",
    "None — keyword search only": "Ninguno: solo búsqueda por palabras clave",
    "Off, a scanned PDF is stored with an explanation saying why it contributes nothing — there is no OCR here. That is usually what somebody wants: the file is still attached and still downloadable.": "Desactivado, un PDF escaneado se guarda con una explicación de por qué no aporta nada: aquí no hay OCR. Normalmente es lo que se quiere: el archivo sigue adjunto y se puede descargar.",
    "Pages read from a PDF": "Páginas leídas de un PDF",
    "Pieces per request": "Fragmentos por solicitud",
    "Pixels. Images are made smaller before they are sent, because a photo from a phone is several megabytes.": "Píxeles. Las imágenes se reducen antes de enviarse, porque una foto de móvil ocupa varios megabytes.",
    "Refuse a PDF whose text cannot be read": "Rechazar un PDF cuyo texto no se pueda leer",
    "Save extraction": "Guardar extracción",
    "Save search": "Guardar búsqueda",
    "Searching by meaning": "Búsqueda por significado",
    "Text kept per file": "Texto conservado por archivo",
    "What a file may cost": "Lo que puede costar un archivo",
    "What happens to a file between the upload and the model, and how anything is found again afterwards. The two are the same pipeline: what is extracted decides what there is to search.": "Lo que le ocurre a un archivo entre la subida y el modelo, y cómo se vuelve a encontrar cualquier cosa después. Las dos cosas son el mismo proceso: lo que se extrae decide en qué se puede buscar.",
    "embeddings": "embeddings",
    "A long conversation eventually fills the model's context. When it gets close, the earlier turns are summarised and the summary is sent in their place. The messages themselves are kept and stay readable in the transcript — they simply stop being sent.": "Una conversación larga acaba llenando el contexto del modelo. Cuando se acerca al límite, los turnos anteriores se resumen y se envía el resumen en su lugar. Los mensajes en sí se conservan y siguen siendo legibles en la transcripción: simplemente dejan de enviarse.",
    "A model ends its own turn the moment it stops asking for tools — that is it saying it has what it needs, and nothing here overrides it. This is a ceiling for the case where it never says so.": "Un modelo termina su turno en cuanto deja de pedir herramientas: es su forma de decir que tiene lo que necesita, y nada de aquí lo anula. Esto es un límite para el caso en que nunca lo diga.",
    "Applied to every chat that does not have a prompt of its own. A model's prompt overrides this, and a chat's prompt overrides both — most specific wins outright rather than the three being stacked together.": "Se aplica a cada chat que no tenga un prompt propio. El prompt de un modelo anula este, y el prompt de un chat anula ambos: el más específico gana por completo, en lugar de apilarse los tres.",
    "Compact at": "Compactar al llegar a",
    "Compaction": "Compactación",
    "Default system prompt": "Prompt de sistema predeterminado",
    "Delete a temporary chat after": "Eliminar un chat temporal tras",
    "Each person then chooses for themselves, under Settings → Account: how they want to be helped, and a personality (concise, pragmatic, optimistic, funny, formal, Socratic, or their own words). It applies to every model, after the system prompt. Nothing is sent for anybody who has not chosen.": "Después cada persona elige por sí misma, en Ajustes → Cuenta, cómo quiere que se le ayude y una personalidad (concisa, pragmática, optimista, divertida, formal, socrática o con sus propias palabras). Se aplica a todos los modelos, después del prompt de sistema. No se envía nada para quien no haya elegido.",
    "Instance name": "Nombre de la instancia",
    "Instance-wide settings. These are stored in the database and take effect immediately — no restart, and they survive one.": "Ajustes de toda la instancia. Se guardan en la base de datos y se aplican de inmediato: sin reinicio, y sobreviven a uno.",
    "Interface language": "Idioma de la interfaz",
    "Leave empty to send no system prompt at all.": "Déjelo vacío para no enviar ningún prompt de sistema.",
    "Let people set custom instructions and a personality": "Permitir que las personas definan instrucciones personalizadas y una personalidad",
    "Minutes after its last message, up to 1440 (a day). 0 deletes it a minute after the person leaves it; one left open in a tab that was closed without saying so goes ten minutes after its last message.": "Minutos después de su último mensaje, hasta 1440 (un día). 0 lo elimina un minuto después de que la persona lo abandone; uno que quedó abierto en una pestaña que se cerró sin avisar desaparece diez minutos después de su último mensaje.",
    "Personalisation": "Personalización",
    "System prompt": "Prompt de sistema",
    "Temporary chats": "Chats temporales",
    "Tool calls in an ordinary chat": "Llamadas a herramientas en un chat normal",
    "What a device asked to sign in here is told it is signing in to, and what the LLeMbas CLI names this connection after. Empty is LLeMbas.": "Lo que se indica a un dispositivo que pide iniciar sesión aquí como destino de su inicio de sesión, y el nombre que la LLeMbas CLI da a esta conexión. Vacío equivale a LLeMbas.",
    "What the interface is in for anybody who has not chosen for themselves. Everyone can pick their own under Appearance in their settings, and that choice wins here.": "El idioma de la interfaz para quien no lo haya elegido. Cada persona puede elegir el suyo en Apariencia, en sus ajustes, y esa elección prevalece sobre esta.",
    "You are a helpful assistant.": "Eres un asistente útil.",
    "A model marked public is available to everyone; one that is not is available to the groups named here. Model access is separate from permissions — one says what somebody may do, the other what with.": "Un modelo marcado como público está disponible para todos; uno que no lo está, para los grupos indicados aquí. El acceso a los modelos es independiente de los permisos: uno dice qué puede hacer alguien y el otro con qué.",
    "Members": "Miembros",
    "Members keep their accounts and lose whatever this group granted them.": "Los miembros conservan sus cuentas y pierden lo que este grupo les otorgaba.",
    "Models this group unlocks": "Modelos que desbloquea este grupo",
    "Permissions this group adds": "Permisos que añade este grupo",
    "Quotas": "Cuotas",
    "Remove": "Quitar",
    "Save group": "Guardar grupo",
    "Membership is changed here, and nowhere else.": "La pertenencia se cambia aquí y en ningún otro sitio.",
    "already in the baseline": "ya en la base",
    "no opinion": "sin opinión",
    "Baseline permissions": "Permisos base",
    "New group name": "Nombre del nuevo grupo",
    "No groups yet. Everybody gets the baseline above and nothing more.": "Aún no hay grupos. Todo el mundo recibe la base de arriba y nada más.",
    "Save baseline": "Guardar base",
    "What every signed-in user can do before any group is considered. Turn something off here and grant it through a group to make it opt-in.": "Lo que puede hacer cada usuario con sesión iniciada antes de considerar ningún grupo. Desactive algo aquí y otórguelo mediante un grupo para que sea opcional.",
    "quotas": "cuotas",
    "ComfyUI": "ComfyUI",
    "Default workflow": "Flujo de trabajo predeterminado",
    "Denoise": "Denoise",
    "Height": "Alto",
    "Memory": "Memoria",
    "Model that reviews": "Modelo revisor",
    "Negative prompt": "Prompt negativo",
    "Sampler": "Sampler",
    "Scheduler": "Scheduler",
    "Steps": "Pasos",
    "Timeout (seconds)": "Tiempo de espera (segundos)",
    "Width": "Ancho",
    "Workflows": "Flujos de trabajo",
    "A server's tool names and descriptions are sent to the model as instructions, and what it returns is read back as fact. Add servers you trust, the way you would a dependency.": "Los nombres y descripciones de las herramientas de un servidor se envían al modelo como instrucciones, y lo que devuelve se lee como hechos. Añada servidores de su confianza, igual que haría con una dependencia.",
    "No servers yet. You will need the URL of an MCP endpoint that speaks streamable HTTP — local ones launched as a subprocess are not supported.": "Aún no hay servidores. Necesitará la URL de un endpoint MCP que hable HTTP transmitible (streamable HTTP); los locales lanzados como subproceso no son compatibles.",
    "- Use the GitHub tools for anything about our repositories.": "- Usa las herramientas de GitHub para cualquier cosa sobre nuestros repositorios.",
    "All servers": "Todos los servidores",
    "Availability": "Disponibilidad",
    "Available to everyone": "Disponible para todos",
    "Credential": "Credencial",
    "Discovered at the last refresh. Untick one to withhold it — a tool this server adds later is offered by default.": "Detectadas en la última actualización. Desmarque una para retenerla; una herramienta que este servidor añada más adelante se ofrece de forma predeterminada.",
    "Enabled — offered in chats": "Activado: se ofrece en los chats",
    "Endpoint URL": "URL del endpoint",
    "GitHub": "GitHub",
    "Groups with access": "Grupos con acceso",
    "Guidance": "Orientación",
    "Header or parameter name": "Nombre de la cabecera o del parámetro",
    "How it is sent": "Cómo se envía",
    "Identifier": "Identificador",
    "Ignored while the server is available to everyone.": "Se ignora mientras el servidor esté disponible para todos.",
    "May reach private and loopback addresses": "Puede acceder a direcciones privadas y de loopback",
    "Most characters to keep per call": "Máximo de caracteres que conservar por llamada",
    "No secret set": "No hay secreto configurado",
    "Position": "Posición",
    "Secret": "Secreto",
    "The server": "El servidor",
    "The streamable-HTTP endpoint itself, the one that accepts a POST. A server that answers with a redirect to somewhere else will be refused.": "El propio endpoint streamable HTTP, el que acepta un POST. Se rechazará un servidor que responda con una redirección a otro sitio.",
    "Tools it offers": "Herramientas que ofrece",
    "github": "github",
    "https://mcp.example.com/mcp": "https://mcp.example.com/mcp",
    "All models": "Todos los modelos",
    "Capabilities": "Capacidades",
    "Context length": "Longitud de contexto",
    "Default reasoning effort": "Esfuerzo de razonamiento predeterminado",
    "Description": "Descripción",
    "Display name": "Nombre visible",
    "Facts for other models": "Datos para otros modelos",
    "How many tokens this model can hold, filled in from the endpoint where it says. Leave it empty if you do not know: the context percentage and automatic compaction both stay off rather than working from a guess.": "Cuántos tokens puede contener este modelo; se rellena desde el endpoint cuando lo indica. Déjelo vacío si no lo sabe: tanto el porcentaje de contexto como la compactación automática permanecen desactivados en lugar de trabajar con una suposición.",
    "Ignored while the model is available to everyone.": "Se ignora mientras el modelo esté disponible para todos.",
    "Model image": "Imagen del modelo",
    "Never shown to a person. It goes into the list of the other models that a model sees when it is allowed to ask one of them a question, so write what would help it choose: size, what this one is good and bad at, a score you trust. Leave it empty and the description above carries that on its own.": "Nunca se muestra a una persona. Va a la lista de los demás modelos que ve un modelo cuando se le permite hacer una pregunta a uno de ellos, así que escriba lo que le ayudaría a elegir: tamaño, en qué es bueno y malo este, una puntuación de su confianza. Si lo deja vacío, la descripción de arriba cumple esa función por sí sola.",
    "PNG, JPEG, WEBP or GIF, under 2 MB. Without one, the model gets a generated badge whose colour is derived from its id.": "PNG, JPEG, WEBP o GIF, de menos de 2 MB. Sin ella, el modelo recibe una insignia generada cuyo color se deriva de su id.",
    "Parameters, quantisation, a benchmark figure, what it is bad at": "Parámetros, cuantización, una cifra de benchmark, en qué es malo",
    "Pinned — shortcut in the chat sidebar": "Fijado: acceso directo en la barra lateral del chat",
    "Presentation": "Presentación",
    "Reasoning": "Razonamiento",
    "Reasoning efforts this model accepts": "Esfuerzos de razonamiento que acepta este modelo",
    "Remove image": "Quitar imagen",
    "Shown instead of the raw id. Empty uses the id.": "Se muestra en lugar del id sin procesar. Vacío usa el id.",
    "Uncheck to restrict this model to chosen groups. Administrators always have access.": "Desmárquelo para restringir este modelo a los grupos elegidos. Los administradores siempre tienen acceso.",
    "Used by chats on this model that have no prompt of their own. A chat's own prompt overrides this; this overrides the instance prompt.": "Lo usan los chats de este modelo que no tienen un prompt propio. El prompt propio de un chat anula este; este anula el prompt de la instancia.",
    "What is this model good at?": "¿En qué es bueno este modelo?",
    "needs tools": "necesita herramientas",
    "unknown": "desconocido",
    "All connections": "Todas las conexiones",
    "Connection": "Conexión",
    "Disable": "Desactivar",
    "Enable": "Activar",
    "Make public": "Hacer público",
    "Next": "Siguiente",
    "Nothing matches that filter.": "Nada coincide con ese filtro.",
    "Previous": "Anterior",
    "Restrict": "Restringir",
    "Search models": "Buscar modelos",
    "Search models…": "Buscar modelos…",
    "Select all": "Seleccionar todo",
    "With selected:": "Con los seleccionados:",
    "pinned": "fijado",
    "Agent mode": "Modo agente",
    "Answering model": "Modelo que responde",
    "Attached files": "Archivos adjuntos",
    "Built in, and not edited here: each one states what its tool does, so it changes only when the tool does. A custom tool's description is edited on the tool's own page.": "Integradas, y no se editan aquí: cada una dice lo que hace su herramienta, así que solo cambia cuando cambia la herramienta. La descripción de una herramienta personalizada se edita en la página de esa herramienta.",
    "Length": "Longitud",
    "No models configured": "No hay modelos configurados",
    "Preamble character cap": "Límite de caracteres del preámbulo",
    "Preview": "Vista previa",
    "Prompt groups": "Grupos de prompts",
    "Prompts saved.": "Prompts guardados.",
    "Put every prompt back to its built-in wording? Everything you have edited here is lost.": "¿Devolver cada prompt a su texto integrado? Se perderá todo lo que haya editado aquí.",
    "Restore": "Restaurar",
    "Restore all defaults": "Restaurar todos los predeterminados",
    "Restore defaults": "Restaurar predeterminados",
    "The whole system message, assembled from what is in the boxes below — including changes you have not saved yet. Your own memories and skills are used, because a preview against invented ones cannot tell you whether it reads well against what is actually there.": "El mensaje de sistema completo, montado a partir de lo que hay en los campos de abajo, incluidos los cambios que aún no ha guardado. Se usan sus propias memorias y habilidades, porque una vista previa con unas inventadas no puede decirle si se lee bien frente a lo que realmente hay.",
    "This chat is": "Este chat es",
    "Tool descriptions": "Descripciones de herramientas",
    "Tools offered": "Herramientas ofrecidas",
    "Variables": "Variables",
    "empty": "vacío",
    "only in the title request": "solo en la solicitud de título",
    "A schedule that comes round faster than its chat can answer would build a backlog for ever. Past this, a run is skipped and says so on the schedule rather than joining the queue.": "Una programación que se repite más rápido de lo que su chat puede responder acumularía trabajo pendiente para siempre. Por encima de esto, una ejecución se omite y así se indica en la programación, en lugar de sumarse a la cola.",
    "Check for due work every": "Comprobar el trabajo pendiente cada",
    "Fifty schedules due at nine o'clock must not open fifty replies against one endpoint. The rest wait their turn rather than being dropped.": "Cincuenta programaciones previstas para las nueve no deben abrir cincuenta respuestas contra un mismo endpoint. El resto espera su turno en lugar de descartarse.",
    "How often it looks": "Con qué frecuencia comprueba",
    "Let scheduled work run": "Permitir que se ejecute el trabajo programado",
    "Nothing may repeat faster than": "Nada puede repetirse con más frecuencia que",
    "Refused at the point of creation, with the reason. Existing schedules over a lowered limit keep running; only new ones are refused.": "Se rechaza en el momento de crearla, con el motivo. Las programaciones existentes que superen un límite reducido siguen funcionando; solo se rechazan las nuevas.",
    "Runs at once": "Ejecuciones a la vez",
    "Schedule work": "Programar trabajo",
    "Scheduled": "Programado",
    "Schedules per person": "Programaciones por persona",
    "Seconds. A floor on how often one schedule may come round. Raise it if people are setting things to run more often than the work takes.": "Segundos. Un mínimo de la frecuencia con que puede repetirse una programación. Auméntelo si la gente programa cosas para que se ejecuten más a menudo de lo que tarda el trabajo.",
    "Seconds. This is how late a run can be, not how often anything happens: the finest a schedule can be set to is one minute, so anything under that buys nothing.": "Segundos. Esto indica cuánto puede retrasarse una ejecución, no con qué frecuencia ocurre algo: lo más fino a lo que se puede ajustar una programación es un minuto, así que cualquier valor por debajo no aporta nada.",
    "Turns that may pile up in one chat": "Turnos que pueden acumularse en un chat",
    "What it may spend": "Lo que puede gastar",
    "A ceiling — a model asking for more gets this.": "Un límite: un modelo que pide más recibe esto.",
    "API URL": "URL de la API",
    "Allow fetching addresses on this machine and this network": "Permitir obtener direcciones de esta máquina y de esta red",
    "Change only for a self-hosted Firecrawl.": "Cámbielo solo para un Firecrawl autoalojado.",
    "DuckDuckGo region": "Región de DuckDuckGo",
    "Firecrawl": "Firecrawl",
    "Instance URL": "URL de la instancia",
    "Let a model fetch a page itself": "Permitir que un modelo obtenga una página por sí mismo",
    "Lets a model look things up while it answers. It is offered as a tool the model chooses to call, so nothing changes for a question that does not need it — and it is only offered to models marked as supporting tools, because sending a tool list to one that does not fails the whole request.": "Permite a un modelo buscar información mientras responde. Se ofrece como herramienta que el modelo decide llamar, así que nada cambia para una pregunta que no la necesita, y solo se ofrece a los modelos marcados como compatibles con herramientas, porque enviar una lista de herramientas a uno que no lo es hace fallar toda la solicitud.",
    "Link": "Enlace",
    "Offer web search to models that support tools": "Ofrecer búsqueda web a los modelos que admiten herramientas",
    "Only used when SearXNG is the chosen provider. Your own instance, so no third party sees the queries.": "Solo se usa cuando SearXNG es el proveedor elegido. Su propia instancia, así que ningún tercero ve las consultas.",
    "Provider": "Proveedor",
    "Results per search": "Resultados por búsqueda",
    "Safe search": "Búsqueda segura",
    "Saving links": "Guardar enlaces",
    "SearXNG": "SearXNG",
    "Search settings saved.": "Ajustes de búsqueda guardados.",
    "Try it": "Probarlo",
    "http://127.0.0.1:8888": "http://127.0.0.1:8888",
    "https://api.firecrawl.dev": "https://api.firecrawl.dev",
    "mallorn tree": "mallorn",
    "no setup": "sin configuración",
    "wt-wt": "wt-wt",
    "Add": "Añadir",
    "Add a suggestion": "Añadir una sugerencia",
    "Delete suggestion": "Eliminar sugerencia",
    "No suggestions": "No hay sugerencias",
    "One line under the name, saying what it is for.": "Una línea bajo el nombre que dice para qué sirve.",
    "Order on the screen, lowest first.": "Orden en la pantalla, el más bajo primero.",
    "Prompt": "Prompt",
    "Sent as the first message when the card is clicked.": "Se envía como primer mensaje al hacer clic en la tarjeta.",
    "Sent as the first message. Nothing is added to it, so a prompt that needs material should ask for it.": "Se envía como primer mensaje. No se le añade nada, así que un prompt que necesite material debería pedirlo.",
    "Show this one": "Mostrar esta",
    "Summarise a document": "Resumir un documento",
    "The heading on the card.": "El título de la tarjeta.",
    "The new-chat screen shows its empty state instead.": "La pantalla de chat nuevo muestra en su lugar su estado vacío.",
    "What it is for, in one line.": "Para qué sirve, en una línea.",
    "below the cut": "bajo el corte",
    "hidden": "oculta",
    "- Check the weather rather than guessing at it.": "- Consulta el tiempo en lugar de adivinarlo.",
    "Accept: application/json": "Accept: application/json",
    "All tools": "Todas las herramientas",
    "Arguments": "Argumentos",
    "Body": "Cuerpo",
    "Dotted; a number indexes a list. Leave empty for the whole document. A path that leads nowhere gives the whole document rather than nothing.": "Con puntos; un número indexa una lista. Déjelo vacío para el documento completo. Una ruta que no lleva a ninguna parte devuelve el documento completo en lugar de nada.",
    "Headers": "Cabeceras",
    "Ignored for GET. Placeholders are escaped for JSON, so a value cannot end the string it sits in and add a field.": "Se ignora con GET. Los marcadores se escapan para JSON, así que un valor no puede cerrar la cadena en la que está y añadir un campo.",
    "Ignored while the tool is available to everyone.": "Se ignora mientras la herramienta esté disponible para todos.",
    "Leave the second unticked unless this tool points at something on your own network. It is what stops a tool being aimed at this server, a router, or a cloud metadata endpoint.": "Deje la segunda sin marcar salvo que esta herramienta apunte a algo de su propia red. Es lo que impide que una herramienta se dirija a este servidor, a un router o a un endpoint de metadatos de la nube.",
    "Look up the current weather for a city.": "Consulta el tiempo actual de una ciudad.",
    "Method": "Método",
    "Most characters to keep": "Máximo de caracteres que conservar",
    "Parameters": "Parámetros",
    "Path into the JSON": "Ruta dentro del JSON",
    "Placeholders are filled from the arguments and escaped, so a value cannot add a path segment or a query of its own. The scheme and host must be written out — they cannot come from an argument.": "Los marcadores se rellenan a partir de los argumentos y se escapan, así que un valor no puede añadir un segmento de ruta ni una consulta propia. El esquema y el host deben escribirse: no pueden venir de un argumento.",
    "Read the response as": "Leer la respuesta como",
    "Sent to the model verbatim. This is the whole basis on which it decides whether to call this tool, so say what it does and when it is the right thing to use.": "Se envía al modelo literalmente. Es toda la base sobre la que decide si llamar a esta herramienta, así que diga qué hace y cuándo es lo adecuado usarla.",
    "Shown in the transcript when the model uses it.": "Se muestra en la transcripción cuando el modelo la usa.",
    "Spent out of the context window on every call. The rest is cut off, and the model is told so.": "Se descuenta de la ventana de contexto en cada llamada. El resto se corta y se informa al modelo.",
    "The answer": "La respuesta",
    "The call": "La llamada",
    "URL": "URL",
    "Uncheck to restrict this tool to chosen groups. Administrators always have access.": "Desmárquelo para restringir esta herramienta a los grupos elegidos. Los administradores siempre tienen acceso.",
    "Weather": "Tiempo",
    "What it is": "Qué es",
    "data.items.0.title": "data.items.0.title",
    "weather": "weather",
    "Custom tools": "Herramientas personalizadas",
    "Search tools": "Buscar herramientas",
    "Search tools…": "Buscar herramientas…",
    "last call failed": "la última llamada falló",
    "%(want)s in %(label)s": "%(want)s en %(label)s",
    "An update has been requested and is waiting for the helper to pick it up. The service restarts when it does.": "Se ha solicitado una actualización y está esperando a que el ayudante la recoja. El servicio se reiniciará cuando lo haga.",
    "Applying an update": "Aplicando una actualización",
    "Automatic updates": "Actualizaciones automáticas",
    "Check every (hours)": "Comprobar cada (horas)",
    "Check for releases on a schedule and install the ones the policy allows — only when nothing is running and nobody has been active for a while, and always after a backup. Off by default.": "Buscar versiones de forma programada e instalar las que permita la política: solo cuando no haya nada en marcha y nadie haya estado activo durante un rato, y siempre después de una copia de seguridad. Desactivado de forma predeterminada.",
    "Checkout": "Checkout",
    "Commit": "Commit",
    "Every release": "Todas las versiones",
    "Every restart ends every open terminal session — a command still running on the far side is cut off. A reply being written is saved with whatever it has.": "Cada reinicio cierra todas las sesiones de terminal abiertas: un comando que aún se esté ejecutando en el otro lado se corta. Una respuesta que se esté escribiendo se guarda con lo que tenga.",
    "Fixes and features": "Correcciones y funciones",
    "Fixes only": "Solo correcciones",
    "Agent specification shared with the LLeMbas CLI: %(have)s here": "Especificación del agente compartida con la CLI de LLeMbas: %(have)s aquí",
    "Hold new replies after (minutes)": "Retener respuestas nuevas tras (minutos)",
    "Idle for (minutes)": "Inactivo durante (minutos)",
    "If it is never idle, new replies wait so the running ones can finish. 0: never hold.": "Si nunca está inactivo, las respuestas nuevas esperan para que las que están en curso puedan terminar. 0: no retener nunca.",
    "Install automatically": "Instalar automáticamente",
    "Judged on the newest release, because that is the one installed. A new major version is never installed automatically.": "Se juzga por la versión más reciente, porque es la que se instala. Una nueva versión mayor nunca se instala automáticamente.",
    "Last checked %(when)s UTC.": "Última comprobación: %(when)s UTC.",
    "Never": "Nunca",
    "New replies are held until it is done.": "Las respuestas nuevas se retienen hasta que termine.",
    "Nobody opened a page or sent anything for this long.": "Nadie ha abierto una página ni enviado nada durante este tiempo.",
    "Nothing known about the remote yet. Check it above.": "Aún no se sabe nada del remoto. Compruébelo arriba.",
    "Nothing released": "No hay nada publicado",
    "Nothing to apply": "No hay nada que aplicar",
    "Now": "Ahora",
    "Only between": "Solo entre",
    "Replies being written are saved with what they have; open terminals are cut off. A backup is taken first.": "Las respuestas que se estén escribiendo se guardan con lo que tengan; los terminales abiertos se cortan. Antes se hace una copia de seguridad.",
    "Running": "En ejecución",
    "Server time. Empty: any time.": "Hora del servidor. Vacío: a cualquier hora.",
    "Still: %(what)s.": "Pendiente: %(what)s.",
    "Files of this installation were changed by hand, and updating discards those changes. Nothing here is meant to be edited in place, so this usually means somebody was trying something out on the server.": "Alguien cambió a mano archivos de esta instalación, y actualizar descarta esos cambios. Nada de aquí está pensado para editarse in situ, así que normalmente significa que alguien estaba probando algo en el servidor.",
    "This was not installed from a git checkout — a container image, or a wheel — so there is nothing here to compare or update. Pull a new image instead.": "Esto no se instaló desde un checkout de git (es una imagen de contenedor o un wheel), así que aquí no hay nada que comparar ni actualizar. Descargue una imagen nueva en su lugar.",
    "Update now": "Actualizar ahora",
    "Update now?": "¿Actualizar ahora?",
    "Update to %(label)s when idle": "Actualizar a %(label)s cuando esté inactivo",
    "Version": "Versión",
    "Waiting to install %(label)s.": "Esperando para instalar %(label)s.",
    "Withdraw the request": "Retirar la solicitud",
    "nothing released yet": "aún no hay nada publicado",
    "uncommitted changes": "cambios sin confirmar",
    "up to date": "al día",
    "Active": "Activa",
    "An administrator bypasses every permission and every quota below.": "Un administrador omite todos los permisos y todas las cuotas de abajo.",
    "Counted from the first of the month, UTC. Recorded for every reply including one that was stopped or failed — an endpoint charges for tokens it generated whether or not anybody wanted them.": "Se cuenta desde el día uno del mes, en UTC. Se registra en cada respuesta, incluidas las detenidas o fallidas: un endpoint cobra los tokens que ha generado, los quisiera alguien o no.",
    "Changed on the group's own page.": "Se cambia en la propia página del grupo.",
    "Groups": "Grupos",
    "Images": "Imágenes",
    "In no group. They get the baseline and nothing more.": "En ningún grupo. Reciben la base y nada más.",
    "Kind": "Tipo",
    "Last used": "Último uso",
    "Limits in force": "Límites vigentes",
    "Model access is separate from permissions: a permission says what somebody may do, this says what they may do it with.": "El acceso a los modelos es independiente de los permisos: un permiso dice qué puede hacer alguien, esto dice con qué puede hacerlo.",
    "Models they can use": "Modelos que puede usar",
    "New password": "Nueva contraseña",
    "None.": "Ninguno.",
    "None. They cannot start a chat at all.": "Ninguno. No puede iniciar ningún chat.",
    "Password and removal": "Contraseña y eliminación",
    "Replies": "Respuestas",
    "Reset password": "Restablecer contraseña",
    "Revoke": "Revocar",
    "Revoke this token?": "¿Revocar este token?",
    "Role": "Rol",
    "Scopes": "Ámbitos",
    "The API tokens this account made and the LLeMbas CLIs it signed in. Each acts as this account, with only its scopes. Revoking one deletes it and signs out whatever holds it at once.": "Los tokens de API que ha creado esta cuenta y las LLeMbas CLI en las que ha iniciado sesión. Cada uno actúa como esta cuenta, solo con sus ámbitos. Revocar uno lo elimina y cierra al instante la sesión de lo que lo tenga.",
    "This month": "Este mes",
    "Tokens": "Tokens",
    "Tokens and devices": "Tokens y dispositivos",
    "Turning this off signs them out everywhere at once, rather than waiting for a cookie to expire.": "Desactivar esto cierra su sesión en todas partes a la vez, en lugar de esperar a que caduque una cookie.",
    "What this account can do": "Lo que puede hacer esta cuenta",
    "Whatever holds %(name)s is signed out at once.": "Lo que tenga %(name)s cerrará sesión al instante.",
    "device": "dispositivo",
    "linked now": "vinculado ahora",
    "never": "nunca",
    "not granted": "no concedido",
    "personal": "personal",
    "Add an account": "Añadir una cuenta",
    "Email": "Correo electrónico",
    "Password": "Contraseña",
    "Search by name or email…": "Buscar por nombre o correo electrónico…",
    "Search users": "Buscar usuarios",
    "Tokens this month": "Tokens este mes",
    "Without going through registration — useful when sign-up is closed.": "Sin pasar por el registro: útil cuando el registro está cerrado.",
    "admin": "administrador",
    "pending": "pendiente",
    "ComfyUI API format": "Formato API de ComfyUI",
    "Lowercase letters, digits, hyphens and underscores. This is what the model writes when it picks this workflow.": "Letras minúsculas, dígitos, guiones y guiones bajos. Es lo que escribe el modelo cuando elige este flujo de trabajo.",
    "Name the model uses": "Nombre que usa el modelo",
    "Offer this workflow": "Ofrecer este flujo de trabajo",
    "Photographic and slow. Best for people, interiors and product shots at 1024px.": "Fotográfico y lento. Ideal para personas, interiores y fotos de producto a 1024 px.",
    "Required.": "Obligatorio.",
    "SDXL, photographic": "SDXL, fotográfico",
    "Shown to you, in the list.": "Se le muestra a usted, en la lista.",
    "The placeholders": "Los marcadores",
    "The workflow": "El flujo de trabajo",
    "sdxl-photo": "sdxl-photo",
    "All places": "Todos los lugares",
    "No directories here.": "Aquí no hay carpetas.",
    "Not trusted on the device": "No es de confianza en el dispositivo",
    "Places on this device": "Lugares de este dispositivo",
    "The device will not open a session here.": "El dispositivo no abrirá una sesión aquí.",
    "This device offers no directories: its remote roots are empty or missing.": "Este dispositivo no ofrece carpetas: sus raíces remotas están vacías o no existen.",
    "Up a level": "Subir un nivel",
    "Sign in": "Iniciar sesión",
    "At least 8 characters.": "Al menos 8 caracteres.",
    "Nobody has claimed this instance yet. The first account becomes its administrator.": "Nadie ha reclamado todavía esta instancia. La primera cuenta será su administradora.",
    "Copy code": "Copiar código",
    "Dismiss": "Descartar",
    "Canvas": "Lienzo",
    "Opening…": "Abriendo…",
    "Cancel": "Cancelar",
    "/ for commands": "/ para comandos",
    "A temporary chat reads and changes nothing. Keep it to choose another mode.": "Un chat temporal lee y no cambia nada. Consérvelo para elegir otro modo.",
    "Always allowed here": "Siempre permitido aquí",
    "Approval mode": "Modo de aprobación",
    "Ask me about these again": "Volver a preguntarme por esto",
    "Attach": "Adjuntar",
    "Choose the directory this chat works in": "Elegir la carpeta en la que trabaja este chat",
    "Dictate a message": "Dictar un mensaje",
    "Drop to attach": "Suelte para adjuntar",
    "Fetch a page and attach its text": "Obtener una página y adjuntar su texto",
    "File": "Archivo",
    "Image": "Imagen",
    "Message": "Mensaje",
    "PDF, text, code": "PDF, texto, código",
    "Project directory": "Carpeta del proyecto",
    "Reasoning effort": "Esfuerzo de razonamiento",
    "Send": "Enviar",
    "Sent only to vision models": "Solo se envía a modelos con visión",
    "Skills": "Habilidades",
    "Edit message": "Editar mensaje",
    "Rewind and send": "Rebobinar y enviar",
    "Rewind the conversation": "Rebobinar la conversación",
    "editing": "editando",
    "Close inspector": "Cerrar inspector",
    "Request inspector": "Inspector de solicitudes",
    "Last reply": "Última respuesta",
    "None is being sent.": "No se envía ninguna.",
    "None. A model has to be marked as supporting tools, the user needs the permission, and the tool itself has to be turned on.": "Ninguna. Un modelo tiene que estar marcado como compatible con herramientas, el usuario necesita el permiso y la propia herramienta tiene que estar activada.",
    "Nothing has been answered in this chat yet.": "Todavía no se ha respondido nada en este chat.",
    "Rebuilt now against the current configuration. This is not a recording of the request that produced the last reply — if a prompt or a setting has changed since, this shows what would be sent today.": "Reconstruido ahora según la configuración actual. No es una grabación de la solicitud que produjo la última respuesta: si un prompt o un ajuste ha cambiado desde entonces, esto muestra lo que se enviaría hoy.",
    "Request body": "Cuerpo de la solicitud",
    "System message": "Mensaje de sistema",
    "This chat": "Este chat",
    "complete": "completo",
    "error": "error",
    "estimated": "estimado",
    "writing": "escribiendo",
    "Allow runs what is in the box. It is not checked against this chat's rules again — you typed it.": "Permitir ejecuta lo que hay en el cuadro. No se vuelve a comprobar con las reglas de este chat: lo ha escrito usted.",
    "Change this before it runs": "Cambiar esto antes de que se ejecute",
    "Something else": "Otra cosa",
    "The model is asking you": "El modelo le pregunta",
    "Why not, and what to do instead": "Por qué no, y qué hacer en su lugar",
    "Why not, and what to do instead…": "Por qué no, y qué hacer en su lugar…",
    "Your own answer…": "Su propia respuesta…",
    "A page to read": "Una página para leer",
    "Already in this chat": "Ya en este chat",
    "Fetch this page": "Obtener esta página",
    "Background job": "Tarea en segundo plano",
    "Continue": "Continuar",
    "Continue from where it stopped": "Continuar desde donde se detuvo",
    "Copy message": "Copiar mensaje",
    "Discard": "Descartar",
    "Discard this message?": "¿Descartar este mensaje?",
    "Edit and retry from here": "Editar y reintentar desde aquí",
    "Files the device changed are not undone": "Los archivos que el dispositivo cambió no se deshacen",
    "Read this reply aloud": "Leer esta respuesta en voz alta",
    "Regenerate reply": "Regenerar respuesta",
    "Send now": "Enviar ahora",
    "Thinking": "Pensando",
    "Typed in the terminal on the device; this chat shows the same session": "Escrito en el terminal del dispositivo; este chat muestra la misma sesión",
    "Written by": "Escrito por",
    "in the terminal": "en el terminal",
    "Choose a model": "Elegir un modelo",
    "Context window": "Ventana de contexto",
    "Filter models": "Filtrar modelos",
    "Filter models…": "Filtrar modelos…",
    "In another data group than this chat (%(group)s). Start a new chat to use them:": "En otro grupo de datos distinto del de este chat (%(group)s). Inicie un chat nuevo para usarlos:",
    "Loaded": "Cargado",
    "Loading": "Cargando",
    "No model matches that.": "Ningún modelo coincide.",
    "Sees images": "Ve imágenes",
    "Carry it out": "Llevarlo a cabo",
    "Switches to Edit — commands still ask.": "Cambia al modo Edit; los comandos siguen preguntando.",
    "What was found": "Lo que se ha encontrado",
    "Auto: copy": "Auto: copiar",
    "Auto: off": "Auto: nada",
    "Auto: send": "Auto: enviar",
    "Close terminal": "Cerrar terminal",
    "Connecting…": "Conectando…",
    "Copy the last command and its output": "Copiar el último comando y su salida",
    "Put the last command and its output into the message box": "Poner el último comando y su salida en el cuadro de mensaje",
    "Resize the terminal": "Cambiar el tamaño del terminal",
    "Send to chat": "Enviar al chat",
    "Terminal": "Terminal",
    "What to do when a command finishes": "Qué hacer cuando termina un comando",
    "What to do with each command you run": "Qué hacer con cada comando que ejecute",
    "the device": "el dispositivo",
    "Carried on after the instance restarted": "Continuado tras reiniciarse la instancia",
    "These are no longer sent to the model; a summary of them goes instead. They are kept here so nothing is lost.": "Estos ya no se envían al modelo; en su lugar va un resumen de ellos. Se conservan aquí para que no se pierda nada.",
    "No output.": "Sin salida.",
    "Nothing was found.": "No se ha encontrado nada.",
    "Show the whole change": "Mostrar el cambio completo",
    "The generated image": "La imagen generada",
    "edited by you": "editado por usted",
    "failed": "falló",
    "Compacted": "Compactado",
    "Earlier turns are summarised. They are still in the transcript; they just stop being sent.": "Los turnos anteriores están resumidos. Siguen en la transcripción; simplemente dejan de enviarse.",
    "In the window now": "Ahora en la ventana",
    "Of which sent": "De ello, enviado",
    "Of which written": "De ello, escrito",
    "Spent in total": "Gastado en total",
    "Window size": "Tamaño de la ventana",
    "Chat": "Chat",
    "Chat settings": "Ajustes del chat",
    "Compact": "Compactar",
    "Inspect this chat": "Inspeccionar este chat",
    "Keep this chat": "Conservar este chat",
    "Leave a field empty to let the provider decide. Values outside the allowed range are ignored rather than clamped.": "Deje un campo vacío para que decida el proveedor. Los valores fuera del rango permitido se ignoran en lugar de ajustarse al límite.",
    "Makes it an ordinary chat that can save. Otherwise it is deleted %(after)s.": "Lo convierte en un chat normal que puede guardar. De lo contrario, se eliminará %(after)s.",
    "Max tokens": "Máximo de tokens",
    "No models available": "No hay modelos disponibles",
    "Open a shell on %(device)s": "Abrir un shell en %(device)s",
    "Rename chat": "Renombrar chat",
    "Start a temporary chat: not listed, saves nothing, and deleted %(after)s.": "Iniciar un chat temporal: no aparece en la lista, no guarda nada y se eliminará %(after)s.",
    "Starting a temporary chat. Click to go back to a normal one.": "Iniciando un chat temporal. Haga clic para volver a uno normal.",
    "Summarise the earlier turns so they stop costing context": "Resumir los turnos anteriores para que dejen de ocupar contexto",
    "Temperature": "Temperatura",
    "Temporary chat": "Chat temporal",
    "Temporary · read-only": "Temporal · solo lectura",
    "Top-p": "Top-p",
    "What would you ask?": "¿Qué quiere preguntar?",
    "Windows": "Ventanas",
    "device missing": "falta el dispositivo",
    "A program on another machine is asking to use this instance as you.": "Un programa de otra máquina solicita usar esta instancia en su nombre.",
    "Approve": "Aprobar",
    "Asked from": "Solicitado desde",
    "Back to your settings": "Volver a sus ajustes",
    "Deny": "Denegar",
    "Device": "Dispositivo",
    "It may": "Puede",
    "Machine": "Máquina",
    "Program": "Programa",
    "Sign in a device": "Iniciar sesión en un dispositivo",
    "That code is not waiting for anybody. It may have expired — codes last ten minutes — or been used already.": "Ese código no está esperando a nadie. Puede que haya caducado (los códigos duran diez minutos) o que ya se haya usado.",
    "The code the device shows": "El código que muestra el dispositivo",
    "Your account may not sign devices in. Ask an administrator for the “Use the API” permission.": "Su cuenta no puede iniciar sesión en dispositivos. Pida a un administrador el permiso «Usar la API».",
    "A folder inside another inherits its system prompt where it has none of its own.": "Una carpeta dentro de otra hereda el prompt de sistema de esta cuando no tiene uno propio.",
    "A folder set to one kind shows on only that side of the sidebar's switch, and opens the new-chat screen already on that fork.": "Una carpeta configurada para un tipo solo aparece en ese lado del selector de la barra lateral, y abre la pantalla de chat nuevo ya en esa rama.",
    "Agent chat": "Chat de agente",
    "Folder name": "Nombre de la carpeta",
    "For you, not for any model. It is never sent anywhere.": "Para usted, no para ningún modelo. Nunca se envía a ninguna parte.",
    "Inside": "Dentro de",
    "Leave empty to fall through to the model's prompt, then the instance's.": "Déjelo vacío para recurrir al prompt del modelo y, después, al de la instancia.",
    "No opinion": "Sin preferencia",
    "Nothing — a folder at the top": "Ninguna: una carpeta de nivel superior",
    "Precedence, not concatenation: chat, then folder, then model, then instance. The most specific one wins outright.": "Precedencia, no concatenación: chat, luego carpeta, luego modelo, luego instancia. El más específico gana por completo.",
    "Starting values: copied onto a chat when it is created, and the chat's own from then on. Anything chosen on the new-chat screen wins over these.": "Valores iniciales que se copian en un chat al crearlo y que desde entonces son suyos. Lo que se elija en la pantalla de chat nuevo prevalece sobre ellos.",
    "Used by every chat in this folder, and by folders nested inside it, unless the chat has a prompt of its own. Read each time a reply is built rather than copied when a chat is made, so editing this reaches the chats already here.": "Lo usan todos los chats de esta carpeta, y las carpetas anidadas en ella, salvo que el chat tenga un prompt propio. Se lee cada vez que se construye una respuesta en lugar de copiarse al crear un chat, así que editarlo afecta a los chats que ya están aquí.",
    "What a new chat starts as": "Cómo empieza un chat nuevo",
    "What this folder is for.": "Para qué es esta carpeta.",
    "Library": "Biblioteca",
    "Try again": "Reintentar",
    "Delete chat": "Eliminar chat",
    "New reply": "Nueva respuesta",
    "Delete folder": "Eliminar carpeta",
    "Empty": "Vacía",
    "Folder settings": "Ajustes de la carpeta",
    "New chat here": "Nuevo chat aquí",
    "New chat in this folder": "Nuevo chat en esta carpeta",
    "Rename folder": "Renombrar carpeta",
    "New folder": "Nueva carpeta",
    "Close sidebar": "Cerrar barra lateral",
    "Toggle sidebar": "Mostrar u ocultar la barra lateral",
    "Which chats to show": "Qué chats mostrar",
    "Endpoint default": "Predeterminado del endpoint",
    "Admin settings": "Ajustes de administración",
    "Chats": "Chats",
    "Install as an app": "Instalar como aplicación",
    "Sign out": "Cerrar sesión",
    "At": "A las",
    "Check whether the build is passing and summarise anything that broke since last week.": "Comprueba si la compilación pasa y resume todo lo que se haya roto desde la semana pasada.",
    "Days of the month, if you want it narrower. Optional.": "Días del mes, si quiere acotarlo más. Opcional.",
    "Every so often": "Cada cierto tiempo",
    "Leave all of them unticked for every day.": "Déjelos todos sin marcar para todos los días.",
    "Monday build check": "Comprobación de la compilación del lunes",
    "Number of runs. Leave it at 0 to keep going until you stop it.": "Número de ejecuciones. Déjelo en 0 para que continúe hasta que usted lo detenga.",
    "On particular days": "En días concretos",
    "On these days": "Estos días",
    "Once": "Una vez",
    "One or more times, separated by commas. These are wall-clock times: 09:00 stays 09:00 when the clocks change.": "Una o más horas, separadas por comas. Son horas de reloj: las 09:00 siguen siendo las 09:00 cuando cambia la hora.",
    "Only on these dates": "Solo en estas fechas",
    "Optional. Nothing runs after this date.": "Opcional. No se ejecuta nada después de esta fecha.",
    "Or stop on": "O detener el",
    "Repeat every": "Repetir cada",
    "Starting": "A partir de",
    "Stop after": "Detener tras",
    "What should happen": "Qué debe ocurrir",
    "What this appears as in the list.": "Cómo aparece en la lista.",
    "Written for a model that will read it with no conversation around it, so say the whole thing. Nobody will be there to answer a question about it.": "Se escribe para un modelo que lo leerá sin ninguna conversación alrededor, así que dígalo todo. No habrá nadie para responder a una pregunta sobre ello.",
    "Run it now without using up the next scheduled run": "Ejecutarla ahora sin gastar la siguiente ejecución programada",
    "This chat belonged to a schedule that has been removed. It is kept as a record of what was done.": "Este chat pertenecía a una programación que se ha eliminado. Se conserva como registro de lo que se hizo.",
    "Nothing scheduled": "Nada programado",
    "Set something to run later — a daily summary, a check every Monday morning, a reminder in an hour.": "Programe algo para más tarde: un resumen diario, una comprobación cada lunes por la mañana, un recordatorio dentro de una hora.",
    "Work that runs on its own, whether or not you are here. Each one has its own chat, and replies into it every time it comes round.": "Trabajo que se ejecuta por sí solo, esté usted o no. Cada uno tiene su propio chat y responde en él cada vez que le toca.",
    "files a report": "archiva un informe",
    "set up for you": "configurado para usted",
    "Every Monday morning, check whether the build is passing and write me a report.": "Cada lunes por la mañana, comprueba si la compilación pasa y escríbeme un informe.",
    "Say it in your own words": "Dígalo con sus propias palabras",
    "%(name)s loses access at once, and has to log in again.": "%(name)s pierde el acceso al instante y tendrá que volver a iniciar sesión.",
    "A group of your own, for keeping one provider away from the rest of your data. Nobody else can see it.": "Un grupo propio, para mantener a un proveedor alejado del resto de sus datos. Nadie más puede verlo.",
    "A register, not a character: how answers sound, never what they say.": "Un registro, no un personaje: cómo suenan las respuestas, nunca lo que dicen.",
    "A reply, a filed report or a scheduled run arriving while you are looking at something else. In the page always; from the browser as well if you allow it here.": "Una respuesta, un informe archivado o una ejecución programada que llega mientras usted mira otra cosa. En la página, siempre; también desde el navegador si lo permite aquí.",
    "API tokens": "Tokens de API",
    "Add one": "Añadir uno",
    "Available to you": "Disponibles para usted",
    "Change password": "Cambiar contraseña",
    "Checking what this browser allows…": "Comprobando lo que permite este navegador…",
    "Confirm new password": "Confirmar la nueva contraseña",
    "Connect a machine": "Conectar una máquina",
    "Create": "Crear",
    "Current password": "Contraseña actual",
    "Custom instructions": "Instrucciones personalizadas",
    "Data": "Datos",
    "Default": "Predeterminado",
    "Default model": "Modelo predeterminado",
    "Delete all chats": "Eliminar todos los chats",
    "Delete all chats?": "¿Eliminar todos los chats?",
    "Delete this": "Eliminar esto",
    "Delete your own data and begin again. None of this can be undone, and nothing here touches anybody else's data. Your account, password and settings stay as they are.": "Elimine sus propios datos y empiece de nuevo. Nada de esto se puede deshacer, y nada de aquí afecta a los datos de nadie más. Su cuenta, contraseña y ajustes se quedan como están.",
    "Dictation": "Dictado",
    "Every chat you own — archived, temporary and scheduled ones too — with its files, and your folders. A schedule that posts into a chat stops, since its chat is gone.": "Cada chat suyo (también los archivados, temporales y programados) con sus archivos, y sus carpetas. Una programación que publica en un chat se detiene, ya que su chat desaparece.",
    "Expires": "Caduca",
    "Follow the instance (%(group)s)": "Seguir a la instancia (%(group)s)",
    "For a script or a program of your own: send one as Authorization: Bearer to /v1 on this instance, an OpenAI-compatible API over your models. The value is shown once, when it is made.": "Para un script o un programa propio: envíelo como Authorization: Bearer a /v1 en esta instancia, una API compatible con OpenAI sobre sus modelos. El valor se muestra una sola vez, al crearlo.",
    "Forget": "Olvidar",
    "Forget everything models remember": "Olvidar todo lo que recuerdan los modelos",
    "Forget everything?": "¿Olvidarlo todo?",
    "Forget this": "Olvidar esto",
    "Forget this?": "¿Olvidar esto?",
    "Full reset": "Restablecimiento completo",
    "How you want to be helped, and in what voice. It goes to every model after the system prompt, here and in the LLeMbas CLI signed in as you. Leave both empty to send nothing.": "Cómo quiere que se le ayude y con qué voz. Se envía a todos los modelos después del prompt de sistema, aquí y en la LLeMbas CLI con su sesión iniciada. Deje ambos vacíos para no enviar nada.",
    "In 30 days": "Dentro de 30 días",
    "In 90 days": "Dentro de 90 días",
    "In a year": "Dentro de un año",
    "In my own words": "Con mis propias palabras",
    "In the order an administrator arranged them.": "En el orden que estableció un administrador.",
    "Install the LLeMbas CLI on it:": "Instale en ella la LLeMbas CLI:",
    "Installing needs a secure connection — HTTPS with a certificate this device trusts, or localhost — and some browsers never offer it. On iOS, use Share → Add to Home Screen.": "La instalación necesita una conexión segura (HTTPS con un certificado en el que confíe este dispositivo, o localhost), y algunos navegadores nunca la ofrecen. En iOS, use Compartir → Añadir a pantalla de inicio.",
    "It dials out to this instance; nothing on your machine listens. It decides which directories and modes remote work may use, whatever is asked here.": "Se conecta ella misma a esta instancia; nada escucha en su máquina. Es ella la que decide qué carpetas y modos puede usar el trabajo remoto, se pida lo que se pida aquí.",
    "Kept per browser, because the permission is. Nothing is shown while you are looking at the page — the toast is there for that.": "Se guarda por navegador, porque así funciona el permiso. No se muestra nada mientras mira la página: para eso está el aviso emergente.",
    "Leave empty to use the instance default.": "Déjelo vacío para usar el valor predeterminado de la instancia.",
    "Make a token": "Crear un token",
    "No models are available to you yet.": "Todavía no tiene ningún modelo disponible.",
    "Nothing to delete.": "No hay nada que eliminar.",
    "Nothing yet. A model with the memory tool adds to this when you tell it something worth keeping.": "Todavía nada. Un modelo con la herramienta de memoria añade algo aquí cuando usted le cuenta algo que vale la pena conservar.",
    "Notifications": "Notificaciones",
    "Only replies that arrive while you are looking at the chat.": "Solo las respuestas que llegan mientras mira el chat.",
    "Overrides what the administrator chose, for you only.": "Anula lo que eligió el administrador, solo para usted.",
    "Personality": "Personalidad",
    "Prefers metric units and a 24-hour clock.": "Prefiere unidades métricas y el reloj de 24 horas.",
    "RESET": "ELIMINAR",
    "Read each reply aloud as it finishes": "Leer cada respuesta en voz alta al terminar",
    "Reading replies aloud": "Lectura de respuestas en voz alta",
    "Reads: %(group)s": "Lee: %(group)s",
    "Remember": "Recordar",
    "Runs in its own window, without browser chrome. Everything still comes from your server — there is no offline mode beyond a page saying so.": "Se ejecuta en su propia ventana, sin la interfaz del navegador. Todo sigue viniendo de su servidor: no hay modo sin conexión más allá de una página que lo indica.",
    "Save audio preferences": "Guardar preferencias de audio",
    "Saved to this browser and to your account, so it follows you.": "Se guarda en este navegador y en su cuenta, así que le acompaña.",
    "Session": "Sesión",
    "Set by the administrator. Changing it for yourself needs the permission to manage your own data groups.": "Lo establece el administrador. Para cambiarlo para usted necesita el permiso de gestionar sus propios grupos de datos.",
    "Settings sections": "Secciones de ajustes",
    "Sign a device in": "Iniciar sesión en un dispositivo",
    "Sign it in to this instance, and approve the code it shows here:": "Inicie sesión en esta instancia desde ella y apruebe aquí el código que muestre:",
    "Sign this device out?": "¿Cerrar la sesión de este dispositivo?",
    "Something worth remembering": "Algo que vale la pena recordar",
    "Start over": "Empezar de cero",
    "Start over completely?": "¿Empezar completamente de cero?",
    "That is not a timezone this server knows about.": "Esa no es una zona horaria que conozca este servidor.",
    "The code the device shows. You see what it asks for before anything is approved.": "El código que muestra el dispositivo. Verá lo que solicita antes de aprobar nada.",
    "The interface only. Models answer in the language you write to them in, whatever this says.": "Solo la interfaz. Los modelos responden en el idioma en el que usted les escribe, diga lo que diga esto.",
    "The microphone needs HTTPS or localhost — browsers do not grant it over plain HTTP.": "El micrófono necesita HTTPS o localhost: los navegadores no lo permiten por HTTP simple.",
    "Theme": "Tema",
    "This deletes %(what)s. It cannot be undone.": "Esto elimina %(what)s. No se puede deshacer.",
    "Timezone": "Zona horaria",
    "To run agent chats on it from here, allow it in its config (~/.config/lembas/config.yaml) and start the service:": "Para ejecutar chats de agente en ella desde aquí, permítalo en su configuración (~/.config/lembas/config.yaml) e inicie el servicio:",
    "Turn on notifications": "Activar notificaciones",
    "Type %(word)s to confirm": "Escriba %(word)s para confirmar",
    "Use the instance default": "Usar el valor predeterminado de la instancia",
    "Used when the personality is “In my own words”.": "Se usa cuando la personalidad es «Con mis propias palabras».",
    "Voice": "Voz",
    "What a new chat starts with. Existing chats keep their model.": "Con qué empieza un chat nuevo. Los chats existentes mantienen su modelo.",
    "What should a model know about you, and how should it answer?": "¿Qué debería saber un modelo sobre usted y cómo debería responder?",
    "What this memory says": "Qué dice esta memoria",
    "What time a model is told it is, and the zone anything you schedule runs in. Leave it unset to follow the server.": "Qué hora se le dice a un modelo que es, y la zona en la que se ejecuta todo lo que programe. Déjelo sin definir para seguir al servidor.",
    "What you can do": "Lo que puede hacer",
    "What you see the interface in. Saved to your account rather than to this browser, so it follows you — and it overrides whatever the instance is set to.": "El idioma en que ve la interfaz. Se guarda en su cuenta y no en este navegador, así que le acompaña, y prevalece sobre lo que tenga configurado la instancia.",
    "Which group each connection reads": "Qué grupo lee cada conexión",
    "Your choice applies to you alone. Following the instance keeps up with whatever the administrator sets. Moving a connection moves no data: from then on it reads the other group, and your chats on it that were started in the old group can no longer use it.": "Su elección solo se aplica a usted. Seguir a la instancia mantiene lo que configure el administrador. Mover una conexión no mueve ningún dato: a partir de entonces lee el otro grupo, y sus chats en ella que se iniciaron en el grupo anterior ya no pueden usarla.",
    "Your data groups": "Sus grupos de datos",
    "Your memories, and what each model has made of you — the two lists on the Memory tab.": "Sus memorias, y lo que cada modelo ha deducido de usted: las dos listas de la pestaña Memoria.",
    "Your own words": "Sus propias palabras",
    "Your password": "Su contraseña",
    "Your settings": "Sus ajustes",
    "Your timezone": "Su zona horaria",
    "chats": "chats",
    "expired": "caducado",
    "expires %(when)s": "caduca %(when)s",
    "folders": "carpetas",
    "last used %(when)s": "último uso %(when)s",
    "memories": "memorias",
    "messages": "mensajes",
    "never used": "nunca usado",
    "nothing": "nada",
    "remembered": "recordado",
    "revoked": "revocado",
    "schedules": "programaciones",
    "yours": "suyo",
    "Copy it now. It is shown this once and cannot be shown again; if it is lost, revoke it and make another.": "Cópielo ahora. Se muestra esta única vez y no se puede volver a mostrar; si se pierde, revóquelo y cree otro.",
    "Done": "Hecho",
    "Send it as Authorization: Bearer … to /v1 on this instance.": "Envíelo como Authorization: Bearer … a /v1 en esta instancia.",
    "Token": "Token",
    "Your new token": "Su nuevo token",
    "No expiry": "Sin caducidad",
    "A panel beside an agent chat holding an interactive shell on the linked device, when the device allows it (remote.terminal: true). What somebody types there is theirs: the modes govern the model, not the person at the keyboard. The model cannot see the panel; sending it something is a button they press.": "Un panel junto a un chat de agente con una shell interactiva en el dispositivo vinculado, si el dispositivo lo permite (remote.terminal: true). Lo que alguien escribe ahí es suyo: los modos rigen al modelo, no a la persona al teclado. El modelo no ve el panel; enviarle algo es un botón que se pulsa.",
    "An agent chat runs on a linked LLeMbas CLI: the CLI on somebody's machine does the work, under its own limits (its remote: roots and modes), and this instance shows it and passes on what is typed here. Nothing runs on this server. What you decide here is whether the feature exists, how long an approval waits, and the terminal panel.": "Un chat de agente se ejecuta en un LLeMbas CLI vinculado: el CLI en el equipo de alguien hace el trabajo, dentro de sus propios límites (sus raíces remote: y sus modos), y esta instancia lo muestra y le transmite lo que se escribe aquí. En este servidor no se ejecuta nada. Aquí decide si la función existe, cuánto espera una aprobación y lo relativo al panel de terminal.",
    "People also need the permission “%(permission)s”.": "También se necesita el permiso «%(permission)s».",
    "Shells open right now: %(n)s": "Shells abiertas ahora: %(n)s",
    "This device's LLeMbas CLI is too old to list its directories. Type the path below.": "El LLeMbas CLI de este dispositivo es demasiado antiguo para listar sus carpetas. Escriba la ruta abajo.",
}

# --- 2.2.0: the strings added in 2.2.0 ---------------------------------------------------------
MESSAGES.update(
    {
        "1 model": "1 modelo",
        "%(n)s models": "modelos: %(n)s",
        "Test & refresh": "Probar y actualizar",
        "Currently <code>%(masked)s</code>. Leave the dots alone to keep it, or clear the field to remove the key entirely.": "Actualmente <code>%(masked)s</code>. Deje los puntos como están para conservarla, o vacíe el campo para eliminar la clave por completo.",
        "No key is stored for this endpoint.": "No hay ninguna clave guardada para este endpoint.",
        "Only used by image generation's Preserve VRAM, to free this endpoint's memory while ComfyUI works. llama-swap answers <code>GET /unload</code>. Leave it empty for anything on another machine — its memory is not the memory being freed, and it would be an unexplained request.": "Solo la usa la opción Ahorrar VRAM de la generación de imágenes, para liberar la memoria de este endpoint mientras trabaja ComfyUI. llama-swap responde a <code>GET /unload</code>. Déjela vacía para cualquier cosa en otra máquina: su memoria no es la que se libera, y sería una solicitud sin explicación.",
        "One <code>Name: value</code> per line, sent with every request to this endpoint. OpenRouter reads <code>HTTP-Referer</code> and <code>X-Title</code> and attributes your usage with them. Leave it empty unless an endpoint has asked for something.": "Un <code>Name: value</code> por línea, enviado con cada solicitud a este endpoint. OpenRouter lee <code>HTTP-Referer</code> y <code>X-Title</code> y atribuye su consumo con ellos. Déjelo vacío salvo que un endpoint haya pedido algo.",
        "Last checked %(when)s UTC": "Última comprobación: %(when)s UTC",
        "Never checked": "Nunca comprobado",
        "Delete the connection “%(name)s”? Existing chats keep their history.": "¿Eliminar la conexión «%(name)s»? Los chats existentes conservan su historial.",
        "Groups & permissions": "Grupos y permisos",
        "1 tool": "1 herramienta",
        "%(n)s tools": "herramientas: %(n)s",
        "Edit": "Editar",
        "Put the built-in wording back in this box? Your edit is lost, but nothing is saved until you press Save settings.": "¿Devolver el texto integrado a este cuadro? Su edición se pierde, pero no se guarda nada hasta que pulse Guardar ajustes.",
        "— only appears when %(names)s has something in it.": "— solo aparece cuando %(names)s tiene algo.",
        "Leave the box empty to leave this out of the prompt entirely.": "Deje el cuadro vacío para dejar esto fuera del prompt por completo.",
        "The preamble is %(chars)s characters and the cap is %(limit)s. Everything past the cap is cut off before it reaches the model.": "El preámbulo tiene %(chars)s caracteres y el límite es %(limit)s. Todo lo que pasa del límite se corta antes de llegar al modelo.",
        "%(chars)s of %(limit)s characters before the authored prompt.": "%(chars)s de %(limit)s caracteres antes del prompt redactado.",
        "The instance prompt is shown below the line; a model or chat prompt would replace it, never stack with it.": "El prompt de la instancia se muestra bajo la línea; el prompt de un modelo o de un chat lo sustituiría, nunca se apilaría con él.",
        "No instance prompt is set, so nothing follows the preamble.": "No hay prompt de instancia, así que nada sigue al preámbulo.",
        "%(name)s answered.": "%(name)s ha respondido.",
        "People also need the permission “%(permission)s” and a linked LLeMbas CLI (Settings → Devices).": "También se necesita el permiso «%(permission)s» y una LLeMbas CLI vinculada (Ajustes → Dispositivos).",
        "Seconds with nobody watching <em>and</em> nothing typed. Closing the panel does not end the session — a build carries on and is still there on the way back — so this is what eventually ends one.": "Segundos sin nadie mirando <em>y</em> sin nada escrito. Cerrar el panel no termina la sesión (una compilación continúa y sigue ahí al volver), así que esto es lo que acaba terminándola.",
        "<strong>Asking another model a question uses the same switch and the same allowance below</strong>, because it costs the same thing: one reply setting another reply going. Which people may do it is a separate permission — <strong>%(permission)s</strong> — and which models may is a switch on each model's own page.": "<strong>Preguntar a otro modelo usa la misma activación y el mismo límite de abajo</strong>, porque cuesta lo mismo: una respuesta que pone en marcha otra. Qué personas pueden hacerlo es un permiso aparte (<strong>%(permission)s</strong>), y qué modelos pueden es una opción en la página de cada modelo.",
        'People also need the <strong>%(permission)s</strong> permission, and the model needs the <strong>%(capability)s</strong> capability. Off by default: a reply that spawns subagents spends model time multiplicatively, and on one local endpoint four at once is four times the queue rather than four times the speed.': 'También se necesita el permiso <strong>%(permission)s</strong>, y el modelo necesita la capacidad <strong>%(capability)s</strong>. Desactivado de forma predeterminada: una respuesta que lanza subagentes multiplica el tiempo de modelo, y en un único endpoint local cuatro a la vez son cuatro veces la cola, no cuatro veces la velocidad.',
        'Seconds. Past it the subagent is <em>stopped</em>, not abandoned: what it had written is kept and handed back with a note saying it is partial.': 'Segundos. Pasado este tiempo, el subagente se <em>detiene</em>, no se abandona: lo que había escrito se conserva y se devuelve con una nota que indica que es parcial.',
        "Add and load models": "Añadir y cargar modelos",
        "Extraction and search": "Extracción y búsqueda",
        "One extension per line, <code>.env</code> or <code>env</code>. Only needed to pick a media type — whether the bytes decode as text is what actually decides, so an unlisted extension already works.": "Una extensión por línea, <code>.env</code> o <code>env</code>. Solo hace falta para elegir un tipo de medio: lo que de verdad decide es si los bytes se decodifican como texto, así que una extensión no listada ya funciona.",
        "Keyword search finds a document that uses your words. This finds one that means the same thing — <em>\"how do I get in\"</em> reaching a note about passwords. Both run and the two rankings are fused, so nothing that keyword search found is lost.": "La búsqueda por palabras clave encuentra un documento que usa sus palabras. Esta encuentra uno que significa lo mismo: <em>\"cómo entro\"</em> llega a una nota sobre contraseñas. Se ejecutan ambas y se fusionan las dos clasificaciones, así que no se pierde nada de lo que encontró la búsqueda por palabras clave.",
        "No model is marked as producing embeddings. Tick <strong>%(capability)s</strong> on one under <a href=\"/admin/models\">Models</a> — usually a small dedicated model such as <code>nomic-embed-text</code> or <code>bge-m3</code>, not a chat model.": "Ningún modelo está marcado como generador de embeddings. Marque <strong>%(capability)s</strong> en uno, en <a href=\"/admin/models\">Modelos</a>: normalmente un modelo pequeño y dedicado como <code>nomic-embed-text</code> o <code>bge-m3</code>, no un modelo de chat.",
        "<code>%(model)s</code> is selected but is not available — its model or its connection has gone, or it is no longer marked for embeddings. Search has fallen back to keywords.": "<code>%(model)s</code> está seleccionado pero no está disponible: su modelo o su conexión ya no existen, o ya no está marcado para embeddings. La búsqueda ha vuelto a las palabras clave.",
        "<strong>%(none)s</strong> is not a degraded mode: it is the keyword search this has always had, with nothing stored and nothing sent anywhere. Changing the model changes what a vector means, so anything already indexed is ignored until it is rebuilt.": "<strong>%(none)s</strong> no es un modo degradado: es la búsqueda por palabras clave de siempre, sin guardar nada ni enviar nada a ninguna parte. Cambiar el modelo cambia lo que significa un vector, así que todo lo ya indexado se ignora hasta que se reconstruya.",
        "Instance mode": "Modo de la instancia",
        "What this instance is": "Qué es esta instancia",
        "Full": "Completa",
        "API only": "Solo API",
        "This is the interface only. Models answer in whatever language you write to them in, which is a line you can edit under <a href=\"/admin/prompts\">Prompts</a>.": "Esto es solo la interfaz. Los modelos responden en el idioma en el que se les escriba, que es una línea que puede editar en <a href=\"/admin/prompts\">Prompts</a>.",
        "Percent of the model's context length. <code>0</code> turns automatic compaction off; the button in each chat still works. Nothing happens for a model whose context length is unset under <a href=\"/admin/models\">Models</a> — that is \"unknown\", not \"small\", and this will not act on a number nobody supplied. The wording of the summary is under <a href=\"/admin/prompts\">Prompts</a>.": "Porcentaje de la longitud de contexto del modelo. <code>0</code> desactiva la compactación automática; el botón de cada chat sigue funcionando. No ocurre nada con un modelo cuya longitud de contexto no esté definida en <a href=\"/admin/models\">Modelos</a>: eso es \"desconocida\", no \"pequeña\", y esto no actuará sobre un número que nadie ha dado. El texto del resumen está en <a href=\"/admin/prompts\">Prompts</a>.",
        "All groups": "Todos los grupos",
        "A group only ever <em>adds</em>. Anything already in the baseline is shown below as such, so a tick here that changes nothing looks like one.": "Un grupo solo <em>añade</em>. Lo que ya está en la base se indica abajo como tal, para que una marca que aquí no cambia nada lo parezca.",
        "Resolved across a person's groups by <strong>maximum</strong> — the union rule applied to numbers, so a second group can only grant more.": "Se resuelve entre los grupos de una persona por el <strong>máximo</strong>: la regla de la unión aplicada a números, así que un segundo grupo solo puede conceder más.",
        "<strong>Leave a box empty</strong> for “no opinion”, and use <strong>0</strong> for “no limit”, which beats any number another group sets. Administrators are unlimited whatever is here.": "<strong>Deje un cuadro vacío</strong> para «sin opinión», y use <strong>0</strong> para «sin límite», que gana a cualquier número que fije otro grupo. Los administradores no tienen límites, ponga lo que ponga aquí.",
        "Delete %(name)s? Its members keep their accounts.": "¿Eliminar %(name)s? Sus miembros conservan sus cuentas.",
        "Delete this group": "Eliminar este grupo",
        "Permissions are a <strong>union</strong>: everyone starts with the baseline below, and each group they belong to can add more. A group never takes something away, so being in a second group can only widen what someone can do — which is what keeps “why can this person not do X?” answerable without simulating every group they are in. Administrators bypass all of it.": "Los permisos son una <strong>unión</strong>: todos parten de la base de abajo, y cada grupo al que pertenecen puede añadir más. Un grupo nunca quita nada, así que estar en un segundo grupo solo puede ampliar lo que alguien puede hacer, y eso es lo que permite responder a «¿por qué esta persona no puede hacer X?» sin simular cada grupo en el que está. Los administradores se saltan todo esto.",
        "1 member": "1 miembro",
        "%(n)s members": "miembros: %(n)s",
        "+1 permission": "+1 permiso",
        "+%(n)s permissions": "permisos: +%(n)s",
        "Create group": "Crear grupo",
        "Currently <code>%(masked)s</code>. Leave the dots alone to keep it, or clear the field to remove it.": "Actualmente <code>%(masked)s</code>. Deje los puntos como están para conservarlo, o vacíe el campo para eliminarlo.",
        "Remote servers speaking the Model Context Protocol over HTTP. Their tools are offered beside the built-in ones to models marked <strong>%(mcp)s</strong>. The list of tools is discovered and cached — press <strong>%(button)s</strong> after adding one, and again whenever the server changes.": "Servidores remotos que hablan el Model Context Protocol por HTTP. Sus herramientas se ofrecen junto a las integradas a los modelos marcados con <strong>%(mcp)s</strong>. La lista de herramientas se detecta y se guarda en caché: pulse <strong>%(button)s</strong> después de añadir uno, y de nuevo cada vez que cambie el servidor.",
        "Add a server": "Añadir un servidor",
        "New server": "Nuevo servidor",
        "New MCP server": "Nuevo servidor MCP",
        "Last contacted unsuccessfully: %(error)s": "Último contacto fallido: %(error)s",
        "Prefixed onto every tool name this server offers, so that two servers both exposing <code>search</code> do not collide.": "Se antepone a cada nombre de herramienta que ofrece este servidor, para que dos servidores que expongan <code>search</code> no choquen.",
        "One <code>Name: value</code> per line.": "Un <code>Name: value</code> por línea.",
        "Encrypted at rest and never shown again.": "Cifrado en reposo y nunca se vuelve a mostrar.",
        "%(name)s on the server": "%(name)s en el servidor",
        "Nothing discovered yet. Save, then press <strong>%(button)s</strong> on the <a href=\"/admin/mcp\">list</a>.": "Aún no se ha detectado nada. Guarde y luego pulse <strong>%(button)s</strong> en la <a href=\"/admin/mcp\">lista</a>.",
        "Added to the system message whenever any tool from this server is offered. One piece of guidance for the server, not one per tool — the tools carry their own descriptions.": "Se añade al mensaje de sistema siempre que se ofrece alguna herramienta de este servidor. Una sola orientación para el servidor, no una por herramienta: las herramientas llevan sus propias descripciones.",
        "<strong>Someone has overridden this wording under <a href=\"/admin/prompts\">Prompts</a></strong> — that is what the model sees, not this.": "<strong>Alguien ha sustituido este texto en <a href=\"/admin/prompts\">Prompts</a></strong>: eso es lo que ve el modelo, no esto.",
        "Tick the second only for a server on your own network. It is what stops this being aimed at %(brand)s itself, a router, or a metadata endpoint.": "Marque la segunda solo para un servidor de su propia red. Es lo que impide que esto se dirija contra el propio %(brand)s, un router o un endpoint de metadatos.",
        "No groups yet — <a href=\"/admin/groups\">create one</a> to restrict access.": "Aún no hay grupos: <a href=\"/admin/groups\">cree uno</a> para restringir el acceso.",
        "Add server": "Añadir servidor",
        "Back to all servers": "Volver a todos los servidores",
        "Delete the server “%(name)s”? Chats that used its tools keep their transcripts.": "¿Eliminar el servidor «%(name)s»? Los chats que usaron sus herramientas conservan sus transcripciones.",
        "%(n)s of %(total)s": "%(n)s de %(total)s",
        "via %(connection)s": "mediante %(connection)s",
        "default model": "modelo predeterminado",
        "Make default": "Hacer predeterminado",
        "Upload image": "Subir imagen",
        "Place in the picker, 1–%(total)s. Typing a number is the workable way to move a model a long distance.": "Posición en el selector, 1–%(total)s. Escribir un número es la forma práctica de mover un modelo muchas posiciones.",
        "Detect from the endpoint": "Detectar desde el endpoint",
        "The vocabulary is <strong>not the same for every model</strong>, and sending one a model does not know is not ignored — it is rendered into the model's chat template, which raises and fails the whole reply. gpt-oss takes <span class=\"mono\">low/medium/high</span>; Bonsai takes <span class=\"mono\">low/medium/xhigh</span> and refuses <span class=\"mono\">high</span>; OpenAI has added <span class=\"mono\">minimal</span>, <span class=\"mono\">xhigh</span> and <span class=\"mono\">max</span> at various points.": "El vocabulario <strong>no es el mismo para todos los modelos</strong>, y enviar uno que el modelo no conoce no se ignora: se inserta en la plantilla de chat del modelo, que lanza un error y hace fallar toda la respuesta. gpt-oss acepta <span class=\"mono\">low/medium/high</span>; Bonsai acepta <span class=\"mono\">low/medium/xhigh</span> y rechaza <span class=\"mono\">high</span>; OpenAI ha ido añadiendo <span class=\"mono\">minimal</span>, <span class=\"mono\">xhigh</span> y <span class=\"mono\">max</span>.",
        "Tick none and the common three are offered, which is right for almost everything. If an endpoint ever refuses one anyway, that reply is retried without it and this list corrects itself — so this is worth setting by hand only to save that one round trip.": "Si no marca ninguno, se ofrecen los tres habituales, que es lo correcto para casi todo. Si un endpoint rechaza alguno de todos modos, esa respuesta se reintenta sin él y esta lista se corrige sola; así que solo merece la pena configurarlo a mano para ahorrar ese único viaje de ida y vuelta.",
        "A <em>starting value</em>, not a per-request setting: it is copied onto a chat when the chat is created and when somebody switches to this model, and from then on the chat's own value is what is sent. Changing it here therefore does nothing to chats that already exist. The composer's picker shows whichever level is actually in force, so what somebody sees there is what goes out. Anyone can change it per chat with <span class=\"mono\">/effort</span>, and the control only appears on a model marked <strong>Reasoning</strong> above.": "Un <em>valor inicial</em>, no un ajuste por solicitud: se copia en un chat cuando se crea y cuando alguien cambia a este modelo, y desde entonces se envía el valor propio del chat. Por eso, cambiarlo aquí no afecta a los chats que ya existen. El selector del editor de mensajes muestra el nivel realmente vigente, así que lo que alguien ve ahí es lo que se envía. Cualquiera puede cambiarlo por chat con <span class=\"mono\">/effort</span>, y el control solo aparece en un modelo marcado arriba con <strong>Razonamiento</strong>.",
        "Shown in the chat settings panel and your users' settings — and, if any model here may ask another one a question, read by those models too.": "Se muestra en el panel de ajustes del chat y en los ajustes de sus usuarios; y, si algún modelo de aquí puede preguntar a otro, también lo leen esos modelos.",
        "No instance prompt is set.": "No hay prompt de instancia.",
        "Leave empty to fall back to the instance prompt shown above.": "Déjelo vacío para recurrir al prompt de la instancia que se muestra arriba.",
        "Leave empty to send no system prompt.": "Déjelo vacío para no enviar ningún prompt de sistema.",
        "Built-in tools": "Herramientas integradas",
        "What this model is given, as opposed to what it is capable of. None of it applies unless <strong>tools</strong> is ticked above. Each one is also subject to the instance being configured for it and to the reader's own permissions — this only decides whether it is offered to <em>this</em> model.": "Lo que se le da a este modelo, a diferencia de lo que es capaz de hacer. Nada de esto se aplica salvo que <strong>tools</strong> esté marcado arriba. Cada una depende además de que la instancia esté configurada para ella y de los permisos del lector: esto solo decide si se ofrece a <em>este</em> modelo.",
        "Back to all models": "Volver a todos los modelos",
        "No models yet. <a href=\"/admin/connections\">Add a connection</a> and run “%(button)s”.": "Aún no hay modelos. <a href=\"/admin/connections\">Añada una conexión</a> y ejecute «%(button)s».",
        "Clear": "Borrar",
        "Select %(name)s": "Seleccionar %(name)s",
        "Showing %(first)s–%(last)s of %(matched)s": "Mostrando %(first)s–%(last)s de %(matched)s",
        "(filtered from %(total)s)": "(filtrado de %(total)s)",
        "Page %(page)s of %(pages)s": "Página %(page)s de %(pages)s",
        "Everything %(brand)s puts in front of a model on its own: what day it is, how to use each tool, what it has been asked to remember. These sit above whichever system prompt was authored for the instance, the model or the chat — that prompt still wins where the two disagree. Clear a box to leave that piece out altogether; press <strong>%(use_default)s</strong> to put the built-in wording back.": "Todo lo que %(brand)s pone por su cuenta delante de un modelo: qué día es, cómo usar cada herramienta, qué se le ha pedido recordar. Va por encima del prompt de sistema que se haya redactado para la instancia, el modelo o el chat; ese prompt sigue ganando donde ambos discrepen. Vacíe un cuadro para dejar fuera esa parte por completo; pulse <strong>%(use_default)s</strong> para recuperar el texto integrado.",
        "Everything above is cut off past this. <code>0</code> means the built-in %(default)s. It is a backstop against a large skill index or memory list quietly eating the context window, not a budget to tune.": "Todo lo de arriba se corta a partir de aquí. <code>0</code> significa el valor integrado, %(default)s. Es una red de seguridad para que un índice de habilidades o una lista de memorias grandes no se coman en silencio la ventana de contexto, no un presupuesto que ajustar.",
        "Write these in double braces. Anything in double braces that is not on this list is left exactly as you typed it — variable names are lowercase letters, digits and underscores, so <code>{\"total\": 1}</code> and <code>${PATH}</code> are never mistaken for one. A variable with nothing in it takes its whole line with it, so a section never appears empty.": "Escríbalas entre llaves dobles. Todo lo que esté entre llaves dobles y no figure en esta lista se deja exactamente como lo escribió: los nombres de variable son letras minúsculas, dígitos y guiones bajos, así que <code>{\"total\": 1}</code> y <code>${PATH}</code> nunca se confunden con una. Una variable vacía se lleva toda su línea, así que una sección nunca aparece vacía.",
        "Only reaches the prompt with <code>agent</code> ticked below. The machine, directory and plan shown there are samples.": "Solo llega al prompt con <code>agent</code> marcado abajo. La máquina, la carpeta y el plan que se muestran ahí son de ejemplo.",
        "Refresh": "Actualizar",
        "A <strong>schedule</strong> runs a piece of work because time has passed rather than because somebody asked just now — a daily summary, a check every Monday, a reminder in an hour. Each one has its own chat and replies into it, or files a report. People make their own under <strong>%(scheduled)s</strong>; what you decide here is whether the feature exists and what it may spend.": "Una <strong>programación</strong> ejecuta un trabajo porque ha pasado el tiempo, no porque alguien lo acabe de pedir: un resumen diario, una comprobación cada lunes, un recordatorio dentro de una hora. Cada una tiene su propio chat y responde en él, o archiva un informe. Cada persona crea las suyas en <strong>%(scheduled)s</strong>; lo que usted decide aquí es si la función existe y cuánto puede gastar.",
        "This is the one thing here that spends model time with nobody watching. A schedule pointed at a chat that can run commands would run them unattended, so a scheduled task is never an agent chat — but everything else a model can reach, it can reach on a timer. Give <strong>%(permission)s</strong> under %(groups)s to the people who should have it; it is off for everybody by default.": "Es lo único de aquí que gasta tiempo de modelo sin que nadie mire. Una programación dirigida a un chat que puede ejecutar comandos los ejecutaría sin supervisión, así que una tarea programada nunca es un chat de agente; pero todo lo demás a lo que llega un modelo, puede alcanzarlo con un temporizador. Conceda <strong>%(permission)s</strong> en %(groups)s a las personas que deban tenerlo; de forma predeterminada está desactivado para todos.",
        "Off by default. Turning this off stops everything firing and deletes nothing — schedules keep their place and resume when it is turned back on.": "Desactivado de forma predeterminada. Desactivarlo detiene todas las ejecuciones y no elimina nada: las programaciones conservan su sitio y se reanudan cuando se vuelve a activar.",
        "There is 1 schedule on this instance, %(active)s of them not paused.": "Hay 1 programación en esta instancia; sin pausar: %(active)s.",
        "There are %(total)s schedules on this instance, %(active)s of them not paused.": "Programaciones en esta instancia: %(total)s; sin pausar: %(active)s.",
        "Who may use it is the permission <strong>%(permission)s</strong>, under %(groups)s.": "Quién puede usarla lo decide el permiso <strong>%(permission)s</strong>, en %(groups)s.",
        "<code>wt-wt</code> is no region at all. <code>uk-en</code>, <code>de-de</code> and so on bias results to a country.": "<code>wt-wt</code> es ninguna región. <code>uk-en</code>, <code>de-de</code>, etc. orientan los resultados hacia un país.",
        "A stock SearXNG refuses JSON. Add <code>- json</code> under <code>search.formats</code> in its <code>settings.yml</code> and restart it, or every search will fail with that message.": "Un SearXNG de serie rechaza JSON. Añada <code>- json</code> bajo <code>search.formats</code> en su <code>settings.yml</code> y reinícielo, o todas las búsquedas fallarán con ese mensaje.",
        "Applies to the composer's <strong>%(link)s</strong> option and to anything the model fetches: %(brand)s retrieves the page and keeps its text.": "Se aplica a la opción <strong>%(link)s</strong> del editor de mensajes y a todo lo que obtenga el modelo: %(brand)s descarga la página y guarda su texto.",
        "Offers the <code>web_fetch</code> tool, so a model can read an address it found in a search result or was given. Turning this off leaves the composer's Link option working: that one is somebody's instruction, while this is the model choosing an address — possibly one it read in a page it had just fetched.": "Ofrece la herramienta <code>web_fetch</code>, para que un modelo pueda leer una dirección que encontró en un resultado de búsqueda o que le dieron. Desactivarlo deja funcionando la opción Enlace del editor de mensajes: esa es una instrucción de alguien, mientras que esto es el modelo eligiendo una dirección, quizá una que leyó en una página que acababa de obtener.",
        "Off by default, and worth leaving off. This server can reach your router, your other services and %(brand)s itself; the address to fetch can come from a model, which can be talked into things by a web page it just read. Turn this on only if you actually want to archive pages from your own network.": "Desactivado de forma predeterminada, y conviene dejarlo así. Este servidor puede llegar a su router, a sus otros servicios y al propio %(brand)s; la dirección que obtener puede venir de un modelo, al que una página web que acaba de leer puede convencer de cualquier cosa. Actívelo solo si de verdad quiere archivar páginas de su propia red.",
        "Runs a real search against the <em>saved</em> settings, which is what a chat would do. Save first if you have just changed something.": "Ejecuta una búsqueda real con los ajustes <em>guardados</em>, que es lo que haría un chat. Guarde primero si acaba de cambiar algo.",
        "Search": "Buscar",
        "Cards on the new-chat screen. Clicking one sends its prompt straight away, so each has to work on its own — write one that asks for whatever it needs, and the first reply becomes the right question rather than a guess. The first %(n)s enabled ones are shown, in this order.": "Tarjetas en la pantalla de chat nuevo. Al hacer clic en una se envía su prompt al instante, así que cada una tiene que funcionar por sí sola: escriba una que pida lo que necesite, y la primera respuesta será la pregunta adecuada en lugar de una suposición. Se muestran las %(n)s primeras activadas, en este orden.",
        "Only the first %(n)s are shown": "Solo se muestran las %(n)s primeras",
        "Delete the suggestion “%(name)s”?": "¿Eliminar la sugerencia «%(name)s»?",
        "%(n)s is the limit. Delete one to add another.": "El límite es %(n)s. Elimine una para añadir otra.",
        "New tool": "Nueva herramienta",
        "The name the model calls, and the key its guidance is stored under. Lowercase letters, digits, hyphens and underscores.": "El nombre al que llama el modelo y la clave bajo la que se guarda su orientación. Letras minúsculas, dígitos, guiones y guiones bajos.",
        "Changing it starts its guidance afresh.": "Cambiarlo hace que su orientación empiece de cero.",
        "A JSON Schema object. Each property becomes a <code>{{name}}</code> you can use below, and a <code>description</code> on each one is worth writing — the model reads those too.": "Un objeto JSON Schema. Cada propiedad se convierte en un <code>{{name}}</code> que puede usar abajo, y merece la pena escribir una <code>description</code> en cada una: el modelo también las lee.",
        "One <code>Name: value</code> per line. Placeholders work here too.": "Un <code>Name: value</code> por línea. Los marcadores también funcionan aquí.",
        "Encrypted at rest and never shown again. It is dropped if the endpoint redirects to another host.": "Cifrado en reposo y nunca se vuelve a mostrar. Se descarta si el endpoint redirige a otro host.",
        "Added to the system message whenever this tool is offered, and nowhere else. Start a line with <code>- </code> and it joins the list of tool instructions. Optional: the description above is what makes the tool usable, this is for habits.": "Se añade al mensaje de sistema siempre que se ofrece esta herramienta, y en ningún otro sitio. Empiece una línea con <code>- </code> y se une a la lista de instrucciones de herramientas. Opcional: la descripción de arriba es lo que hace usable la herramienta; esto es para costumbres.",
        "Create tool": "Crear herramienta",
        "Back to all tools": "Volver a todas las herramientas",
        "Delete the tool “%(name)s”? Chats that used it keep their transcripts.": "¿Eliminar la herramienta «%(name)s»? Los chats que la usaron conservan sus transcripciones.",
        "Calls the <em>saved</em> tool once, so what you see here is what a chat would get. Nothing is sent to a model.": "Llama una vez a la herramienta <em>guardada</em>, así que lo que ve aquí es lo que recibiría un chat. No se envía nada a ningún modelo.",
        "Run once": "Ejecutar una vez",
        "HTTP calls a model can make while it answers. Each one is offered to models marked <strong>%(custom)s</strong>, to people who have the permission, and — if it is restricted — only to the groups you choose. The model decides <em>when</em> to call it from the description you write, so write that as if explaining to a colleague what the tool is for.": "Llamadas HTTP que un modelo puede hacer mientras responde. Cada una se ofrece a los modelos marcados con <strong>%(custom)s</strong>, a las personas que tienen el permiso y, si está restringida, solo a los grupos que usted elija. El modelo decide <em>cuándo</em> llamarla a partir de la descripción que usted escribe, así que escríbala como si explicara a un colega para qué sirve la herramienta.",
        "No tools yet. <a href=\"/admin/tools/new\">Define one</a> — a name, a description, and a URL with <code>{{placeholders}}</code> in it.": "Aún no hay herramientas. <a href=\"/admin/tools/new\">Defina una</a>: un nombre, una descripción y una URL con <code>{{placeholders}}</code>.",
        "This host follows the <strong>stable</strong> channel — the newest release tag.": "Este host sigue el canal <strong>stable</strong>: la etiqueta de versión más reciente.",
        "This host follows the <strong>edge</strong> channel — the tip of <code>%(branch)s</code>, which is whatever was pushed most recently and may be half finished.": "Este host sigue el canal <strong>edge</strong>: la punta de <code>%(branch)s</code>, que es lo último que se subió y puede estar a medio terminar.",
        "Checking reaches the remote; opening this page does not.": "Comprobar contacta con el remoto; abrir esta página, no.",
        "reports %(version)s": "indica %(version)s",
        "This is tagged <strong>%(tag)s</strong> but reports version <strong>%(version)s</strong>. A tag cut before the version bump names a release nobody can identify afterwards.": "Esto está etiquetado como <strong>%(tag)s</strong> pero indica la versión <strong>%(version)s</strong>. Una etiqueta creada antes de subir la versión nombra una publicación que después nadie puede identificar.",
        "Check the remote": "Comprobar el remoto",
        "Available": "Disponible",
        "1 commit behind": "1 commit por detrás",
        "%(n)s commits behind": "commits por detrás: %(n)s",
        "Nothing on <code>%(branch)s</code> has been tagged as a release yet, so the stable channel has nothing to offer. Switch this host to <code>edge</code> in <code>lembas.env</code> to follow the branch instead.": "Todavía no hay nada en <code>%(branch)s</code> etiquetado como versión, así que el canal stable no tiene nada que ofrecer. Cambie este host a <code>edge</code> en <code>lembas.env</code> para seguir la rama.",
        "<strong>%(label)s</strong> is what is running.": "Lo que se está ejecutando es <strong>%(label)s</strong>.",
        "1 commit between": "1 commit entre ambas",
        "%(n)s commits between": "commits entre ambas: %(n)s",
        "This page follows <strong>%(channel)s</strong> but the update helper on this host was installed for <strong>%(helper)s</strong> — so the button would deploy the second, not the first. They are set in two places (<code>lembas.env</code> and the systemd unit); re-run the installer with <code>INSTALL_UPDATE_HELPER=1</code> and the channel you want, which writes both.": "Esta página sigue <strong>%(channel)s</strong>, pero el ayudante de actualización de este host se instaló para <strong>%(helper)s</strong>, así que el botón desplegaría el segundo, no el primero. Se configuran en dos sitios (<code>lembas.env</code> y la unidad de systemd); vuelva a ejecutar el instalador con <code>INSTALL_UPDATE_HELPER=1</code> y el canal que quiera, lo que escribe ambos.",
        "This host has the update helper installed, so the button below asks it to update: a system service picks the request up and runs as root. It always installs the <strong>%(channel)s</strong> channel — the button cannot be made to install anything else.": "Este host tiene instalado el ayudante de actualización, así que el botón de abajo le pide que actualice: un servicio del sistema recoge la solicitud y se ejecuta como root. Siempre instala el canal <strong>%(channel)s</strong>: el botón no puede hacer que se instale otra cosa.",
        "The update helper is <strong>not installed on this host</strong>, so there is no button. That is the honest default: the service runs as an unprivileged account and cannot restart itself, and a web application that <em>can</em> is one whose worst day is much worse. Run this instead: <code>%(command)s</code>": "El ayudante de actualización <strong>no está instalado en este host</strong>, así que no hay botón. Es el valor predeterminado honesto: el servicio se ejecuta con una cuenta sin privilegios y no puede reiniciarse a sí mismo, y una aplicación web que <em>sí</em> puede es una cuyo peor día es mucho peor. Ejecute esto en su lugar: <code>%(command)s</code>",
        "To install it, re-run the installer with <code>INSTALL_UPDATE_HELPER=1</code>. Doing so means anybody who can administer this web interface can deploy the <code>%(channel)s</code> channel — which is the point, and worth deciding on purpose rather than arriving at.": "Para instalarlo, vuelva a ejecutar el instalador con <code>INSTALL_UPDATE_HELPER=1</code>. Hacerlo significa que cualquiera que pueda administrar esta interfaz web puede desplegar el canal <code>%(channel)s</code>: esa es la idea, y conviene decidirlo a propósito en lugar de acabar ahí.",
        "All users": "Todos los usuarios",
        "Nothing is changed on this page. Each permission is set in the <a href=\"/admin/groups\">baseline</a> or in a group; what this page adds is the <em>source</em>: where each one came from.": "En esta página no se cambia nada. Cada permiso se define en la <a href=\"/admin/groups\">base</a> o en un grupo; lo que esta página añade es el <em>origen</em>: de dónde viene cada uno.",
        "being an administrator": "ser administrador",
        "the baseline": "la base",
        "from %(sources)s": "de %(sources)s",
        "%(prompt)s prompt, %(written)s written": "prompt: %(prompt)s, escritos: %(written)s",
        "%(month)s this month, %(today)s today": "este mes: %(month)s, hoy: %(today)s",
        "limit %(n)s a day": "límite de %(n)s al día",
        "Resolved across their groups by <strong>maximum</strong> — the union rule applied to numbers, so a second group can only ever grant more. Zero means no limit and wins outright, because a group saying “unlimited” must not count for less than one saying “a million”.": "Se resuelve entre sus grupos por el <strong>máximo</strong>: la regla de la unión aplicada a números, así que un segundo grupo solo puede conceder más. Cero significa sin límite y gana directamente, porque un grupo que dice «ilimitado» no debe contar menos que uno que dice «un millón».",
        "no limit": "sin límite",
        "Delete this account": "Eliminar esta cuenta",
        "Every account on this instance. Open one to see what it can actually do and where each of those permissions came from. Group membership is changed on the <a href=\"/admin/groups\">group's</a> own page.": "Todas las cuentas de esta instancia. Abra una para ver lo que puede hacer realmente y de dónde viene cada uno de esos permisos. La pertenencia a grupos se cambia en la propia página del <a href=\"/admin/groups\">grupo</a>.",
        "Nobody matches that.": "Nadie coincide.",
        "No accounts yet.": "Aún no hay cuentas.",
        "%(n)s accounts": "cuentas: %(n)s",
        "Create account": "Crear cuenta",
        "New workflow": "Nuevo flujo de trabajo",
        "The only thing the model has to choose with, so say what this is <em>for</em> rather than what it contains. It never sees the graph.": "Es lo único con lo que el modelo puede elegir, así que diga <em>para qué</em> sirve en lugar de lo que contiene. Nunca ve el grafo.",
        "Export this from ComfyUI with <strong>Export (API)</strong>, not Save — the two formats are different and only the API one can be submitted.": "Expórtelo desde ComfyUI con <strong>Export (API)</strong>, no con Save: los dos formatos son distintos y solo se puede enviar el de la API.",
        "Then put a placeholder where each value goes. A placeholder that is the <em>whole</em> value keeps its type, so <code>\"steps\": {{steps}}</code> sends the number 20 rather than the text “20”; one inside a longer string is substituted as text, so <code>\"{{prompt}}, masterpiece\"</code> works. Anything you leave out takes its default.": "Después ponga un marcador donde va cada valor. Un marcador que es el valor <em>entero</em> conserva su tipo, así que <code>\"steps\": {{steps}}</code> envía el número 20 y no el texto «20»; uno dentro de una cadena más larga se sustituye como texto, así que <code>\"{{prompt}}, masterpiece\"</code> funciona. Lo que omita toma su valor predeterminado.",
        "Every hole a template may carry, what it fills, and what it resolves to right now. <code>{{prompt}}</code> is required — without it every image would be the same one, whatever anybody typed.": "Cada hueco que puede llevar una plantilla, qué rellena y a qué se resuelve ahora mismo. <code>{{prompt}}</code> es obligatorio: sin él, todas las imágenes serían la misma, escribiera lo que escribiera cualquiera.",
        "Two of these are not spelled the way ComfyUI spells them, which is the mistake that costs an afternoon: <code>{{model}}</code> fills <code>ckpt_name</code> and <code>{{sampler}}</code> fills <code>sampler_name</code>.": "Dos de ellos no se escriben como los escribe ComfyUI, que es el error que cuesta una tarde: <code>{{model}}</code> rellena <code>ckpt_name</code> y <code>{{sampler}}</code> rellena <code>sampler_name</code>.",
        "The right-hand column is what an omitted placeholder resolves to today — the instance defaults from the image settings page, falling back to the built-in floor. A model may override any of them except <code>{{batch}}</code>, which is yours alone.": "La columna de la derecha es a lo que se resuelve hoy un marcador omitido: los valores predeterminados de la instancia de la página de ajustes de imágenes, con los valores integrados como último recurso. Un modelo puede sustituir cualquiera de ellos excepto <code>{{batch}}</code>, que es solo suyo.",
        "Add workflow": "Añadir flujo de trabajo",
        "Back": "Volver",
        "Delete the workflow “%(name)s”? Chats that used it fall back to the default.": "¿Eliminar el flujo de trabajo «%(name)s»? Los chats que lo usaban pasan al predeterminado.",
        "Set up %(name)s": "Configurar %(name)s",
        "Create administrator account": "Crear cuenta de administrador",
        "%(name)s — a web UI for your language models.": "%(name)s: una interfaz web para sus modelos de lenguaje.",
        "%(n)s page": "%(n)s página",
        "%(n)s pages": "páginas: %(n)s",
        "truncated": "truncado",
        "Remove %(name)s": "Quitar %(name)s",
        "On the device": "En el dispositivo",
        "Send a message…": "Escriba un mensaje…",
        "Ask anything…": "Pregunte lo que quiera…",
        "Effort and subagents": "Esfuerzo y subagentes",
        "Tools and skills": "Herramientas y habilidades",
        "Waiting for you to confirm it on your phone…": "Esperando a que lo confirme en su teléfono…",
        "Confirm it on your phone, in the app. It is not done until you do.": "Confírmelo en su teléfono, en la aplicación. No se hace hasta que lo confirme.",
        "Decline": "Rechazar",
        "What to draw…": "Qué dibujar…",
        "The reply to the next message is a picture drawn from it.": "La respuesta al siguiente mensaje es una imagen dibujada a partir de él.",
        "Enter to send, Shift+Enter for a new line. %(commands)s, @ for files.": "Enter para enviar, Shift+Enter para una línea nueva. %(commands)s, @ para archivos.",
        "Drag files in, or paste an image.": "Arrastre archivos aquí o pegue una imagen.",
        "<strong>%(model)s has no vision</strong>, so images will not be sent — documents still will.": "<strong>%(model)s no tiene visión</strong>, así que no se enviarán imágenes; los documentos sí.",
        "Switched on the device; this chat sends no model while it runs on this one": "Cambiado en el dispositivo; este chat no envía ningún modelo mientras se ejecute en este",
        "on the device: %(ref)s": "en el dispositivo: %(ref)s",
        "Rewind here? The %(n)s message after this one will be deleted.": "¿Rebobinar hasta aquí? Se eliminará %(n)s mensaje posterior a este.",
        "Rewind here? The %(n)s messages after this one will be deleted.": "¿Rebobinar hasta aquí? Se eliminarán los mensajes posteriores a este (%(n)s).",
        "Send again": "Enviar de nuevo",
        "%(n)s later message will be discarded.": "Se descartará %(n)s mensaje posterior.",
        "%(n)s later messages will be discarded.": "Se descartarán los mensajes posteriores (%(n)s).",
        "Inspector": "Inspector",
        "Context": "Contexto",
        "%(n)s tokens": "tokens: %(n)s",
        "not set — <a href=\"/admin/models/%(id)s/edit\">set it</a>": "sin definir: <a href=\"/admin/models/%(id)s/edit\">definirla</a>",
        "not set": "sin definir",
        "Lifetime": "Duración",
        "temporary": "temporal",
        "%(sent)s in, %(received)s out": "entrada: %(sent)s, salida: %(received)s",
        "not reported": "no indicado",
        "Elapsed": "Tiempo transcurrido",
        "Tool calls": "Llamadas a herramientas",
        "Rounds": "Rondas",
        "State": "Estado",
        "It says:": "Dice:",
        "recommended": "recomendado",
        "Answer": "Responder",
        "Send answers": "Enviar respuestas",
        "All of them at once. Leave any blank to skip it.": "Todas a la vez. Deje en blanco las que quiera omitir.",
        "Leave any blank to skip it.": "Deje en blanco las que quiera omitir.",
        "The plan": "El plan",
        "How to carry it out": "Cómo llevarlo a cabo",
        "Approve, and let it edit": "Aprobar y dejar que edite",
        "Edit mode: it asks only before running commands.": "Modo Edit: solo pregunta antes de ejecutar comandos.",
        "Approve, and ask me each time": "Aprobar y preguntarme cada vez",
        "Manual mode: every change waits for you.": "Modo Manual: cada cambio espera por usted.",
        "Revise": "Revisar",
        "What to change": "Qué cambiar",
        "What to change in the plan…": "Qué cambiar en el plan…",
        "Send it back": "Devolverlo",
        "It says: %(purpose)s": "Dice: %(purpose)s",
        "Nothing matches “%(q)s”.": "Nada coincide con «%(q)s».",
        "Nothing to mention yet.": "Aún no hay nada que mencionar.",
        "view extracted text": "ver el texto extraído",
        "Attached in the terminal; the file is on the device": "Adjuntado en el terminal; el archivo está en el dispositivo",
        "%(kb)s KB": "%(kb)s KB",
        "on the device": "en el dispositivo",
        "Waiting to be sent": "Esperando para enviarse",
        "A message that is still waiting cannot be edited. Send it or discard it.": "Un mensaje que aún espera no se puede editar. Envíalo o descártalo.",
        "The computer has this message and takes it in with its next turn.": "El ordenador tiene este mensaje y lo incorporará en su próximo turno.",
        "It is not known whether this reached the computer. Send it again, or discard it.": "No se sabe si esto llegó al ordenador. Envíalo de nuevo o descártalo.",
        "Estimated.": "Estimado.",
        "What the conversation now occupies: %(n)s of %(limit)s tokens (%(percent)s%%)": "Lo que ocupa ahora la conversación: %(n)s de %(limit)s tokens (%(percent)s%%)",
        "What the conversation now occupies: %(n)s tokens; the window's size is not known": "Lo que ocupa ahora la conversación: %(n)s tokens; no se conoce el tamaño de la ventana",
        "in context": "en contexto",
        "Estimated: this endpoint reports no token counts.": "Estimado: este endpoint no indica recuentos de tokens.",
        "What this reply cost: %(sent)s in, %(received)s out, the prompt paid for once in each of %(n)s rounds of tool calls": "Lo que costó esta respuesta: entrada %(sent)s, salida %(received)s; el prompt se pagó una vez en cada una de las rondas de llamadas a herramientas (%(n)s)",
        "What this reply cost: %(sent)s in, %(received)s out": "Lo que costó esta respuesta: entrada %(sent)s, salida %(received)s",
        "%(n)s processed": "procesados: %(n)s",
        "The reply took %(total)s s, %(thinking)s s of it thinking": "La respuesta tardó %(total)s s, de ellos %(thinking)s s pensando",
        "The reply took %(total)s s": "La respuesta tardó %(total)s s",
        "thought %(time)s": "pensó %(time)s",
        "%(n)s tokens in %(ms)s ms": "tokens: %(n)s en %(ms)s ms",
        "Switch this chat to Edit mode and carry out this plan? Every command will still be shown to you before it runs.": "¿Cambiar este chat al modo Edit y llevar a cabo este plan? Cada comando se le seguirá mostrando antes de ejecutarse.",
        "Carry out this plan": "Llevar a cabo este plan",
        "Close chat settings": "Cerrar los ajustes del chat",
        "Switched off here only. What is on to begin with is your default for this model, in Settings → Models.": "Desactivado solo aquí. Lo que está activado al principio es su valor predeterminado para este modelo, en Ajustes → Modelos.",
        "Instructions that apply to every message in this chat.": "Instrucciones que se aplican a cada mensaje de este chat.",
        "Leave empty to use the folder prompt shown above.": "Déjelo vacío para usar el prompt de la carpeta que se muestra arriba.",
        "Leave empty to use the model prompt shown above.": "Déjelo vacío para usar el prompt del modelo que se muestra arriba.",
        "Leave empty to use the instance prompt shown above.": "Déjelo vacío para usar el prompt de la instancia que se muestra arriba.",
        "Overrides the model and instance prompts for this chat only.": "Sustituye los prompts del modelo y de la instancia solo en este chat.",
        "Your defaults per model": "Sus valores predeterminados por modelo",
        "Thought %(label)s": "Pensó %(label)s",
        "Thought": "Pensamiento",
        "Nothing has been run in this shell yet.": "Aún no se ha ejecutado nada en este shell.",
        "The previous command (Ctrl+Shift+↑)": "El comando anterior (Ctrl+Shift+↑)",
        "The previous command": "El comando anterior",
        "The next command (Ctrl+Shift+↓)": "El comando siguiente (Ctrl+Shift+↓)",
        "The next command": "El comando siguiente",
        "%(n)s earlier messages, summarised": "Mensajes anteriores resumidos: %(n)s",
        "Web search failed": "La búsqueda web falló",
        "Searched the web for “%(query)s”": "Ha buscado en la web «%(query)s»",
        "Searched the web": "Ha buscado en la web",
        "%(tool)s failed": "%(tool)s: falló",
        "%(n)s result": "%(n)s resultado",
        "%(n)s results": "resultados: %(n)s",
        "%(n)s tokens — %(percent)s%% of %(limit)s": "tokens: %(n)s — %(percent)s%% de %(limit)s",
        "Nothing yet.": "Aún nada.",
        "Not recorded for %(model)s, so there is no percentage and this chat will never compact itself.": "No consta para %(model)s, así que no hay porcentaje y este chat nunca se compactará solo.",
        "Not recorded for this model, so there is no percentage and this chat will never compact itself.": "No consta para este modelo, así que no hay porcentaje y este chat nunca se compactará solo.",
        "Set it under <a href=\"/admin/models\">Models</a>.": "Defínala en <a href=\"/admin/models\">Modelos</a>.",
        "%(n)s tokens across %(replies)s reply": "tokens: %(n)s en %(replies)s respuesta",
        "%(n)s tokens across %(replies)s replies": "tokens: %(n)s, respuestas: %(replies)s",
        "%(n)s tokens/second": "%(n)s tokens/s",
        "New chat": "Nuevo chat",
        "What should this chat be called?": "¿Cómo debe llamarse este chat?",
        "Add an OpenAI-compatible connection and %(name)s will load its models.": "Añada una conexión compatible con OpenAI y %(name)s cargará sus modelos.",
        "No model connections have been set up yet. Ask an administrator.": "Aún no se ha configurado ninguna conexión de modelos. Pregunte a un administrador.",
        "Set up a connection": "Configurar una conexión",
        "Approve only a device you are signing in yourself, right now. It keeps access until you revoke it under Settings → Devices.": "Apruebe solo un dispositivo en el que esté iniciando sesión usted mismo, ahora mismo. Conserva el acceso hasta que lo revoque en Ajustes → Dispositivos.",
        "Back to your chats": "Volver a sus chats",
        "Nothing found": "No se ha encontrado nada",
        "Offline": "Sin conexión",
        "%(name)s answers from your server, so there is nothing to read until it can be reached again.": "%(name)s responde desde su servidor, así que no hay nada que leer hasta que se pueda volver a acceder a él.",
        "Restore chat": "Restaurar chat",
        "Archive chat": "Archivar chat",
        "Put this chat back in the list": "Devolver este chat a la lista",
        "Hide this chat without deleting it": "Ocultar este chat sin eliminarlo",
        "Delete “%(title)s”? This cannot be undone.": "¿Eliminar «%(title)s»? No se puede deshacer.",
        "What should this folder be called?": "¿Cómo debe llamarse esta carpeta?",
        "Delete the folder “%(name)s”? Chats inside it are kept.": "¿Eliminar la carpeta «%(name)s»? Los chats que contiene se conservan.",
        "Pinned models": "Modelos fijados",
        "Agent chats run on a machine with the LLeMbas CLI, signed in to this instance and linked. None is linked now.": "Los chats de agente se ejecutan en una máquina con la LLeMbas CLI, con sesión iniciada en esta instancia y vinculada. Ahora no hay ninguna vinculada.",
        "Settings → Devices": "Ajustes → Dispositivos",
        "offline": "sin conexión",
        "New agent chat on %(device)s": "Nuevo chat de agente en %(device)s",
        "No agent chats yet. Nothing is stirring out there.": "Aún no hay chats de agente. Nada se mueve ahí fuera.",
        "No chats yet. The road begins here.": "Aún no hay chats. El camino empieza aquí.",
        "Archived": "Archivados",
        "Instance default — %(voice)s": "Predeterminada de la instancia: %(voice)s",
        "%(voice)s (not currently offered)": "%(voice)s (no disponible ahora)",
        "Devices": "Dispositivos",
        "Leave the date empty for a repeating schedule and it begins now. Times are %(timezone)s.": "Deje la fecha vacía para una programación repetida y empezará ahora. Las horas son de %(timezone)s.",
        "next %(when)s": "siguiente: %(when)s",
        "run %(n)s times": "ejecuciones: %(n)s",
        "%a %-d %b, %H:%M": "%a %-d %b, %H:%M",
        "Paused.": "En pausa.",
        "Next run %(when)s.": "Siguiente ejecución: %(when)s.",
        "Nothing left to run.": "No queda nada por ejecutar.",
        "Run %(n)s times so far.": "Ejecuciones hasta ahora: %(n)s.",
        "Files a report each time.": "Archiva un informe cada vez.",
        "Run now": "Ejecutar ahora",
        "Pause": "Pausar",
        "Resume": "Reanudar",
        "Open its chat": "Abrir su chat",
        "Remove schedule": "Eliminar programación",
        "New scheduled task": "Nueva tarea programada",
        "What do you want to schedule?": "¿Qué quiere programar?",
        "Times are read as %(timezone)s. Say how often, and what should happen.": "Las horas se interpretan como %(timezone)s. Diga con qué frecuencia y qué debe ocurrir.",
        "Work it out": "Interpretarlo",
        "This will run <strong>%(summary)s</strong>. Check it below and change anything that is not what you meant.": "Esto se ejecutará <strong>%(summary)s</strong>. Revíselo abajo y cambie lo que no sea lo que quería decir.",
        "Schedule it": "Programarlo",
        "Appearance": "Apariencia",
        "Security": "Seguridad",
        "Language saved.": "Idioma guardado.",
        "Timezone saved.": "Zona horaria guardada.",
        "That language is not offered here.": "Ese idioma no está disponible aquí.",
        "Switched off from the LLeMbas CLI: nothing is sent. Saving here switches it on again.": "Desactivado desde la LLeMbas CLI: no se envía nada. Guardar aquí lo vuelve a activar.",
        "Administrator": "Administrador",
        "Member": "Miembro",
        "You are an administrator, so every permission applies.": "Es administrador, así que se aplican todos los permisos.",
        "From the instance baseline plus whatever your groups add.": "De la base de la instancia más lo que añadan sus grupos.",
        "allowed": "permitido",
        "not allowed": "no permitido",
        "Which tools a model may use with you, and how hard a reasoning model thinks when a chat starts. These apply to you only, can only narrow what this instance allows, and a chat's own settings still win.": "Qué herramientas puede usar un modelo con usted, y cuánto se esfuerza un modelo de razonamiento al empezar un chat. Se aplica solo a usted, solo puede restringir lo que permite esta instancia, y los ajustes propios de un chat siguen prevaleciendo.",
        "%(n)s tools off": "herramientas desactivadas: %(n)s",
        "effort %(level)s": "esfuerzo: %(level)s",
        "Unticked ones are not offered to this model when you chat with it. Only what this instance already offers you is listed.": "Las no marcadas no se ofrecen a este modelo cuando chatea con él. Solo aparece lo que esta instancia ya le ofrece.",
        "This model is offered no tools here.": "Aquí no se ofrece ninguna herramienta a este modelo.",
        "As the instance sets it (%(level)s)": "Como lo define la instancia (%(level)s)",
        "Where a new chat with this model starts. Change it in the chat for that chat only.": "Con qué empieza un chat nuevo con este modelo. Cámbielo en el chat para ese chat solamente.",
        "Follow the instance (%(language)s)": "Seguir a la instancia (%(language)s)",
        "dark": "oscuro",
        "light": "claro",
        "Follow the server (%(zone)s)": "Seguir al servidor (%(zone)s)",
        "Saved. It is %(time)s where you are.": "Guardado. Donde está usted son las %(time)s.",
        "It is currently %(time)s where you are.": "Donde está usted son ahora las %(time)s.",
        "Install": "Instalar",
        "The voice list could not be read: %(error)s": "No se pudo leer la lista de voces: %(error)s",
        "%(n)s available.": "Disponibles: %(n)s.",
        "An ISO code such as <code>en</code> or <code>sk</code>. Empty lets the server work it out, which is usually best.": "Un código ISO como <code>en</code> o <code>sk</code>. Vacío deja que lo deduzca el servidor, que suele ser lo mejor.",
        "What models remember about you": "Lo que los modelos recuerdan de usted",
        "One fact per record, at most %(n)s characters. Never put a password or a key here — it is sent to the model with every message.": "Un dato por registro, de %(n)s caracteres como máximo. No ponga nunca aquí una contraseña ni una clave: se envía al modelo con cada mensaje.",
        "That connection no longer exists.": "Esa conexión ya no existe.",
        "The base URL must start with http:// or https://": "La URL base debe empezar por http:// o https://",
        "%(name)s: found 1 model.": "%(name)s: 1 modelo encontrado.",
        "%(name)s: found %(count)s models.": "%(name)s: modelos encontrados: %(count)s.",
        "Spoke the test phrase: %(size)s bytes of audio.": "Ha dicho la frase de prueba: %(size)s bytes de audio.",
        "Heard \"%(text)s\".": "Se ha oído «%(text)s».",
        "Heard nothing, as expected.": "No se ha oído nada, como era de esperar.",
        "The endpoint answered. %(heard)s": "El endpoint ha respondido. %(heard)s",
        "No such data group.": "No existe ese grupo de datos.",
        "A data group needs a name.": "Un grupo de datos necesita un nombre.",
        "Extraction saved.": "Extracción guardada.",
        "Search saved.": "Búsqueda guardada.",
        "Search saved. Rebuild the index to use the new model.": "Búsqueda guardada. Reconstruya el índice para usar el nuevo modelo.",
        "Found 1 checkpoint, %(samplers)s samplers and %(schedulers)s schedulers.": "Encontrados: 1 checkpoint, samplers: %(samplers)s, schedulers: %(schedulers)s.",
        "Found %(checkpoints)s checkpoints, %(samplers)s samplers and %(schedulers)s schedulers.": "Encontrados: checkpoints: %(checkpoints)s, samplers: %(samplers)s, schedulers: %(schedulers)s.",
        "That workflow no longer exists.": "Ese flujo de trabajo ya no existe.",
        "A workflow needs a name.": "Un flujo de trabajo necesita un nombre.",
        "The name the model uses must be lowercase letters, digits, hyphens or underscores, and start with a letter or digit.": "El nombre que usa el modelo debe constar de letras minúsculas, dígitos, guiones o guiones bajos, y empezar por una letra o un dígito.",
        "There is already a workflow called “%(slug)s”.": "Ya existe un flujo de trabajo llamado «%(slug)s».",
        "Paste the workflow, in ComfyUI's API format.": "Pegue el flujo de trabajo en el formato API de ComfyUI.",
        "That is not valid JSON: %(error)s": "Eso no es JSON válido: %(error)s",
        "A ComfyUI API workflow is a JSON object keyed by node id. Use “Export (API)” in ComfyUI rather than “Save”.": "Un flujo de trabajo de la API de ComfyUI es un objeto JSON cuyas claves son ids de nodo. Use «Export (API)» en ComfyUI en lugar de «Save».",
        "The workflow never uses %(placeholder)s, so every image would be the same. Put it where the text prompt goes.": "El flujo de trabajo nunca usa %(placeholder)s, así que todas las imágenes serían iguales. Póngalo donde va el prompt de texto.",
        "Unknown placeholder %(placeholder)s.": "Marcador desconocido: %(placeholder)s.",
        "Added %(name)s.": "Añadido: %(name)s.",
        "Deleted %(name)s.": "Eliminado: %(name)s.",
        "Saved %(name)s.": "Guardado: %(name)s.",
        "Fetch a page": "Obtener una página",
        "Ask the reader": "Preguntar al lector",
        "That model no longer exists.": "Ese modelo ya no existe.",
        "All": "Todos",
        "Enabled": "Activados",
        "Disabled": "Desactivados",
        "Restricted": "Restringidos",
        "%(n)s model(s) updated.": "Modelos actualizados: %(n)s.",
        "This model's template accepts: %(efforts)s.": "La plantilla de este modelo acepta: %(efforts)s.",
        "The endpoint gave up its chat template, but nothing in it names a set of reasoning efforts. Either this model does not take one, or it accepts anything and never checks.": "El endpoint ha entregado su plantilla de chat, pero nada en ella nombra un conjunto de esfuerzos de razonamiento. O este modelo no acepta ninguno, o lo acepta todo y nunca comprueba.",
        "This endpoint does not publish its chat template, so there is nothing to read. llama.cpp does; OpenAI and vLLM do not.": "Este endpoint no publica su plantilla de chat, así que no hay nada que leer. llama.cpp sí lo hace; OpenAI y vLLM, no.",
        "Now the default model.": "Ahora es el modelo predeterminado.",
        "Image updated.": "Imagen actualizada.",
        "Image removed.": "Imagen quitada.",
        "No such image.": "No existe esa imagen.",
        "An ordinary chat": "Un chat normal",
        "A scheduled task, running unattended": "Una tarea programada, sin supervisión",
        'A subagent sent by another model': 'Un subagente enviado por otro modelo',
        "%(provider)s returned 1 result.": "%(provider)s ha devuelto 1 resultado.",
        "%(provider)s returned %(n)s results.": "%(provider)s: resultados: %(n)s.",
        "That suggestion no longer exists.": "Esa sugerencia ya no existe.",
        "A suggestion needs a name.": "Una sugerencia necesita un nombre.",
        "That is already %(n)s, which is plenty.": "Ya hay %(n)s, que es más que suficiente.",
        "Text — HTML reduced to prose": "Texto: HTML reducido a prosa",
        "JSON — parsed, narrowed by the path below": "JSON: analizado y acotado por la ruta de abajo",
        "Raw — exactly as it arrived": "Sin procesar: exactamente como llegó",
        "None — this endpoint needs no credential": "Ninguna: este endpoint no necesita credencial",
        "Bearer token in a header": "Token Bearer en una cabecera",
        "The header named below, verbatim": "La cabecera indicada abajo, literalmente",
        "A query parameter named below": "Un parámetro de consulta indicado abajo",
        "That tool no longer exists.": "Esa herramienta ya no existe.",
        "A tool needs a name.": "Una herramienta necesita un nombre.",
        "The identifier must be lowercase letters, digits, hyphens or underscores, start with a letter or digit, and be at most 48 characters. It is the name the model calls.": "El identificador debe constar de letras minúsculas, dígitos, guiones o guiones bajos, empezar por una letra o un dígito y tener como máximo 48 caracteres. Es el nombre al que llama el modelo.",
        "“%(slug)s” is the name of a built-in tool. Choose another.": "«%(slug)s» es el nombre de una herramienta integrada. Elija otro.",
        "There is already a tool called “%(slug)s”.": "Ya existe una herramienta llamada «%(slug)s».",
        "%(method)s is not a method this can send.": "%(method)s no es un método que se pueda enviar.",
        "The parameters are not valid JSON: %(error)s": "Los parámetros no son JSON válido: %(error)s",
        "The parameters must be a JSON object whose \"type\" is \"object\".": "Los parámetros deben ser un objeto JSON cuyo \"type\" sea \"object\".",
        "Arguments must be a JSON object.": "Los argumentos deben ser un objeto JSON.",
        "Those arguments are not a JSON object: %(error)s": "Esos argumentos no son un objeto JSON: %(error)s",
        "That server no longer exists.": "Ese servidor ya no existe.",
        "A server needs a name.": "Un servidor necesita un nombre.",
        "The identifier must be lowercase letters, digits, hyphens or underscores, and at most 24 characters. It prefixes every tool name this server offers.": "El identificador debe constar de letras minúsculas, dígitos, guiones o guiones bajos, y tener como máximo 24 caracteres. Se antepone a cada nombre de herramienta que ofrece este servidor.",
        "There is already a server called “%(slug)s”.": "Ya existe un servidor llamado «%(slug)s».",
        "Added %(name)s, but it could not be reached: %(error)s": "Se ha añadido %(name)s, pero no se ha podido contactar con él: %(error)s",
        "Added %(name)s — %(count)s tool(s).": "Añadido %(name)s; herramientas: %(count)s.",
        "%(name)s: found 1 tool.": "%(name)s: 1 herramienta encontrada.",
        "%(name)s: found %(count)s tools.": "%(name)s: herramientas encontradas: %(count)s.",
        "The update helper is not installed on this host.": "El ayudante de actualización no está instalado en este host.",
        "Request withdrawn.": "Solicitud retirada.",
        "That user no longer exists.": "Ese usuario ya no existe.",
        "That group no longer exists.": "Ese grupo ya no existe.",
        "That email is already registered.": "Ese correo electrónico ya está registrado.",
        "Created %(email)s.": "Creado: %(email)s.",
        "That is the only administrator. Promote someone else first.": "Es el único administrador. Promueva primero a otra persona.",
        "Saved %(email)s.": "Guardado: %(email)s.",
        "You cannot delete your own account.": "No puede eliminar su propia cuenta.",
        "That is the only administrator.": "Es el único administrador.",
        "Deleted %(email)s.": "Eliminado: %(email)s.",
        "A group needs a name.": "Un grupo necesita un nombre.",
        "A group with that name already exists.": "Ya existe un grupo con ese nombre.",
        "Created %(name)s.": "Creado: %(name)s.",
        "Default permissions saved.": "Permisos predeterminados guardados.",
        "Dictation is not enabled on this instance.": "El dictado no está activado en esta instancia.",
        "That recording is too long.": "Esa grabación es demasiado larga.",
        "The recording was empty.": "La grabación estaba vacía.",
        "Read-aloud is not enabled on this instance.": "La lectura en voz alta no está activada en esta instancia.",
        "There is nothing to read out.": "No hay nada que leer en voz alta.",
        "That chat no longer exists.": "Ese chat ya no existe.",
        "That message no longer exists.": "Ese mensaje ya no existe.",
        "Too many failed attempts. Try again in %(seconds)s seconds.": "Demasiados intentos fallidos. Vuelva a intentarlo dentro de %(seconds)s segundos.",
        "That email and password do not match.": "Ese correo electrónico y esa contraseña no coinciden.",
        "This account has been deactivated. Ask an administrator.": "Esta cuenta se ha desactivado. Pregunte a un administrador.",
        "Registration is closed. Ask an administrator for an account.": "El registro está cerrado. Pida una cuenta a un administrador.",
        "Please enter a name.": "Introduzca un nombre.",
        "Please enter a valid email address.": "Introduzca una dirección de correo electrónico válida.",
        "An account with that email already exists.": "Ya existe una cuenta con ese correo electrónico.",
        "This chat runs on a device, which keeps its own history. Send a new message instead.": "Este chat se ejecuta en un dispositivo, que guarda su propio historial. Envíe un mensaje nuevo en su lugar.",
        "The inspector is restricted to administrators.": "El inspector está reservado a los administradores.",
        "Wait for the current reply to finish, then compact.": "Espere a que termine la respuesta actual y luego compacte.",
        "There is nothing here to summarise yet.": "Aquí aún no hay nada que resumir.",
        "Not compacted: %(error)s": "No compactado: %(error)s",
        "The device returned no summary, so nothing changed.": "El dispositivo no ha devuelto ningún resumen, así que no ha cambiado nada.",
        "Compaction is turned off: its prompt is empty under Admin → Prompts.": "La compactación está desactivada: su prompt está vacío en Administración → Prompts.",
        "This chat has no model that can summarise it -- pick one in the composer first.": "Este chat no tiene ningún modelo que pueda resumirlo; elija uno primero en el editor de mensajes.",
        "Could not compact: %(error)s": "No se ha podido compactar: %(error)s",
        "The model returned no summary, so nothing changed.": "El modelo no ha devuelto ningún resumen, así que no ha cambiado nada.",
        "Say what to turn on or off.": "Indique qué activar o desactivar.",
        "Too many things switched off.": "Hay demasiadas cosas desactivadas.",
        "You already have 1 reply being written, which is this account's limit. Wait for one to finish.": "Ya tiene 1 respuesta en curso, que es el límite de esta cuenta. Espere a que termine.",
        "You already have %(n)s replies being written, which is this account's limit. Wait for one to finish.": "Ya tiene respuestas en curso (%(n)s), que es el límite de esta cuenta. Espere a que termine una.",
        "There are already %(n)s messages waiting to be sent.": "Ya hay mensajes esperando para enviarse: %(n)s.",
        "A background job's message cannot be edited.": "El mensaje de una tarea en segundo plano no se puede editar.",
        "A message cannot be empty.": "Un mensaje no puede estar vacío.",
        "Wait for the current reply to finish, or stop it.": "Espere a que termine la respuesta actual, o deténgala.",
        "There is no plan on that message.": "Ese mensaje no tiene ningún plan.",
        "That message is not waiting to be sent.": "Ese mensaje no está esperando para enviarse.",
        "That question is no longer waiting for an answer.": "Esa pregunta ya no está esperando respuesta.",
        "This chat will not ask about 1 more action. Clear that from the menu beside the composer.": "Este chat no preguntará por 1 acción más. Puede borrarlo desde el menú junto al editor de mensajes.",
        "This chat will not ask about %(n)s more actions. Clear that from the menu beside the composer.": "Este chat no preguntará por más acciones (%(n)s). Puede borrarlo desde el menú junto al editor de mensajes.",
        "Allowed once. A command line that runs more than one thing cannot be stored as a rule, so this chat will ask again.": "Permitido una vez. Una línea de comandos que ejecuta más de una cosa no se puede guardar como regla, así que este chat volverá a preguntar.",
        "A chat's connection is fixed when it is created. Start a new chat to work somewhere else.": "La conexión de un chat se fija al crearlo. Inicie un chat nuevo para trabajar en otro sitio.",
        "You may not change the model for a chat.": "No tiene permiso para cambiar el modelo de un chat.",
        "That model is in another data group than this chat (%(group)s), so it cannot be given this chat's history. Start a new chat with it instead.": "Ese modelo está en otro grupo de datos distinto del de este chat (%(group)s), así que no se le puede dar el historial de este chat. Inicie un chat nuevo con él.",
        "That model is not available to you.": "Ese modelo no está disponible para usted.",
        "You may not set a system prompt.": "No tiene permiso para definir un prompt de sistema.",
        "You may not change sampling parameters.": "No tiene permiso para cambiar los parámetros de muestreo.",
        "That reply no longer exists.": "Esa respuesta ya no existe.",
        "This area is restricted to administrators.": "Esta zona está reservada a los administradores.",
        "You do not have permission to do that.": "No tiene permiso para hacer eso.",
        "No such device.": "No existe ese dispositivo.",
        "That file no longer exists.": "Ese archivo ya no existe.",
        "That file is part of a sent message.": "Ese archivo forma parte de un mensaje enviado.",
        "That file is no longer on disk.": "Ese archivo ya no está en el disco.",
        "That folder no longer exists.": "Esa carpeta ya no existe.",
        "Folders cannot be nested more than %(n)s deep.": "Las carpetas no se pueden anidar más de %(n)s niveles.",
        "A folder cannot be moved inside itself.": "Una carpeta no se puede mover dentro de sí misma.",
        "Memory added.": "Memoria añadida.",
        "That memory no longer exists.": "Esa memoria ya no existe.",
        "Memory updated.": "Memoria actualizada.",
        "Memory removed.": "Memoria eliminada.",
        "You cannot manage folders.": "No puede gestionar carpetas.",
        "Default model updated.": "Modelo predeterminado actualizado.",
        "Saved for %(model)s.": "Guardado para %(model)s.",
        "Audio preferences updated.": "Preferencias de audio actualizadas.",
        "Your current password is not correct.": "Su contraseña actual no es correcta.",
        "The new passwords do not match.": "Las contraseñas nuevas no coinciden.",
        "That is already your password.": "Esa ya es su contraseña.",
        "You may not manage your own data groups.": "No tiene permiso para gestionar sus propios grupos de datos.",
        "Data groups updated.": "Grupos de datos actualizados.",
        "Data group created.": "Grupo de datos creado.",
        "Personalisation is off here.": "La personalización está desactivada aquí.",
        "Personalisation saved.": "Personalización guardada.",
        "There is no model configured to work this out, so fill it in yourself.": "No hay ningún modelo configurado para interpretarlo, así que rellénelo usted.",
        "That schedule is not available.": "Esa programación no está disponible.",
        "The shell exited.": "El shell ha terminado.",
        "This terminal was closed after sitting idle.": "Este terminal se cerró tras estar inactivo.",
        "LLeMbas restarted, so this shell was closed.": "LLeMbas se ha reiniciado, así que este shell se cerró.",
        "The connection behind this terminal was closed.": "Se ha cerrado la conexión que había detrás de este terminal.",
        "The connection to the machine was lost.": "Se ha perdido la conexión con la máquina.",
        "You do not have permission to open a terminal.": "No tiene permiso para abrir un terminal.",
        "This is an ordinary chat, so it has no machine to open a shell on.": "Es un chat normal, así que no tiene ninguna máquina en la que abrir un shell.",
        "The terminal is switched off on this instance.": "El terminal está desactivado en esta instancia.",
        "That device is not yours.": "Ese dispositivo no es suyo.",
        "%(device)s is not linked right now.": "%(device)s no está vinculado en este momento.",
        "This chat is not on a linked device, so it has no shell to open.": "Este chat no está en un dispositivo vinculado, así que no tiene ningún shell que abrir.",
        "The shell could not be started.": "No se ha podido iniciar el shell.",
        "Reconnecting: output arrived faster than this window could draw it.": "Reconectando: la salida llegó más rápido de lo que esta ventana podía dibujarla.",
        "This terminal closed.": "Este terminal se ha cerrado.",
        "There is no such token.": "No existe ese token.",
        "Something went wrong.": "Algo ha fallado.",
        "Password must be at least %(n)s characters.": "La contraseña debe tener al menos %(n)s caracteres.",
        "Start chats": "Iniciar chats",
        "Create new conversations.": "Crear conversaciones nuevas.",
        "Delete chats": "Eliminar chats",
        "Delete their own conversations.": "Eliminar sus propias conversaciones.",
        "Set system prompts": "Definir prompts de sistema",
        "Give an individual chat its own system prompt.": "Dar a un chat concreto su propio prompt de sistema.",
        "Adjust sampling": "Ajustar el muestreo",
        "Change temperature, top-p and similar per chat.": "Cambiar la temperatura, top-p y similares por chat.",
        "Choose the model": "Elegir el modelo",
        "Switch a chat to a different model. Without this, chats use the default.": "Cambiar un chat a otro modelo. Sin esto, los chats usan el predeterminado.",
        "Manage folders": "Gestionar carpetas",
        "Create, rename, nest and delete folders.": "Crear, renombrar, anidar y eliminar carpetas.",
        "Attach files": "Adjuntar archivos",
        "Attach images, PDFs and text files to a message. Images only reach models marked as having vision.": "Adjuntar imágenes, PDF y archivos de texto a un mensaje. Las imágenes solo llegan a los modelos marcados con visión.",
        "Search the web": "Buscar en la web",
        "Let a model look things up while it answers. Only offered to models marked as supporting tools, and only when web search is configured.": "Permitir que un modelo busque cosas mientras responde. Solo se ofrece a los modelos marcados como compatibles con herramientas, y solo cuando la búsqueda web está configurada.",
        "Let a model retrieve one web page and read it, given its address. Addresses on this machine and this network are refused unless an administrator has allowed them.": "Permitir que un modelo obtenga una página web a partir de su dirección y la lea. Las direcciones de esta máquina y de esta red se rechazan salvo que un administrador las haya permitido.",
        "Generate images": "Generar imágenes",
        "Let a model draw a picture and show it in the conversation. Only offered when an image generator has been configured, and every generation spends time on whatever machine is running it.": "Permitir que un modelo dibuje una imagen y la muestre en la conversación. Solo se ofrece cuando hay un generador de imágenes configurado, y cada generación consume tiempo en la máquina que lo ejecute.",
        "Use custom tools": "Usar herramientas personalizadas",
        "Let a model call the HTTP tools an administrator has defined. Which ones depends on the groups each tool is restricted to.": "Permitir que un modelo llame a las herramientas HTTP que ha definido un administrador. Cuáles depende de los grupos a los que esté restringida cada herramienta.",
        "Use MCP servers": "Usar servidores MCP",
        "Let a model call tools from the MCP servers an administrator has added. Which ones depends on the groups each server is restricted to.": "Permitir que un modelo llame a herramientas de los servidores MCP que ha añadido un administrador. Cuáles depende de los grupos a los que esté restringido cada servidor.",
        "Let them start agent chats on a LLeMbas CLI they have linked: its model reads files, writes files and runs commands on that machine, within the CLI's own limits and the chat's mode. Nothing runs on this server.": "Permitir iniciar chats de agente en una LLeMbas CLI vinculada: su modelo lee archivos, escribe archivos y ejecuta comandos en esa máquina, dentro de los límites propios de la CLI y del modo del chat. Nada se ejecuta en este servidor.",
        "Open an interactive shell on their linked device, from inside an agent chat, where the device allows it. What they type there is theirs: the chat's mode governs the model, not the person at the keyboard.": "Abrir un shell interactivo en su dispositivo vinculado, desde dentro de un chat de agente, si el dispositivo lo permite. Lo que se escribe ahí es de quien lo escribe: el modo del chat gobierna al modelo, no a la persona que está al teclado.",
        'Let a model hand a self-contained piece of work to a second one that runs on its own and reports back — reading and searching in parallel rather than one thing at a time. A subagent cannot ask questions, cannot spawn subagents of its own, and can only do what this chat could already do without stopping to ask.': 'Permitir que un modelo encargue una tarea autónoma a un segundo modelo que trabaja por su cuenta e informa al terminar: leer y buscar en paralelo en lugar de una cosa cada vez. Un subagente no puede hacer preguntas, no puede lanzar subagentes propios y solo puede hacer lo que este chat ya podría hacer sin detenerse a preguntar.',
        "Be asked questions": "Recibir preguntas",
        "Let a model stop mid-reply and ask you something, with answers to pick from or a box to write your own.": "Permitir que un modelo se detenga a mitad de respuesta y le pregunte algo, con respuestas para elegir o un cuadro para escribir la suya.",
        "Set things to run later, on their own — once, or on a repeating timetable. This spends model time with nobody at the keyboard, so it is a capability chosen on purpose rather than one everybody has.": "Programar cosas para que se ejecuten más tarde por sí solas: una vez o con un calendario que se repite. Esto gasta tiempo de modelo sin nadie al teclado, así que es una capacidad que se concede a propósito, no una que tenga todo el mundo.",
        "Dictate messages": "Dictar mensajes",
        "Speak a message instead of typing it. Needs a transcription endpoint.": "Decir un mensaje en lugar de escribirlo. Necesita un endpoint de transcripción.",
        "Play replies aloud": "Reproducir respuestas en voz alta",
        "Have a reply read out. Needs a speech endpoint.": "Hacer que se lea una respuesta en voz alta. Necesita un endpoint de voz.",
        "Use the library": "Usar la biblioteca",
        "Remember things": "Recordar cosas",
        "Let a model record short facts about this user, shown to it on every turn.": "Permitir que un modelo anote datos breves sobre este usuario, que se le muestran en cada turno.",
        "Use and write skills": "Usar y escribir habilidades",
        "Let a model follow saved instructions, and write new ones. Every change is recorded and can be rolled back.": "Permitir que un modelo siga instrucciones guardadas y escriba otras nuevas. Cada cambio queda registrado y se puede revertir.",
        "Record memories": "Anotar memorias",
        "Let a model add and forget short facts about this person. Without it, the memories it already has are still shown to it every turn.": "Permitir que un modelo añada y olvide datos breves sobre esta persona. Sin esto, se le siguen mostrando en cada turno las memorias que ya tiene.",
        "Write skills": "Escribir habilidades",
        "Let a model write new skills and change existing ones. Without it, it follows the skills that are there and cannot add to them — which is the setting for an instance whose skills are curated by hand.": "Permitir que un modelo escriba habilidades nuevas y cambie las existentes. Sin esto, sigue las habilidades que hay y no puede añadir más, que es el ajuste para una instancia cuyas habilidades se mantienen a mano.",
        "Manage their own data groups": "Gestionar sus propios grupos de datos",
        "Make personal data groups, choose which of them each connection reads for this person, and move their own records between groups.": "Crear grupos de datos personales, elegir cuál de ellos lee cada conexión para esta persona y mover sus propios registros entre grupos.",
        "Use the API": "Usar la API",
        "Make API tokens and sign devices in (the LLeMbas CLI's /login): their own models through /v1, as themselves, counted in their usage.": "Crear tokens de API e iniciar sesión en dispositivos (el /login de la CLI de LLeMbas): sus propios modelos a través de /v1, en su propio nombre, contabilizados en su consumo.",
        "See who signed in, who changed what and which devices were signed in, across the instance.": "Ver quién inició sesión, quién cambió qué y qué dispositivos iniciaron sesión, en toda la instancia.",
        "Workspace": "Espacio de trabajo",
        "Agent": "Agente",
        "API": "API",
        "Tools a model may use": "Herramientas que puede usar un modelo",
        "Agents, devices and the API": "Agentes, dispositivos y la API",
        "Scheduling and reports": "Programación e informes",
        "Other people": "Otras personas",
        "Start new chats.": "Iniciar chats nuevos.",
        "Delete your own chats.": "Eliminar sus propios chats.",
        "Give a chat its own system prompt.": "Dar a un chat su propio prompt de sistema.",
        "Change temperature, top-p and the like for a chat.": "Cambiar la temperatura, top-p y similares en un chat.",
        "Switch a chat to another model.": "Cambiar un chat a otro modelo.",
        "Attach images, PDFs and text files to a message.": "Adjuntar imágenes, PDF y archivos de texto a un mensaje.",
        "Look things up on the web while answering.": "Buscar cosas en la web mientras responde.",
        "Read a web page from its address.": "Leer una página web a partir de su dirección.",
        "Draw pictures in the conversation.": "Dibujar imágenes en la conversación.",
        "Call the HTTP tools an administrator has defined.": "Llamar a las herramientas HTTP que ha definido un administrador.",
        "Use tools from the MCP servers an administrator has added.": "Usar herramientas de los servidores MCP que ha añadido un administrador.",
        'Hand a self-contained task to a subagent.': 'Encargar una tarea autónoma a un subagente.',
        "Stop mid-reply and ask you a question.": "Detenerse a mitad de respuesta y hacerle una pregunta.",
        "Start agent chats on a LLeMbas CLI you have linked.": "Iniciar chats de agente en una LLeMbas CLI que haya vinculado.",
        "Open a shell on your linked device from an agent chat.": "Abrir un shell en su dispositivo vinculado desde un chat de agente.",
        "Make API tokens and sign the LLeMbas CLI in as you.": "Crear tokens de API e iniciar sesión en la LLeMbas CLI en su nombre.",
        "Set work to run later, once or on a timetable.": "Programar trabajo para más tarde, una vez o con un calendario.",
        "Speak a message instead of typing it.": "Decir un mensaje en lugar de escribirlo.",
        "Have replies read aloud.": "Hacer que se lean las respuestas en voz alta.",
        "Let a model see what it remembers about you.": "Permitir que un modelo vea lo que recuerda de usted.",
        "Let a model add and forget facts about you.": "Permitir que un modelo añada y olvide datos sobre usted.",
        "Let a model follow your saved skills.": "Permitir que un modelo siga sus habilidades guardadas.",
        "Let a model write and change skills.": "Permitir que un modelo escriba y cambie habilidades.",
        "Make your own data groups and choose what each connection reads.": "Crear sus propios grupos de datos y elegir qué lee cada conexión.",
        "Read the instance's audit log.": "Leer el registro de auditoría de la instancia.",
        "Everything is shown to you before it happens.": "Todo se le muestra antes de que ocurra.",
        "Files are read and written freely; commands are shown to you first.": "Los archivos se leen y escriben libremente; los comandos se le muestran antes.",
        "Nothing is shown to you first. Only for work you would do yourself.": "No se le muestra nada antes. Solo para trabajo que haría usted mismo.",
        "Reads freely, changes nothing, and finishes by proposing a plan.": "Lee libremente, no cambia nada y termina proponiendo un plan.",
        "A terminal opens only on a linked LLeMbas CLI device.": "Un terminal solo se abre en un dispositivo con una LLeMbas CLI vinculada.",
        "This instance already has as many terminals open as it allows. Close one, or ask an administrator to raise the limit.": "Esta instancia ya tiene abiertos todos los terminales que permite. Cierre uno o pida a un administrador que suba el límite.",
        "No audio endpoint has been configured.": "No se ha configurado ningún endpoint de audio.",
        "The transcription endpoint returned no text.": "El endpoint de transcripción no ha devuelto texto.",
        "The endpoint returned a response that was not JSON.": "El endpoint ha devuelto una respuesta que no era JSON.",
        "Waybread for the long road of thought.": "Pan del camino para el largo viaje del pensamiento.",
        "Speak friend and enter.": "Habla, amigo, y entra.",
        "No road from here": "No hay camino desde aquí",
        "The Road goes ever on and on — but not without a connection.": "El Camino sigue y sigue, pero no sin conexión.",
        "Speak friend and enter. This door is not yours to open.": "Habla, amigo, y entra. Pero esta puerta no le corresponde abrirla.",
        "Not all those who wander are lost. This page, however, is.": "No todos los que vagan están perdidos. Esta página, en cambio, sí.",
        "The Road goes ever on, but this stretch of it has washed out.": "El Camino sigue y sigue, pero este tramo se lo ha llevado el agua.",
        "This chat has no model selected.": "Este chat no tiene ningún modelo seleccionado.",
        "No enabled connection currently offers the model '%(model)s'. Pick another model for this chat.": "Ninguna conexión activada ofrece ahora el modelo '%(model)s'. Elija otro modelo para este chat.",
        "This chat belongs to the data group %(chat_group)s, and its model is now in %(model_group)s, so it cannot be sent this chat's history. Pick a model in %(chat_group)s, or start a new chat.": "Este chat pertenece al grupo de datos %(chat_group)s y su modelo está ahora en %(model_group)s, así que no se le puede enviar el historial de este chat. Elija un modelo de %(chat_group)s o inicie un chat nuevo.",
        "The default group cannot be deleted.": "El grupo predeterminado no se puede eliminar.",
        "%(n)s %(label)s": "%(label)s: %(n)s",
        "The group still holds %(listed)s. Move them out first.": "El grupo aún contiene %(listed)s. Sáquelos primero.",
        "This account cannot run agent chats.": "Esta cuenta no puede ejecutar chats de agente.",
        "This instance serves the API only; agent chats are switched off.": "Esta instancia solo sirve la API; los chats de agente están desactivados.",
        "Agent chats are switched off on this instance.": "Los chats de agente están desactivados en esta instancia.",
        "You no longer have permission to run agent chats.": "Ya no tiene permiso para ejecutar chats de agente.",
        "This chat's device is no longer signed in as you.": "El dispositivo de este chat ya no tiene su sesión iniciada.",
        "Taking in what you just added…": "Incorporando lo que acaba de añadir…",
        "The device reported an error.": "El dispositivo ha informado de un error.",
        "That image's dimensions are implausibly large.": "Las dimensiones de esa imagen son inverosímilmente grandes.",
        "That image could not be read. Is it corrupt?": "No se ha podido leer esa imagen. ¿Está dañada?",
        "That file is not text, and is not a format LLeMbas can read.": "Ese archivo no es texto ni está en un formato que LLeMbas pueda leer.",
        "That is not an image.": "Eso no es una imagen.",
        "That file is empty.": "Ese archivo está vacío.",
        "Files must be under %(mb)s MB.": "Los archivos deben ocupar menos de %(mb)s MB.",
        "Something went wrong while generating this reply.": "Algo ha fallado al generar esta respuesta.",
        "Summarising earlier messages…": "Resumiendo mensajes anteriores…",
        "Your reply is ready.": "Su respuesta está lista.",
        "Waiting for your answer…": "Esperando su respuesta…",
        "Waiting for your answers…": "Esperando sus respuestas…",
        "Waiting for you to allow %(tool)s…": "Esperando a que permita %(tool)s…",
        "Waiting for you to allow %(n)s actions…": "Esperando a que permita las acciones (%(n)s)…",
        "A memory cannot be empty.": "Una memoria no puede estar vacía.",
        "There are already %(n)s memories, which is the limit, so nothing was saved. Do not remove one to make room — you are not shown all of them and would be guessing. Say that the limit has been reached, and put this in a note instead.": "Ya hay %(n)s memorias, que es el límite, así que no se ha guardado nada. No elimines ninguna para hacer sitio: no se te muestran todas y estarías adivinando. Di que se ha alcanzado el límite y pon esto en una nota.",
        "A reply is still being written in one of your chats. Stop it, or wait for it to finish, and try again.": "Todavía se está escribiendo una respuesta en uno de sus chats. Deténgala o espere a que termine, y vuelva a intentarlo.",
        "%(n)s replies are still being written in your chats. Stop them, or wait for them to finish, and try again.": "Todavía se están escribiendo respuestas en sus chats (%(n)s). Deténgalas o espere a que terminen, y vuelva a intentarlo.",
        "Your schedule “%(title)s” is running right now. Try again when it has finished.": "Su programación «%(title)s» se está ejecutando ahora mismo. Vuelva a intentarlo cuando haya terminado.",
        "That does not describe a time anything could run at. Say when it should happen — a date and time, or how often.": "Eso no describe ningún momento en que algo pueda ejecutarse. Diga cuándo debe ocurrir: una fecha y hora, o con qué frecuencia.",
        "That schedule has no next run — its time has already passed.": "Esa programación no tiene siguiente ejecución: su hora ya ha pasado.",
        "You already have %(limit)s schedules, which is the most this instance allows. Remove one before adding another.": "Ya tiene %(limit)s programaciones, el máximo que permite esta instancia. Elimine una antes de añadir otra.",
        "Start a session": "Iniciar una sesión",
        "Open a fresh conversation with nothing assumed.": "Abrir una conversación nueva sin dar nada por supuesto.",
        "What can you do?": "¿Qué sabes hacer?",
        "Have the model say which tools, instructions and limits it has.": "Que el modelo diga qué herramientas, instrucciones y límites tiene.",
        "Show me some code": "Enséñame algo de código",
        "See how the model writes, in a language of its own choosing.": "Ver cómo escribe el modelo, en un lenguaje de su elección.",
        "Tell me something": "Cuéntame algo",
        "A fact worth knowing, from a subject picked at random.": "Un dato que vale la pena saber, de un tema elegido al azar.",
        "Fetching pages": "Obtener páginas",
        "Asking you questions": "Hacerle preguntas",
        "Generating images": "Generar imágenes",
        "Scheduling work": "Programar trabajo",
        'Sending subagents': 'Enviar subagentes',
        "Running commands": "Ejecutar comandos",
        "Updating in a moment — try again shortly.": "Actualizando en un momento: vuelva a intentarlo en breve.",
        "The backup before the update failed, so nothing was requested: %(error)s": "Falló la copia de seguridad previa a la actualización, así que no se ha solicitado nada: %(error)s",
        "The file was empty.": "El archivo estaba vacío.",
        "Images must be under %(mb)s MB.": "Las imágenes deben ocupar menos de %(mb)s MB.",
        "That does not look like a PNG, JPEG, WEBP or GIF image.": "Eso no parece una imagen PNG, JPEG, WEBP ni GIF.",
        "Switch to the light theme": "Cambiar al tema claro",
        "Switch to the dark theme": "Cambiar al tema oscuro",
        "Copied": "Copiado",
        "Upload failed.": "La subida ha fallado.",
        "Attach a web page": "Adjuntar una página web",
        "The page is fetched now and its text attached, so it will not change between writing this and sending it.": "La página se obtiene ahora y se adjunta su texto, así que no cambiará entre que escribe esto y lo envía.",
        "Fetch": "Obtener",
        "Close": "Cerrar",
        "Where this chat works on the device: its trusted places and anything in them. The device has the last word.": "Dónde trabaja este chat en el dispositivo: sus lugares de confianza y lo que contienen. El dispositivo tiene la última palabra.",
        "Where this chat starts, and what a relative path is measured from. You can walk anywhere the account can reach.": "Dónde empieza este chat y desde dónde se mide una ruta relativa. Puede moverse a cualquier sitio al que llegue la cuenta.",
        "Path": "Ruta",
        "Use this directory": "Usar esta carpeta",
        "Could not reach that machine.": "No se ha podido contactar con esa máquina.",
        "Already installed — you are using the installed app now.": "Ya está instalada: ahora mismo está usando la aplicación instalada.",
        "This page is not a secure context, so the browser will not install it. That means plain http, or https with a certificate this device does not trust — a private or self-signed certificate has to be installed on the device before any browser will treat the site as secure.": "Esta página no es un contexto seguro, así que el navegador no la instalará. Eso significa http simple, o https con un certificado en el que este dispositivo no confía: un certificado privado o autofirmado tiene que instalarse en el dispositivo antes de que un navegador trate el sitio como seguro.",
        "The service worker could not be registered, so the browser will not offer an install. The usual cause is a certificate this device does not trust. The browser said: %(reason)s": "No se ha podido registrar el service worker, así que el navegador no ofrecerá la instalación. La causa habitual es un certificado en el que este dispositivo no confía. El navegador dijo: %(reason)s",
        "This browser does not support installing. On iOS, use Share → Add to Home Screen.": "Este navegador no admite la instalación. En iOS, use Compartir → Añadir a pantalla de inicio.",
        "Everything this end is ready and your browser has not offered an install. Some never do — Firefox and desktop Safari — and Chrome will not offer one twice for the same app.": "Por esta parte todo está listo y su navegador no ha ofrecido la instalación. Algunos no lo hacen nunca (Firefox y Safari de escritorio), y Chrome no la ofrece dos veces para la misma aplicación.",
        "A new version is ready. Reload to use it.": "Hay una versión nueva lista. Recargue para usarla.",
        "Reload": "Recargar",
        "Stop recording": "Detener la grabación",
        "Transcription failed.": "La transcripción ha fallado.",
        "Nothing was heard in that recording.": "No se ha oído nada en esa grabación.",
        "The microphone needs HTTPS or localhost. This page is served over plain HTTP, so the browser will not grant it.": "El micrófono necesita HTTPS o localhost. Esta página se sirve por HTTP simple, así que el navegador no lo permitirá.",
        "That reply could not be read out.": "No se ha podido leer esa respuesta en voz alta.",
        "Open the command menu": "Abrir el menú de comandos",
        "Send, from anywhere on the page": "Enviar, desde cualquier parte de la página",
        "Dictate": "Dictar",
        "Read the last reply aloud": "Leer en voz alta la última respuesta",
        "Sidebar": "Barra lateral",
        "↑ in an empty box": "↑ en un cuadro vacío",
        "Edit your last message": "Editar su último mensaje",
        "Close what is open, or stop the reply": "Cerrar lo que esté abierto, o detener la respuesta",
        "Copy and paste inside the terminal": "Copiar y pegar dentro del terminal",
        "Commands and keyboard shortcuts": "Comandos y atajos de teclado",
        "Tokens and context used by this chat": "Tokens y contexto que ha usado este chat",
        "Usage": "Consumo",
        "Could not read this chat's usage.": "No se ha podido leer el consumo de este chat.",
        "How hard a reasoning model should think": "Cuánto debe esforzarse un modelo de razonamiento",
        "Approval mode: manual, edit, auto or plan": "Modo de aprobación: manual, edit, auto o plan",
        "Modes: manual, edit, auto, plan.": "Modos: manual, edit, auto, plan.",
        "“%(mode)s” is not a mode.": "«%(mode)s» no es un modo.",
        "Mode set to %(mode)s.": "Modo: %(mode)s.",
        "Rename this chat": "Renombrar este chat",
        "the new title": "el nuevo título",
        "Give it a title: /title Something.": "Dele un título: /title Algo.",
        "Renamed.": "Renombrado.",
        "Show or hide the terminal": "Mostrar u ocultar el terminal",
        "Show or hide the request inspector": "Mostrar u ocultar el inspector de solicitudes",
        "Show or hide the sidebar": "Mostrar u ocultar la barra lateral",
        "Draw a picture": "Dibujar una imagen",
        "what to draw": "qué dibujar",
        "Say what to draw: /image a red bicycle in the rain.": "Diga qué dibujar: /image una bicicleta roja bajo la lluvia.",
        "Could not start the image.": "No se ha podido empezar la imagen.",
        "Start a new chat": "Iniciar un chat nuevo",
        "Start a temporary chat that saves nothing": "Iniciar un chat temporal que no guarda nada",
        "Carry on from where the reply stopped": "Seguir desde donde se detuvo la respuesta",
        "There is no reply to continue yet.": "Aún no hay ninguna respuesta que continuar.",
        "Stop the reply being written": "Detener la respuesta en curso",
        "Nothing is being written.": "No se está escribiendo nada.",
        "Your devices: the LLeMbas CLI signed in as you": "Sus dispositivos: la LLeMbas CLI con su sesión iniciada",
        "Your scheduled tasks": "Sus tareas programadas",
        "Effort set to %(level)s.": "Esfuerzo: %(level)s.",
        "Already summarising.": "Ya se está resumiendo.",
        "Summarise everything before the last reply? The messages stay in the transcript; they just stop being sent to the model.": "¿Resumir todo lo anterior a la última respuesta? Los mensajes siguen en la transcripción; simplemente dejan de enviarse al modelo.",
        "Compact this chat": "Compactar este chat",
        "Summarising the earlier messages…": "Resumiendo los mensajes anteriores…",
        "Could not compact.": "No se ha podido compactar.",
        "Could not compact this chat.": "No se ha podido compactar este chat.",
        "No command called “%(name)s”. It will be sent as a message.": "No hay ningún comando llamado «%(name)s». Se enviará como mensaje.",
        "Commands": "Comandos",
        "Commands and shortcuts": "Comandos y atajos",
        "Keyboard": "Teclado",
        "A message that starts with a slash but is not a command is sent as written. Type <span class='mono'>//</span> to start one with a literal slash.": "Un mensaje que empieza por una barra pero no es un comando se envía tal cual. Escriba <span class='mono'>//</span> para empezar uno con una barra literal.",
        "↑↓ choose · Tab complete · Enter run · Esc dismiss": "↑↓ elegir · Tab completar · Enter ejecutar · Esc cerrar",
        "↑↓ choose · Enter attach · Esc dismiss": "↑↓ elegir · Enter adjuntar · Esc cerrar",
        "Esc dismiss": "Esc cerrar",
        "Could not attach that.": "No se ha podido adjuntar.",
        "Choose a connection above, and this panel will open a shell on it.": "Elija una conexión arriba y este panel abrirá un shell en ella.",
        "Could not connect. If this instance is behind a proxy, it may not be passing WebSocket upgrades through.": "No se ha podido conectar. Si esta instancia está detrás de un proxy, puede que no deje pasar las actualizaciones a WebSocket.",
        "Connected. This shell is also open in another tab, and they share a size.": "Conectado. Este shell también está abierto en otra pestaña, y comparten tamaño.",
        "Connected.": "Conectado.",
        "Reconnecting…": "Reconectando…",
        "The terminal could not be loaded.": "No se ha podido cargar el terminal.",
        "This shell did not load the LLeMbas command markers, so there is no way to tell where the output of one command ends.": "Este shell no ha cargado los marcadores de comandos de LLeMbas, así que no hay forma de saber dónde termina la salida de un comando.",
        "Commands are no longer attached automatically.": "Los comandos ya no se adjuntan automáticamente.",
        "Every command you run will be put into the message box.": "Cada comando que ejecute se pondrá en el cuadro de mensaje.",
        "Every command you run will be sent as a message on its own.": "Cada comando que ejecute se enviará como un mensaje aparte.",
        "Nothing to send: select some output first.": "Nada que enviar: seleccione primero algo de la salida.",
        "Copied the last of the screen, as it appeared. This shell does not mark where commands begin.": "Se ha copiado el final de la pantalla, tal como aparecía. Este shell no marca dónde empiezan los comandos.",
        "Copied.": "Copiado.",
        "Value": "Valor",
        "OK": "Aceptar",
        "Model switched to %(model)s": "Modelo cambiado a %(model)s",
        "%(n)s new arrivals": "Novedades: %(n)s",
        "New message": "Mensaje nuevo",
        "Reply ready in “%(title)s”": "Respuesta lista en «%(title)s»",
        "This browser has no notifications to offer.": "Este navegador no ofrece notificaciones.",
        "Notifications are blocked for this site in your browser's own settings, which is the only place that can be undone.": "Las notificaciones están bloqueadas para este sitio en los propios ajustes de su navegador, que es el único lugar donde se puede deshacer.",
        "Left off — nothing was changed.": "Se deja desactivado: no se ha cambiado nada.",
        "Notifications on, including while LLeMbas is closed.": "Notificaciones activadas, también con LLeMbas cerrado.",
        "Notifications on while LLeMbas is open.": "Notificaciones activadas mientras LLeMbas esté abierto.",
        "Let LLeMbas tell you when a reply, a report or a scheduled run arrives while you are looking at something else?": "¿Permitir que LLeMbas le avise cuando llegue una respuesta, un informe o una ejecución programada mientras mira otra cosa?",
        "Turn on": "Activar",
        "Not now": "Ahora no",
        "Turn off notifications": "Desactivar notificaciones",
        "Blocked for this site in your browser's settings, which is the only place that can be undone.": "Bloqueadas para este sitio en los ajustes de su navegador, que es el único lugar donde se puede deshacer.",
        "On in this browser. Nothing is shown while you are looking at the page.": "Activadas en este navegador. No se muestra nada mientras mira la página.",
        "Off in this browser.": "Desactivadas en este navegador.",
        "Stop generating": "Detener la generación",
        "Send — it waits for its turn": "Enviar: espera su turno",
        "Sent now, taken in at the reply's next step or after it": "Se envía ahora y se incorpora en el siguiente paso de la respuesta o después",
        "the connection's own default": "el valor predeterminado de la conexión",
        "Choose a connection first — there is nothing to browse without one.": "Elija primero una conexión: sin ella no hay nada que explorar.",
    }
)

# --- 2.2.0: Anthropic connections and provider names -------------------------------------------
MESSAGES.update(
    {
        "Provider name": "Nombre del proveedor",
        "Type": "Tipo",
        "How clients such as the LLeMbas CLI name this connection's models: <code>provider/model</code>, for example <code>llama/bonsai</code>. Lowercase letters, digits and hyphens, unique among connections.": "Así nombran los clientes como LLeMbas CLI los modelos de esta conexión: <code>provider/model</code>, por ejemplo <code>llama/bonsai</code>. Minúsculas, dígitos y guiones, único entre las conexiones.",
        "llama": "llama",
        "A provider name is 1 to 32 lowercase letters, digits and hyphens, and starts with a letter or a digit.": "Un nombre de proveedor tiene de 1 a 32 minúsculas, dígitos y guiones, y empieza por una letra o un dígito.",
        "The connection “%(name)s” already uses the provider name “%(provider)s”.": "La conexión «%(name)s» ya usa el nombre de proveedor «%(provider)s».",
    }
)

# --- 2.3.0: sidebar and search -------------------------------------------
MESSAGES.update(
    {
        "Which sessions to show on %(device)s": "Qué sesiones mostrar en %(device)s",
        "All sessions": "Todas las sesiones",
        "Active sessions": "Sesiones activas",
        "Archived sessions": "Sesiones archivadas",
        "No archived sessions.": "No hay sesiones archivadas.",
        "No active sessions.": "No hay sesiones activas.",
        "Search…": "Buscar…",
        "What to search": "Qué buscar",
        "Chats & agent sessions": "Chats y sesiones de agente",
        "Type a word or a phrase to search everything you have here.": "Escribe una palabra o una frase para buscar en todo lo que tienes aquí.",
        "Show all": "Mostrar todo",
        "archived": "archivado",
        "Nothing matches “%(q)s”.": "Nada coincide con «%(q)s».",
    }
)

# --- 2.3.0: settings window and composer ---------------------------------
MESSAGES.update(
    {
        "Open as a page": "Abrir como página",
    }
)

# --- 2.4.0: credits worth money, every AI service over the API, the phone folder menu ---
MESSAGES.update(
    {
        "More for the folder %(name)s": "Más para la carpeta %(name)s",
        "Price": "Precio",
        "Chat models answer through the API's chat completions; embedding models only through its embeddings. A model saved before this existed answers both until it is set.": "Los modelos de chat responden por las chat completions de la API; los de embeddings, solo por sus embeddings. Un modelo guardado antes de este ajuste responde a ambos hasta que se defina.",
        "Cost": "Coste",
    }
)

# --- 1.1: the agent's directory, picked from the ones already used ---------------
MESSAGES.update(
    {
        "Choose a directory": "Elige un directorio",
        "Recent directories": "Directorios recientes",
        "Browse…": "Explorar…",
        "Choose the directory this agent works in before sending.": "Elige el directorio en el que trabaja este agente antes de enviar.",
    }
)

MESSAGES.update(
    {
        "Local": "Local",
        "This computer (%(host)s)": "Este equipo (%(host)s)",
        "This computer allows no folders yet. Add one in LLeMbas Desktop, or run <code>%(command)s</code>.": "Este equipo aún no permite ninguna carpeta. Añada una en LLeMbas Desktop o ejecute <code>%(command)s</code>.",
        "This device allows no folders yet. Add one there in LLeMbas Desktop, or run <code>%(command)s</code> on it.": "Este dispositivo aún no permite ninguna carpeta. Añada una allí en LLeMbas Desktop o ejecute <code>%(command)s</code> en él.",
    }
)

# --- 1.3: the plan in every chat, and Plan mode for a chat --------------------
MESSAGES.update(
    {
        "An older override, saved for <code>%(key)s</code> before it became part of this fragment — review it: it is no longer sent.": "Una modificación anterior, guardada para <code>%(key)s</code> antes de que pasara a formar parte de este fragmento — revísela: ya no se envía.",
        "Mode": "Modo",
        "Answers and acts as usual.": "Responde y actúa como de costumbre.",
        "Normal": "Normal",
        "Approving ends Plan mode: the model carries the plan out in this reply, keeping it current above the message box.": "Aprobarlo termina el modo Plan: el modelo lleva a cabo el plan en esta respuesta y lo mantiene al día encima del cuadro de mensaje.",
        "Carry out this plan? The model works through it in order, and the plan stays above the message box while it does.": "¿Llevar a cabo este plan? El modelo lo recorre en orden y el plan se queda encima del cuadro de mensaje mientras tanto.",
        "Show the whole plan": "Mostrar el plan completo",
        "This chat has no plan.": "Este chat no tiene plan.",
        "Waiting for you to look at the plan…": "Esperando a que revise el plan…",
        "Ask it something back": "Preguntarle algo a su vez",
        "Your question for the model…": "Su pregunta para el modelo…",
        "Keeping a plan": "Llevar un plan",
    }
)

# --- 1.6.0: background jobs, the helper panel, the subagent preamble ---
MESSAGES["A reply can hand a self-contained piece of work to a second model that runs on its own and reports back — several at once, which is what makes research fan out instead of queueing, and in the background, so the reply carries on and is told when the subagent is done. There are two kinds: explore, which reads and searches only, and general, which may also change things the chat itself may change. An agent chat's subagents run on its linked device instead, under the device's own limits."] = 'Una respuesta puede encargar una pieza de trabajo autónoma a un segundo modelo que trabaja por su cuenta e informa — varios a la vez, que es lo que hace que la investigación se ramifique en vez de hacer cola; y en segundo plano, de modo que la respuesta sigue y se le avisa cuando el subagente termina. Hay dos clases: explore, que solo lee y busca, y general, que también puede cambiar lo que el propio chat puede cambiar. Los subagentes de un chat de agente se ejecutan en su dispositivo vinculado, con los límites de ese dispositivo.'
MESSAGES['%(job)s asks:'] = '%(job)s pregunta:'
MESSAGES['Subagent'] = 'Subagente'
MESSAGES['Close the subagent panel'] = 'Cerrar el panel del subagente'
MESSAGES['Open a subagent from the strip above the composer to follow it here.'] = 'Abra un subagente desde la franja sobre el cuadro de mensaje para seguirlo aquí.'
MESSAGES['subagent'] = 'subagente'
MESSAGES['Stop'] = 'Detener'
MESSAGES['A message to the subagent'] = 'Un mensaje para el subagente'
MESSAGES['Message the subagent — it reads it at its next step; a finished one is started again with it'] = 'Escriba al subagente — lo lee en su siguiente paso; uno terminado se reinicia con ello'
MESSAGES['From the main agent'] = 'Del agente principal'
MESSAGES['The task'] = 'La tarea'
MESSAGES['Working…'] = 'Trabajando…'
MESSAGES['Background jobs'] = 'Trabajos en segundo plano'
MESSAGES['Running for %(time)s'] = 'En marcha desde hace %(time)s'
MESSAGES['Follow this subagent'] = 'Seguir a este subagente'
MESSAGES['Follow this subagent and message it'] = 'Seguir a este subagente y escribirle'
MESSAGES['Stop %(job)s'] = 'Detener %(job)s'
MESSAGES['Stop this job'] = 'Detener este trabajo'
MESSAGES['Scheduled run'] = 'Ejecución programada'
MESSAGES['The device did not answer in time.'] = 'El dispositivo no respondió a tiempo.'
MESSAGES['Not done: %(error)s'] = 'No se hizo: %(error)s'
MESSAGES['That job is not here any more.'] = 'Ese trabajo ya no está aquí.'
MESSAGES['Write something to send.'] = 'Escriba algo para enviar.'
MESSAGES["That subagent's conversation is gone, so it cannot be messaged."] = 'La conversación de ese subagente ya no existe, así que no se le puede escribir.'
MESSAGES['running'] = 'en marcha'
MESSAGES['done'] = 'terminado'
MESSAGES['lost'] = 'perdido'

# The app's door (/api/v2) and its notifications.
MESSAGES['Read and write your chats, as the web interface does'] = 'Leer y escribir tus chats, como hace la interfaz web'
MESSAGES['A reply is waiting'] = 'Una respuesta está esperando'
MESSAGES['A reply is waiting for your answer.'] = 'Una respuesta espera tu contestación.'
MESSAGES['That push address cannot be used: it must be https and reachable from here.'] = 'No se puede usar esa dirección de notificaciones: debe ser https y accesible desde aquí.'

# Stopping a reply, and why the microphone did not open.
MESSAGES['Stopping…'] = 'Deteniendo…'
MESSAGES['The reply could not be stopped. Try again.'] = 'No se ha podido detener la respuesta. Inténtelo de nuevo.'
MESSAGES["Microphone access was refused. Allow it for this site in the browser's address bar or site settings, then try again."] = 'Se ha denegado el acceso al micrófono. Permítalo para este sitio en la barra de direcciones o en la configuración del sitio del navegador y vuelva a intentarlo.'
MESSAGES['No microphone was found. Connect one, or check that the system can see it, then try again.'] = 'No se ha encontrado ningún micrófono. Conecte uno o compruebe que el sistema lo detecta y vuelva a intentarlo.'
MESSAGES['The microphone is in use by another application, or the system would not let the browser open it.'] = 'Otra aplicación está usando el micrófono, o el sistema no ha permitido que el navegador lo abra.'
MESSAGES['The microphone could not be opened (%(error)s).'] = 'No se ha podido abrir el micrófono (%(error)s).'
MESSAGES['Move to folder'] = 'Mover a carpeta'
MESSAGES['Move'] = 'Mover'
MESSAGES['No folder'] = 'Sin carpeta'
MESSAGES['Order saved.'] = 'Orden guardado.'
MESSAGES['Move %(name)s: drag, or use the arrow keys'] = 'Mover %(name)s: arrastre o use las flechas'
MESSAGES['Drag to put in order'] = 'Arrastre para ordenar'
MESSAGES['That did not work.'] = 'Eso no ha funcionado.'
MESSAGES['That file is not here any more.'] = 'Ese archivo ya no está aquí.'
MESSAGES['That is not a path.'] = 'Eso no es una ruta.'
MESSAGES['That did not work: %(reason)s'] = 'No ha funcionado: %(reason)s'
MESSAGES['Uploaded.'] = 'Subido.'
MESSAGES['Nothing was uploaded.'] = 'No se ha subido nada.'
MESSAGES['A folder needs a name without a slash.'] = 'Una carpeta necesita un nombre sin barra.'
MESSAGES['Folder made.'] = 'Carpeta creada.'
MESSAGES['A name cannot be empty or hold a slash.'] = 'Un nombre no puede estar vacío ni contener una barra.'
MESSAGES['Moved.'] = 'Movido.'
MESSAGES['Moved to the trash.'] = 'Movido a la papelera.'
MESSAGES['Restored.'] = 'Restaurado.'
MESSAGES['That version is the current one again.'] = 'Esa versión vuelve a ser la actual.'
MESSAGES['This file changed since you opened it. Reload it, or save anyway.'] = 'El archivo ha cambiado desde que lo abrió. Vuelva a cargarlo o guárdelo de todos modos.'
MESSAGES['The files are back as they were.'] = 'Los archivos vuelven a estar como estaban.'
MESSAGES['Nothing to put back.'] = 'No hay nada que deshacer.'
MESSAGES['No access'] = 'Sin acceso'
MESSAGES['Read only'] = 'Solo lectura'
MESSAGES['Read and write'] = 'Lectura y escritura'
MESSAGES['Read, write and commit'] = 'Lectura, escritura y commit'
MESSAGES['That data group no longer exists.'] = 'Ese grupo de datos ya no existe.'
MESSAGES['What this chat may reach'] = 'A qué puede llegar este chat'
MESSAGES['Tick what the chat may use, and how. Everything below a ticked folder comes with it unless you tick it differently. The chat never gets more than you have yourself, or more than its data group allows.'] = 'Marque lo que el chat puede usar y cómo. Todo lo que hay bajo una carpeta marcada va con ella salvo que lo marque de otro modo. El chat nunca obtiene más de lo que usted tiene, ni más de lo que permite su grupo de datos.'
MESSAGES["Back to the data group's preset."] = 'De vuelta al ajuste predefinido del grupo de datos.'
MESSAGES['What a new chat in %(name)s starts with'] = 'Con qué empieza un chat nuevo en %(name)s'
MESSAGES['A new chat in this data group may reach what is ticked here, until somebody changes it for their chat. Nothing ticked means everything its person has.'] = 'Un chat nuevo en este grupo de datos puede llegar a lo marcado aquí, hasta que alguien lo cambie para su chat. Nada marcado significa todo lo que tiene su persona.'
MESSAGES['The most any chat in %(name)s may reach'] = 'Lo máximo a lo que puede llegar cualquier chat en %(name)s'
MESSAGES['A ceiling: no chat in this data group goes above what is ticked here, whatever it is granted. Nothing ticked means no ceiling.'] = 'Un techo: ningún chat de este grupo de datos supera lo marcado aquí, se le conceda lo que se le conceda. Nada marcado significa sin techo.'
MESSAGES['Where you are'] = 'Dónde está'
MESSAGES['All files'] = 'Todos los archivos'
MESSAGES['Files'] = 'Archivos'
MESSAGES['%(n)s B'] = '%(n)s B'
MESSAGES['%(n)s KB'] = '%(n)s KB'
MESSAGES['%(n)s MB'] = '%(n)s MB'
MESSAGES['This chat has not changed any file that is still as it left it.'] = 'Este chat no ha cambiado ningún archivo que siga como lo dejó.'
MESSAGES['Undoing puts these files back as they were before this chat changed them. Each is a new version, so this can be undone too.'] = 'Deshacer devuelve estos archivos a como estaban antes de que este chat los cambiara. Cada uno es una versión nueva, así que también esto se puede deshacer.'
MESSAGES['restored'] = 'se restaura'
MESSAGES['moved to the trash'] = 'a la papelera'
MESSAGES['changed since by someone else'] = 'cambiado después por otra persona'
MESSAGES['Undo these changes'] = 'Deshacer estos cambios'
MESSAGES['an older version'] = 'una versión anterior'
MESSAGES['Open in Files'] = 'Abrir en Archivos'
MESSAGES['Download'] = 'Descargar'
MESSAGES['The page in %(name)s, sealed off from this application'] = 'La página de %(name)s, aislada de esta aplicación'
MESSAGES['This file is too large to show here.'] = 'Este archivo es demasiado grande para mostrarlo aquí.'
MESSAGES['This is not a text file, so it is not shown here.'] = 'No es un archivo de texto, así que no se muestra aquí.'
MESSAGES['Contents of %(name)s'] = 'Contenido de %(name)s'
MESSAGES['Not here'] = 'No está aquí'
MESSAGES['Back to all files'] = 'Volver a todos los archivos'
MESSAGES['What should the folder be called?'] = '¿Cómo debe llamarse la carpeta?'
MESSAGES['Upload'] = 'Subir'
MESSAGES['Trash'] = 'Papelera'
MESSAGES['Folders'] = 'Carpetas'
MESSAGES['Contents'] = 'Contenido'
MESSAGES['Nothing here yet. Not even a hobbit hole.'] = 'Aquí aún no hay nada. Ni siquiera un agujero hobbit.'
MESSAGES['Size'] = 'Tamaño'
MESSAGES['Changed'] = 'Cambiado'
MESSAGES['Actions'] = 'Acciones'
MESSAGES['read-only'] = 'solo lectura'
MESSAGES['mount'] = 'montaje'
MESSAGES['More for %(name)s'] = 'Más para %(name)s'
MESSAGES['Open'] = 'Abrir'
MESSAGES['New name'] = 'Nombre nuevo'
MESSAGES['Rename'] = 'Renombrar'
MESSAGES['Move “%(name)s” to the trash? It can be restored from there.'] = '¿Mover «%(name)s» a la papelera? Se puede restaurar desde allí.'
MESSAGES['Move to the trash'] = 'Mover a la papelera'
MESSAGES['The trash is empty.'] = 'La papelera está vacía.'
MESSAGES["Undo this chat's changes"] = 'Deshacer los cambios de este chat'
MESSAGES['Versions'] = 'Versiones'
MESSAGES['by a chat'] = 'por un chat'
MESSAGES['Make this version the current one? The current one stays in the list.'] = '¿Hacer actual esta versión? La actual se queda en la lista.'
MESSAGES['Restore this version'] = 'Restaurar esta versión'
MESSAGES['current'] = 'actual'
MESSAGES['Give %(path)s a level of its own'] = 'Dar a %(path)s un nivel propio'
MESSAGES['Show what is in %(path)s'] = 'Mostrar lo que hay en %(path)s'
MESSAGES['Passage: not listed or readable; what is ticked inside is reached by its full path.'] = 'Paso: no se lista ni se lee; lo marcado dentro se alcanza solo por su ruta completa.'
MESSAGES['As above: %(level)s'] = 'Como arriba: %(level)s'
MESSAGES['Level for %(path)s'] = 'Nivel para %(path)s'
MESSAGES['Access'] = 'Acceso'
MESSAGES['Which rules'] = 'Qué reglas'
MESSAGES['Preset'] = 'Predefinido'
MESSAGES['Ceiling'] = 'Techo'
MESSAGES["These are this chat's own grants."] = 'Estos son los permisos propios de este chat.'
MESSAGES["This chat uses its data group's preset. Saving here gives it grants of its own."] = 'Este chat usa el ajuste predefinido de su grupo de datos. Guardar aquí le da permisos propios.'
MESSAGES['Another path'] = 'Otra ruta'
MESSAGES['For a path not in the tree above.'] = 'Para una ruta que no está en el árbol de arriba.'
MESSAGES['Level'] = 'Nivel'
MESSAGES["Use the data group's preset"] = 'Usar el ajuste predefinido del grupo de datos'
MESSAGES['Saving…'] = 'Guardando…'
MESSAGES['Not saved: the server could not be reached.'] = 'No guardado: no se pudo contactar con el servidor.'
MESSAGES['Changed meanwhile'] = 'Cambiado mientras tanto'
MESSAGES['Save anyway'] = 'Guardar de todos modos'
MESSAGES['Not saved yet'] = 'Aún sin guardar'
MESSAGES['What it may reach'] = 'A qué puede llegar'
MESSAGES['Undo its file changes'] = 'Deshacer sus cambios en archivos'
MESSAGES['Files a chat may reach'] = 'Archivos a los que puede llegar un chat'
MESSAGES['The preset is what a new chat in this group may reach until its person changes it; the ceiling is the most any chat in it ever may.'] = 'El ajuste predefinido es aquello a lo que puede llegar un chat nuevo de este grupo hasta que su persona lo cambie; el techo es lo máximo que cualquier chat de él puede alcanzar.'
MESSAGES['%(failed)s did not answer (%(reason)s), so %(answered)s answered instead.'] = '%(failed)s no respondió (%(reason)s), así que respondió %(answered)s en su lugar.'
MESSAGES['%(ms)s ms'] = '%(ms)s ms'
MESSAGES['%(name)s: balance read.'] = '%(name)s: saldo consultado.'
MESSAGES['Add a fallback model'] = 'Añadir un modelo de reserva'
MESSAGES['Add a fallback model…'] = 'Añadir un modelo de reserva…'
MESSAGES['An admin key from the provider, used only to read what the account has spent. Never used for a reply; a reply never fails on it.'] = 'Una clave de administrador del proveedor, usada solo para leer lo que ha gastado la cuenta. Nunca se usa para una respuesta; una respuesta nunca falla por ella.'
MESSAGES['Answering'] = 'Responde'
MESSAGES['Answering with an error'] = 'Responde con un error'
MESSAGES['As detected'] = 'Según lo detectado'
MESSAGES['As the provider reported it at %(when)s UTC.'] = 'Tal como lo informó el proveedor a las %(when)s UTC.'
MESSAGES['Balance at the provider'] = 'Saldo en el proveedor'
MESSAGES['Billing key (optional)'] = 'Clave de facturación (opcional)'
MESSAGES['Check balance'] = 'Consultar saldo'
MESSAGES['Default currency'] = 'Moneda predeterminada'
MESSAGES['Detect'] = 'Detectar'
MESSAGES['Detected: no'] = 'Detectado: no'
MESSAGES['Detected: yes'] = 'Detectado: sí'
MESSAGES['Fallback models'] = 'Modelos de reserva'
MESSAGES['Found:'] = 'Encontrado:'
MESSAGES['Loading a model'] = 'Cargando un modelo'
MESSAGES['No'] = 'No'
MESSAGES['Not checked yet'] = 'Aún sin comprobar'
MESSAGES['Not detected'] = 'No detectado'
MESSAGES['Not read yet.'] = 'Aún sin consultar.'
MESSAGES['Nothing at that address answered like a model server.'] = 'Nada en esa dirección respondió como un servidor de modelos.'
MESSAGES['Nothing reported.'] = 'Nada informado.'
MESSAGES['OpenAI-compatible (llama.cpp, llama-swap, vLLM, Ollama, LM Studio)'] = 'Compatible con OpenAI (llama.cpp, llama-swap, vLLM, Ollama, LM Studio)'
MESSAGES["OpenRouter's answer had no credits in it."] = 'La respuesta de OpenRouter no traía créditos.'
MESSAGES['Spent at the provider, last 30 days'] = 'Gastado en el proveedor, últimos 30 días'
MESSAGES['The address could not be asked.'] = 'No se pudo consultar la dirección.'
MESSAGES['The endpoint says %(n)s tokens (%(source)s). A number typed here wins over it; empty follows the endpoint.'] = 'El endpoint indica %(n)s tokens (%(source)s). Un número escrito aquí tiene prioridad; vacío sigue al endpoint.'
MESSAGES['The key was refused for this.'] = 'La clave fue rechazada para esto.'
MESSAGES['The provider did not answer with a balance.'] = 'El proveedor no respondió con un saldo.'
MESSAGES["The provider's own figure. A reply's cost here is this instance's estimate from the model's prices, or the provider's when it reports one."] = 'La cifra propia del proveedor. El coste de una respuesta aquí es la estimación de esta instancia según los precios del modelo, o la del proveedor cuando la informa.'
MESSAGES['This needs an admin key from the provider (the billing key).'] = 'Esto necesita una clave de administrador del proveedor (la clave de facturación).'
MESSAGES['This provider has no balance to read.'] = 'Este proveedor no tiene saldo que consultar.'
MESSAGES['Time to answer the last check'] = 'Tiempo de respuesta de la última comprobación'
MESSAGES["Tried in order when this model's connection cannot be reached, times out or answers with a server error, before anything of the reply was written — never on Stop or on a refused request. A reply from a fallback says which model answered, and keeps its cost. Only models in the same data group are tried. None listed: a failed reply fails, as it always has."] = 'Se prueban en orden cuando la conexión de este modelo no responde, agota el tiempo o devuelve un error del servidor, antes de que se haya escrito nada de la respuesta; nunca al pulsar Detener ni ante una petición rechazada. Una respuesta de reserva dice qué modelo respondió y conserva su coste. Solo se prueban modelos del mismo grupo de datos. Ninguno en la lista: una respuesta fallida falla, como siempre.'
MESSAGES['Unreachable'] = 'Inaccesible'
MESSAGES["What a new connection starts in, and what speech and picture prices are typed in. Each connection has its own currency for its models' prices (Connections). A reply keeps the currency it was priced in."] = 'Con la que empieza una conexión nueva, y en la que se escriben los precios de voz e imágenes. Cada conexión tiene su propia moneda para los precios de sus modelos (Conexiones). Una respuesta conserva la moneda en que se calculó.'
MESSAGES["What this connection's model prices are typed in, and what a reply on one of them costs in."] = 'En qué se escriben los precios de los modelos de esta conexión y en qué cuesta una respuesta de uno de ellos.'
MESSAGES['What this model can do. <strong>reasoning</strong> shows the thinking block, <strong>vision</strong> lets images be sent, and <strong>tools</strong> is whether a tool list may be sent at all — turn it on for a model that does not support tool calling and every one of its replies fails. <strong>embeddings</strong> is the odd one out: it says this is not a chat model at all, but one that turns text into vectors, and it is what <a href="/admin/extraction">Extraction</a> picks from.'] = 'Lo que puede hacer este modelo. <strong>reasoning</strong> muestra el bloque de razonamiento, <strong>vision</strong> permite enviar imágenes y <strong>tools</strong> indica si se puede enviar una lista de herramientas: actívelo en un modelo que no admite llamadas a herramientas y todas sus respuestas fallarán. <strong>embeddings</strong> es la excepción: dice que no es un modelo de chat, sino uno que convierte texto en vectores, y es de donde elige <a href="/admin/extraction">Extracción</a>.'
MESSAGES['Where the endpoint says (llama.cpp, Ollama, LM Studio, OpenRouter and others do), it is filled in on every refresh; what you choose here always wins.'] = 'Donde el endpoint lo indica (llama.cpp, Ollama, LM Studio, OpenRouter y otros lo hacen), se rellena en cada actualización; lo que elija aquí siempre tiene prioridad.'
MESSAGES["With or without the trailing <code>/v1</code> — both are accepted. Empty takes the type's own address."] = 'Con o sin el <code>/v1</code> final: se aceptan ambos. Vacío toma la dirección propia del tipo.'
MESSAGES['Yes'] = 'Sí'
MESSAGES['loading %(model)s'] = 'cargando %(model)s'
MESSAGES['Invites'] = 'Invitaciones'
MESSAGES['The search index'] = 'El índice de búsqueda'
MESSAGES['Files and chats are indexed as they change. A rebuild reads everything again — after changing the embedding model, or when a search misses something it should find.'] = 'Los archivos y chats se indexan a medida que cambian. Una reconstrucción vuelve a leerlo todo: tras cambiar el modelo de embeddings, o cuando una búsqueda no encuentra algo que debería.'
MESSAGES['Waiting'] = 'En espera'
MESSAGES['Failed'] = 'Fallidos'
MESSAGES['Pieces'] = 'Fragmentos'
MESSAGES['With a vector'] = 'Con vector'
MESSAGES['The indexer is running.'] = 'El indexador está en marcha.'
MESSAGES['The indexer is not running.'] = 'El indexador no está en marcha.'
MESSAGES['Search by meaning is not available on this server (sqlite-vec is not installed); keywords still work.'] = 'La búsqueda por significado no está disponible en este servidor (sqlite-vec no está instalado); las palabras clave siguen funcionando.'
MESSAGES['Last error: %(error)s'] = 'Último error: %(error)s'
MESSAGES['The index could not be read.'] = 'No se pudo leer el índice.'
MESSAGES['Rebuild the index'] = 'Reconstruir el índice'
MESSAGES['Logo'] = 'Logotipo'
MESSAGES["Shown where the instance's name is: the sidebar, the sign-in page, the empty pages. A PNG, JPEG or WebP of at most 512 KB, square looks best. The themes stay as they are."] = 'Se muestra donde está el nombre de la instancia: la barra lateral, la página de inicio de sesión, las páginas vacías. Un PNG, JPEG o WebP de hasta 512 KB; mejor cuadrado. Los temas siguen igual.'
MESSAGES['The current logo'] = 'El logotipo actual'
MESSAGES['Logo image'] = 'Imagen del logotipo'
MESSAGES['Use the LLeMbas mark'] = 'Usar la marca de LLeMbas'
MESSAGES['Python in the browser'] = 'Python en el navegador'
MESSAGES['Offer the python tool in chats'] = 'Ofrecer la herramienta python en los chats'
MESSAGES["Code runs in the person's own browser (Pyodide), never on this server, with only the files the chat hands it, and only while a page of that chat is open."] = 'El código se ejecuta en el propio navegador de la persona (Pyodide), nunca en este servidor, solo con los archivos que le pasa el chat y solo mientras haya una página de ese chat abierta.'
MESSAGES['Notifications when LLeMbas is closed'] = 'Notificaciones con LLeMbas cerrado'
MESSAGES['Allow Web Push'] = 'Permitir Web Push'
MESSAGES["A browser's push goes through its maker's relay — Google's, Mozilla's or Apple's — so they learn that this server sent something, and when. What is sent says only that something is waiting, never what. Off, people still get notified while a LLeMbas page is open, and the apps are not affected."] = 'El push de un navegador pasa por el servicio de su fabricante —Google, Mozilla o Apple—, que así sabe que este servidor envió algo y cuándo. Lo enviado solo dice que algo espera, nunca qué. Desactivado, las personas siguen recibiendo avisos mientras haya una página de LLeMbas abierta, y las apps no se ven afectadas.'
MESSAGES['Nobody can sign up here on their own. Send a person an invite link: it works once, and stops working when it expires or is revoked.'] = 'Nadie puede registrarse aquí por su cuenta. Envíe a una persona un enlace de invitación: funciona una vez y deja de funcionar cuando caduca o se revoca.'
MESSAGES['The invite link'] = 'El enlace de invitación'
MESSAGES['Copy it now: it is not shown again. Send it to the person it is for.'] = 'Cópielo ahora: no se vuelve a mostrar. Envíelo a la persona a la que va dirigido.'
MESSAGES['Copy'] = 'Copiar'
MESSAGES['New invite'] = 'Nueva invitación'
MESSAGES['For one address (optional)'] = 'Para una dirección (opcional)'
MESSAGES['Then only that address can use it.'] = 'Entonces solo esa dirección podrá usarla.'
MESSAGES['Joins as'] = 'Se une como'
MESSAGES['Organisation administrator'] = 'Administrador de la organización'
MESSAGES['An organisation administrator manages its folders and people, not the instance.'] = 'Un administrador de la organización gestiona sus carpetas y personas, no la instancia.'
MESSAGES['Expires after'] = 'Caduca tras'
MESSAGES['1 day'] = '1 día'
MESSAGES['%(n)s days'] = '%(n)s días'
MESSAGES['Make the link'] = 'Crear el enlace'
MESSAGES['Waiting to be used'] = 'Pendientes de usar'
MESSAGES['Anyone with the link'] = 'Cualquiera con el enlace'
MESSAGES['Revoke this invite? Its link stops working at once.'] = '¿Revocar esta invitación? Su enlace deja de funcionar al instante.'
MESSAGES['Join %(name)s'] = 'Unirse a %(name)s'
MESSAGES['You are invited to %(org)s.'] = 'Está invitado a %(org)s.'
MESSAGES['Create my account'] = 'Crear mi cuenta'
MESSAGES['Step 2 of 3: what this place is called. Next, a connection to your models.'] = 'Paso 2 de 3: cómo se llama este lugar. Después, una conexión con sus modelos.'
MESSAGES['Organisation'] = 'Organización'
MESSAGES['Your team, your company, or your own name. People you invite join it.'] = 'Su equipo, su empresa o su propio nombre. Las personas que invite se unen a ella.'
MESSAGES['What a device asked to sign in here is told it is signing in to. Empty is LLeMbas.'] = 'Lo que se le dice a un dispositivo que inicia sesión aquí. Vacío es LLeMbas.'
MESSAGES['Next: a connection'] = 'Siguiente: una conexión'
MESSAGES['Skip for now'] = 'Omitir por ahora'
MESSAGES['Memory import'] = 'Importación de memoria'
MESSAGES['Back to Memory'] = 'Volver a Memoria'
MESSAGES['Imported'] = 'Importados'
MESSAGES['Nothing.'] = 'Nada.'
MESSAGES['Left out'] = 'Omitidos'
MESSAGES['Export, import, forget'] = 'Exportar, importar, olvidar'
MESSAGES['Export'] = 'Exportar'
MESSAGES['Every data group'] = 'Todos los grupos de datos'
MESSAGES['A file you can import here or on another LLeMbas.'] = 'Un archivo que puede importar aquí o en otro LLeMbas.'
MESSAGES['Import'] = 'Importar'
MESSAGES['Into which data group'] = 'En qué grupo de datos'
MESSAGES['The group of the same name'] = 'El grupo del mismo nombre'
MESSAGES['A memory export from LLeMbas 1.7 or later. What cannot be taken is listed, with the reason.'] = 'Una exportación de memoria de LLeMbas 1.7 o posterior. Lo que no se puede tomar se enumera con el motivo.'
MESSAGES['Forget every memory in this data group? This cannot be undone; export first if you may want them.'] = '¿Olvidar todos los recuerdos de este grupo de datos? No se puede deshacer; exporte primero si puede que los quiera.'
MESSAGES['Forget all'] = 'Olvidar todo'
MESSAGES['Every memory in that data group, at once.'] = 'Todos los recuerdos de ese grupo de datos a la vez.'
MESSAGES['The logo can be at most 512 KB.'] = 'El logotipo puede tener como máximo 512 KB.'
MESSAGES['The logo must be a PNG, JPEG or WebP image.'] = 'El logotipo debe ser una imagen PNG, JPEG o WebP.'
MESSAGES['Logo saved.'] = 'Logotipo guardado.'
MESSAGES['The LLeMbas mark is back.'] = 'Vuelve la marca de LLeMbas.'
MESSAGES['The index is being rebuilt.'] = 'El índice se está reconstruyendo.'
MESSAGES['This invite link is not valid.'] = 'Este enlace de invitación no es válido.'
MESSAGES['This invite has already been used.'] = 'Esta invitación ya se ha usado.'
MESSAGES['This invite has expired.'] = 'Esta invitación ha caducado.'
MESSAGES['This invite is for another email address.'] = 'Esta invitación es para otra dirección de correo.'
MESSAGES['Only an administrator can invite.'] = 'Solo un administrador puede invitar.'
MESSAGES['That invite is not there any more.'] = 'Esa invitación ya no existe.'
MESSAGES['Invite revoked.'] = 'Invitación revocada.'
MESSAGES['That data group is not one of yours.'] = 'Ese grupo de datos no es suyo.'
MESSAGES['Forgotten.'] = 'Olvidado.'
MESSAGES['There was nothing to forget.'] = 'No había nada que olvidar.'
MESSAGES['Settings'] = 'Ajustes'
MESSAGES['Python is not switched on here.'] = 'Python no está activado aquí.'
MESSAGES['That file is too large to be a memory export.'] = 'Ese archivo es demasiado grande para ser una exportación de memoria.'
MESSAGES['That file is not an export: it is not JSON.'] = 'Ese archivo no es una exportación: no es JSON.'
MESSAGES['That file is not a LLeMbas export.'] = 'Ese archivo no es una exportación de LLeMbas.'
MESSAGES['That export is format version %(theirs)s; this server reads version %(ours)s.'] = 'Esa exportación es de la versión de formato %(theirs)s; este servidor lee la versión %(ours)s.'
MESSAGES["That is not a memory export; an administrator's export is imported elsewhere."] = 'Eso no es una exportación de memoria; la de un administrador se importa en otro sitio.'
MESSAGES['That export has no items.'] = 'Esa exportación no tiene elementos.'
MESSAGES['not an item'] = 'no es un elemento'
MESSAGES['not a memory (%(type)s)'] = 'no es un recuerdo (%(type)s)'
MESSAGES['already remembered'] = 'ya recordado'
MESSAGES['Go to'] = 'Ir a'
MESSAGES['Go to a chat, a file, a model or a setting…'] = 'Ir a un chat, un archivo, un modelo o un ajuste…'
MESSAGES['Commands…'] = 'Comandos…'
MESSAGES['Something new is waiting for you.'] = 'Algo nuevo le espera.'

# --- Import from 1.x and backups (2.0) ---
MESSAGES['%(count)s memories were left in the 1.x database; they come across only when asked for, into the account with the same email address.'] = '%(count)s recuerdos se quedaron en la base 1.x; solo se traen si se piden, a la cuenta con la misma dirección de correo.'
MESSAGES['%(count)s values'] = '%(count)s valores'
MESSAGES['%(field)s did not open with the passphrase'] = '%(field)s no se abrió con la frase de paso'
MESSAGES['%(field)s was left out of the file (%(why)s)'] = '%(field)s falta en el archivo (%(why)s)'
MESSAGES['%(n)s notes, reports, skills and documents'] = '%(n)s notas, informes, habilidades y documentos'
MESSAGES['%(name)s in the backup does not match its manifest.'] = '%(name)s en la copia de seguridad no coincide con su manifiesto.'
MESSAGES['%(name)s in the backup failed its integrity check.'] = '%(name)s en la copia de seguridad no pasó la comprobación de integridad.'
MESSAGES['%(path)s belongs to someone else; the import cannot write there.'] = '%(path)s pertenece a otra persona; la importación no puede escribir allí.'
MESSAGES['%d %B %Y, %H:%M UTC'] = '%d %B %Y, %H:%M UTC'
MESSAGES['2.0 has no credits'] = '2.0 no tiene créditos'
MESSAGES['A backup from the list'] = 'Una copia de la lista'
MESSAGES["A backup is one file: both databases, the uploaded files, and a manifest with every file's size and checksum. Taken while the instance runs, without stopping anything."] = 'Una copia de seguridad es un archivo: las dos bases de datos, los archivos subidos y un manifiesto con el tamaño y la suma de comprobación de cada archivo. Se hace con la instancia en marcha, sin detener nada.'
MESSAGES['A restore is waiting: the backup of %(when)s (LLeMbas %(version)s). It is put in place when the service restarts; the data it replaces is kept in a pre-restore folder.'] = 'Hay una restauración esperando: la copia del %(when)s (LLeMbas %(version)s). Se pone en su sitio cuando el servicio se reinicia; los datos que reemplaza se guardan en una carpeta pre-restore.'
MESSAGES['Also bring memories across'] = 'Traer también los recuerdos'
MESSAGES["An administrator's export; a memory export is imported under Settings → Memory."] = 'Una exportación de administración; una exportación de memoria se importa en Ajustes → Memoria.'
MESSAGES['And the newest of each of the last this many weeks. Both 0 keeps every backup.'] = 'Y la más reciente de cada una de las últimas semanas, tantas como este número. Ambos a 0 conservan todas las copias.'
MESSAGES['Back to Import'] = 'Volver a Importar'
MESSAGES['Back up every day'] = 'Hacer copia cada día'
MESSAGES['Back up now'] = 'Hacer copia ahora'
MESSAGES['Backed up: %(name)s'] = 'Copia hecha: %(name)s'
MESSAGES['Backups'] = 'Copias de seguridad'
MESSAGES['Backups go to <code>%(dir)s</code> (set by <code>LEMBAS_BACKUP_DIR</code>).'] = 'Las copias van a <code>%(dir)s</code> (lo fija <code>LEMBAS_BACKUP_DIR</code>).'
MESSAGES['Cancel the restore'] = 'Cancelar la restauración'
MESSAGES["Chats, attachments, connections and models are not imported from the 1.x database. Connections and models come from an administrator's export file."] = 'Los chats, adjuntos, conexiones y modelos no se importan de la base 1.x. Las conexiones y los modelos vienen de un archivo de exportación de administración.'
MESSAGES['Check and stage'] = 'Comprobar y preparar'
MESSAGES['Choose a backup, or upload one.'] = 'Elija una copia o suba una.'
MESSAGES['Custom tool'] = 'Herramienta personalizada'
MESSAGES['Days to keep'] = 'Días que conservar'
MESSAGES['Delete this backup? It cannot be brought back.'] = '¿Eliminar esta copia? No se puede recuperar.'
MESSAGES['Deleted.'] = 'Eliminado.'
MESSAGES['Document'] = 'Documento'
MESSAGES['Every 1.x account, a folder each'] = 'Cada cuenta 1.x, cada una en su carpeta'
MESSAGES['Export file'] = 'Archivo de exportación'
MESSAGES['From an export file'] = 'Desde un archivo de exportación'
MESSAGES['From the 1.x database'] = 'Desde la base 1.x'
MESSAGES['Image workflow'] = 'Flujo de imágenes'
MESSAGES['Import the file'] = 'Importar el archivo'
MESSAGES['Import the library'] = 'Importar la biblioteca'
MESSAGES['Imported skills are files, not live skills yet: move one into <code>/skills/</code> or your own <code>skills/</code> folder to use it.'] = 'Las habilidades importadas aún son archivos, no habilidades activas: mueva una a <code>/skills/</code> o a su propia carpeta <code>skills/</code> para usarla.'
MESSAGES["In the server's time."] = 'En la hora del servidor.'
MESSAGES['Into the 2.0 account with the same email address only, as memories rather than files.'] = 'Solo a la cuenta 2.0 con la misma dirección de correo, como recuerdos y no como archivos.'
MESSAGES['It failed: %(error)s'] = 'Falló: %(error)s'
MESSAGES['Its passphrase (optional)'] = 'Su frase de paso (opcional)'
MESSAGES['Key'] = 'Clave'
MESSAGES['Keys to enter again'] = 'Claves que volver a introducir'
MESSAGES['LLeMbas 2.0 started on a new database. What you want to keep from 1.x comes across here, by hand: the library from the old database, and the connections, models and services from an export file made on 1.7.'] = 'LLeMbas 2.0 empezó con una base de datos nueva. Lo que quiera conservar de 1.x se trae aquí, a mano: la biblioteca de la base antigua, y las conexiones, modelos y servicios de un archivo de exportación hecho en 1.7.'
MESSAGES['Last run: %(day)s.'] = 'Última vez: %(day)s.'
MESSAGES['MCP server'] = 'Servidor MCP'
MESSAGES['None yet.'] = 'Ninguna todavía.'
MESSAGES['None: upload one instead'] = 'Ninguna: subir una'
MESSAGES['Note'] = 'Nota'
MESSAGES['Notes, reports, skills and knowledge from <code>lembas.db.old</code> become files in the home folder of the person you choose, under <code>Imported/</code>, private to them. The old file is only read. Running it again skips what is already there.'] = 'Las notas, informes, habilidades y conocimiento de <code>lembas.db.old</code> pasan a ser archivos en la carpeta personal de la persona que elija, en <code>Imported/</code>, privados para ella. El archivo antiguo solo se lee. Volver a ejecutarlo omite lo que ya está.'
MESSAGES['Only the library of (optional)'] = 'Solo la biblioteca de (opcional)'
MESSAGES['Or a backup file'] = 'O un archivo de copia'
MESSAGES['Passphrase'] = 'Frase de paso'
MESSAGES['Passphrase for the secret key'] = 'Frase de paso para la clave secreta'
MESSAGES['Passphrase for the secret key (optional)'] = 'Frase de paso para la clave secreta (opcional)'
MESSAGES['Report'] = 'Informe'
MESSAGES['Schedule'] = 'Programación'
MESSAGES['Scheduled backups carry the secret key under this passphrase. Empty leaves it out. Keep the passphrase somewhere other than this server.'] = 'Las copias programadas llevan la clave secreta bajo esta frase de paso. Vacía la deja fuera. Guarde la frase de paso en otro sitio que no sea este servidor.'
MESSAGES['Skill'] = 'Habilidad'
MESSAGES['Stage this backup? At the next restart it replaces everything here.'] = '¿Preparar esta copia? En el próximo reinicio reemplaza todo lo de aquí.'
MESSAGES['That account is not here.'] = 'Esa cuenta no está aquí.'
MESSAGES['That backup is format version %(theirs)s; this server reads version %(ours)s.'] = 'Esa copia tiene la versión de formato %(theirs)s; este servidor lee la versión %(ours)s.'
MESSAGES['That backup is from LLeMbas %(theirs)s; only a backup from %(major)s.x can be restored here.'] = 'Esa copia es de LLeMbas %(theirs)s; aquí solo se puede restaurar una copia de %(major)s.x.'
MESSAGES['That backup is not there any more.'] = 'Esa copia ya no está.'
MESSAGES['That file carries no encrypted keys.'] = 'Ese archivo no lleva claves cifradas.'
MESSAGES['That file is not a LLeMbas 1.x database.'] = 'Ese archivo no es una base de datos de LLeMbas 1.x.'
MESSAGES['That file is not a LLeMbas backup.'] = 'Ese archivo no es una copia de seguridad de LLeMbas.'
MESSAGES["That file is too large to be an administrator's export."] = 'Ese archivo es demasiado grande para ser una exportación de administración.'
MESSAGES["That is not an administrator's export; memories are imported under Settings."] = 'Esto no es una exportación de administración; los recuerdos se importan en Ajustes.'
MESSAGES['The 1.x database could not be read: %(error)s'] = 'No se pudo leer la base 1.x: %(error)s'
MESSAGES['The 1.x database has no account %(email)s.'] = 'La base 1.x no tiene la cuenta %(email)s.'
MESSAGES["The backup carries its secret key, but no passphrase was given: stored keys will open only if this instance's secret key is the one the backup was taken under."] = 'La copia lleva su clave secreta, pero no se dio frase de paso: las claves guardadas solo se abrirán si esta instancia tiene la misma clave secreta con la que se hizo la copia.'
MESSAGES["The backup does not carry its secret key: stored keys will open only if this instance's secret key is the one the backup was taken under."] = 'La copia no lleva su clave secreta: las claves guardadas solo se abrirán si esta instancia tiene la misma clave secreta con la que se hizo la copia.'
MESSAGES['The backup failed: %(error)s'] = 'La copia falló: %(error)s'
MESSAGES['The backup has no database in it.'] = 'La copia no contiene ninguna base de datos.'
MESSAGES['The backup holds a file its manifest does not name: %(name)s'] = 'La copia contiene un archivo que su manifiesto no nombra: %(name)s'
MESSAGES['The backup is checked and staged. It is put in place when the service restarts.'] = 'La copia está comprobada y preparada. Se pone en su sitio cuando el servicio se reinicia.'
MESSAGES["The backup is checked first: its manifest, every file's checksum, both databases' integrity, and that it is from this major version. Then it waits until the service restarts, and the data it replaces is moved aside, not deleted."] = 'Primero se comprueba la copia: su manifiesto, la suma de comprobación de cada archivo, la integridad de ambas bases y que sea de esta versión principal. Después espera al reinicio del servicio, y los datos que reemplaza se apartan, no se borran.'
MESSAGES['The backup is missing files its manifest names: %(names)s'] = 'A la copia le faltan archivos que su manifiesto nombra: %(names)s'
MESSAGES["The backup's manifest is damaged."] = 'El manifiesto de la copia está dañado.'
MESSAGES['The database in the backup is not a 2.x database.'] = 'La base de datos de la copia no es una base 2.x.'
MESSAGES['The file 1.7 writes under Admin → Updates → Export the configuration: connections and their models, data groups, speech, web search, image generation, custom tools and MCP servers. Anything 2.0 has no place for is listed, with the reason.'] = 'El archivo que 1.7 escribe en Administración → Actualizaciones → Exportar la configuración: conexiones y sus modelos, grupos de datos, voz, búsqueda web, generación de imágenes, herramientas personalizadas y servidores MCP. Lo que no tiene sitio en 2.0 se lista, con el motivo.'
MESSAGES['The newest backup of each of the last this many days.'] = 'La copia más reciente de cada uno de los últimos días, tantos como este número.'
MESSAGES["The one chosen at export, if the file's keys were encrypted. Without one, the keys were left out and are listed to be entered again."] = 'La elegida al exportar, si las claves del archivo se cifraron. Sin ella, las claves se dejaron fuera y se listan para volver a introducirlas.'
MESSAGES['The staged restore is cancelled.'] = 'La restauración preparada se ha cancelado.'
MESSAGES['The time must be HH:MM, for example 03:00.'] = 'La hora debe ser HH:MM, por ejemplo 03:00.'
MESSAGES['There is no 1.x database here (lembas.db.old) to import from.'] = 'Aquí no hay una base 1.x (lembas.db.old) desde la que importar.'
MESSAGES['There is no <code>lembas.db.old</code> in the data directory. The update to 2.0 leaves the 1.x database there under that name; a new installation has none.'] = 'No hay <code>lembas.db.old</code> en la carpeta de datos. La actualización a 2.0 deja allí la base 1.x con ese nombre; una instalación nueva no la tiene.'
MESSAGES["They go into this person's organisation, and only this person can see them until they share them."] = 'Van a la organización de esta persona, y solo ella los ve hasta que los comparta.'
MESSAGES['This backup is zstd-compressed and the zstandard module is not installed here.'] = 'Esta copia está comprimida con zstd y el módulo zstandard no está instalado aquí.'
MESSAGES["This file's keys are encrypted: enter the passphrase it was exported with."] = 'Las claves de este archivo están cifradas: introduzca la frase de paso con la que se exportó.'
MESSAGES['This instance runs on a temporary secret key, so no backup carries one.'] = 'Esta instancia funciona con una clave secreta temporal, así que ninguna copia lleva una.'
MESSAGES['Weeks to keep'] = 'Semanas que conservar'
MESSAGES["When the backup carries its secret key, the stored keys are re-encrypted for this instance. Without it, they open only if this instance's secret key is the one the backup was taken under."] = 'Si la copia lleva su clave secreta, las claves guardadas se vuelven a cifrar para esta instancia. Sin ella, solo se abren si esta instancia tiene la misma clave secreta con la que se hizo la copia.'
MESSAGES['Whose files they become'] = 'De quién serán los archivos'
MESSAGES["With more than one account, each one's files go into a folder named after it."] = 'Con más de una cuenta, los archivos de cada una van a una carpeta con su nombre.'
MESSAGES["With one, the secret key goes into the backup, encrypted, and a restore on another machine can read the stored keys. Empty uses the schedule's passphrase, if one is set."] = 'Con ella, la clave secreta entra cifrada en la copia, y una restauración en otra máquina puede leer las claves guardadas. Vacía usa la frase de paso de la programación, si hay una.'
MESSAGES['Worth knowing'] = 'Conviene saber'
MESSAGES['Wrong passphrase for the secret key in this backup.'] = 'Frase de paso incorrecta para la clave secreta de esta copia.'
MESSAGES["Wrong passphrase, or the file's encryption is damaged."] = 'Frase de paso incorrecta, o el cifrado del archivo está dañado.'
MESSAGES['a connection with the provider name %(provider)s is already here'] = 'ya hay una conexión con el nombre de proveedor %(provider)s'
MESSAGES['a data group of that name is already here'] = 'ya hay un grupo de datos con ese nombre'
MESSAGES['already here'] = 'ya está aquí'
MESSAGES['already imported'] = 'ya importado'
MESSAGES['as %(type)s'] = 'como %(type)s'
MESSAGES['capabilities as set by hand'] = 'capacidades puestas a mano'
MESSAGES['it could not be saved: %(error)s'] = 'no se pudo guardar: %(error)s'
MESSAGES['it failed in 1.x'] = 'falló en 1.x'
MESSAGES['it has no model id'] = 'no tiene ID de modelo'
MESSAGES['it has no name'] = 'no tiene nombre'
MESSAGES['it has no name or no http(s) address'] = 'no tiene nombre o dirección http(s)'
MESSAGES['its connection was not imported'] = 'su conexión no se importó'
MESSAGES["its name cannot be a skill's name"] = 'su nombre no puede ser el de una habilidad'
MESSAGES['its prices were credits, which 2.0 does not have'] = 'sus precios eran créditos, que 2.0 no tiene'
MESSAGES['neither the original file nor any extracted text is left'] = 'no queda ni el archivo original ni texto extraído'
MESSAGES['no account with that email address here (%(count)s memories)'] = 'no hay aquí una cuenta con esa dirección de correo (%(count)s recuerdos)'
MESSAGES['no place here for: %(keys)s'] = 'no hay sitio aquí para: %(keys)s'
MESSAGES['not a server this release can use'] = 'no es un servidor que esta versión pueda usar'
MESSAGES['not a tool this release can use'] = 'no es una herramienta que esta versión pueda usar'
MESSAGES['not a workflow this release can use'] = 'no es un flujo que esta versión pueda usar'
MESSAGES["the default group is this instance's own"] = 'el grupo predeterminado es el propio de esta instancia'
MESSAGES['this release does not know what that is'] = 'esta versión no sabe qué es eso'
MESSAGES['this release has no such settings'] = 'esta versión no tiene esos ajustes'
MESSAGES['unknown kind %(kind)s'] = 'tipo desconocido %(kind)s'
MESSAGES['user groups not here: %(names)s'] = 'grupos de usuarios que no están aquí: %(names)s'
MESSAGES['with %(count)s earlier versions'] = 'con %(count)s versiones anteriores'
# --- 2.0: files, memory and money in place of the library and credits ---------
MESSAGES["Its models read only this group's memories, and a chat started on one of them stays in it. Moving a connection does not move any data: it starts reading the other group."] = 'Sus modelos leen solo las memorias de este grupo, y un chat iniciado en uno de ellos permanece en él. Mover una conexión no mueve ningún dato: simplemente empieza a leer el otro grupo.'
MESSAGES["A subagent cannot ask anybody anything, so nothing in its chat can stop for approval. It therefore gets only what this chat could already do <em>without</em> asking: it reads and searches files and the web, and the general kind writes what the chat may write. It cannot send subagents of its own; it can message the main agent, and be messaged, while it works. <strong>%(mode)s</strong> is not inherited: a subagent's task text can have come from a page it read."] = 'Un subagente no puede preguntar nada a nadie, así que nada en su chat puede detenerse a pedir aprobación. Por eso recibe solo lo que este chat ya podía hacer <em>sin</em> preguntar: lee y busca en los archivos y en la web, y la clase general escribe lo que el chat puede escribir. No puede enviar subagentes propios; mientras trabaja puede escribir al agente principal y recibir sus mensajes. <strong>%(mode)s</strong> no se hereda: el texto de la tarea de un subagente puede proceder de una página que leyó.'
MESSAGES["A data group keeps one provider's models away from the data another provider's models have been given. Every connection is in one group. Its models read only that group's memories and personalities, and a chat stays in the group it was started in."] = 'Un grupo de datos mantiene a los modelos de un proveedor alejados de los datos que se han dado a los modelos de otro proveedor. Cada conexión está en un grupo. Sus modelos leen solo las memorias y personalidades de ese grupo, y un chat permanece en el grupo en el que se inició.'
MESSAGES['Prices'] = 'Precios'
MESSAGES['API only switches off chats, agent chats, scheduled tasks and the MCP server; the API, device sign-in, Settings and Admin keep working.'] = 'Solo API desactiva los chats, los chats de agente, las tareas programadas y el servidor MCP; la API, el inicio de sesión de dispositivos, Ajustes y Administración siguen funcionando.'
MESSAGES['Several tools can be called in one round, so this is not a count of tools. Leave room for at least two: <code>search</code> finds a passage and <code>read</code> reads the file around it, so a ceiling of one leaves files searchable and not readable. <code>0</code> means no ceiling, which is how an agent chat already works — those are bounded under <a href="/admin/agents">Agents</a> by time and tokens instead.'] = 'En una ronda se pueden llamar varias herramientas, así que esto no es un recuento de herramientas. Deje margen para al menos dos: <code>search</code> encuentra un pasaje y <code>read</code> lee el archivo que lo rodea, así que un límite de una deja los archivos buscables pero no legibles. <code>0</code> significa sin límite, que es como ya funciona un chat de agente: estos se limitan en <a href="/admin/agents">Agentes</a> por tiempo y tokens.'
MESSAGES['A temporary chat is not listed in the sidebar, may read files and memories but cannot change anything — no files, memories, skills or schedules — and is deleted when its time is up. Keep this chat turns one into an ordinary chat.'] = 'Un chat temporal no aparece en la barra lateral, puede leer archivos y memorias pero no cambiar nada (ni archivos, ni memorias, ni habilidades, ni programaciones) y se elimina cuando se le acaba el tiempo. «Conservar este chat» lo convierte en un chat normal.'
MESSAGES['%d %B %Y'] = '%-d de %B de %Y'
MESSAGES["What a reply on this model costs, in %(currency)s. Per million tokens, except per reply. Each reply's cost is worked out when it is written and kept with it, so a new price does not change old replies. Leave everything empty to make it free — a local model, say."] = 'Lo que cuesta una respuesta de este modelo, en %(currency)s. Por millón de tokens, salvo el precio por respuesta. El coste de cada respuesta se calcula al escribirla y se guarda con ella, así que un precio nuevo no cambia las respuestas antiguas. Déjelo todo vacío para que sea gratis; un modelo local, por ejemplo.'
MESSAGES['Delete %(email)s? Their chats and folders go with them.'] = '¿Eliminar %(email)s? Sus chats y carpetas se eliminan con la cuenta.'
MESSAGES['Their chats and folders go too.'] = 'Sus chats y carpetas también se eliminan.'
MESSAGES['Tools, skills, prompt, sampling'] = 'Herramientas, habilidades, prompt, muestreo'
MESSAGES['Not listed in the sidebar. It may read your files but saves nothing, and is deleted %(after)s.'] = 'No aparece en la barra lateral. Puede leer sus archivos pero no guarda nada, y se eliminará %(after)s.'
MESSAGES['This instance serves the API only; chats and scheduled tasks are switched off.'] = 'Esta instancia solo sirve la API; los chats y las tareas programadas están desactivados.'
MESSAGES['Short facts, shown to every model you talk to on every turn — so they are few and short on purpose. Anything longer belongs in a file. Nothing here is shared with anyone else, ever.'] = 'Datos breves que se muestran a cada modelo con el que habla en cada turno; por eso son pocos y cortos a propósito. Lo que sea más largo va en un archivo. Nada de esto se comparte nunca con nadie.'
MESSAGES['The LLeMbas CLI on your machines, signed in as you. Each uses your models, your memory and your usage, and an agent chat here runs on one of them — under its own limits — while it is linked.'] = 'La LLeMbas CLI en sus máquinas, con su sesión iniciada. Cada una usa sus modelos, su memoria y su consumo, y un chat de agente de aquí se ejecuta en una de ellas (dentro de sus propios límites) mientras está vinculada.'
MESSAGES["A model reads only the memories of the data group its connection is in, and a chat stays in the group it was started in. Two providers in different groups never see each other's."] = 'Un modelo solo lee las memorias del grupo de datos en el que está su conexión, y un chat permanece en el grupo en el que se inició. Dos proveedores en grupos distintos nunca ven los datos del otro.'
MESSAGES['Both of the above, and your schedules. Kept: your account, password, settings, groups, usage, and your files, which you delete from the file tree.'] = 'Las dos cosas anteriores, y además sus programaciones. Se conserva: su cuenta, contraseña, ajustes, grupos, consumo y sus archivos, que se eliminan desde el árbol de archivos.'
MESSAGES['Read and write your memory'] = 'Leer y escribir su memoria'
MESSAGES['Keep memories and skills of their own.'] = 'Tener memorias y habilidades propias.'
MESSAGES['Keep memories and skills of your own.'] = 'Tener memorias y habilidades propias.'
MESSAGES['Working with files'] = 'Trabajar con archivos'
MESSAGES['Running Python'] = 'Ejecutar Python'
MESSAGES['Recalling earlier results'] = 'Recuperar resultados anteriores'
# --- Pyodide by download, apps beside devices (2.0) ---
MESSAGES['Pyodide %(version)s'] = 'Pyodide %(version)s'
MESSAGES['Downloading Pyodide'] = 'Descargando Pyodide'
MESSAGES['Downloading: %(done)s of %(total)s'] = 'Descargando: %(done)s de %(total)s'
MESSAGES['On this server: %(count)s files, %(size)s, each checked against its pinned SHA-256.'] = 'En este servidor: %(count)s archivos, %(size)s, cada uno comprobado con su SHA-256 fijado.'
MESSAGES["Not on this server. Downloading fetches %(count)s files (%(size)s) once, from the Pyodide release's own address, and refuses them unless each matches the SHA-256 pinned in this version of LLeMbas. Nothing is loaded from anywhere else afterwards."] = 'No está en este servidor. La descarga obtiene %(count)s archivos (%(size)s) una sola vez, desde la dirección propia de la versión de Pyodide, y los rechaza salvo que cada uno coincida con el SHA-256 fijado en esta versión de LLeMbas. Después no se carga nada de ningún otro sitio.'
MESSAGES['The last download was refused: %(why)s'] = 'La última descarga fue rechazada: %(why)s'
MESSAGES['Remove Pyodide?'] = '¿Quitar Pyodide?'
MESSAGES['The python tool is switched off, and its files are deleted from this server. It can be downloaded again.'] = 'La herramienta python se desactiva y sus archivos se eliminan de este servidor. Se puede volver a descargar.'
MESSAGES['Download Pyodide'] = 'Descargar Pyodide'
MESSAGES['Pyodide is not on this server yet, so there is nothing to switch on.'] = 'Pyodide aún no está en este servidor, así que no hay nada que activar.'
MESSAGES['app'] = 'aplicación'
MESSAGES['Its agent may'] = 'Su agente puede'
MESSAGES['Apps'] = 'Aplicaciones'
MESSAGES['Sign this app out?'] = '¿Cerrar la sesión de esta aplicación?'
MESSAGES['Pyodide is already on this server.'] = 'Pyodide ya está en este servidor.'
MESSAGES['Downloading Pyodide.'] = 'Descargando Pyodide.'
MESSAGES['There is no Pyodide on this server to remove.'] = 'No hay ningún Pyodide en este servidor que quitar.'
MESSAGES['Pyodide removed, and the python tool switched off.'] = 'Pyodide quitado y la herramienta python desactivada.'
MESSAGES['The download was answered with %(status)s.'] = 'La descarga recibió la respuesta %(status)s.'
MESSAGES['%(name)s is larger than its pinned size.'] = '%(name)s es más grande que su tamaño fijado.'
MESSAGES['%(name)s is not its pinned size.'] = '%(name)s no tiene su tamaño fijado.'
MESSAGES['%(name)s does not match its pinned SHA-256.'] = '%(name)s no coincide con su SHA-256 fijado.'
MESSAGES['The download failed: %(why)s'] = 'La descarga falló: %(why)s'
MESSAGES['LLeMbas %(label)s, a new major version, is out. It is not offered here: moving to a new major version is done by hand.'] = 'Ha salido LLeMbas %(label)s, una nueva versión mayor. No se ofrece aquí: el paso a una nueva versión mayor se hace a mano.'
MESSAGES['The update helper on this host was installed by an older release and does not keep to one major version: it would install a new major version as soon as one is out. Re-run the installer with <code>INSTALL_UPDATE_HELPER=1</code> to replace it.'] = 'El asistente de actualización de este equipo lo instaló una versión anterior y no se mantiene en una versión mayor: instalaría una nueva versión mayor en cuanto saliera. Vuelva a ejecutar el instalador con <code>INSTALL_UPDATE_HELPER=1</code> para sustituirlo.'
MESSAGES['The update helper on this host would install %(label)s, a new major version. Re-run the installer with INSTALL_UPDATE_HELPER=1 to replace it; nothing was requested.'] = 'El asistente de actualización de este equipo instalaría %(label)s, una nueva versión mayor. Vuelva a ejecutar el instalador con INSTALL_UPDATE_HELPER=1 para sustituirlo; no se ha solicitado nada.'

# The explorer in the whole window, new files, and Run (2.0.0-beta.2).
MESSAGES['A file needs a name without a slash.'] = 'Un archivo necesita un nombre sin barra.'
MESSAGES['Back to the current one'] = 'Volver a la actual'
MESSAGES['Back to your files'] = 'Volver a tus archivos'
MESSAGES['Failed after %(s)s s'] = 'Falló tras %(s)s s'
MESSAGES['Finished in %(s)s s'] = 'Terminado en %(s)s s'
MESSAGES['Home'] = 'Inicio'
MESSAGES['Make a file or a folder above, or drop files here to upload them.'] = 'Crea un archivo o una carpeta arriba, o suelta aquí archivos para subirlos.'
MESSAGES['New file'] = 'Nuevo archivo'
MESSAGES['Run'] = 'Ejecutar'
MESSAGES['Run %(name)s with Python in this browser'] = 'Ejecutar %(name)s con Python en este navegador'
MESSAGES['Run with Python (Pyodide), in this browser'] = 'Ejecutar con Python (Pyodide), en este navegador'
MESSAGES['Running…'] = 'En ejecución…'
MESSAGES['Starting Python… (the first run downloads it)'] = 'Iniciando Python… (la primera ejecución lo descarga)'
MESSAGES['Stopped'] = 'Detenido'
MESSAGES['There is already something called %(name)s here.'] = 'Ya hay algo llamado %(name)s aquí.'
MESSAGES['What should the file be called? With its extension, such as notes.md.'] = '¿Cómo debe llamarse el archivo? Con su extensión, por ejemplo notes.md.'
MESSAGES['folder'] = 'carpeta'

# One way to say what an action did, and confirmations (2.0.0-beta.3).
MESSAGES['Not saved'] = 'Sin guardar'
MESSAGES['Remove the uploaded logo and show the LLeMbas mark again?'] = '¿Quitar el logotipo subido y volver a mostrar la marca de LLeMbas?'
MESSAGES['Remove this model’s image? It gets its generated badge again.'] = '¿Quitar la imagen de este modelo? Volverá a tener su insignia generada.'

# Teams: subagents that work together (2.0.0-beta.5, harness spec 3.2.0).
MESSAGES['Stop %(name)s'] = 'Detener %(name)s'
MESSAGES['Stop %(name)s and the members under it? They leave the team.'] = '¿Detener %(name)s y a los miembros que dependen de él? Dejan el equipo.'
MESSAGES['Room'] = 'Sala'
MESSAGES['report'] = 'informe'
MESSAGES['Nothing has been said in the room yet.'] = 'Todavía no se ha dicho nada en la sala.'
MESSAGES['That member is not on the team.'] = 'Ese miembro no está en el equipo.'
MESSAGES["You may not change the team's size."] = 'No tiene permiso para cambiar el tamaño del equipo.'
MESSAGES['Team size for new chats saved.'] = 'Tamaño del equipo para chats nuevos guardado.'
MESSAGES['working'] = 'trabajando'
# The activity panel: context, outputs, background tasks and the team's room.
MESSAGES['Outputs'] = 'Resultados'
MESSAGES['No files written in this chat yet.'] = 'Todavía no se ha escrito ningún archivo en este chat.'
MESSAGES['Background tasks'] = 'Tareas en segundo plano'
MESSAGES['Not measured.'] = 'Sin medir.'
MESSAGES['%(percent)s%% used'] = '%(percent)s %% usado'
MESSAGES['%(tokens)s tokens'] = '%(tokens)s tokens'
MESSAGES['window unknown'] = 'ventana desconocida'
MESSAGES['%(percent)s%% of the context window used'] = '%(percent)s %% de la ventana de contexto usado'
MESSAGES['Counted by the model at the last reply; the categories are estimated.'] = 'Contado por el modelo en la última respuesta; las categorías son estimaciones.'
MESSAGES['Estimated: no reply has been counted yet.'] = 'Estimado: aún no se ha contado ninguna respuesta.'
MESSAGES['%(n)s tools offered.'] = '%(n)s herramientas ofrecidas.'
MESSAGES['Activity'] = 'Actividad'
MESSAGES['Close the activity panel'] = 'Cerrar el panel de actividad'
MESSAGES['Loading…'] = 'Cargando…'
MESSAGES['%(steps)s steps, %(tools)s tools'] = '%(steps)s pasos, %(tools)s herramientas'
MESSAGES['Open its conversation'] = 'Abrir su conversación'
MESSAGES["Nothing runs in the background. Subagents, commands and a team's members show here while they work."] = 'No hay nada en segundo plano. Los subagentes, los comandos y los miembros de un equipo aparecen aquí mientras trabajan.'
MESSAGES['Nothing running.'] = 'Nada en marcha.'
MESSAGES['Team: %(size)s of %(max)s agents'] = 'Equipo: %(size)s de %(max)s agentes'
MESSAGES['Show %(n)s more'] = 'Mostrar %(n)s más'
MESSAGES['%(n)s finished'] = '%(n)s terminados'
MESSAGES['team member'] = 'miembro del equipo'
MESSAGES['Open the activity panel'] = 'Abrir el panel de actividad'
MESSAGES['Context, outputs, background tasks and the plan'] = 'Contexto, resultados, tareas en segundo plano y el plan'
MESSAGES['That agent is not here.'] = 'Ese agente no está aquí.'
MESSAGES['That agent is not running.'] = 'Ese agente no está en marcha.'
MESSAGES['queued'] = 'en cola'
MESSAGES['waiting'] = 'esperando'
MESSAGES['%(n)s queued'] = '%(n)s en cola'
MESSAGES['%(n)s waiting'] = '%(n)s esperando'
MESSAGES['Messages'] = 'Mensajes'
MESSAGES['Memory and personal'] = 'Memoria y datos personales'
MESSAGES['Instruction files'] = 'Archivos de instrucciones'
MESSAGES['MCP tools'] = 'Herramientas MCP'
MESSAGES['Since the last reply'] = 'Desde la última respuesta'
MESSAGES['Compaction buffer'] = 'Reserva para la compactación'
MESSAGES['Free space'] = 'Espacio libre'

# Effort levels and the thinking switch, requests at once (2.0.0-beta.5, harness spec 3.2.0).
MESSAGES['Can switch thinking off'] = 'Puede desactivar el razonamiento'
MESSAGES['Tick this when the model\'s server turns thinking off for a request that sends <span class="mono">chat_template_kwargs.enable_thinking: false</span> — Qwen3 and Nemotron 3 models on llama.cpp, vLLM or SGLang. A chat then offers <em>off</em>, which sends exactly that and no effort. Without it there is no off: sending no effort leaves such a model thinking at its server\'s default.'] = 'Marque esto cuando el servidor del modelo desactive el razonamiento en una solicitud que envíe <span class="mono">chat_template_kwargs.enable_thinking: false</span>: modelos Qwen3 y Nemotron 3 en llama.cpp, vLLM o SGLang. Un chat ofrece entonces <em>desactivado</em>, que envía exactamente eso y ningún esfuerzo. Sin esto no hay desactivado: sin enviar esfuerzo, ese modelo razona con el valor predeterminado de su servidor.'
MESSAGES['Not set — medium where offered, else the first effort'] = 'Sin definir: medium donde se ofrezca; si no, el primer esfuerzo'
MESSAGES['off — thinking switched off'] = 'desactivado: razonamiento desactivado'
MESSAGES["default — the model's own"] = 'predeterminado: el del propio modelo'
MESSAGES['Sent two ways at once, because there is no one field that works: OpenAI and vLLM read <span class="mono">reasoning_effort</span>, while llama.cpp drops it silently and reads only <span class="mono">chat_template_kwargs</span> — which is the route by which it reaches gpt-oss. Both go out on every chat with a model marked <strong>Reasoning</strong>: not set here, a chat starts at medium where the model takes it, else at its first effort. <em>Off</em> sends only <span class="mono">enable_thinking: false</span>, and a model not marked <strong>Reasoning</strong> is sent no effort at all.'] = 'Se envía de dos formas a la vez, porque no hay un único campo que funcione: OpenAI y vLLM leen <span class="mono">reasoning_effort</span>, mientras que llama.cpp lo descarta en silencio y solo lee <span class="mono">chat_template_kwargs</span>, que es la vía por la que llega a gpt-oss. Se envían ambos en cada chat con un modelo marcado como <strong>Reasoning</strong>: si aquí no se define nada, un chat empieza en medium donde el modelo lo acepte y, si no, en su primer esfuerzo. <em>Desactivado</em> envía solo <span class="mono">enable_thinking: false</span>, y a un modelo sin la marca <strong>Reasoning</strong> no se le envía ningún esfuerzo.'
MESSAGES['Requests at once'] = 'Solicitudes a la vez'
MESSAGES["How many requests the model's server answers at the same time — llama.cpp's slots, a vLLM batch. Empty is no limit, right for a hosted API. At 1 the model cannot be its own subagent, because the subagent would take the only slot and push out the conversation the server has cached, so the waiting reply would have to read it all again. Other models can still be its subagents."] = 'Cuántas solicitudes atiende a la vez el servidor del modelo: las ranuras de llama.cpp, un lote de vLLM. Vacío es sin límite, lo correcto para una API alojada. Con 1 el modelo no puede ser su propio subagente, porque el subagente ocuparía la única ranura y expulsaría la conversación que el servidor tiene en caché, de modo que la respuesta en espera tendría que volver a leerla entera. Otros modelos sí pueden ser sus subagentes.'
MESSAGES['Think before answering'] = 'Razonar antes de responder'
MESSAGES['thinking off'] = 'razonamiento desactivado'
MESSAGES["This model offers no choice of effort. An administrator sets what it takes on the model's page."] = 'Este modelo no ofrece elegir el esfuerzo. Lo que acepta lo define un administrador en la página del modelo.'
MESSAGES['Effort is %(level)s. /effort %(levels)s.'] = 'Esfuerzo: %(level)s. /effort %(levels)s.'
MESSAGES['“%(level)s” is not a level this model offers. Try %(levels)s.'] = '«%(level)s» no es un nivel que ofrezca este modelo. Pruebe %(levels)s.'
MESSAGES['Thinking switched off.'] = 'Razonamiento desactivado.'
MESSAGES['Models for scheduled work'] = 'Modelos para el trabajo programado'
MESSAGES["A run takes its schedule's own model when it is free, else the first free one of these, in this order. A model is free when it is hosted, when it has a slot nobody is using, or — on a server that holds one model at a time — when nothing is being answered there. When none is free, the run waits and tries again. People can untick any of these for their own runs."] = 'Una ejecución usa el modelo propio de su programación cuando está libre; si no, el primero libre de estos, en este orden. Un modelo está libre cuando está alojado, cuando tiene una ranura que nadie usa o — en un servidor que mantiene un modelo a la vez — cuando allí no se está respondiendo nada. Si ninguno está libre, la ejecución espera y lo vuelve a intentar. Cada persona puede desmarcar cualquiera de ellos para sus propias ejecuciones.'
MESSAGES['one model at a time'] = 'un modelo a la vez'
MESSAGES['%(n)s at once'] = '%(n)s a la vez'
MESSAGES['no stated limit'] = 'sin límite indicado'
MESSAGES['Order'] = 'Orden'
MESSAGES['Tick the models scheduled work may use and number them in the order they are tried. With none ticked, a run uses its own model only.'] = 'Marque los modelos que puede usar el trabajo programado y numérelos en el orden en que se prueban. Si no hay ninguno marcado, una ejecución usa solo su propio modelo.'
MESSAGES['There are no chat models yet.'] = 'Todavía no hay modelos de chat.'
MESSAGES['History'] = 'Historial'
MESSAGES["Keep each run's record for"] = 'Conservar el registro de cada ejecución durante'
MESSAGES["Days. Older runs are forgotten, and the chats of fresh runs with them; a schedule's current chat is kept."] = 'Días. Las ejecuciones más antiguas se olvidan, y con ellas los chats de las ejecuciones nuevas; el chat actual de una programación se conserva.'
MESSAGES['Or by its place in the month'] = 'O por su posición en el mes'
MESSAGES['Not used'] = 'Sin usar'
MESSAGES['First'] = 'Primer'
MESSAGES['Second'] = 'Segundo'
MESSAGES['Third'] = 'Tercer'
MESSAGES['Fourth'] = 'Cuarto'
MESSAGES['Fifth'] = 'Quinto'
MESSAGES['Last'] = 'Último'
MESSAGES['Day'] = 'Día'
MESSAGES['day of the month'] = 'día del mes'
MESSAGES['The second Monday, the last Friday, the last day of the month. When set, it replaces the days and dates above.'] = 'El segundo lunes, el último viernes, el último día del mes. Si se indica, sustituye a los días y fechas de arriba.'
MESSAGES['Show the next runs'] = 'Mostrar las próximas ejecuciones'
MESSAGES['How it runs'] = 'Cómo se ejecuta'
MESSAGES['The first free one of your scheduling models'] = 'El primero libre de sus modelos para programación'
MESSAGES['Tried first. When it is busy answering someone, the next free model runs it instead.'] = 'Se prueba primero. Si está ocupado respondiendo a alguien, la ejecuta en su lugar el siguiente modelo libre.'
MESSAGES['Each run'] = 'Cada ejecución'
MESSAGES['A fresh chat is told what the previous run found.'] = 'A un chat nuevo se le dice lo que encontró la ejecución anterior.'
MESSAGES["The model's own"] = 'La del modelo'
MESSAGES['Used when the model that runs it offers it.'] = 'Se usa cuando el modelo que la ejecuta lo ofrece.'
MESSAGES['When a run was missed'] = 'Cuando se perdió una ejecución'
MESSAGES['A run up to half its period late still runs; past that, this decides.'] = 'Una ejecución con un retraso de hasta la mitad de su periodo aún se ejecuta; más allá, decide esto.'
MESSAGES['Still run when late by up to'] = 'Ejecutar aún con un retraso de hasta'
MESSAGES['automatic'] = 'automático'
MESSAGES['Minutes. Empty: half the time between runs, from 2 minutes to 2 hours.'] = 'Minutos. Vacío: la mitad del tiempo entre ejecuciones, de 2 minutos a 2 horas.'
MESSAGES['Tools a run may use'] = 'Herramientas que puede usar una ejecución'
MESSAGES['Nobody is there to answer a question during a run, and a run never sets up schedules of its own.'] = 'Durante una ejecución no hay nadie para responder una pregunta, y una ejecución nunca crea programaciones propias.'
MESSAGES['Last run'] = 'Última ejecución'
MESSAGES['Paused'] = 'En pausa'
MESSAGES['This does not describe a time anything could run at yet.'] = 'Esto todavía no describe un momento en que algo pudiera ejecutarse.'
MESSAGES['%a %-d %b %Y, %H:%M'] = '%A %-d %B %Y, %H:%M'
MESSAGES['Times are %(timezone)s.'] = 'Horas en %(timezone)s.'
MESSAGES['It has not run yet.'] = 'Todavía no se ha ejecutado.'
MESSAGES['missed ×%(n)s'] = 'perdidas ×%(n)s'
MESSAGES['%(name)s was busy'] = '%(name)s estaba ocupado'
MESSAGES['tries again at %(when)s'] = 'lo reintenta a las %(when)s'
MESSAGES['Open the report'] = 'Abrir el informe'
MESSAGES['Older runs'] = 'Ejecuciones anteriores'
MESSAGES['%H:%M'] = '%H:%M'
MESSAGES['A run takes its own model when it is free, else the first free one of these, in this order. Untick the ones your runs should not use.'] = 'Una ejecución usa su propio modelo cuando está libre; si no, el primero libre de estos, en este orden. Desmarque los que sus ejecuciones no deben usar.'
MESSAGES['Every run'] = 'En cada ejecución'
MESSAGES['A fresh chat each time'] = 'Un chat nuevo cada vez'
MESSAGES['One chat that keeps growing'] = 'Un solo chat que va creciendo'
MESSAGES['Run once when it can'] = 'Ejecutarla una vez cuando pueda'
MESSAGES['Skip it'] = 'Omitirla'
MESSAGES['Earlier results'] = 'Resultados anteriores'
MESSAGES['Reading web pages'] = 'Lectura de páginas web'
MESSAGES['Pictures'] = 'Imágenes'
MESSAGES['Monday'] = 'lunes'
MESSAGES['Tuesday'] = 'martes'
MESSAGES['Wednesday'] = 'miércoles'
MESSAGES['Thursday'] = 'jueves'
MESSAGES['Friday'] = 'viernes'
MESSAGES['Saturday'] = 'sábado'
MESSAGES['Sunday'] = 'domingo'
MESSAGES['Nothing new'] = 'Nada nuevo'
MESSAGES['Skipped'] = 'Omitida'
MESSAGES['Missed'] = 'Perdida'
MESSAGES['on time'] = 'a tiempo'
MESSAGES['late'] = 'con retraso'
MESSAGES['caught up'] = 'recuperada'
MESSAGES['run by hand'] = 'ejecutada a mano'
MESSAGES['Say what you want to happen.'] = 'Diga qué quiere que ocurra.'
MESSAGES['That run is not available.'] = 'Esa ejecución no está disponible.'
MESSAGES['A scheduled task failed 3 times in a row. Pause it?'] = 'Una tarea programada falló 3 veces seguidas. ¿Pausarla?'
MESSAGES['A scheduled task failed.'] = 'Una tarea programada ha fallado.'
MESSAGES['A scheduled task has finished.'] = 'Una tarea programada ha terminado.'
MESSAGES['That model is not one you can use.'] = 'Ese modelo no es uno que pueda usar.'
MESSAGES['Planning'] = 'Planificación'

# --- 2.0.0-beta.7: Subagents (harness spec 3.3.0), the activity panel's compaction and tasks ---
MESSAGES.update(
    {
        'This model serves one request at a time: subagents need another model, on another server, named in the chat.': 'Este modelo atiende una solicitud a la vez: los subagentes necesitan otro modelo, en otro servidor, nombrado en el chat.',
        '%(tokens)s until auto-compact': '%(tokens)s hasta la compactación automática',
        'Automatic compaction is off.': 'La compactación automática está desactivada.',
        'Tasks: %(n)s': 'Tareas: %(n)s',
        'Finished': 'Terminados',
        '%(n)s running': '%(n)s en ejecución',
    }
)

# --- 2.0.0 Unreleased: the Subagents setting as one Min/Max range; 1 is the agent alone ---
MESSAGES.update(
    {
        'Min': 'Mín',
        'Max': 'Máx',
        "Counted with this chat's own agent: 1 is the agent alone, no subagents; Max 4 is the agent and up to 3 subagents, which do the work while it leads them.": 'Cuenta el propio agente del chat: 1 es el agente solo, sin subagentes; Máx 4 es el agente y hasta 3 subagentes, que hacen el trabajo mientras él los dirige.',
        "How many agents a new chat may have, counted with its own: 1 is the agent alone, no subagents; Max 4 is the agent and up to 3 subagents, working beside it while it leads them. With Min 2 or more it leads from the start. A subagent runs on the chat's own model, or on another only when you name it in the chat. Existing chats keep their own.": 'Cuántos agentes puede tener un chat nuevo, contando el suyo: 1 es el agente solo, sin subagentes; Máx 4 es el agente y hasta 3 subagentes, que trabajan a su lado mientras él los dirige. Con Mín 2 o más, dirige desde el principio. Un subagente se ejecuta en el propio modelo del chat, o en otro solo cuando usted lo nombra en el chat. Los chats existentes conservan el suyo.',
        "Max agents on a run, counted with its own: 1 is the agent alone, no subagents; 4 is the agent and up to 3 subagents. Only where its model can serve more than one request at once: a run's subagents run on its model, since nobody names another.": 'Máx de agentes en una ejecución, contando el suyo: 1 es el agente solo, sin subagentes; 4 es el agente y hasta 3 subagentes. Solo cuando su modelo puede atender más de una solicitud a la vez: los subagentes de una ejecución usan su modelo, ya que nadie nombra otro.',
        'Max agents in a chat': 'Máx de agentes en un chat',
        "Each subagent is a whole generation of its own. People choose Min and Max for a chat, counted with its own agent (1 is the agent alone, no subagents), up to this. Offered where some model can serve as a subagent: the chat's own, serving two requests at once, or another off its one-model server, named by the person in the chat. Nobody sets a subagent's model.": 'Cada subagente es una generación completa propia. Las personas eligen Mín y Máx para un chat, contando su propio agente (1 es el agente solo, sin subagentes), hasta este valor. Se ofrece donde algún modelo puede servir como subagente: el propio del chat, si atiende dos solicitudes a la vez, u otro fuera de su servidor de un solo modelo, nombrado por la persona en el chat. Nadie fija el modelo de un subagente.',
        "Min and Max are 1 to %(cap)s, counted with the chat's own agent, and Min cannot be more than Max.": 'Mín y Máx van de 1 a %(cap)s, contando el propio agente del chat, y Mín no puede ser mayor que Máx.',
    }
)

# Progress (harness spec 3.4.0, progress.md): the shared texts every client
# draws a reply's phase with, keyed by the spec's English with its {{fields}}.
MESSAGES.update(
    {
        'Queued': 'En cola',
        'Queued: {{ahead}} ahead': 'En cola: {{ahead}} por delante',
        'Waiting for {{model}}: {{reason}}': 'Esperando a {{model}}: {{reason}}',
        'Loading {{model}}': 'Cargando {{model}}',
        'Reading the prompt: {{done}} / {{total}} tokens ({{percent}}%)': 'Leyendo el prompt: {{done}} / {{total}} tokens ({{percent}} %)',
        'Reading the prompt': 'Leyendo el prompt',
        'Writing: {{rate}} tok/s': 'Escribiendo: {{rate}} tok/s',
        'Writing': 'Escribiendo',
        'Running {{tool}}: {{what}}': 'Ejecutando {{tool}}: {{what}}',
        'Running {{tool}}': 'Ejecutando {{tool}}',
        'Waiting for you: {{what}}': 'Esperándote: {{what}}',
        'Waiting for subagents: {{running}} running': 'Esperando a los subagentes: {{running}} en marcha',
        'Compacting the conversation': 'Compactando la conversación',
        'Retrying in {{in}} s: {{reason}}': 'Reintento en {{in}} s: {{reason}}',
        'Stopped: {{reason}}': 'Detenido: {{reason}}',
        'Failed: {{reason}}': 'Error: {{reason}}',
        'it serves one request at a time and is answering another': 'atiende una petición a la vez y está respondiendo otra',
        'all its slots are in use': 'todas sus plazas están ocupadas',
        'its server holds another model now': 'su servidor tiene ahora otro modelo',
        'allow {{tool}}?': '¿permitir {{tool}}?',
        'an approval': 'una aprobación',
        'a question': 'una pregunta',
        'the plan': 'el plan',
        'by you': 'por ti',
        'step limit': 'límite de pasos',
        'budget': 'presupuesto',
    }
)

# Subagents in agent chats (harness spec 3.4.0).
MESSAGES.update(
    {
        'Subagent %(name)s (%(id)s), %(position)s, asks:': 'El subagente %(name)s (%(id)s), %(position)s, pregunta:',
        'The computer this chat runs on does not run subagents: update its LLeMbas CLI.': 'El ordenador en el que se ejecuta este chat no ejecuta subagentes: actualiza allí LLeMbas CLI.',
    }
)

# The subagent tree in the activity panel (harness spec 3.4.0).
MESSAGES.update(
    {
        'the main agent': 'el agente principal',
        'Context used': 'Contexto usado',
        'Stop %(name)s and the subagents under it?': '¿Detener a %(name)s y a los subagentes que tiene debajo?',
        'messages: %(n)s': 'mensajes: %(n)s',
        'findings: %(n)s': 'hallazgos: %(n)s',
        'Findings': 'Hallazgos',
        '%(size)s of %(max)s': '%(size)s de %(max)s',
        'Open slots: %(n)s': 'Plazas libres: %(n)s',
        'They run on the computer this chat runs on.': 'Se ejecutan en el ordenador en el que se ejecuta este chat.',
        'Ended': 'Terminados',
        'No findings yet.': 'Todavía no hay hallazgos.',
        'No subagent with that id in this chat.': 'No hay ningún subagente con ese id en este chat.',
        'That is kept on the computer this chat runs on, which is not linked right now.': 'Eso se guarda en el ordenador en el que se ejecuta este chat, que ahora no está conectado.',
        'Choose a directory, and the terminal opens there.': 'Elige una carpeta y el terminal se abrirá allí.',
        'waiting for a slot': 'esperando una plaza',
        'finished': 'terminado',
        'idle': 'inactivo',
        'paused: context full': 'en pausa: contexto lleno',
        'out of context': 'sin contexto',
    }
)

# Scheduled-run notifications: the full and the lock screen's version.
MESSAGES.update(
    {
        'Scheduled task': 'Tarea programada',
        'Failed 3 times in a row. Pause it?': 'Ha fallado 3 veces seguidas. ¿Pausarla?',
        'Run again': 'Ejecutar de nuevo',
    }
)

# Monitor mode: a schedule that watches a web address.
MESSAGES.update(
    {
        'Only when this page changes': 'Solo cuando esta página cambie',
        'Optional. Each run first looks at this address; when nothing changed since the last look, the run stops there and you are not told.': 'Opcional. Cada ejecución mira primero esta dirección; si nada cambió desde la última vez, la ejecución termina ahí y no se le avisa.',
        'Unchanged': 'Sin cambios',
        'Say which address to watch.': 'Indique qué dirección vigilar.',
        'That address is too long.': 'Esa dirección es demasiado larga.',
        'Only http and https addresses can be watched.': 'Solo se pueden vigilar direcciones http y https.',
    }
)

# Pinned chats.
MESSAGES.update(
    {
        'Pinned chats': 'Chats fijados',
        'Pin chat': 'Fijar chat',
        'Unpin chat': 'Dejar de fijar el chat',
    }
)

# /api/v2 parity: folders, language and theme.
MESSAGES.update(
    {
        'A folder needs a name.': 'Una carpeta necesita un nombre.',
        'That language is not offered.': 'Ese idioma no está disponible.',
        'That theme is not offered.': 'Ese tema no está disponible.',
    }
)

# Scheduled work on a linked computer (harness spec 3.5.0).
MESSAGES.update(
    {
        'Only a web address or a command can be watched.': 'Solo se puede vigilar una dirección web o un comando.',
        'Say which command to watch.': 'Indica qué comando vigilar.',
        'That command is too long.': 'Ese comando es demasiado largo.',
        'A command is watched on a linked computer: choose the computer it runs on.': 'Un comando se vigila en un ordenador vinculado: elige el ordenador donde se ejecuta.',
        'Say which computer to run it on.': 'Indica en qué ordenador ejecutarlo.',
        'Only a linked computer can say "this" computer.': 'Solo un ordenador vinculado puede decir «este» ordenador.',
        'That computer is not one of your linked computers.': 'Ese ordenador no es uno de tus ordenadores vinculados.',
        'Say which folder on the computer, as a full path.': 'Indica la carpeta del ordenador como ruta completa.',
        'A scheduled run cannot use plan mode: nobody is there to approve a plan.': 'Una ejecución programada no puede usar el modo plan: no hay nadie para aprobar un plan.',
        'Choose Manual, Edit or Auto.': 'Elige Manual, Edit o Auto.',
        "That computer's LLeMbas CLI is too old to run scheduled work. Update it.": 'El LLeMbas CLI de ese ordenador es demasiado antiguo para trabajo programado. Actualízalo.',
        'Where it runs': 'Dónde se ejecuta',
        'Computer': 'Ordenador',
        'not linked now': 'no vinculado ahora',
        'does not accept scheduled work': 'no acepta trabajo programado',
        'Folder on the computer': 'Carpeta en el ordenador',
        'A full path, inside a folder the computer allows remote work in.': 'Una ruta completa, dentro de una carpeta en la que el ordenador permite trabajo remoto.',
        'Edit unless you choose otherwise; Auto runs commands without asking. The computer may lower it.': 'Edit salvo que elijas otro; Auto ejecuta comandos sin preguntar. El ordenador puede rebajarlo.',
        'An approval waits (minutes)': 'Una aprobación espera (minutos)',
        'A command the run needs approved comes to your phone as a card. Unanswered by then, it counts as denied.': 'Un comando que la ejecución necesita aprobar llega a tu teléfono como tarjeta. Sin respuesta para entonces, cuenta como denegado.',
        "Only when this command's output changes": 'Solo cuando cambie la salida de este comando',
        'Optional, on the computer. Run in the folder before each run; when its output is the same as last time, the run stops there. A command the mode would ask about is refused.': 'Opcional, en el ordenador. Se ejecuta en la carpeta antes de cada ejecución; cuando su salida es la misma que la última vez, la ejecución se detiene ahí. Se rechaza un comando por el que el modo preguntaría.',
        'The command may take (seconds)': 'El comando puede tardar (segundos)',
        'Stopped after this; the run then fails.': 'Después se detiene y la ejecución falla.',
        'a computer no longer signed in': 'un ordenador que ya no tiene sesión iniciada',
        'Earlier messages': 'Mensajes anteriores',
        'Name one thing to attach: an attachment, a path or a URL.': 'Indique una sola cosa para adjuntar: un adjunto, una ruta o una URL.',
        'That is not available to attach here.': 'Eso no se puede adjuntar aquí.',
        'That file is too large to attach.': 'Ese archivo es demasiado grande para adjuntarlo.',
        'End this shell': 'Terminar este shell',
        'Your open shells': 'Sus shells abiertos',
        'Reconnect': 'Reconectar',
        'This shell was ended.': 'Este shell se terminó.',
        "%(device)s does not open terminals. Switch it on there: in LLeMbas Desktop's settings, or with the LLeMbas CLI's remote.terminal setting.": '%(device)s no abre terminales. Actívelo allí: en los ajustes de LLeMbas Desktop o con el ajuste remote.terminal de LLeMbas CLI.',
        'That shell is no longer open.': 'Ese shell ya no está abierto.',
        'You already have as many terminals open as you may (%(n)s). End one first.': 'Ya tiene abiertos tantos terminales como puede (%(n)s). Termine uno primero.',
        'Disconnected.': 'Desconectado.',
        'Reconnected. This is a new shell: the one before ended with the connection.': 'Reconectado. Este es un shell nuevo: el anterior terminó con la conexión.',
        '%(why)s Press Reconnect to try again.': '%(why)s Pulse Reconectar para intentarlo de nuevo.',
        '%(why)s Trying again in %(n)s s…': '%(why)s Nuevo intento en %(n)s s…',
        'just now': 'ahora mismo',
        '%(n)s min': '%(n)s min',
        '%(n)s h': '%(n)s h',
        'End': 'Terminar',
        'End the shell on %(device)s in %(dir)s': 'Terminar el shell en %(device)s en %(dir)s',
        'End this shell?': '¿Terminar este shell?',
        'Whatever is running in it stops, and what it showed is gone.': 'Lo que se esté ejecutando en él se detiene y lo que mostró desaparece.',
        'End shell': 'Terminar shell',
        'The browser did not allow reading the clipboard. Use its own paste (the menu, or Shift+Insert).': 'El navegador no permitió leer el portapapeles. Use su propio pegado (el menú o Mayús+Insert).',
        'running': 'en ejecución',
        'not run': 'no ejecutado',
        'Still running.': 'Sigue en ejecución.',
        'Where this chat runs': 'Dónde se ejecuta este chat',
        'Folder': 'Carpeta',
        'Allow once': 'Permitir una vez',
        'Always allow': 'Permitir siempre',
        'Deny, and say why': 'Denegar y decir por qué',
        'Details': 'Detalles',
        'Back to the report': 'Volver al informe',
        'Reports': 'Informes',
        'All schedules': 'Todas las programaciones',
        'Unread only': 'Solo no leídos',
        'No reports match.': 'Ningún informe coincide.',
        'No reports yet. A scheduled task files one when it has something to tell you.': 'Aún no hay informes. Una tarea programada crea uno cuando tiene algo que decirle.',
        'Unread': 'No leído',
        'Important': 'Importante',
        'Continue this report as a conversation. It stays under Reports.': 'Continúe este informe como una conversación. Permanece en Informes.',
        'Reply': 'Responder',
        'Delete this report? The conversation that continued it goes with it.': '¿Eliminar este informe? La conversación que lo continuó se elimina con él.',
        'Open the conversation': 'Abrir la conversación',
        'Also save each report as a file': 'Guardar también cada informe como archivo',
        'In your reports folder, as Markdown, beside the report under Reports.': 'En su carpeta de informes, como Markdown, además del informe en Informes.',
        'Notify when': 'Notificar cuando',
        'A report every time, also when nothing was found.': 'Un informe cada vez, también cuando no se encontró nada.',
        'When…': 'Cuando…',
        'A report only when this holds; otherwise the run leaves one line in the history.': 'Un informe solo cuando esto se cumple; si no, la ejecución deja una línea en el historial.',
        'When to write a report': 'Cuándo escribir un informe',
        'No report and no notification: each run is only a line in the history.': 'Sin informe ni notificación: cada ejecución es solo una línea en el historial.',
        'Also saved as a file in your reports folder': 'También se guardan como archivo en su carpeta de informes',
        'Open the run': 'Abrir la ejecución',
        'Open the file': 'Abrir el archivo',
        'That report no longer exists.': 'Ese informe ya no existe.',
        'New report': 'Nuevo informe',
        'Stops it running and removes the chats its runs worked in. Its reports stay under Reports.': 'Lo detiene y elimina los chats en los que trabajaron sus ejecuciones. Sus informes permanecen en Informes.',
        'Remove this schedule? It will stop running, and the chats of its runs are removed. Its reports stay.': '¿Eliminar esta programación? Dejará de ejecutarse y se eliminarán los chats de sus ejecuciones. Sus informes permanecen.',
        'HTML pages in answers (experimental)': 'Páginas HTML en las respuestas (experimental)',
        'Let models add pages to their answers': 'Permitir que los modelos añadan páginas a sus respuestas',
        'Can write HTML pages': 'Puede escribir páginas HTML',
        'Pages in answers': 'Páginas en las respuestas',
        'Experimental. The model may add a small page — a chart, a diagram — to an answer, shown here in a sealed frame without scripts or network access.': 'Experimental. El modelo puede añadir a una respuesta una pequeña página — un gráfico, un diagrama — mostrada aquí en un marco sellado, sin scripts ni acceso a la red.',
        'Pages in answers are switched off here.': 'Las páginas en las respuestas están desactivadas aquí.',
        'Writing the page…': 'Escribiendo la página…',
        'The page “%(title)s”, sealed off from this application': 'La página «%(title)s», aislada de esta aplicación',
        'This answer has a page: %(title)s': 'Esta respuesta tiene una página: %(title)s',
        'Open larger': 'Abrir más grande',
        'View source': 'Ver el código fuente',
        'Pages in answers are not offered in this chat.': 'Las páginas en las respuestas no se ofrecen en este chat.',
        'New report: %(title)s': 'Nuevo informe: %(title)s',
        "A report's conversation stays with its report: it cannot be archived, pinned or moved.": 'La conversación de un informe permanece con su informe: no se puede archivar, fijar ni mover.',
        "A model may then put a small page — a chart, a diagram, a table laid out with colour — into its answer, shown in a sealed frame at that place. This switch is all it takes: pages are then on in every chat, and a person can switch them off in a chat's settings. The page is shown without scripts and without any network access: HTML, CSS and drawings only. On a phone and in a terminal there is a one-line note in its place. Experimental: off by default, and it may change.": 'Un modelo puede entonces poner una pequeña página — un gráfico, un diagrama, una tabla con color — en su respuesta, mostrada en ese lugar en un marco sellado. Este interruptor basta: las páginas quedan activadas en todos los chats, y una persona puede desactivarlas en los ajustes de un chat. La página se muestra sin scripts y sin acceso a la red: solo HTML, CSS y dibujos. En un teléfono y en una terminal hay en su lugar una nota de una línea. Experimental: desactivado de forma predeterminada, y puede cambiar.',
        'Tick this for a model that writes a working, self-contained page when asked — the larger models do, the small ones mostly do not. It matters where pages in answers are offered on chosen models only (<a href="/admin/general">General</a>): there an unticked model is simply not asked to. Where they are offered on all models, every model has them.': 'Márquelo para un modelo que escribe una página funcional y autónoma cuando se le pide — los modelos grandes lo hacen, los pequeños casi nunca. Importa donde las páginas en las respuestas se ofrecen solo a los modelos elegidos (<a href="/admin/general">General</a>): allí a un modelo sin marcar simplemente no se le pide. Donde se ofrecen a todos los modelos, todos las tienen.',
        'Which models may write pages': 'Qué modelos pueden escribir páginas',
        'Only the models marked “Can write HTML pages”': 'Solo los modelos marcados «Puede escribir páginas HTML»',
        'Pages are off: no model is offered them.': 'Las páginas están desactivadas: no se ofrecen a ningún modelo.',
        '%(able)s of %(all)s chat models are offered pages now.': 'Ahora se ofrecen páginas a %(able)s de %(all)s modelos de chat.',
        'A model is marked on its own page, under <a href="/admin/models">Models</a>.': 'Un modelo se marca en su propia página, en <a href="/admin/models">Modelos</a>.',
        "Not available with this model: pages are offered only on models an administrator chose (Admin → General).": "No disponible con este modelo: las páginas solo se ofrecen a los modelos que eligió un administrador (Administración → General).",
        'Not available in an agent chat.': 'No disponible en un chat de agente.',
        'Not available in this chat.': 'No disponible en este chat.',
        'Open in viewer': 'Abrir en el visor',
        'Run page': 'Ejecutar página',
        'This page has scripts or other parts that only work when it runs, so it is not shown until you run it. It runs sealed off from LLeMbas.': 'Esta página tiene scripts u otras partes que solo funcionan al ejecutarla, así que no se muestra hasta que la ejecute. Se ejecuta aislada de LLeMbas.',
    }
)

MESSAGES.update(
    {
        "The provider has no balance to read with a model key and does not say what a reply cost: a cost here is this instance's estimate from the model's prices.": 'El proveedor no tiene un saldo que se pueda leer con una clave de modelos y no dice cuánto costó una respuesta: un coste aquí es la estimación de esta instancia a partir de los precios del modelo.',
        'Region': 'Región',
        'As typed above': 'Como está escrito arriba',
        "Fills the base URL, which stays editable. A key works only with the address of its own product and region; for a workspace's own host, change the host and keep the path.": 'Rellena la URL base, que sigue siendo editable. Una clave solo funciona con la dirección de su propio producto y región; para el host propio de un espacio de trabajo, cambie el host y conserve la ruta.',
        "This key does not look like one for this type: a plan's key starts with sk-sp-, a pay-as-you-go key does not. A key works only with its own product's address.": 'Esta clave no parece de este tipo: la clave de un plan empieza por sk-sp-, la de pago por uso no. Una clave solo funciona con la dirección de su propio producto.',
        "This model's connection is a subscription. Its replies are counted — tokens, cached tokens, time — and never priced: a figure per token would be made up. What the plan has left is in the provider's console.": 'La conexión de este modelo es una suscripción. Sus respuestas se cuentan — tokens, tokens en caché, tiempo — y nunca se les pone precio: una cifra por token sería inventada. Lo que le queda al plan está en la consola del proveedor.',
        "Replace {WorkspaceId} in the base URL with your workspace's id: the provider's console shows the whole host.": 'Sustituya {WorkspaceId} en la URL base por el identificador de su espacio de trabajo: la consola del proveedor muestra el host completo.',
        "%(model)s is on a connection for interactive use only: its provider's terms do not allow scheduled or background work. Choose a model on a pay-as-you-go connection.": '%(model)s está en una conexión solo para uso interactivo: las condiciones de su proveedor no permiten trabajo programado ni en segundo plano. Elija un modelo en una conexión de pago por uso.',
        "This chat's model is on a connection for interactive use only, and compacting is background work its provider's terms do not allow. It needs the same model on a pay-as-you-go connection, or a default model that is not interactive-only.": 'El modelo de este chat está en una conexión solo para uso interactivo, y compactar es trabajo en segundo plano que las condiciones de su proveedor no permiten. Hace falta el mismo modelo en una conexión de pago por uso, o un modelo predeterminado que no sea solo interactivo.',
        'Singapore (international)': 'Singapur (internacional)',
        'China (Beijing)': 'China (Pekín)',
        'US (Virginia)': 'EE. UU. (Virginia)',
        'China (Hong Kong)': 'China (Hong Kong)',
        "Germany (Frankfurt), your workspace's host": 'Alemania (Fráncfort), el host de su espacio de trabajo',
        "Japan (Tokyo), your workspace's host": 'Japón (Tokio), el host de su espacio de trabajo',
        'Token Plan, Singapore': 'Token Plan, Singapur',
        'Token Plan, China (Beijing)': 'Token Plan, China (Pekín)',
        'Coding Plan (international)': 'Coding Plan (internacional)',
        'Alibaba Cloud Model Studio (pay-as-you-go)': 'Alibaba Cloud Model Studio (pago por uso)',
        'Alibaba Cloud Model Studio (Token Plan, Coding Plan)': 'Alibaba Cloud Model Studio (Token Plan, Coding Plan)',
        "The plan's quota is used up. The provider does not fall back to pay-as-you-go: wait for the plan's next month, add to the plan, or choose a model on another connection.": 'La cuota del plan está agotada. El proveedor no pasa a pago por uso: espere al siguiente mes del plan, amplíe el plan o elija un modelo en otra conexión.',
        "That model is on a connection for interactive use only: its provider's terms do not allow scheduled work. Choose a model on a pay-as-you-go connection.": 'Ese modelo está en una conexión solo para uso interactivo: las condiciones de su proveedor no permiten trabajo programado. Elija un modelo en una conexión de pago por uso.',
    }
)

MESSAGES.update(
    {
        'Last used here: %(model)s. A new chat in this directory starts on it unless you choose another.': 'Último usado aquí: %(model)s. Un chat nuevo en este directorio empieza con él salvo que elija otro.',
        "Runs on this server, like a chat: with the server's tools (search, your files here, memory) and on a scheduling model.": 'Se ejecuta en este servidor, como un chat: con las herramientas del servidor (búsqueda, sus archivos aquí, memoria) y en un modelo de programación.',
        'Agentic': 'Agéntico',
        "Runs on one of your computers, in one folder there, as an agent: with the agent's tools on that computer — its files and its shell — under the computer's own limits. It belongs to that computer and folder.": 'Se ejecuta en uno de sus ordenadores, en una carpeta de él, como agente: con las herramientas del agente en ese ordenador — sus archivos y su shell — dentro de los límites propios del ordenador. Pertenece a ese ordenador y a esa carpeta.',
        'None of your computers accepts scheduled work now. Link one and switch on “Accept scheduled work” in its LLeMbas CLI (lembas service scheduled on).': 'Ninguno de sus ordenadores acepta trabajo programado ahora. Vincule uno y active «Accept scheduled work» en su LLeMbas CLI (lembas service scheduled on).',
        "The computer must allow it: “Accept scheduled work” in its LLeMbas CLI (lembas service scheduled on). When it is not linked at the time of a run, the run waits for it; if it has not come back before the run's time has passed, the run is recorded as missed and you are told.": 'El ordenador debe permitirlo: «Accept scheduled work» en su LLeMbas CLI (lembas service scheduled on). Si no está vinculado en el momento de una ejecución, la ejecución lo espera; si no ha vuelto antes de que pase su hora, la ejecución se registra como perdida y se le avisa.',
        'Browse': 'Examinar',
        "The folder's usual model": 'El modelo habitual de la carpeta',
        "The folder's usual model is the one you last used in that folder on that computer — the computer remembers it, and each run asks it — or your default model where there is none. A model chosen here is the run's, whatever the folder's is. A run never changes the folder's model.": 'El modelo habitual de la carpeta es el último que usó en esa carpeta de ese ordenador — el ordenador lo recuerda y cada ejecución se lo pregunta — o su modelo predeterminado donde no hay ninguno. Un modelo elegido aquí es el de la ejecución, sea cual sea el de la carpeta. Una ejecución nunca cambia el modelo de la carpeta.',
        "the folder's usual model": 'el modelo habitual de la carpeta',
    }
)

MESSAGES.update(
    {
        "Interactive use only: the provider's terms forbid automated services, batch scripts and scheduled background jobs on a plan, and a key used for them can be suspended. So this server sends no scheduled or background work of its own to this connection — it goes to a pay-as-you-go one, or is not done — and refuses its models to personal API keys. A linked LLeMbas CLI may use them and is trusted to keep its own scheduled and background calls off them. A plan is sold for its subscriber's own use in coding and agent tools; whether this instance's use fits is yours to judge.": 'Solo para uso interactivo: las condiciones del proveedor prohíben en un plan los servicios automatizados, los scripts por lotes y las tareas programadas en segundo plano, y una clave usada para ellos puede ser suspendida. Por eso este servidor no envía a esta conexión ningún trabajo programado ni en segundo plano propio — va a una de pago por uso, o no se hace — y niega sus modelos a las claves de API personales. Un LLeMbas CLI vinculado puede usarlos, y se confía en que mantenga fuera de ellos sus propias llamadas programadas y en segundo plano. Un plan se vende para el uso propio de su suscriptor en herramientas de programación y agentes; si el uso de esta instancia encaja, le corresponde a usted juzgarlo.',
        'The earlier turns of this chat were not summarised: its model is on a connection for interactive use only, and there is no other model to ask for the summary. Switch model or start a new chat before the conversation outgrows this one.': 'Los turnos anteriores de este chat no se resumieron: su modelo está en una conexión solo para uso interactivo y no hay otro modelo al que pedir el resumen. Cambie de modelo o empiece un chat nuevo antes de que la conversación supere a este.',
    }
)

# Media from connections: speech and pictures a connection carries itself.
MESSAGES.update(
    {
        "Use this connection's own speech models for its chats": 'Usar los modelos de voz propios de esta conexión en sus chats',
        "Use this connection's own image model for its chats": 'Usar el modelo de imagen propio de esta conexión en sus chats',
        'On': 'Activo',
        'Speech to text': 'Voz a texto',
        'Text to speech': 'Texto a voz',
        'model id': 'id del modelo',
        'voice': 'voz',
        'per minute': 'por minuto',
        'per 1M characters': 'por 1 M de caracteres',
        'per picture': 'por imagen',
        "On a plan this is for a person's own turns only — dictation, a reply they asked to hear, a picture inside their own reply — never for scheduled work or a personal API key, and it is counted, not priced.": 'En un plan esto es solo para los turnos propios de una persona —el dictado, una respuesta que pidió escuchar, una imagen dentro de su propia respuesta—, nunca para trabajo programado ni para una clave de API personal, y se cuenta, no se le pone precio.',
        'QwenCloud, Singapore': 'QwenCloud, Singapur',
        'QwenCloud, US (Virginia)': 'QwenCloud, EE. UU. (Virginia)',
        'QwenCloud, Germany (Frankfurt)': 'QwenCloud, Alemania (Fráncfort)',
        'QwenCloud, Japan (Tokyo)': 'QwenCloud, Japón (Tokio)',
        'QwenCloud, China (Hong Kong)': 'QwenCloud, China (Hong Kong)',
        'QwenCloud, China (Beijing)': 'QwenCloud, China (Pekín)',
        'Token Plan, QwenCloud': 'Token Plan, QwenCloud',
        "This connection's base URL is not an address.": 'La URL base de esta conexión no es una dirección.',
        '%(name)s answered %(status)s: %(said)s': '%(name)s respondió %(status)s: %(said)s',
        "The provider's answer named no result.": 'La respuesta del proveedor no indicó ningún resultado.',
        "The provider's result could not be fetched: %(why)s": 'No se pudo obtener el resultado del proveedor: %(why)s',
        "The provider's result is larger than this server keeps.": 'El resultado del proveedor es mayor de lo que este servidor guarda.',
        'Nothing is configured to do that on this instance.': 'No hay nada configurado para hacer eso en esta instancia.',
        'The image endpoint returned a picture that could not be read.': 'El endpoint de imágenes devolvió una imagen que no se pudo leer.',
        'The image endpoint returned no picture.': 'El endpoint de imágenes no devolvió ninguna imagen.',
        'That recording is longer than this provider transcribes at once.': 'Esa grabación es más larga de lo que este proveedor transcribe de una vez.',
        'The speech endpoint returned audio that could not be read.': 'El endpoint de voz devolvió un audio que no se pudo leer.',
        'The speech endpoint returned no audio.': 'El endpoint de voz no devolvió ningún audio.',
        "Transcribed by %(source)s: this chat's own speech model did not answer.": 'Transcrito por %(source)s: el modelo de voz propio de este chat no respondió.',
        "Read by %(source)s: this chat's own speech model did not answer.": 'Leído por %(source)s: el modelo de voz propio de este chat no respondió.',
    }
)
MESSAGES["The endpoint's answer is larger than this server reads."] = 'La respuesta del endpoint es mayor de lo que este servidor lee.'
MESSAGES['The image endpoint returned something that is not a picture.'] = 'El endpoint de imágenes devolvió algo que no es una imagen.'
MESSAGES['The picture is larger than this instance stores.'] = 'La imagen es mayor de lo que esta instancia almacena.'

# Files: copy, the folder picker, selecting several, the trash for good, limits.
MESSAGES['The limits of the file tree itself, apart from what a chat may be handed above.'] = 'Los límites del propio árbol de archivos, aparte de lo que se puede entregar a un chat arriba.'
MESSAGES['Largest file uploaded to Files'] = 'Archivo más grande que se sube a Archivos'
MESSAGES['Megabytes. A larger file is refused, with a message that says so.'] = 'Megabytes. Un archivo mayor se rechaza, con un mensaje que lo dice.'
MESSAGES['Largest download as a zip'] = 'Descarga más grande como zip'
MESSAGES['Megabytes of files, before they are packed. A larger selection is refused before anything is sent.'] = 'Megabytes de archivos, antes de empaquetarlos. Una selección mayor se rechaza antes de enviar nada.'
MESSAGES['Selected'] = 'Seleccionado'
MESSAGES['Copy to…'] = 'Copiar a…'
MESSAGES['Download as a zip'] = 'Descargar como zip'
MESSAGES['Clear the selection'] = 'Quitar la selección'
MESSAGES['Select everything here'] = 'Seleccionar todo lo de aquí'
MESSAGES['Remove everything in the trash for good? This cannot be undone.'] = '¿Eliminar para siempre todo lo que hay en la papelera? No se puede deshacer.'
MESSAGES['Empty the trash'] = 'Vaciar la papelera'
MESSAGES['Remove “%(name)s” for good? This cannot be undone.'] = '¿Eliminar «%(name)s» para siempre? No se puede deshacer.'
MESSAGES['Remove for good'] = 'Eliminar para siempre'
MESSAGES['Remove %(name)s for good'] = 'Eliminar %(name)s para siempre'
MESSAGES['%(name)s is larger than %(n)s MB, the most that can be uploaded here.'] = '%(name)s supera los %(n)s MB, lo máximo que se puede subir aquí.'
MESSAGES['Copied as %(name)s.'] = 'Copiado como %(name)s.'
MESSAGES['Choose at least one file or folder.'] = 'Elija al menos un archivo o una carpeta.'
MESSAGES['Done: %(done)s. Not done: %(failed)s. %(reason)s'] = 'Hecho: %(done)s. Sin hacer: %(failed)s. %(reason)s'
MESSAGES['Moved: %(n)s.'] = 'Movidos: %(n)s.'
MESSAGES['Copied: %(n)s.'] = 'Copiados: %(n)s.'
MESSAGES['Moved to the trash: %(n)s.'] = 'Movidos a la papelera: %(n)s.'
MESSAGES['That is more than %(n)s MB, the most a zip may hold. Choose less.'] = 'Son más de %(n)s MB, lo máximo que puede contener un zip. Elija menos.'
MESSAGES['Removed for good.'] = 'Eliminado para siempre.'
MESSAGES['There is no text to save.'] = 'No hay texto que guardar.'
MESSAGES['At most %(n)s files or folders at once.'] = 'Como máximo %(n)s archivos o carpetas a la vez.'
MESSAGES['That is not something to do.'] = 'Eso no se puede hacer.'
MESSAGES['Choose a folder.'] = 'Elija una carpeta.'
MESSAGES['No folder chosen yet.'] = 'Aún no se ha elegido ninguna carpeta.'
MESSAGES['Move to which folder?'] = '¿A qué carpeta mover?'
MESSAGES['Move here'] = 'Mover aquí'
MESSAGES['Copy to which folder?'] = '¿A qué carpeta copiar?'
MESSAGES['Copy here'] = 'Copiar aquí'
MESSAGES['%(n)s selected'] = 'Seleccionados: %(n)s'
MESSAGES['Move the %(n)s selected to the trash? They can be restored from there.'] = '¿Mover los %(n)s seleccionados a la papelera? Desde allí se pueden restaurar.'
MESSAGES['shared sign-in'] = 'inicio de sesión compartido'
MESSAGES['each person signs in'] = 'cada persona inicia sesión'
MESSAGES['%(count)s signed in'] = '%(count)s con sesión iniciada'
MESSAGES['How it is signed in to'] = 'Cómo se inicia sesión en él'
MESSAGES['Nothing — the server is open'] = 'De ninguna forma: el servidor está abierto'
MESSAGES['A secret this instance sends'] = 'Un secreto que envía esta instancia'
MESSAGES["OAuth — people sign in at the server's provider"] = 'OAuth: las personas inician sesión en el proveedor del servidor'
MESSAGES['Where to sign in is read from the server itself. Most servers also register this instance by themselves, and the three fields below stay empty.'] = 'Dónde iniciar sesión se lee del propio servidor. La mayoría de los servidores también registran esta instancia por sí mismos, y los tres campos de abajo quedan vacíos.'
MESSAGES['Client ID'] = 'ID de cliente'
MESSAGES['Only for a provider where applications are registered by hand. The redirect address to register there is <code>%(address)s</code>.'] = 'Solo para un proveedor en el que las aplicaciones se registran a mano. La dirección de redirección que hay que registrar allí es <code>%(address)s</code>.'
MESSAGES['Client secret'] = 'Secreto de cliente'
MESSAGES['Separated by spaces. Empty asks for what the server itself names.'] = 'Separados por espacios. Vacío pide lo que el propio servidor indica.'
MESSAGES['One shared sign-in for everyone allowed to use this server'] = 'Un inicio de sesión compartido para todos los que pueden usar este servidor'
MESSAGES["Off, each person signs in with an account of their own, and a person who has not is not offered this server's tools. On, an administrator signs in once and everyone acts as that account: whatever it may read or change there, every one of them may, through a model."] = 'Desactivado, cada persona inicia sesión con una cuenta propia, y a quien no lo ha hecho no se le ofrecen las herramientas de este servidor. Activado, un administrador inicia sesión una vez y todos actúan como esa cuenta: lo que ella pueda leer o cambiar allí, puede hacerlo cada uno de ellos a través de un modelo.'
MESSAGES['Signed in now: %(count)s. Changing the address or the client signs everyone out.'] = 'Con sesión iniciada ahora: %(count)s. Cambiar la dirección o el cliente cierra la sesión de todos.'
MESSAGES['Sign in to an MCP server'] = 'Iniciar sesión en un servidor MCP'
MESSAGES["Signed in. The server's tools are offered in your chats from now on. You can close this tab."] = 'Sesión iniciada. Las herramientas del servidor se ofrecen en sus chats a partir de ahora. Puede cerrar esta pestaña.'
MESSAGES['Server'] = 'Servidor'
MESSAGES['Address'] = 'Dirección'
MESSAGES['This server has one shared sign-in. Everyone allowed to use it acts as the account you sign in with.'] = 'Este servidor tiene un inicio de sesión compartido. Todos los que pueden usarlo actúan como la cuenta con la que usted inicie sesión.'
MESSAGES['You reached this instance over plain HTTP. Most providers only send a sign-in back to an https address, and may refuse this one.'] = 'Ha llegado a esta instancia por HTTP sin cifrar. La mayoría de los proveedores solo devuelven un inicio de sesión a una dirección https y pueden rechazar esta.'
MESSAGES["The provider's page is ready."] = 'La página del proveedor está lista.'
MESSAGES['Continue to the provider'] = 'Continuar al proveedor'
MESSAGES["You are sent to the server's own sign-in page and come back here. This instance keeps the sign-in encrypted and never shows it."] = 'Se le envía a la página de inicio de sesión del propio servidor y vuelve aquí. Esta instancia guarda el inicio de sesión cifrado y nunca lo muestra.'
MESSAGES['This server has one shared sign-in, which an administrator makes.'] = 'Este servidor tiene un inicio de sesión compartido, que hace un administrador.'
MESSAGES['Back to settings'] = 'Volver a los ajustes'
MESSAGES['signed in'] = 'sesión iniciada'
MESSAGES['as %(account)s'] = 'como %(account)s'
MESSAGES['by %(who)s'] = 'por %(who)s'
MESSAGES['renewed by itself'] = 'se renueva solo'
MESSAGES['until %(when)s'] = 'hasta %(when)s'
MESSAGES['needs sign-in'] = 'hay que iniciar sesión'
MESSAGES['not signed in'] = 'sin sesión iniciada'
MESSAGES['%Y-%m-%d %H:%M'] = '%Y-%m-%d %H:%M'
MESSAGES['Sign-ins to MCP servers'] = 'Inicios de sesión en servidores MCP'
MESSAGES["These servers are used with an account of your own there. A server's tools are offered in your chats while you are signed in to it."] = 'Estos servidores se usan con una cuenta suya en ellos. Las herramientas de un servidor se ofrecen en sus chats mientras tenga la sesión iniciada en él.'
MESSAGES['Added %(name)s. Sign in to it to discover its tools.'] = 'Se añadió %(name)s. Inicie sesión en él para descubrir sus herramientas.'
MESSAGES['Signed out of %(name)s, and its provider withdrew the sign-in.'] = 'Sesión cerrada en %(name)s, y su proveedor retiró el inicio de sesión.'
MESSAGES['Signed out of %(name)s.'] = 'Sesión cerrada en %(name)s.'
MESSAGES['This cell is longer than is shown here.'] = 'Esta celda es más larga de lo que se muestra aquí.'
MESSAGES['A picture the notebook made'] = 'Una imagen creada por el cuaderno'
MESSAGES['An output of the type %(type)s is not shown here.'] = 'Una salida del tipo %(type)s no se muestra aquí.'
MESSAGES['This notebook has no cells.'] = 'Este cuaderno no tiene celdas.'
MESSAGES['%(n)s more cells are not shown.'] = 'No se muestran %(n)s celdas más.'
MESSAGES['Show as text'] = 'Mostrar como texto'
MESSAGES['%(name)s, drawn sealed off from this application'] = '%(name)s, dibujado aislado de esta aplicación'
MESSAGES['What is inside this kind of archive cannot be listed here.'] = 'El contenido de este tipo de archivo comprimido no se puede listar aquí.'
MESSAGES['This archive could not be read.'] = 'No se pudo leer este archivo comprimido.'
MESSAGES['Only the first %(n)s entries are listed.'] = 'Solo se listan las primeras %(n)s entradas.'
MESSAGES['%(n)s entries. Nothing is unpacked here.'] = '%(n)s entradas. Aquí no se descomprime nada.'
MESSAGES['There is no viewer for this kind of file.'] = 'No hay visor para este tipo de archivo.'
MESSAGES['Only the first rows and columns are laid out. The text has all of it.'] = 'Solo las primeras filas y columnas se disponen como tabla. El texto lo contiene todo.'
MESSAGES['Show as a table'] = 'Mostrar como tabla'
MESSAGES['This file could not be shown here. It can still be downloaded.'] = 'Este archivo no se pudo mostrar aquí. Aún se puede descargar.'
MESSAGES['More pages'] = 'Más páginas'
MESSAGES['This model is stored in a way this viewer cannot read. It can still be downloaded.'] = 'Este modelo está guardado de una forma que este visor no puede leer. Aún se puede descargar.'
MESSAGES['This model keeps its data in other files, which cannot be read here. It can still be downloaded.'] = 'Este modelo guarda sus datos en otros archivos, que no se pueden leer aquí. Aún se puede descargar.'
MESSAGES['This browser cannot draw 3D here.'] = 'Este navegador no puede dibujar 3D aquí.'
MESSAGES['Drag to turn it, scroll to zoom.'] = 'Arrastre para girarlo, desplace para acercar.'
MESSAGES['Only part of this model is drawn.'] = 'Solo se dibuja una parte de este modelo.'

# --- The unified Connections, Models and Media pages (2.x): 171 strings ---
MESSAGES['Test'] = 'Probar'
MESSAGES['Media'] = 'Multimedia'
MESSAGES['%(name)s is on. Switch it off — applies at once.'] = '%(name)s está activado. Desactivarlo: se aplica al instante.'
MESSAGES['%(name)s is off. Switch it on — applies at once.'] = '%(name)s está desactivado. Activarlo: se aplica al instante.'
MESSAGES['Applies at once'] = 'Se aplica al instante'
MESSAGES['Off'] = 'Inactivo'
MESSAGES['Sections'] = 'Secciones'
MESSAGES['Where it is'] = 'Dónde está'
MESSAGES['Enabled — its models are offered'] = 'Activada: sus modelos se ofrecen'
MESSAGES['Options'] = 'Opciones'
MESSAGES['Longest generation, in seconds'] = 'Generación más larga, en segundos'
MESSAGES['A generation is tens of seconds, and a queue in front of it can be minutes. After this long the reply stops waiting.'] = 'Una generación tarda decenas de segundos, y una cola por delante puede tardar minutos. Pasado este tiempo, la respuesta deja de esperar.'
MESSAGES["Preserve VRAM: unload the chat's model while this ComfyUI draws"] = 'Ahorrar VRAM: descargar el modelo del chat mientras este ComfyUI dibuja'
MESSAGES["For a machine that cannot hold a chat model and a checkpoint at once. The chat's connection is asked to unload (its Unload URL), and the ComfyUI is freed afterwards. It makes every picture slower; leave it off where there is memory for both."] = 'Para una máquina que no puede mantener a la vez un modelo de chat y un checkpoint. Se pide a la conexión del chat que descargue su modelo (su URL de descarga), y después se libera el ComfyUI. Hace más lenta cada imagen; déjelo desactivado donde haya memoria para ambos.'
MESSAGES['What it was found to have'] = 'Lo que se encontró en él'
MESSAGES['%(samplers)s samplers and %(schedulers)s schedulers. Its checkpoints are under Models. Test asks again.'] = 'Samplers: %(samplers)s, schedulers: %(schedulers)s. Sus checkpoints están en Modelos. Probar vuelve a preguntar.'
MESSAGES["Everything this connection offers: the chat models it lists, and the speech and picture models added to it. A line opens the model's own page."] = 'Todo lo que ofrece esta conexión: los modelos de chat que lista y los modelos de voz y de imagen que se le han añadido. Una línea abre la página propia del modelo.'
MESSAGES["A ComfyUI's models are its checkpoints. Refresh asks it which it has; a new one arrives switched off, so a list you narrowed stays narrow."] = 'Los modelos de un ComfyUI son sus checkpoints. Actualizar le pregunta cuáles tiene; uno nuevo llega desactivado, así que una lista que usted redujo sigue reducida.'
MESSAGES["A speech server's models are the ids it is asked with: one that transcribes, one that reads aloud. They are typed, not found."] = 'Los modelos de un servidor de voz son los id con los que se le pregunta: uno que transcribe y otro que lee en voz alta. Se escriben, no se detectan.'
MESSAGES['Refresh from the provider'] = 'Actualizar desde el proveedor'
MESSAGES['No models here yet.'] = 'Aquí todavía no hay modelos.'
MESSAGES['Add a model'] = 'Añadir un modelo'
MESSAGES['Capability'] = 'Capacidad'
MESSAGES['Model id'] = 'Id del modelo'
MESSAGES['As the provider spells it: the name sent with every request.'] = 'Tal como lo escribe el proveedor: el nombre que se envía con cada solicitud.'
MESSAGES['This provider documents: %(models)s.'] = 'Este proveedor documenta: %(models)s.'
MESSAGES['Add model'] = 'Añadir modelo'
MESSAGES['Speech and pictures for its own chats'] = 'Voz e imágenes para sus propios chats'
MESSAGES["A chat whose model is on this connection uses these when the switch is on and a model of that kind is ticked — the first ticked one. Otherwise, and once when this connection's own does not answer, the instance's default under Media is used; the result says which answered. A chat on another connection is never sent here unless you make one of these the default there."] = 'Un chat cuyo modelo está en esta conexión los usa cuando el interruptor está activado y hay marcado un modelo de ese tipo: el primero marcado. En otro caso, y una vez cuando el propio de esta conexión no responde, se usa el predeterminado de la instancia, en Multimedia; el resultado indica cuál respondió. Un chat de otra conexión nunca se envía aquí, salvo que usted convierta uno de estos en el predeterminado allí.'
MESSAGES['Its media models'] = 'Sus modelos multimedia'
MESSAGES["Ticked is on. A model's voice, options and price are on its own page; new ones are added under Models."] = 'Marcado significa activado. La voz, las opciones y el precio de un modelo están en su propia página; los nuevos se añaden en Modelos.'
MESSAGES['None yet. Add a speech or picture model under Models.'] = 'Ninguno todavía. Añada un modelo de voz o de imagen en Modelos.'
MESSAGES['A workflow is a ComfyUI graph with holes where the prompt, the checkpoint and the numbers go. A model picks one by the name and description you give it.'] = 'Un flujo de trabajo es un grafo de ComfyUI con huecos donde van el prompt, el checkpoint y los números. Un modelo elige uno por el nombre y la descripción que usted le dé.'
MESSAGES['every ComfyUI'] = 'todos los ComfyUI'
MESSAGES['The first in the list'] = 'El primero de la lista'
MESSAGES['Used when neither the model nor the chat names one.'] = 'Se usa cuando ni el modelo ni el chat indican uno.'
MESSAGES['No workflow yet. Without one this ComfyUI has nothing to draw with.'] = 'Aún no hay ningún flujo de trabajo. Sin uno, este ComfyUI no tiene con qué dibujar.'
MESSAGES['Remove this connection'] = 'Quitar esta conexión'
MESSAGES['Its models go with it: %(chat)s listed and %(media)s added. Existing chats keep their history, and a chat on one of its models has to be moved to another model to go on.'] = 'Sus modelos se van con ella: %(chat)s listados y %(media)s añadidos. Los chats existentes conservan su historial, y un chat que use uno de sus modelos debe pasarse a otro modelo para continuar.'
MESSAGES['Its workflows stay, for every ComfyUI.'] = 'Sus flujos de trabajo se conservan, para todos los ComfyUI.'
MESSAGES['One of its models is a default under Media. Removing it leaves that default pointing at nothing until you choose another there: nothing is quietly served in its place.'] = 'Uno de sus modelos es un predeterminado en Multimedia. Al quitarla, ese predeterminado no apuntará a nada hasta que usted elija otro allí: no se sirve nada en su lugar sin avisar.'
MESSAGES['Add connection'] = 'Añadir conexión'
MESSAGES['What kind of connection'] = 'Qué tipo de conexión'
MESSAGES['What is at the address? The kind decides which questions the form asks, and what the connection can offer.'] = '¿Qué hay en la dirección? El tipo decide qué preguntas hace el formulario y qué puede ofrecer la conexión.'
MESSAGES['http://workstation:8188'] = 'http://workstation:8188'
MESSAGES['http://workstation:8000/v1'] = 'http://workstation:8000/v1'
MESSAGES['Where the ComfyUI answers, without a path. Its checkpoints, samplers and schedulers are asked for as soon as it is added.'] = 'Dónde responde el ComfyUI, sin ruta. Sus checkpoints, samplers y schedulers se consultan en cuanto se añade.'
MESSAGES['The address whose <code>/audio/transcriptions</code> and <code>/audio/speech</code> are asked, usually ending in <code>/v1</code>. One server may do both, or only one.'] = 'La dirección a cuyos <code>/audio/transcriptions</code> y <code>/audio/speech</code> se pregunta; suele terminar en <code>/v1</code>. Un servidor puede hacer ambas cosas o solo una.'
MESSAGES['Speech'] = 'Voz'
MESSAGES["A connection is anything this instance reaches at an address: a provider of chat models, a ComfyUI that draws, a server that transcribes and reads aloud. What each one offers are models, listed under Models; a line here opens the connection's own page."] = 'Una conexión es cualquier cosa a la que esta instancia llega en una dirección: un proveedor de modelos de chat, un ComfyUI que dibuja, un servidor que transcribe y lee en voz alta. Lo que cada una ofrece son modelos, listados en Modelos; una línea aquí abre la página propia de la conexión.'
MESSAGES['No roads lead anywhere yet. Add a connection and its models appear under Models.'] = 'Todavía ningún camino lleva a ninguna parte. Añada una conexión y sus modelos aparecerán en Modelos.'
MESSAGES['no models'] = 'sin modelos'
MESSAGES['Speech and pictures, for the whole instance: whether each is on, which model is the default, and what is not any one model\'s. Where it comes from is a <a href="/admin/connections">connection</a>, and how a model is asked is on the <a href="/admin/models">model\'s</a> own page.'] = 'Voz e imágenes, para toda la instancia: si cada una está activada, qué modelo es el predeterminado y lo que no es de ningún modelo en particular. De dónde viene es una <a href="/admin/connections">conexión</a>, y cómo se le pregunta a un modelo está en la página propia del <a href="/admin/models">modelo</a>.'
MESSAGES['Dictation is on'] = 'El dictado está activado'
MESSAGES['Read-aloud is on'] = 'La lectura en voz alta está activada'
MESSAGES['Image generation is on'] = 'La generación de imágenes está activada'
MESSAGES["Off is off for every source, a connection's own included."] = 'Desactivado es desactivado para todas las fuentes, incluida la propia de una conexión.'
MESSAGES['An address from an older release (it becomes a connection at the next start)'] = 'Una dirección de una versión anterior (se convierte en conexión en el próximo arranque)'
MESSAGES['Not chosen yet'] = 'Aún sin elegir'
MESSAGES['(no longer available)'] = '(ya no disponible)'
MESSAGES['Chosen from the models that are added and switched on. It serves every chat whose own connection has none of its own.'] = 'Se elige entre los modelos añadidos y activados. Sirve a todos los chats cuya propia conexión no tiene uno propio.'
MESSAGES["Open the default model's page"] = 'Abrir la página del modelo predeterminado'
MESSAGES['The model chosen as the default can no longer serve: it was removed, switched off, or its connection was. Until you choose again nothing is served by default.'] = 'El modelo elegido como predeterminado ya no puede servir: se quitó o se desactivó, o le ocurrió a su conexión. Hasta que usted elija de nuevo, no se sirve nada de forma predeterminada.'
MESSAGES['No model of this kind is added yet. Add one on a <a href="/admin/connections">connection</a>\'s Models tab.'] = 'Aún no se ha añadido ningún modelo de este tipo. Añada uno en la pestaña Modelos de una <a href="/admin/connections">conexión</a>.'
MESSAGES['The order sources are tried in'] = 'El orden en que se prueban las fuentes'
MESSAGES["The chat's own connection, where that connection is set to use its own:"] = 'La propia conexión del chat, cuando esa conexión está configurada para usar los suyos:'
MESSAGES['none is, at present.'] = 'ninguna, por ahora.'
MESSAGES['The default above:'] = 'El predeterminado de arriba:'
MESSAGES['nothing.'] = 'nada.'
MESSAGES["One step, in this direction only, and the answer says which source gave it. A chat on a local model is never sent to a provider unless that provider's model is the default here."] = 'Un solo paso, solo en esta dirección, y la respuesta indica qué fuente la dio. Un chat con un modelo local nunca se envía a un proveedor, salvo que el modelo de ese proveedor sea aquí el predeterminado.'
MESSAGES['Read replies aloud by default'] = 'Leer las respuestas en voz alta de forma predeterminada'
MESSAGES["Where each person's own setting starts. It forces nothing on anyone."] = 'Donde empieza el ajuste propio de cada persona. No impone nada a nadie.'
MESSAGES['Review of generated pictures'] = 'Revisión de las imágenes generadas'
MESSAGES["A vision model looks at what a ComfyUI drew and says whether to keep it. A provider's model is never reviewed: every retry would be a picture somebody pays for."] = 'Un modelo con visión mira lo que dibujó un ComfyUI y dice si conservarlo. El modelo de un proveedor nunca se revisa: cada reintento sería una imagen que alguien paga.'
MESSAGES['Review each picture before it is kept'] = 'Revisar cada imagen antes de conservarla'
MESSAGES["The chat's own, when it has vision"] = 'El propio del chat, si tiene visión'
MESSAGES['Only models marked as having vision can review.'] = 'Solo pueden revisar los modelos marcados con visión.'
MESSAGES['Tries'] = 'Intentos'
MESSAGES['How many pictures may be drawn for one request before the last is kept.'] = 'Cuántas imágenes pueden dibujarse para una solicitud antes de conservar la última.'
MESSAGES['Limits and price'] = 'Límites y precio'
MESSAGES['Pictures per API request'] = 'Imágenes por solicitud de API'
MESSAGES['The most one <code>/v1/images/generations</code> may ask for.'] = 'Lo máximo que puede pedir un <code>/v1/images/generations</code>.'
MESSAGES['Price per picture'] = 'Precio por imagen'
MESSAGES['For a picture a ComfyUI draws, unless its checkpoint has a price of its own.'] = 'Para una imagen que dibuja un ComfyUI, salvo que su checkpoint tenga precio propio.'
MESSAGES['Instructions to the model'] = 'Instrucciones para el modelo'
MESSAGES["Given to every model that can draw, beside the tool's own guidance. Where “always add these words to the negative prompt” lives."] = 'Se dan a todo modelo que puede dibujar, junto a la orientación propia de la herramienta. Aquí es donde va «añade siempre estas palabras al prompt negativo».'
MESSAGES['Drawing defaults for a ComfyUI'] = 'Valores predeterminados de dibujo para un ComfyUI'
MESSAGES["What a generation uses when neither the request nor the checkpoint's own page says. Empty is no opinion: the built-in floor applies."] = 'Lo que usa una generación cuando ni la solicitud ni la página propia del checkpoint lo indican. Vacío es sin preferencia: se aplica el mínimo integrado.'
MESSAGES['CFG'] = 'CFG'
MESSAGES['Pictures per run'] = 'Imágenes por ejecución'
MESSAGES['What to keep out of every picture, unless the request says its own.'] = 'Lo que debe quedar fuera de todas las imágenes, salvo que la solicitud indique lo suyo.'
MESSAGES['Kept and listed. Nothing on this instance asks a model of this capability for anything yet.'] = 'Guardado y listado. Nada en esta instancia le pide todavía nada a un modelo con esta capacidad.'
MESSAGES["There is no Test for a provider's picture model: the only test would be a picture somebody pays for."] = 'No hay Probar para el modelo de imagen de un proveedor: la única prueba sería una imagen que alguien paga.'
MESSAGES['For whoever administers this instance next: what it is, and why it is here.'] = 'Para quien administre esta instancia después: qué es y por qué está aquí.'
MESSAGES['On — may be used'] = 'Activado: se puede usar'
MESSAGES['Off, it cannot be the default and is not offered to a chat.'] = 'Desactivado, no puede ser el predeterminado y no se ofrece a ningún chat.'
MESSAGES["Off, it serves neither its connection's own chats nor as the default."] = 'Desactivado, no sirve ni a los chats propios de su conexión ni como predeterminado.'
MESSAGES["This model's connection is a subscription. What it does is counted and never priced: a figure would be made up."] = 'La conexión de este modelo es una suscripción. Lo que hace se cuenta y nunca se le pone precio: una cifra sería inventada.'
MESSAGES["What one picture from this checkpoint costs. Empty takes the instance's price per picture, under Media."] = 'Lo que cuesta una imagen de este checkpoint. Vacío toma el precio por imagen de la instancia, en Multimedia.'
MESSAGES["In the connection's currency, in the unit the provider bills in. Empty is free, which is what a server of your own is."] = 'En la moneda de la conexión, en la unidad en que factura el proveedor. Vacío es gratis, que es lo que es un servidor propio.'
MESSAGES['How this model is asked'] = 'Cómo se le pregunta a este modelo'
MESSAGES["Each of these is this model's own. An empty box is no opinion: the instance's setting, or the provider's own default, applies."] = 'Cada uno de estos valores es propio de este modelo. Un campo vacío es sin preferencia: se aplica el ajuste de la instancia o el valor predeterminado del proveedor.'
MESSAGES["The server's own"] = 'La propia del servidor'
MESSAGES['Read in when a person has chosen none of their own.'] = 'Con ella se lee cuando una persona no ha elegido la suya.'
MESSAGES["0.25 to 4. A person's own speed wins."] = 'De 0,25 a 4. La velocidad propia de cada persona tiene prioridad.'
MESSAGES['Audio format'] = 'Formato de audio'
MESSAGES['What the model is asked to answer in.'] = 'En qué se le pide al modelo que responda.'
MESSAGES['Language hint'] = 'Indicación de idioma'
MESSAGES['A code such as en or sk. Empty lets the model detect it, which it usually does best.'] = 'Un código como en o sk. Vacío deja que el modelo lo detecte, que es lo que suele hacer mejor.'
MESSAGES['More is slower, not always better.'] = 'Más es más lento, no siempre mejor.'
MESSAGES['How closely to follow the prompt.'] = 'Con qué fidelidad seguir el prompt.'
MESSAGES['Voices'] = 'Voces'
MESSAGES['one voice per line'] = 'una voz por línea'
MESSAGES['The voices this model has, one per line: what a person chooses from where this model is the default. Empty asks the server each time.'] = 'Las voces que tiene este modelo, una por línea: entre ellas elige una persona allí donde este modelo es el predeterminado. Vacío pregunta al servidor cada vez.'
MESSAGES['Ask the server for its voices'] = 'Preguntar al servidor por sus voces'
MESSAGES['Sizes'] = 'Tamaños'
MESSAGES['Width x height, one per line; the first is what a picture is drawn at when nothing asks for a size.'] = 'Ancho x alto, uno por línea; el primero es el tamaño al que se dibuja una imagen cuando nada pide otro.'
MESSAGES['Remove this model'] = 'Quitar este modelo'
MESSAGES['It is taken off its connection, with its options and its price. Nothing is deleted at the provider.'] = 'Se retira de su conexión, con sus opciones y su precio. No se elimina nada en el proveedor.'
MESSAGES['A checkpoint the ComfyUI still has comes back, switched off, at the next refresh.'] = 'Un checkpoint que el ComfyUI siga teniendo vuelve, desactivado, en la próxima actualización.'
MESSAGES['This is a default under Media. Removing it leaves that default pointing at nothing until you choose another there: nothing is quietly served in its place.'] = 'Este es un predeterminado en Multimedia. Al quitarlo, ese predeterminado no apuntará a nada hasta que usted elija otro allí: no se sirve nada en su lugar sin avisar.'
MESSAGES['Remove the model “%(name)s” from %(connection)s?'] = '¿Quitar el modelo «%(name)s» de %(connection)s?'
MESSAGES['Icon'] = 'Icono'
MESSAGES['Limits'] = 'Límites'
MESSAGES['Longest reply'] = 'Respuesta más larga'
MESSAGES['The endpoint says this model writes at most %(n)s tokens in one reply. A ceiling only: no request asks for all of it by default.'] = 'El endpoint indica que este modelo escribe como máximo %(n)s tokens en una respuesta. Solo un techo: ninguna solicitud lo pide entero de forma predeterminada.'
MESSAGES['The endpoint does not say how much this model can write in one reply.'] = 'El endpoint no indica cuánto puede escribir este modelo en una respuesta.'
MESSAGES['Pages and plans'] = 'Páginas y planes'
MESSAGES['Interactive use only'] = 'Solo uso interactivo'
MESSAGES['Yes — from its connection, <a href="/admin/connections/%(id)s">%(name)s</a>, a provider\'s plan: a person\'s own turns only, never scheduled or background work.'] = 'Sí: por su conexión, <a href="/admin/connections/%(id)s">%(name)s</a>, el plan de un proveedor: solo los turnos propios de una persona, nunca trabajo programado ni en segundo plano.'
MESSAGES['No. Its connection allows scheduled and background work.'] = 'No. Su conexión permite trabajo programado y en segundo plano.'
MESSAGES["Every model of every connection, whatever it is for: chat, embedding, speech, pictures. A line opens the model's own page; the switch at its end turns it on or off at once."] = 'Todos los modelos de todas las conexiones, sirvan para lo que sirvan: chat, embeddings, voz, imágenes. Una línea abre la página propia del modelo; el interruptor del final lo activa o desactiva al instante.'
MESSAGES['The order of the chat models here is the order people see in the picker, and the <strong>default</strong> is what a new chat starts with.'] = 'El orden de los modelos de chat aquí es el orden que la gente ve en el selector, y el <strong>predeterminado</strong> es con el que empieza un chat nuevo.'
MESSAGES['Every capability'] = 'Todas las capacidades'
MESSAGES['On or off'] = 'Activado o desactivado'
MESSAGES['On and off'] = 'Activados y desactivados'
MESSAGES['Select every chat model on this page'] = 'Seleccionar todos los modelos de chat de esta página'
MESSAGES["Drag a chat model's handle to put the picker in order."] = 'Arrastre el asa de un modelo de chat para ordenar el selector.'
MESSAGES['Every ComfyUI'] = 'Todos los ComfyUI'
MESSAGES["The ComfyUI this graph was written for: it needs that one's nodes and models. Offered only where that ComfyUI draws."] = 'El ComfyUI para el que se escribió este grafo: necesita sus nodos y sus modelos. Solo se ofrece donde dibuja ese ComfyUI.'
MESSAGES['%(name)s was a default under Media. Choose another there: until then nothing is served by default.'] = '%(name)s era un predeterminado en Multimedia. Elija otro allí: hasta entonces no se sirve nada de forma predeterminada.'
MESSAGES['Overview'] = 'Resumen'
MESSAGES['That page does not exist.'] = 'Esa página no existe.'
MESSAGES["A server of your own, or any cloud that speaks OpenAI's API. Chat and embedding models; speech and pictures too where it has them."] = 'Un servidor propio o cualquier nube que hable la API de OpenAI. Modelos de chat y de embeddings; también voz e imágenes donde los tenga.'
MESSAGES['Chat models, and its speech and picture models.'] = 'Modelos de chat, y sus modelos de voz y de imagen.'
MESSAGES['Chat models.'] = 'Modelos de chat.'
MESSAGES['Chat models, with a balance to read.'] = 'Modelos de chat, con un saldo que consultar.'
MESSAGES["Many providers' chat models behind one key."] = 'Modelos de chat de muchos proveedores tras una sola clave.'
MESSAGES['Qwen and more, paid as used: chat, speech and picture models.'] = 'Qwen y más, de pago por uso: modelos de chat, de voz y de imagen.'
MESSAGES["A subscription, for a person's own turns only."] = 'Una suscripción, solo para los turnos propios de una persona.'
MESSAGES['A server that transcribes and reads aloud, such as whisper.cpp or Kokoro. No chat models.'] = 'Un servidor que transcribe y lee en voz alta, como whisper.cpp o Kokoro. Sin modelos de chat.'
MESSAGES['Pictures drawn with your own workflows and checkpoints. No chat models.'] = 'Imágenes dibujadas con sus propios flujos de trabajo y checkpoints. Sin modelos de chat.'
MESSAGES['This connection cannot have a model of that kind.'] = 'Esta conexión no puede tener un modelo de ese tipo.'
MESSAGES["Type the model's id."] = 'Escriba el id del modelo.'
MESSAGES['That model is already here.'] = 'Ese modelo ya está aquí.'
MESSAGES['This connection has as many models as it can keep.'] = 'Esta conexión tiene tantos modelos como puede guardar.'
MESSAGES["%(name)s · the chat's checkpoint, or its first"] = '%(name)s · el checkpoint del chat, o el primero que tenga'
MESSAGES['The server listed no voices. Type them below.'] = 'El servidor no listó ninguna voz. Escríbalas abajo.'
MESSAGES['Found %(count)s voices.'] = 'Voces encontradas: %(count)s.'
MESSAGES['Only a model that is switched on, on a connection that is on, can be the default.'] = 'Solo un modelo activado, en una conexión activada, puede ser el predeterminado.'
MESSAGES['Removed.'] = 'Quitado.'
MESSAGES['Limits and reasoning'] = 'Límites y razonamiento'
MESSAGES['Speech server (OpenAI-compatible transcriptions and speech)'] = 'Servidor de voz (transcripción y voz compatibles con OpenAI)'
MESSAGES['Picture editing'] = 'Edición de imágenes'
MESSAGES['Video'] = 'Vídeo'
MESSAGES['Music'] = 'Música'
MESSAGES['3D models'] = 'Modelos 3D'
MESSAGES['The ComfyUI has this checkpoint.'] = 'El ComfyUI tiene este checkpoint.'
MESSAGES['The ComfyUI answered, and does not list this checkpoint.'] = 'El ComfyUI respondió y no lista este checkpoint.'
MESSAGES['There is nothing to try for this model without generating something.'] = 'No hay nada que probar en este modelo sin generar algo.'
MESSAGES['%(name)s has no model switched on yet. Add one under Models, then test again.'] = '%(name)s aún no tiene ningún modelo activado. Añada uno en Modelos y vuelva a probar.'
MESSAGES['Import a workflow'] = 'Importar un flujo de trabajo'
MESSAGES['Starters for the other kinds'] = 'Plantillas de inicio para los demás tipos'
MESSAGES["One way to make each kind of thing, built on ComfyUI's own nodes. Each names model files you must have, and none has been run against your ComfyUI: add one, press Test on its page, and switch it on once Test passes."] = 'Una forma de crear cada tipo de cosa, construida sobre los nodos propios de ComfyUI. Cada una nombra archivos de modelo que debe tener, y ninguna se ha ejecutado contra su ComfyUI: añada una, pulse Probar en su página y actívela cuando Probar pase.'
MESSAGES['For pictures. Which workflow makes an edit, a video, music or a 3D model is chosen under Media.'] = 'Para imágenes. Qué flujo de trabajo crea una edición, un vídeo, música o un modelo 3D se elige en Multimedia.'
MESSAGES['This is on'] = 'Está activado'
MESSAGES['On a ComfyUI, add a workflow of this kind on its Workflows tab: a starter is offered there.'] = 'En un ComfyUI, añada un flujo de trabajo de este tipo en su pestaña Flujos de trabajo: allí se ofrece una plantilla de inicio.'
MESSAGES['This takes minutes, so it runs as a job: the chat is answered at once and told when it is ready.'] = 'Esto tarda minutos, así que se ejecuta como un trabajo: el chat recibe respuesta de inmediato y se le avisa cuando está listo.'
MESSAGES["A ComfyUI makes these with a workflow of this kind; a provider with a model of this kind. A provider's model has its own price on its page."] = 'Un ComfyUI los crea con un flujo de trabajo de este tipo; un proveedor, con un modelo de este tipo. El modelo de un proveedor tiene su propio precio en su página.'
MESSAGES['Price on a ComfyUI'] = 'Precio en un ComfyUI'
MESSAGES['Longest, in seconds'] = 'Duración máxima, en segundos'
MESSAGES['Largest file kept, in MB'] = 'Archivo más grande que se conserva, en MB'
MESSAGES['Jobs one person may have at once'] = 'Trabajos que una persona puede tener a la vez'
MESSAGES['For video, music and 3D models together.'] = 'Para vídeo, música y modelos 3D en conjunto.'
MESSAGES['Give up after, in minutes'] = 'Desistir después de, en minutos'
MESSAGES["A starter: it was written from ComfyUI's stock nodes and has not been run against your ComfyUI. It is added switched off."] = 'Una plantilla de inicio: se escribió con los nodos de serie de ComfyUI y no se ha ejecutado contra su ComfyUI. Se añade desactivada.'
MESSAGES['Imported and not saved yet: look the placeholders over, give it a name, and add it. It is added switched off.'] = 'Importado y aún sin guardar: revise los marcadores, póngale un nombre y añádalo. Se añade desactivado.'
MESSAGES['After adding it, press Test on its page; switch it on once Test passes.'] = 'Después de añadirlo, pulse Probar en su página; actívelo cuando Probar pase.'
MESSAGES['What it makes'] = 'Qué crea'
MESSAGES['A picture, an edited picture, a video, music or a 3D model. It decides which tool uses it and which file is taken from what the run saves.'] = 'Una imagen, una imagen editada, un vídeo, música o un modelo 3D. Decide qué herramienta lo usa y qué archivo se toma de lo que guarda la ejecución.'
MESSAGES['What this workflow uses'] = 'Qué usa este flujo de trabajo'
MESSAGES['Placeholders it uses'] = 'Marcadores que usa'
MESSAGES['Its kind requires'] = 'Su tipo requiere'
MESSAGES['(missing)'] = '(falta)'
MESSAGES['Model files it expects'] = 'Archivos de modelo que espera'
MESSAGES['None named outright.'] = 'Ninguno nombrado expresamente.'
MESSAGES["The files must be in the ComfyUI's model folders under exactly these names. Nothing here checks that: Test does."] = 'Los archivos deben estar en las carpetas de modelos del ComfyUI exactamente con estos nombres. Aquí nada lo comprueba: lo hace Probar.'
MESSAGES['Last test failed: %(why)s'] = 'La última prueba falló: %(why)s'
MESSAGES['Last test passed.'] = 'La última prueba pasó.'
MESSAGES['Not tested against a ComfyUI yet.'] = 'Aún no se ha probado contra un ComfyUI.'
MESSAGES['Runs the saved workflow once against its ComfyUI. It can take minutes.'] = 'Ejecuta una vez el flujo de trabajo guardado contra su ComfyUI. Puede tardar minutos.'
MESSAGES['Test this workflow'] = 'Probar este flujo de trabajo'
MESSAGES['Paste or choose a workflow exported from ComfyUI with <strong>Export (API)</strong>. You are shown where placeholders would go before anything is changed, and nothing is saved until you add it.'] = 'Pegue o elija un flujo de trabajo exportado desde ComfyUI con <strong>Export (API)</strong>. Se le muestra dónde irían los marcadores antes de cambiar nada, y no se guarda nada hasta que lo añada.'
MESSAGES['A file'] = 'Un archivo'
MESSAGES['Or pasted'] = 'O pegado'
MESSAGES['Read it'] = 'Leerlo'
MESSAGES['%(n)s nodes were read. Below is each place a placeholder is proposed, from what kind of node it is. Untick what you do not want; nothing else in the workflow is touched.'] = 'Se leyeron %(n)s nodos. Abajo está cada lugar donde se propone un marcador, según el tipo de nodo. Desmarque lo que no quiera; no se toca nada más del flujo de trabajo.'
MESSAGES['Read from its save nodes. Change it if that is wrong.'] = 'Leído de sus nodos de guardado. Cámbielo si no es correcto.'
MESSAGES['in node %(node)s (%(cls)s), input %(input)s'] = 'en el nodo %(node)s (%(cls)s), entrada %(input)s'
MESSAGES['now: %(value)s'] = 'ahora: %(value)s'
MESSAGES['Nothing was proposed.'] = 'No se propuso nada.'
MESSAGES['Use these and continue'] = 'Usar estos y continuar'
MESSAGES['Waiting to start'] = 'Esperando para empezar'
MESSAGES['Being made'] = 'En creación'
MESSAGES['Cancelled'] = 'Cancelado'
MESSAGES['Given up on'] = 'Abandonado'
MESSAGES['A workflow of this kind needs %(placeholder)s, and this one never uses it.'] = 'Un flujo de trabajo de este tipo necesita %(placeholder)s, y este no lo usa en ningún sitio.'
MESSAGES['There is no ComfyUI connection to test it on.'] = 'No hay ninguna conexión ComfyUI en la que probarlo.'
MESSAGES['It did not pass: %(why)s'] = 'No pasó: %(why)s'
MESSAGES['It ran on %(name)s and made: %(what)s'] = 'Se ejecutó en %(name)s y creó: %(what)s'
MESSAGES['That job no longer exists.'] = 'Ese trabajo ya no existe.'
MESSAGES['per second'] = 'por segundo'
MESSAGES['per track'] = 'por pista'
MESSAGES['per model'] = 'por modelo'
MESSAGES['What came back is not a picture.'] = 'Lo que se devolvió no es una imagen.'
MESSAGES['What came back is not a video.'] = 'Lo que se devolvió no es un vídeo.'
MESSAGES['What came back is not sound.'] = 'Lo que se devolvió no es sonido.'
MESSAGES['What came back is not a 3D model this instance knows.'] = 'Lo que se devolvió no es un modelo 3D que esta instancia conozca.'
MESSAGES['The file could not be given a name.'] = 'No se pudo dar un nombre al archivo.'
MESSAGES['That is not a picture this instance can send.'] = 'Eso no es una imagen que esta instancia pueda enviar.'
MESSAGES['That picture is larger than the provider takes for editing.'] = 'Esa imagen es más grande de lo que el proveedor acepta para editar.'
MESSAGES['The provider accepted the request but named no task.'] = 'El proveedor aceptó la solicitud pero no indicó ninguna tarea.'
MESSAGES['The provider could not make it.'] = 'El proveedor no pudo crearlo.'
MESSAGES['The provider no longer knows this task.'] = 'El proveedor ya no conoce esta tarea.'
MESSAGES['Resolutions'] = 'Resoluciones'
MESSAGES['Of 480P, 720P and 1080P, the ones this model takes, separated by commas. The first is the one asked for.'] = 'De 480P, 720P y 1080P, las que acepta este modelo, separadas por comas. La primera es la que se solicita.'
MESSAGES['Sign-in provider'] = 'Proveedor de inicio de sesión'
MESSAGES['This client ID is pinned to <code>%(issuer)s</code>, the provider this server named when the client was first used. A sign-in is refused, and the secret sent nowhere, if the server later names another.'] = 'Este ID de cliente está fijado a <code>%(issuer)s</code>, el proveedor que este servidor indicó cuando el cliente se usó por primera vez. Si el servidor indica otro más adelante, el inicio de sesión se rechaza y el secreto no se envía a ninguna parte.'
MESSAGES['Re-pin at the next sign-in'] = 'Fijar de nuevo en el próximo inicio de sesión'
MESSAGES['Re-pinning signs everyone out of this server.'] = 'Fijarlo de nuevo cierra la sesión de todos en este servidor.'
MESSAGES['Too many archives are being read at the moment. Open it again shortly.'] = 'Se están leyendo demasiados archivos comprimidos en este momento. Ábralo de nuevo en un instante.'
MESSAGES['%(name)s takes the provider it names at the next sign-in.'] = '%(name)s tomará el proveedor que indique en el próximo inicio de sesión.'
MESSAGES['The reply to this was not recorded.'] = 'La respuesta a esto no se registró.'

# --- An editor's models: autocomplete and main ---
MESSAGES['Autocomplete'] = 'Autocompletado'
MESSAGES['autocomplete default'] = 'predeterminado para autocompletado'
MESSAGES['What an editor asks for while a person types: the text to insert at the cursor. A small, fast model suits it best.'] = 'Lo que un editor pide mientras una persona escribe: el texto que se inserta en el cursor. Lo mejor es un modelo pequeño y rápido.'
MESSAGES['Allowed for autocomplete'] = 'Permitido para autocompletado'
MESSAGES['While no model is ticked, people may choose any of their chat models for autocomplete. Once one is ticked, only the ticked models can be chosen.'] = 'Mientras no haya ningún modelo marcado, las personas pueden elegir cualquiera de sus modelos de chat para el autocompletado. En cuanto se marca uno, solo se pueden elegir los marcados.'
MESSAGES["The instance's autocomplete model"] = 'Modelo de autocompletado de la instancia'
MESSAGES['Stop using this model as the default'] = 'Dejar de usar este modelo como predeterminado'
MESSAGES['Make this the autocomplete default'] = 'Hacer predeterminado para el autocompletado'
MESSAGES['This model is what a person completes with until they choose their own in their settings.'] = 'Con este modelo se autocompleta hasta que cada persona elija el suyo en sus ajustes.'
MESSAGES['The default is %(model)s: what a person completes with until they choose their own in their settings.'] = 'El predeterminado es %(model)s: con él se autocompleta hasta que cada persona elija el suyo en sus ajustes.'
MESSAGES["No default is set: autocomplete waits for each person's own choice in their settings."] = 'No hay ninguno predeterminado: el autocompletado espera a que cada persona elija el suyo en sus ajustes.'
MESSAGES['Models in an editor'] = 'Modelos en un editor'
MESSAGES['What LLeMbas uses in an editor signed in as you: Neovim, VS Code and the workspace of LLeMbas Desktop. Two separate choices, which may be the same model.'] = 'Lo que LLeMbas usa en un editor con su sesión iniciada: Neovim, VS Code y el espacio de trabajo de LLeMbas Desktop. Dos elecciones separadas, que pueden ser el mismo modelo.'
MESSAGES['Autocomplete model'] = 'Modelo de autocompletado'
MESSAGES['Use the instance default (%(model)s)'] = 'Usar el valor predeterminado de la instancia (%(model)s)'
MESSAGES['Use the instance default (none is set)'] = 'Usar el valor predeterminado de la instancia (no hay ninguno)'
MESSAGES['Writes the text an editor offers while you type. A small, fast model suits it best.'] = 'Escribe el texto que un editor ofrece mientras usted escribe. Lo mejor es un modelo pequeño y rápido.'
MESSAGES['An administrator chose which models can be used for it.'] = 'Un administrador eligió qué modelos se pueden usar para ello.'
MESSAGES['Main model'] = 'Modelo principal'
MESSAGES['No choice: start as a new session does'] = 'Sin elección: empezar como una sesión nueva'
MESSAGES['Answers a question about your code, rewrites a selection and starts a chat in an editor.'] = 'Responde a una pregunta sobre su código, reescribe una selección e inicia un chat en un editor.'
MESSAGES['The instance has no autocomplete model now.'] = 'La instancia ya no tiene modelo de autocompletado.'
MESSAGES['An embedding model cannot write text.'] = 'Un modelo de embeddings no puede escribir texto.'
MESSAGES["Now the instance's autocomplete model."] = 'Ahora es el modelo de autocompletado de la instancia.'
MESSAGES['Editor models updated.'] = 'Modelos del editor actualizados.'
MESSAGES['That is an embedding model: it cannot write text.'] = 'Ese es un modelo de embeddings: no puede escribir texto.'
MESSAGES['That model is not allowed for autocomplete here.'] = 'Ese modelo no está permitido aquí para el autocompletado.'
MESSAGES['A model is named by its id, or null for none.'] = 'Un modelo se indica por su id, o null para ninguno.'

# --- A linked computer's files ---
MESSAGES['Nothing here.'] = 'Aquí no hay nada.'
MESSAGES['This computer shares no folder. Its LLeMbas CLI decides which it shares.'] = 'Este equipo no comparte ninguna carpeta. Su LLeMbas CLI decide cuáles comparte.'
MESSAGES['protected'] = 'protegido'
MESSAGES['outside the shared folders'] = 'fuera de las carpetas compartidas'
MESSAGES['Download %(name)s'] = 'Descargar %(name)s'
MESSAGES['Only the first entries of this folder are listed.'] = 'Solo se muestran las primeras entradas de esta carpeta.'
MESSAGES['Back to this computer'] = 'Volver a este equipo'
MESSAGES['Linked computers'] = 'Equipos vinculados'
MESSAGES['linked computer'] = 'equipo vinculado'
MESSAGES['A linked computer'] = 'Un equipo vinculado'
MESSAGES['No file was named.'] = 'No se indicó ningún archivo.'
MESSAGES['That text is over 1 MB: too large to save from an editor here.'] = 'Ese texto supera 1 MB: es demasiado grande para guardarlo aquí desde un editor.'
MESSAGES['This save does not say what it is based on.'] = 'Este guardado no indica en qué se basa.'
MESSAGES['This file changed on the computer since you opened it. Reload it, or save anyway.'] = 'Este archivo cambió en el equipo desde que lo abrió. Vuelva a cargarlo o guárdelo de todos modos.'
MESSAGES['No folder was named.'] = 'No se indicó ninguna carpeta.'
MESSAGES['%(n)s file(s) uploaded.'] = '%(n)s archivo(s) subido(s).'
MESSAGES['`%(name)s` is required: a path on the computer.'] = '`%(name)s` es obligatorio: una ruta en el equipo.'
MESSAGES['`base` is a hash, or null for a new file.'] = '`base` es un hash, o null para un archivo nuevo.'
MESSAGES["`text` is required: the file's text."] = '`text` es obligatorio: el texto del archivo.'
MESSAGES['An uploaded file has no name.'] = 'Un archivo subido no tiene nombre.'
MESSAGES['%(name)s is larger than this instance takes in one upload (%(mb)s MB).'] = '%(name)s es mayor de lo que esta instancia acepta en una subida (%(mb)s MB).'
MESSAGES['That computer is not one of yours, or is not linked to this account.'] = 'Ese equipo no es suyo o no está vinculado a esta cuenta.'
MESSAGES['This computer is not linked right now.'] = 'Este equipo no está vinculado en este momento.'
MESSAGES["This computer's LLeMbas CLI is too old to show its files here. Update it there."] = 'La LLeMbas CLI de este equipo es demasiado antigua para mostrar aquí sus archivos. Actualícela allí.'
MESSAGES['The computer did not answer.'] = 'El equipo no respondió.'
MESSAGES['The computer answered with something this server cannot read.'] = 'El equipo respondió con algo que este servidor no puede leer.'
MESSAGES['That file is larger than can be sent through this server.'] = 'Ese archivo es mayor de lo que se puede enviar a través de este servidor.'
MESSAGES['The file changed on the computer while it was read.'] = 'El archivo cambió en el equipo mientras se leía.'

# --- A linked computer's files: names, batches, files that run code ---
MESSAGES['A name is one name: no slash in it.'] = 'Un nombre es un solo nombre: sin barra.'
MESSAGES['`paths` is required: a list of paths.'] = '`paths` es obligatorio: una lista de rutas.'
MESSAGES['Too many paths in one request.'] = 'Demasiadas rutas en una sola solicitud.'
MESSAGES['this computer does not let files that run code be changed from here'] = 'este equipo no permite cambiar desde aquí los archivos que ejecutan código'
MESSAGES['This computer does not let files that run code be changed from here.'] = 'Este equipo no permite cambiar desde aquí los archivos que ejecutan código.'

# --- The editor's context with a message ---
MESSAGES['`editor` is an object: what is open in the editor.'] = '`editor` es un objeto: lo que está abierto en el editor.'

# --- Skills and Notes: the central store, its queue and its settings ---
MESSAGES['Skills and notes'] = 'Habilidades y notas'
MESSAGES['As for all notes'] = 'Como para todas las notas'
MESSAGES['Manual: only a person edits'] = 'Manual: solo edita una persona'
MESSAGES["Approve: an agent's change waits"] = 'Aprobación: el cambio de un agente espera'
MESSAGES['Auto: applied at once'] = 'Automático: se aplica al momento'
MESSAGES['One collection of skills and notes for every agent connected to this instance, kept as files in a git repository in the data folder. Every change is a commit that says who made it.'] = 'Una sola colección de habilidades y notas para cada agente conectado a esta instancia, guardada como archivos en un repositorio git en la carpeta de datos. Cada cambio es un commit que dice quién lo hizo.'
MESSAGES['Who may change what'] = 'Quién puede cambiar qué'
MESSAGES["The level alone decides, on every route: the MCP tools, a chat's skill tools and these pages. A skill is an instruction agents follow, so who changes one matters."] = 'Solo el nivel decide, en todas las vías: las herramientas MCP, las herramientas de habilidades de un chat y estas páginas. Una habilidad es una instrucción que los agentes siguen, así que importa quién la cambia.'
MESSAGES['Changing skills'] = 'Cambiar habilidades'
MESSAGES["Adding, editing and removing a skill, and the main skill's prose."] = 'Añadir, editar y quitar una habilidad, y el texto de la habilidad principal.'
MESSAGES['Adding notes'] = 'Añadir notas'
MESSAGES['A new note, adding to one, and confirming one.'] = 'Una nota nueva, añadir a una y confirmar una.'
MESSAGES["Changing somebody else's note"] = 'Cambiar la nota de otro'
MESSAGES['Changing, archiving or removing what another account or another agent wrote.'] = 'Cambiar, archivar o quitar lo que escribió otra cuenta u otro agente.'
MESSAGES['Who approves skills'] = 'Quién aprueba las habilidades'
MESSAGES['Instance administrators'] = 'Administradores de la instancia'
MESSAGES["Administrators, and each organisation's owners and admins"] = 'Administradores, y los propietarios y administradores de cada organización'
MESSAGES["They also edit skills by hand; anybody else's edit waits."] = 'También editan las habilidades a mano; la edición de cualquier otro espera.'
MESSAGES['Who approves changes to notes'] = 'Quién aprueba los cambios en las notas'
MESSAGES["The note's author, the account that asked, or an administrator"] = 'El autor de la nota, la cuenta que lo pidió o un administrador'
MESSAGES['Only somebody who can see the note: a data group stays closed to everybody outside it.'] = 'Solo quien puede ver la nota: un grupo de datos sigue cerrado para todos los de fuera.'
MESSAGES['By kind of note'] = 'Por tipo de nota'
MESSAGES['Seen in every data group'] = 'Visible en todos los grupos de datos'
MESSAGES['Remote repository'] = 'Repositorio remoto'
MESSAGES["Optional. A git repository of yours that keeps a second copy of the store, reached over https or ssh — on a hosting service or on a server of your own. LLeMbas sends every change there, and takes in the changes made there when they continue from its own. When both sides have changed it stops and says so here; it never merges."] = "Opcional. Un repositorio git suyo que guarda una segunda copia del almacén, accesible por https o ssh: en un servicio de alojamiento o en un servidor propio. LLeMbas envía allí cada cambio y toma los cambios hechos allí cuando continúan los suyos. Cuando ambos lados han cambiado, se detiene y lo dice aquí; nunca fusiona."
MESSAGES['Whoever can read the remote repository reads every skill and every note in it, whatever data group a note belongs to. Data groups are kept by LLeMbas, not by git.'] = 'Quien pueda leer el repositorio remoto lee todas las habilidades y todas las notas que contiene, sea cual sea el grupo de datos de una nota. Los grupos de datos los guarda LLeMbas, no git.'
MESSAGES['In sync'] = 'Sincronizado'
MESSAGES['Diverged: syncing has stopped'] = 'Divergió: la sincronización se ha detenido'
MESSAGES['Refused what the remote sent'] = 'Se rechazó lo que envió el remoto'
MESSAGES['Could not reach the remote'] = 'No se pudo alcanzar el remoto'
MESSAGES['Not synced yet'] = 'Aún sin sincronizar'
MESSAGES['%(when)s UTC'] = '%(when)s UTC'
MESSAGES['Sync now'] = 'Sincronizar ahora'
MESSAGES["Take the remote's side? What this instance has is first kept as a branch in the remote, then the store follows the remote."] = '¿Tomar el lado del remoto? Lo que tiene esta instancia se guarda primero como una rama en el remoto; después el almacén sigue al remoto.'
MESSAGES["Take the remote's side"] = 'Tomar el lado del remoto'
MESSAGES['https://… or ssh://… (or user@host:path). Empty: no remote.'] = 'https://… o ssh://… (o user@host:path). Vacío: sin remoto.'
MESSAGES['Branch'] = 'Rama'
MESSAGES['User name (https)'] = 'Nombre de usuario (https)'
MESSAGES['Many hosts take any name with a token.'] = 'Muchos servidores aceptan cualquier nombre con un token.'
MESSAGES['Token (https)'] = 'Token (https)'
MESSAGES['Set. Leave empty to keep it.'] = 'Definido. Déjelo vacío para conservarlo.'
MESSAGES['Stored encrypted and never shown again.'] = 'Se guarda cifrado y no se vuelve a mostrar.'
MESSAGES['Private key (ssh)'] = 'Clave privada (ssh)'
MESSAGES["A key without a passphrase, made for this purpose only. Stored encrypted and never shown again. The first connection remembers the host's key; if the host later shows another, the connection is refused until you forget the remembered keys below."] = 'Una clave sin frase de paso, hecha solo para este fin. Se guarda cifrada y no se vuelve a mostrar. La primera conexión recuerda la clave del servidor; si más tarde el servidor muestra otra, la conexión se rechaza hasta que olvide abajo las claves recordadas.'
MESSAGES['Save and sync'] = 'Guardar y sincronizar'
MESSAGES['Upkeep'] = 'Mantenimiento'
MESSAGES['%(skills)s skills in the store; %(waiting)s changes waiting. The files are the truth: the index used for lookups can be made again from them at any time.'] = '%(skills)s habilidades en el almacén; %(waiting)s cambios en espera. Los archivos son la verdad: el índice de las búsquedas puede rehacerse a partir de ellos en cualquier momento.'
MESSAGES['Forget remembered host keys'] = 'Olvidar las claves de servidor recordadas'
MESSAGES['Notes'] = 'Notas'
MESSAGES['What agents and people found out and wrote down: plans, findings, incidents. A note belongs to the data group it was written under and is seen there, unless it is shared.'] = 'Lo que agentes y personas averiguaron y dejaron escrito: planes, hallazgos, incidentes. Una nota pertenece al grupo de datos bajo el que se escribió y se ve allí, salvo que esté compartida.'
MESSAGES['Subject'] = 'Tema'
MESSAGES['All kinds'] = 'Todos los tipos'
MESSAGES['Status'] = 'Estado'
MESSAGES['Current'] = 'Vigentes'
MESSAGES['No notes match.'] = 'Ninguna nota coincide.'
MESSAGES['No notes yet.'] = 'Aún no hay notas.'
MESSAGES['Shared'] = 'Compartida'
MESSAGES['confirmed %(date)s'] = 'confirmada el %(date)s'
MESSAGES['New note'] = 'Nota nueva'
MESSAGES['Title'] = 'Título'
MESSAGES['Subjects'] = 'Temas'
MESSAGES['The words it is looked up by, with commas between.'] = 'Las palabras por las que se busca, separadas por comas.'
MESSAGES['Summary'] = 'Resumen'
MESSAGES['One line: what a lookup shows.'] = 'Una línea: lo que muestra una búsqueda.'
MESSAGES['Text'] = 'Texto'
MESSAGES['Markdown. Never a password, a key or a token.'] = 'Markdown. Nunca una contraseña, una clave ni un token.'
MESSAGES['Add the note'] = 'Añadir la nota'
MESSAGES['Say you checked this note and it is still true.'] = 'Diga que ha comprobado esta nota y sigue siendo cierta.'
MESSAGES['Confirm'] = 'Confirmar'
MESSAGES['said by the caller'] = 'según quien llama'
MESSAGES['Created'] = 'Creada'
MESSAGES['Updated'] = 'Actualizada'
MESSAGES['Last confirmed'] = 'Última confirmación'
MESSAGES['Add to this note'] = 'Añadir a esta nota'
MESSAGES['Goes at the end, dated and signed. Nothing already there changes.'] = 'Va al final, con fecha y firma. Nada de lo que ya hay cambia.'
MESSAGES['Keeping'] = 'Conservación'
MESSAGES['Bring back'] = 'Recuperar'
MESSAGES['Archive'] = 'Archivar'
MESSAGES['A shared note is seen in every data group, by every provider.'] = 'Una nota compartida se ve en todos los grupos de datos, por todos los proveedores.'
MESSAGES['Stop sharing'] = 'Dejar de compartir'
MESSAGES['Share with every data group'] = 'Compartir con todos los grupos de datos'
MESSAGES['Remove this note? It stays in the history.'] = '¿Quitar esta nota? Queda en el historial.'
MESSAGES['Remove the note'] = 'Quitar la nota'
MESSAGES['from the remote'] = 'del remoto'
MESSAGES['brought in'] = 'incorporado'
MESSAGES['approved by %(name)s'] = 'aprobado por %(name)s'
MESSAGES['Change %(sha)s'] = 'Cambio %(sha)s'
MESSAGES['Nothing to show for this change.'] = 'No hay nada que mostrar de este cambio.'
MESSAGES['Main skill'] = 'Habilidad principal'
MESSAGES["How things are done here, written down once for every agent connected to this instance. Agents read them over the instance's MCP endpoint, and change them as the policy allows."] = 'Cómo se hacen aquí las cosas, escrito una vez para cada agente conectado a esta instancia. Los agentes las leen por el punto de acceso MCP de la instancia y las cambian según lo permita la política.'
MESSAGES['Category'] = 'Categoría'
MESSAGES['All categories'] = 'Todas las categorías'
MESSAGES['No skills match.'] = 'Ninguna habilidad coincide.'
MESSAGES['No skills yet. Write the first one below, or let an agent add one.'] = 'Aún no hay habilidades. Escriba la primera abajo, o deje que un agente añada una.'
MESSAGES['Pinned'] = 'Fijada'
MESSAGES['%(count)s reads in 30 days'] = '%(count)s lecturas en 30 días'
MESSAGES['New skill'] = 'Habilidad nueva'
MESSAGES['Lowercase letters, digits and dashes.'] = 'Letras minúsculas, cifras y guiones.'
MESSAGES['Group in the category'] = 'Grupo dentro de la categoría'
MESSAGES['When to use it'] = 'Cuándo usarla'
MESSAGES['One line. It is what an agent reads to decide whether to open the skill.'] = 'Una línea. Es lo que lee un agente para decidir si abre la habilidad.'
MESSAGES['Instructions'] = 'Instrucciones'
MESSAGES['Markdown. Headings make the sections an agent reads one at a time.'] = 'Markdown. Los títulos forman las secciones que un agente lee de una en una.'
MESSAGES['Add the skill'] = 'Añadir la habilidad'
MESSAGES["A skill is shared by everyone here, so what you write waits for an administrator's approval."] = 'Una habilidad la comparten todos aquí, así que lo que escriba espera la aprobación de un administrador.'
MESSAGES['Waiting for approval'] = 'En espera de aprobación'
MESSAGES['Changes agents asked for that the policy holds until a person says yes. Nothing here is applied yet.'] = 'Cambios que pidieron los agentes y que la política retiene hasta que una persona diga sí. Nada de esto se ha aplicado todavía.'
MESSAGES['Nothing is waiting.'] = 'No hay nada en espera.'
MESSAGES['skill'] = 'habilidad'
MESSAGES['note'] = 'nota'
MESSAGES['Reason'] = 'Motivo'
MESSAGES['Through'] = 'A través de'
MESSAGES['The text changed since this was proposed, so it can no longer be applied as it is.'] = 'El texto cambió desde que se propuso, así que ya no puede aplicarse tal cual.'
MESSAGES['This would remove it.'] = 'Esto la quitaría.'
MESSAGES['A word back (optional)'] = 'Unas palabras de vuelta (opcional)'
MESSAGES['The agent that asked can read it.'] = 'El agente que lo pidió puede leerlas.'
MESSAGES['Reject'] = 'Rechazar'
MESSAGES['Decided lately'] = 'Decidido recientemente'
MESSAGES['Approved'] = 'Aprobado'
MESSAGES['Rejected'] = 'Rechazado'
MESSAGES['Set aside'] = 'Apartado'
MESSAGES['decided by %(name)s'] = 'decidido por %(name)s'
MESSAGES['%-d %b %Y, %H:%M'] = '%-d %b %Y, %H:%M'
MESSAGES['A pinned skill is listed first among the main skills.'] = 'Una habilidad fijada aparece la primera entre las habilidades principales.'
MESSAGES['Unpin'] = 'Desfijar'
MESSAGES['Pin'] = 'Fijar'
MESSAGES['Last changed by %(name)s'] = 'Último cambio de %(name)s'
MESSAGES['The main skill is what every agent reads first: your conventions for how skills and notes are used here. Only this prose is edited; the list of skills below it is made by LLeMbas.'] = 'La habilidad principal es lo primero que lee cada agente: sus convenciones sobre cómo se usan aquí las habilidades y las notas. Solo se edita este texto; la lista de habilidades que hay debajo la hace LLeMbas.'
MESSAGES['Why (optional)'] = 'Por qué (opcional)'
MESSAGES['Kept with the change in the history.'] = 'Se guarda con el cambio en el historial.'
MESSAGES['The list agents are given'] = 'La lista que reciben los agentes'
MESSAGES['No skills yet.'] = 'Aún no hay habilidades.'
MESSAGES['Remove this skill? It stays in the history.'] = '¿Quitar esta habilidad? Queda en el historial.'
MESSAGES['Remove the skill'] = 'Quitar la habilidad'
MESSAGES['The store has no remote now.'] = 'El almacén ya no tiene remoto.'
MESSAGES['The store and its remote agree.'] = 'El almacén y su remoto coinciden.'
MESSAGES['The remote could not be reached.'] = 'No se pudo alcanzar el remoto.'
MESSAGES['The remembered host keys were forgotten.'] = 'Se olvidaron las claves de servidor recordadas.'
MESSAGES['The index was rebuilt from the files.'] = 'El índice se rehízo a partir de los archivos.'
MESSAGES['Not applied yet: the change waits in the queue for approval.'] = 'Aún sin aplicar: el cambio espera aprobación en la cola.'
MESSAGES['Nothing changed.'] = 'No cambió nada.'
MESSAGES['That change is no longer waiting.'] = 'Ese cambio ya no está en espera.'
MESSAGES['Approved and applied.'] = 'Aprobado y aplicado.'
MESSAGES['Rejected.'] = 'Rechazado.'
MESSAGES['That skill no longer exists.'] = 'Esa habilidad ya no existe.'
MESSAGES['That note no longer exists.'] = 'Esa nota ya no existe.'
MESSAGES["This file's header names a field more than once (%(fields)s). The first is the one that is read."] = 'La cabecera de este archivo nombra un campo más de una vez (%(fields)s). Se lee el primero.'
MESSAGES['This request is larger than %(size)s, the most this address takes.'] = 'Esta solicitud supera %(size)s, lo máximo que admite esta dirección.'
MESSAGES['Changing your password signs out your other browser sessions; you stay signed in here. Apps and linked computers stay signed in unless you tick the box below.'] = 'Cambiar la contraseña cierra sus otras sesiones en el navegador; aquí sigue con la sesión iniciada. Las aplicaciones y los equipos vinculados siguen conectados, salvo que marque la casilla de abajo.'
MESSAGES['Also sign out every app and linked computer'] = 'Cerrar también la sesión de todas las aplicaciones y equipos vinculados'
MESSAGES['Every API token is revoked, linked computers have to be linked again, and open terminals close.'] = 'Se revocan todos los tokens de API, los equipos vinculados tendrán que vincularse de nuevo y los terminales abiertos se cierran.'
MESSAGES['Signs them out everywhere: every browser session, every app and linked computer (their API tokens are revoked), and open terminals close. An administrator resetting a password usually means the account is compromised or the person has gone.'] = 'Cierra su sesión en todas partes: cada sesión del navegador, cada aplicación y equipo vinculado (se revocan sus tokens de API), y los terminales abiertos se cierran. Que un administrador restablezca una contraseña suele significar que la cuenta está comprometida o que la persona se ha ido.'
MESSAGES['Password reset. Every browser session, app and linked computer of this account is signed out, and its open terminals are closed.'] = 'Contraseña restablecida. Se han cerrado todas las sesiones del navegador, aplicaciones y equipos vinculados de esta cuenta, y sus terminales abiertos.'
MESSAGES['Password changed. Your other browser sessions are signed out; apps and linked computers stay signed in.'] = 'Contraseña cambiada. Sus otras sesiones del navegador se han cerrado; las aplicaciones y los equipos vinculados siguen conectados.'
MESSAGES['Password changed. Your other browser sessions, every app and every linked computer are signed out, and open terminals are closed.'] = 'Contraseña cambiada. Se han cerrado sus otras sesiones del navegador, todas las aplicaciones y todos los equipos vinculados, y los terminales abiertos.'
