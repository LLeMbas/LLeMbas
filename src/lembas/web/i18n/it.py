"""Italiano (Italian).

Keyed by the English source text, as `web/i18n/__init__.py` explains: a missing
entry renders the English. Made in 2.1.0 from the Slovak catalogue's set of
strings; `tests/test_translations.py` keeps it honest (no orphans, placeholders
kept, nothing empty).
"""

from __future__ import annotations

# What this language calls itself, as the language menus show it.
NAME = "Italiano"

# Dates: the month in the form a date with a day number wants, and the days, Monday first.
MONTHS = ("gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio", "agosto", "settembre", "ottobre", "novembre", "dicembre")
DAYS = ("lunedì", "martedì", "mercoledì", "giovedì", "venerdì", "sabato", "domenica")

MESSAGES: dict[str, str] = {
    "Currency": "Valuta",
    "Chat models": "Modelli di chat",
    "Embedding": "Embedding",
    "Image review": "Revisione delle immagini",
    "connections": "connessioni",
    "Added to every reply, whatever its length.": "Aggiunto a ogni risposta, qualunque sia la sua lunghezza.",
    "Cached input": "Input in cache",
    "Input": "Input",
    "Output": "Output",
    "Per million prompt tokens.": "Per milione di token di prompt.",
    "Per million the server had cached; the input price when empty.": "Per milione di token che il server aveva in cache; se vuoto, il prezzo dell'input.",
    "Per million tokens of thinking; the output price when empty.": "Per milione di token di ragionamento; se vuoto, il prezzo dell'output.",
    "Per million tokens written.": "Per milione di token scritti.",
    "Per reply": "Per risposta",
    "Backed up and requested. The service will restart in a moment.": "Backup fatto e richiesta inviata. Il servizio si riavvierà tra un attimo.",
    "It will be installed as soon as nothing is running and nobody is active.": "Verrà installato non appena nulla sarà in esecuzione e nessuno sarà attivo.",
    "Approved. The device is signing in now; you can close this page.": "Approvato. Il dispositivo sta accedendo ora; puoi chiudere questa pagina.",
    "Denied. The device was not signed in.": "Negato. Il dispositivo non ha effettuato l'accesso.",
    "The device did not answer.": "Il dispositivo non ha risposto.",
    "This device is not linked right now.": "Questo dispositivo non è collegato in questo momento.",
    "You may not sign devices in to this instance.": "Non hai il permesso di far accedere dispositivi a questa istanza.",
    "%H:%M on %A %-d %B": "%A %-d %B alle %H:%M",
    "Everything models remembered about you has been forgotten.": "Tutto ciò che i modelli ricordavano di te è stato dimenticato.",
    "Nothing was deleted.": "Non è stato eliminato nulla.",
    "There is no such reset.": "Questo ripristino non esiste.",
    "There was nothing to delete.": "Non c'era niente da eliminare.",
    "Type %(word)s to confirm a full reset. Nothing was deleted.": "Scrivi %(word)s per confermare un ripristino completo. Non è stato eliminato nulla.",
    "You have started over. Your account and settings are as they were.": "Sei ripartito da zero. Il tuo account e le tue impostazioni sono rimasti come prima.",
    "Your chats and folders have been deleted.": "Le tue chat e cartelle sono state eliminate.",
    "Your password is not correct, so nothing was deleted.": "La password non è corretta, quindi non è stato eliminato nulla.",
    "Choose at least one thing the token may do.": "Scegli almeno una cosa che il token può fare.",
    "Revoked.": "Revocato.",
    "Revoked. Anything using it is signed out now.": "Revocato. Tutto ciò che lo usava è ora disconnesso.",
    "You may not make API tokens.": "Non hai il permesso di creare token API.",
    "You may not read the audit log.": "Non hai il permesso di leggere il registro di audit.",
    "Accept work from this instance as a linked device": "Accettare lavoro da questa istanza come dispositivo collegato",
    "Read every account and its usage": "Leggere ogni account e il suo consumo",
    "Read the audit log": "Leggere il registro di audit",
    "Use your models, and spend your usage": "Usare i tuoi modelli e consumare la tua quota",
    "%(n)s hours after the last message": "%(n)s ore dopo l'ultimo messaggio",
    "%(n)s minutes after the last message": "%(n)s minuti dopo l'ultimo messaggio",
    "1 hour after the last message": "1 ora dopo l'ultimo messaggio",
    "when you leave it": "quando la lasci",
    "API key": "Chiave API",
    "Base URL": "URL di base",
    "Data group": "Gruppo di dati",
    "Extra headers": "Intestazioni aggiuntive",
    "GET": "GET",
    "HTTP-Referer: https://example.org": "HTTP-Referer: https://example.org",
    "Holds one model at a time": "Tiene un solo modello alla volta",
    "How to ask it to unload": "Come chiedergli di scaricare il modello",
    "Name": "Nome",
    "No key set": "Nessuna chiave impostata",
    "No unload call": "Nessuna chiamata di scaricamento",
    "POST": "POST",
    "Save": "Salva",
    'Tick this for llama-swap in front of one GPU, or anything else that unloads one model to serve another. A model here may then be its own subagent, but never send a subagent to another model on this connection: loading it would unload the model whose reply is waiting.': 'Spunta questa casella per llama-swap davanti a una sola GPU, o per qualsiasi altro server che scarica un modello per servirne un altro. Un modello qui può allora essere il proprio sottoagente, ma non mandare mai uno sottoagente a un altro modello di questa connessione: caricarlo scaricherebbe il modello la cui risposta è in attesa.',
    "Unload URL": "URL di scaricamento",
    "disabled": "disattivata",
    "Administration": "Amministrazione",
    "Agents": "Agenti",
    "Audio": "Audio",
    "Audit log": "Registro di audit",
    "Back to chats": "Torna alle chat",
    "Connections": "Connessioni",
    "Data groups": "Gruppi di dati",
    "Extraction": "Estrazione",
    "General": "Generale",
    "Image generation": "Generazione di immagini",
    "MCP servers": "Server MCP",
    "Models": "Modelli",
    "Prompts": "Prompt",
    "Scheduling": "Pianificazione",
    "Suggestions": "Suggerimenti",
    "Switch theme": "Cambia tema",
    "Tools": "Strumenti",
    "Updated to %(version)s.": "Aggiornato alla %(version)s.",
    "Updates": "Aggiornamenti",
    "Users": "Utenti",
    "Web search": "Ricerca web",
    "What changed": "Novità",
    "private network": "rete privata",
    "restricted": "limitato",
    "Use default": "Usa il predefinito",
    "edited": "modificato",
    "with tools": "con strumenti",
    "Chat title request": "Richiesta del titolo della chat",
    "Empty, so no model is asked to name a chat. Chats are named from the first thing said in them.": "Vuoto, quindi a nessun modello viene chiesto di dare un nome a una chat. Le chat prendono il nome dalla prima cosa detta al loro interno.",
    "Sent on its own after the first reply, not as part of any conversation.": "Inviata a parte dopo la prima risposta, non come parte di una conversazione.",
    "This is what the model would read back:": "Ecco cosa leggerebbe il modello:",
    "A backstop, as it is above. The clock and the token ceiling are what normally end one.": "Una rete di sicurezza, come sopra. Normalmente sono l'orologio e il tetto di token a porre fine a un'esecuzione.",
    "Allow agent chats": "Consenti le chat agente",
    "Allow the terminal panel": "Consenti il pannello del terminale",
    "Ask another model": "Chiedi a un altro modello",
    "Asking you things": "Farti domande",
    "Auto": "Automatico",
    "Close a shell after": "Chiudi una shell dopo",
    'Delegate to a subagent': 'Delega a uno sottoagente',
    "Each is a whole generation against the same endpoint the reply that asked for it is waiting on. Past this a model is told to do the work itself rather than made to wait.": "Ognuno è una generazione completa sullo stesso endpoint su cui attende la risposta che l'ha chiesto. Oltre questo limite, al modello viene detto di fare il lavoro da sé invece di farlo aspettare.",
    "Fanning out across a handful of independent questions is what this is for. A reply that wants twenty has misread the tool. Questions put to other models count against this same number, so one reply cannot spend the allowance twice.": "Distribuire il lavoro su una manciata di domande indipendenti: ecco a cosa serve. Una risposta che ne vuole venti ha frainteso lo strumento. Le domande poste ad altri modelli contano su questo stesso numero, così una risposta non può spendere la quota due volte.",
    'Subagents': 'Sottoagenti',
    "How long a question waits": "Quanto attende una domanda",
    'In tokens, across every round. A subagent answers one question, so this should run out well before the reply that asked does. Zero means no ceiling.': "In token, su tutti i turni. Uno sottoagente risponde a una sola domanda, quindi dovrebbe esaurirsi ben prima della risposta che l'ha chiesto. Zero significa nessun tetto.",
    "Keep a subagent's own chat afterwards": 'Conserva poi la chat dello sottoagente',
    "Let a model delegate": "Consenti a un modello di delegare",
    "Let people write their own answer": "Lascia che le persone scrivano la propria risposta",
    'Longest a subagent may take': 'Durata massima di uno sottoagente',
    'Most a subagent may write': 'Massimo che uno sottoagente può scrivere',
    'Most subagents one reply may send': 'Numero massimo di sottoagenti per risposta',
    "Most rounds of tool calls": "Numero massimo di turni di chiamate agli strumenti",
    "Most shells at once": "Numero massimo di shell contemporanee",
    "Most shells per person": "Numero massimo di shell per persona",
    "Off means it is deleted once its answer has been handed over, which is what keeps this cheap to use. Turn it on to work out why one came back with something odd. Kept chats are temporary either way and are swept a day later, and neither appears in anybody's sidebar.": "Disattivato, viene eliminata appena la sua risposta è stata consegnata, ed è questo che lo rende economico da usare. Attivalo per capire perché un aiutante ha riportato qualcosa di strano. Le chat conservate sono comunque temporanee e vengono ripulite un giorno dopo, e nessuna compare nella barra laterale di nessuno.",
    "Off, nobody can start one, whatever permissions they hold.": "Disattivato, nessuno può avviarne una, qualunque permesso abbia.",
    "One per chat. Each keeps a shell open on the linked device, fed over its link.": "Una per chat. Ognuna tiene aperta una shell sul dispositivo collegato, attraverso il suo collegamento.",
    "Open a terminal": "Apri un terminale",
    "Run commands": "Esegui comandi",
    "Running at once, instance-wide": "In esecuzione contemporaneamente, su tutta l'istanza",
    "Save changes": "Salva le modifiche",
    "Saved.": "Salvato.",
    "Seconds. After this the reply carries on without an answer and says so. At least a minute, whatever is typed here.": "Secondi. Trascorso questo tempo la risposta prosegue senza una risposta e lo dice. Almeno un minuto, qualunque cosa sia scritta qui.",
    "Set per chat and switchable at any time. This is what each one means; the two lists below adjust them.": "Impostato per chat e modificabile in qualsiasi momento. Ecco cosa significa ciascuno; i due elenchi qui sotto li regolano.",
    "Switch": "Attivazione",
    "The modes": "Le modalità",
    "The terminal": "Il terminale",
    "When a model asks a question it can offer answers to pick from, and by default a box to write something else. Turn this off if you would rather nobody typed free text into a prompt a model composed.": "Quando un modello fa una domanda può offrire risposte tra cui scegliere e, per impostazione predefinita, un campo per scrivere altro. Disattivalo se preferisci che nessuno scriva testo libero in un prompt composto da un modello.",
    "and": "e",
    "stopped": "interrotto",
    "Default voice": "Voce predefinita",
    "Encrypted at rest. Clear the field to remove it.": "Cifrata a riposo. Svuota il campo per rimuoverla.",
    "Language": "Lingua",
    "Model": "Modello",
    "Save settings": "Salva le impostazioni",
    "Speed": "Velocità",
    "detect": "rileva",
    "off": "disattivato",
    "on": "attivato",
    "%(total)s events · page %(page)s of %(pages)s": "%(total)s eventi · pagina %(page)s di %(pages)s",
    "A prefix: auth finds every sign-in.": "Un prefisso: auth trova tutti gli accessi.",
    "Action": "Azione",
    "Before": "Prima di",
    "Download CSV": "Scarica CSV",
    "Filter": "Filtra",
    "From": "Da",
    "Kept for %(days)s days.": "Conservato per %(days)s giorni.",
    "Kept for ever.": "Conservato per sempre.",
    "Newer": "Più recenti",
    "Nothing matches.": "Nessun risultato.",
    "Older": "Meno recenti",
    "Pages": "Pagine",
    "Part of an email, or an account id.": "Parte di un'email, o un id di account.",
    "Per page": "Per pagina",
    "Show": "Mostra",
    "What": "Cosa",
    "When": "Quando",
    "Who": "Chi",
    "Who did what, when and from where: sign-ins and failed ones, tokens and devices, every change an administrator makes, people starting over, updates. It names things and never quotes them — no chat, note or password is ever in it.": "Chi ha fatto cosa, quando e da dove: accessi riusciti e falliti, token e dispositivi, ogni modifica fatta da un amministratore, persone che ripartono da zero, aggiornamenti. Nomina le cose senza mai citarle — non contiene mai alcuna chat, nota o password.",
    "token": "token",
    "Encrypted before it is stored, and never sent back to the browser. Leave empty for endpoints that need no key.": "Cifrata prima di essere memorizzata e mai rimandata al browser. Lascia vuoto per gli endpoint che non richiedono una chiave.",
    "Local LM Studio": "LM Studio locale",
    "http://localhost:1234/v1": "http://localhost:1234/v1",
    "sk-…": "sk-…",
    "Account": "Account",
    "Delete": "Elimina",
    "None": "Nessuno",
    "Plan": "Piano",
    "A connection leaves the default group by being put into another one.": "Una connessione lascia il gruppo predefinito quando viene messa in un altro.",
    "A personal group of %(who)s.": "Un gruppo personale di %(who)s.",
    "All data groups": "Tutti i gruppi di dati",
    "Changing it leaves this group's search keyword-only until the index is rebuilt on the Extraction page.": "Cambiarlo riduce la ricerca di questo gruppo alle sole parole chiave finché l'indice non viene ricostruito nella pagina Estrazione.",
    "Connections in this group": "Connessioni in questo gruppo",
    "Delete the data group “%(name)s”?": "Eliminare il gruppo di dati “%(name)s”?",
    "Embedding model": "Modello di embedding",
    "Every provider this group's data is sent to, as the instance has it set. A person holding “Manage their own data groups” may have arranged their own differently. Speech to text and text to speech are not grouped: audio is sent and not kept.": "Ogni fornitore a cui vengono inviati i dati di questo gruppo, come lo ha impostato l'istanza. Una persona con il permesso “Gestire i propri gruppi di dati” potrebbe aver sistemato i suoi diversamente. La trascrizione vocale e la sintesi vocale non sono raggruppate: l'audio viene inviato e non conservato.",
    "Holds": "Contiene",
    "Image reviewer": "Revisore di immagini",
    "Nothing: no connection is in this group, and no service reads it.": "Da nessuna parte: nessuna connessione è in questo gruppo e nessun servizio lo legge.",
    "Only models that can see images are listed.": "Sono elencati solo i modelli in grado di vedere le immagini.",
    "Services that read this group": "Servizi che leggono questo gruppo",
    "Settings saved.": "Impostazioni salvate.",
    "The embedding model is sent the full text of every document, note, skill and report it indexes, and the reviewer is sent every generated picture with its prompt. A group can name its own, so its data does not have to go to the instance's.": "Al modello di embedding viene inviato il testo completo di ogni documento, nota, abilità e report che indicizza, e al revisore ogni immagine generata con il suo prompt. Un gruppo può indicare i propri, così i suoi dati non devono finire a quelli dell'istanza.",
    "The instance's choice": "La scelta dell'istanza",
    "Their models read this group's data and nothing else. A connection taken out of a group goes back to the default one. Moving a connection moves no data: it starts reading the other group's.": "I loro modelli leggono i dati di questo gruppo e nient'altro. Una connessione tolta da un gruppo torna in quello predefinito. Spostare una connessione non sposta alcun dato: inizia a leggere quelli dell'altro gruppo.",
    "There are no connections yet.": "Non ci sono ancora connessioni.",
    "What it is for": "A cosa serve",
    "Where this group's data goes": "Dove vanno i dati di questo gruppo",
    "its connection is in %(group)s": "la sua connessione è in %(group)s",
    "%(n)s chats": "%(n)s chat",
    "%(n)s connections": "%(n)s connessioni",
    "A new group holds nothing and reads nothing until a connection is put into it. Nothing moves on its own.": "Un nuovo gruppo non contiene nulla e non legge nulla finché non vi viene messa una connessione. Niente si sposta da solo.",
    "Create data group": "Crea gruppo di dati",
    "Data group deleted.": "Gruppo di dati eliminato.",
    "Instance groups": "Gruppi dell'istanza",
    "New data group name": "Nome del nuovo gruppo di dati",
    "Personal groups": "Gruppi personali",
    "default": "predefinito",
    "own embedding model": "modello di embedding proprio",
    "own reviewer": "revisore proprio",
    "Also treat as text": "Tratta anche come testo",
    "Characters. Roughly four to a token, so 120,000 is about 30,000 tokens — already most of a small context window. The rest is cut and the model is told so.": "Caratteri. Circa quattro per token, quindi 120.000 sono circa 30.000 token — già gran parte di una piccola finestra di contesto. Il resto viene tagliato e il modello ne viene informato.",
    "Every number here is a trade, and a large one usually breaks a request rather than being slow — the text of a whole book does not fit in a context window, and a model handed it fails the request outright rather than reading the first half.": "Ogni numero qui è un compromesso, e un valore grande di solito fa fallire una richiesta invece di renderla lenta — il testo di un intero libro non entra in una finestra di contesto, e un modello che lo riceve fa fallire subito la richiesta invece di leggerne la prima metà.",
    "Extraction is slow and happens once, at upload. Beyond this the file is still stored; only its text stops.": "L'estrazione è lenta e avviene una sola volta, al caricamento. Oltre questo limite il file viene comunque conservato; si ferma solo il suo testo.",
    "Hours. A file chosen in the composer and never sent is deleted once it is this old, the next time the server starts.": "Ore. Un file scelto nell'area di scrittura e mai inviato viene eliminato, trascorso questo tempo, al successivo avvio del server.",
    "JPEG quality": "Qualità JPEG",
    "Keep abandoned uploads for": "Conserva i caricamenti abbandonati per",
    "Largest upload": "Caricamento più grande",
    "Longest image edge": "Lato più lungo dell'immagine",
    "Lower this if the endpoint refuses large requests; raise it if a rebuild is slow and the far side has room.": "Abbassalo se l'endpoint rifiuta le richieste grandi; alzalo se una ricostruzione è lenta e l'altro lato ha margine.",
    "Megabytes, before anything is done to it.": "Megabyte, prima di qualsiasi elaborazione.",
    "None — keyword search only": "Nessuno — solo ricerca per parole chiave",
    "Off, a scanned PDF is stored with an explanation saying why it contributes nothing — there is no OCR here. That is usually what somebody wants: the file is still attached and still downloadable.": "Se disattivato, un PDF scansionato viene conservato con una spiegazione del perché non apporta nulla — qui non c'è OCR. Di solito è ciò che si vuole: il file resta allegato e scaricabile.",
    "Pages read from a PDF": "Pagine lette da un PDF",
    "Pieces per request": "Pezzi per richiesta",
    "Pixels. Images are made smaller before they are sent, because a photo from a phone is several megabytes.": "Pixel. Le immagini vengono rimpicciolite prima dell'invio, perché una foto del telefono pesa diversi megabyte.",
    "Refuse a PDF whose text cannot be read": "Rifiuta un PDF il cui testo non può essere letto",
    "Save extraction": "Salva estrazione",
    "Save search": "Salva ricerca",
    "Searching by meaning": "Ricerca per significato",
    "Text kept per file": "Testo conservato per file",
    "What a file may cost": "Quanto può costare un file",
    "What happens to a file between the upload and the model, and how anything is found again afterwards. The two are the same pipeline: what is extracted decides what there is to search.": "Cosa succede a un file tra il caricamento e il modello, e come si ritrova qualcosa in seguito. Le due cose sono la stessa pipeline: ciò che viene estratto decide cosa c'è da cercare.",
    "embeddings": "embedding",
    "A long conversation eventually fills the model's context. When it gets close, the earlier turns are summarised and the summary is sent in their place. The messages themselves are kept and stay readable in the transcript — they simply stop being sent.": "Una lunga conversazione prima o poi riempie il contesto del modello. Quando ci si avvicina, i turni precedenti vengono riassunti e al loro posto viene inviato il riassunto. I messaggi stessi vengono conservati e restano leggibili nella trascrizione — semplicemente smettono di essere inviati.",
    "A model ends its own turn the moment it stops asking for tools — that is it saying it has what it needs, and nothing here overrides it. This is a ceiling for the case where it never says so.": "Un modello termina il proprio turno nel momento in cui smette di chiedere strumenti — è il suo modo di dire che ha ciò che gli serve, e niente qui lo scavalca. Questo è un tetto per il caso in cui non lo dica mai.",
    "Applied to every chat that does not have a prompt of its own. A model's prompt overrides this, and a chat's prompt overrides both — most specific wins outright rather than the three being stacked together.": "Si applica a ogni chat che non ha un prompt proprio. Il prompt di un modello sostituisce questo, e il prompt di una chat sostituisce entrambi — vince del tutto il più specifico, invece di sommarli tutti e tre.",
    "Compact at": "Compatta al",
    "Compaction": "Compattazione",
    "Default system prompt": "Prompt di sistema predefinito",
    "Delete a temporary chat after": "Elimina una chat temporanea dopo",
    "Each person then chooses for themselves, under Settings → Account: how they want to be helped, and a personality (concise, pragmatic, optimistic, funny, formal, Socratic, or their own words). It applies to every model, after the system prompt. Nothing is sent for anybody who has not chosen.": "Ogni persona sceglie poi da sé, in Impostazioni → Account: come vuole essere aiutata e una personalità (concisa, pragmatica, ottimista, divertente, formale, socratica, o con parole proprie). Vale per ogni modello, dopo il prompt di sistema. Per chi non ha scelto non viene inviato nulla.",
    "Instance name": "Nome dell'istanza",
    "Instance-wide settings. These are stored in the database and take effect immediately — no restart, and they survive one.": "Impostazioni di tutta l'istanza. Sono memorizzate nel database e hanno effetto subito — nessun riavvio, e sopravvivono a uno.",
    "Interface language": "Lingua dell'interfaccia",
    "Leave empty to send no system prompt at all.": "Lascia vuoto per non inviare alcun prompt di sistema.",
    "Let people set custom instructions and a personality": "Consenti di impostare istruzioni personalizzate e una personalità",
    "Minutes after its last message, up to 1440 (a day). 0 deletes it a minute after the person leaves it; one left open in a tab that was closed without saying so goes ten minutes after its last message.": "Minuti dopo il suo ultimo messaggio, fino a 1440 (un giorno). 0 la elimina un minuto dopo che la persona l'ha lasciata; una rimasta aperta in una scheda chiusa senza avvisare se ne va dieci minuti dopo il suo ultimo messaggio.",
    "Personalisation": "Personalizzazione",
    "System prompt": "Prompt di sistema",
    "Temporary chats": "Chat temporanee",
    "Tool calls in an ordinary chat": "Chiamate agli strumenti in una chat normale",
    "What a device asked to sign in here is told it is signing in to, and what the LLeMbas CLI names this connection after. Empty is LLeMbas.": "Ciò che viene detto a un dispositivo a cui si chiede di accedere qui come destinazione dell'accesso, e il nome che la LLeMbas CLI dà a questa connessione. Vuoto significa LLeMbas.",
    "What the interface is in for anybody who has not chosen for themselves. Everyone can pick their own under Appearance in their settings, and that choice wins here.": "La lingua dell'interfaccia per chi non ha scelto da sé. Ognuno può scegliere la propria in Aspetto nelle sue impostazioni, e quella scelta prevale su questa.",
    "You are a helpful assistant.": "Sei un assistente disponibile.",
    "A model marked public is available to everyone; one that is not is available to the groups named here. Model access is separate from permissions — one says what somebody may do, the other what with.": "Un modello contrassegnato come pubblico è disponibile per tutti; uno che non lo è è disponibile per i gruppi indicati qui. L'accesso ai modelli è separato dai permessi — uno dice cosa qualcuno può fare, l'altro con cosa.",
    "Members": "Membri",
    "Members keep their accounts and lose whatever this group granted them.": "I membri conservano i loro account e perdono ciò che questo gruppo concedeva loro.",
    "Models this group unlocks": "Modelli che questo gruppo sblocca",
    "Permissions this group adds": "Permessi che questo gruppo aggiunge",
    "Quotas": "Quote",
    "Remove": "Rimuovi",
    "Save group": "Salva gruppo",
    "Membership is changed here, and nowhere else.": "L'appartenenza si cambia qui e in nessun altro posto.",
    "already in the baseline": "già nella base",
    "no opinion": "nessuna preferenza",
    "Baseline permissions": "Permessi di base",
    "New group name": "Nome del nuovo gruppo",
    "No groups yet. Everybody gets the baseline above and nothing more.": "Ancora nessun gruppo. Tutti ricevono la base qui sopra e niente di più.",
    "Save baseline": "Salva base",
    "What every signed-in user can do before any group is considered. Turn something off here and grant it through a group to make it opt-in.": "Ciò che ogni utente connesso può fare prima che si consideri qualsiasi gruppo. Disattiva qualcosa qui e concedilo tramite un gruppo per renderlo facoltativo.",
    "quotas": "quote",
    "ComfyUI": "ComfyUI",
    "Default workflow": "Workflow predefinito",
    "Denoise": "Denoise",
    "Height": "Altezza",
    "Memory": "Memoria",
    "Model that reviews": "Modello che revisiona",
    "Negative prompt": "Prompt negativo",
    "Sampler": "Sampler",
    "Scheduler": "Scheduler",
    "Steps": "Passi",
    "Timeout (seconds)": "Timeout (secondi)",
    "Width": "Larghezza",
    "Workflows": "Workflow",
    "A server's tool names and descriptions are sent to the model as instructions, and what it returns is read back as fact. Add servers you trust, the way you would a dependency.": "I nomi e le descrizioni degli strumenti di un server vengono inviati al modello come istruzioni, e ciò che restituisce viene letto come un fatto. Aggiungi server di cui ti fidi, come faresti con una dipendenza.",
    "No servers yet. You will need the URL of an MCP endpoint that speaks streamable HTTP — local ones launched as a subprocess are not supported.": "Ancora nessun server. Ti servirà l'URL di un endpoint MCP che parli HTTP streamable — quelli locali avviati come sottoprocesso non sono supportati.",
    "- Use the GitHub tools for anything about our repositories.": "- Usa gli strumenti di GitHub per qualsiasi cosa riguardi i nostri repository.",
    "All servers": "Tutti i server",
    "Availability": "Disponibilità",
    "Available to everyone": "Disponibile per tutti",
    "Credential": "Credenziale",
    "Discovered at the last refresh. Untick one to withhold it — a tool this server adds later is offered by default.": "Rilevati all'ultimo aggiornamento. Togli la spunta a uno per escluderlo — uno strumento che questo server aggiunge in seguito viene offerto per impostazione predefinita.",
    "Enabled — offered in chats": "Attivo — offerto nelle chat",
    "Endpoint URL": "URL dell'endpoint",
    "GitHub": "GitHub",
    "Groups with access": "Gruppi con accesso",
    "Guidance": "Indicazioni",
    "Header or parameter name": "Nome dell'intestazione o del parametro",
    "How it is sent": "Come viene inviato",
    "Identifier": "Identificatore",
    "Ignored while the server is available to everyone.": "Ignorato finché il server è disponibile per tutti.",
    "May reach private and loopback addresses": "Può raggiungere indirizzi privati e di loopback",
    "Most characters to keep per call": "Numero massimo di caratteri conservati per chiamata",
    "No secret set": "Nessun segreto impostato",
    "Position": "Posizione",
    "Secret": "Segreto",
    "The server": "Il server",
    "The streamable-HTTP endpoint itself, the one that accepts a POST. A server that answers with a redirect to somewhere else will be refused.": "L'endpoint HTTP streamable vero e proprio, quello che accetta un POST. Un server che risponde con un reindirizzamento altrove verrà rifiutato.",
    "Tools it offers": "Strumenti che offre",
    "github": "github",
    "https://mcp.example.com/mcp": "https://mcp.example.com/mcp",
    "All models": "Tutti i modelli",
    "Capabilities": "Capacità",
    "Context length": "Lunghezza del contesto",
    "Default reasoning effort": "Sforzo di ragionamento predefinito",
    "Description": "Descrizione",
    "Display name": "Nome visualizzato",
    "Facts for other models": "Informazioni per gli altri modelli",
    "How many tokens this model can hold, filled in from the endpoint where it says. Leave it empty if you do not know: the context percentage and automatic compaction both stay off rather than working from a guess.": "Quanti token può contenere questo modello, compilato dall'endpoint quando lo indica. Lascia vuoto se non lo sai: la percentuale di contesto e la compattazione automatica restano entrambe disattivate invece di basarsi su un'ipotesi.",
    "Ignored while the model is available to everyone.": "Ignorato finché il modello è disponibile per tutti.",
    "Model image": "Immagine del modello",
    "Never shown to a person. It goes into the list of the other models that a model sees when it is allowed to ask one of them a question, so write what would help it choose: size, what this one is good and bad at, a score you trust. Leave it empty and the description above carries that on its own.": "Mai mostrato a una persona. Finisce nell'elenco degli altri modelli che un modello vede quando può fare una domanda a uno di loro, quindi scrivi ciò che lo aiuterebbe a scegliere: le dimensioni, in cosa questo è bravo e in cosa no, un punteggio di cui ti fidi. Lascialo vuoto e basta la descrizione qui sopra.",
    "PNG, JPEG, WEBP or GIF, under 2 MB. Without one, the model gets a generated badge whose colour is derived from its id.": "PNG, JPEG, WEBP o GIF, sotto i 2 MB. Senza immagine, il modello riceve un badge generato il cui colore deriva dal suo id.",
    "Parameters, quantisation, a benchmark figure, what it is bad at": "Parametri, quantizzazione, un risultato di benchmark, in cosa è scarso",
    "Pinned — shortcut in the chat sidebar": "Fissato — scorciatoia nella barra laterale delle chat",
    "Presentation": "Presentazione",
    "Reasoning": "Ragionamento",
    "Reasoning efforts this model accepts": "Sforzi di ragionamento accettati da questo modello",
    "Remove image": "Rimuovi immagine",
    "Shown instead of the raw id. Empty uses the id.": "Mostrato al posto dell'id grezzo. Se vuoto, si usa l'id.",
    "Uncheck to restrict this model to chosen groups. Administrators always have access.": "Togli la spunta per limitare questo modello ai gruppi scelti. Gli amministratori hanno sempre accesso.",
    "Used by chats on this model that have no prompt of their own. A chat's own prompt overrides this; this overrides the instance prompt.": "Usato dalle chat su questo modello che non hanno un prompt proprio. Il prompt di una chat sostituisce questo; questo sostituisce il prompt dell'istanza.",
    "What is this model good at?": "In cosa è bravo questo modello?",
    "needs tools": "richiede strumenti",
    "unknown": "sconosciuto",
    "All connections": "Tutte le connessioni",
    "Connection": "Connessione",
    "Disable": "Disattiva",
    "Enable": "Attiva",
    "Make public": "Rendi pubblico",
    "Next": "Successivo",
    "Nothing matches that filter.": "Nessun risultato per questo filtro.",
    "Previous": "Precedente",
    "Restrict": "Limita",
    "Search models": "Cerca modelli",
    "Search models…": "Cerca modelli…",
    "Select all": "Seleziona tutto",
    "With selected:": "Con i selezionati:",
    "pinned": "fissato",
    "Agent mode": "Modalità agente",
    "Answering model": "Modello che risponde",
    "Attached files": "File allegati",
    "Built in, and not edited here: each one states what its tool does, so it changes only when the tool does. A custom tool's description is edited on the tool's own page.": "Integrate, e non si modificano qui: ciascuna dice cosa fa il suo strumento, quindi cambia solo quando cambia lo strumento. La descrizione di uno strumento personalizzato si modifica nella pagina dello strumento.",
    "Length": "Lunghezza",
    "No models configured": "Nessun modello configurato",
    "Preamble character cap": "Tetto di caratteri del preambolo",
    "Preview": "Anteprima",
    "Prompt groups": "Gruppi di prompt",
    "Prompts saved.": "Prompt salvati.",
    "Put every prompt back to its built-in wording? Everything you have edited here is lost.": "Riportare ogni prompt alla sua formulazione integrata? Tutto ciò che hai modificato qui andrà perso.",
    "Restore": "Ripristina",
    "Restore all defaults": "Ripristina tutti i predefiniti",
    "Restore defaults": "Ripristina i predefiniti",
    "The whole system message, assembled from what is in the boxes below — including changes you have not saved yet. Your own memories and skills are used, because a preview against invented ones cannot tell you whether it reads well against what is actually there.": "L'intero messaggio di sistema, composto da ciò che c'è nei campi qui sotto — comprese le modifiche che non hai ancora salvato. Vengono usate le tue memorie e abilità, perché un'anteprima basata su esempi inventati non può dirti se si legge bene rispetto a ciò che c'è davvero.",
    "This chat is": "Questa chat è",
    "Tool descriptions": "Descrizioni degli strumenti",
    "Tools offered": "Strumenti offerti",
    "Variables": "Variabili",
    "empty": "vuoto",
    "only in the title request": "solo nella richiesta del titolo",
    "A schedule that comes round faster than its chat can answer would build a backlog for ever. Past this, a run is skipped and says so on the schedule rather than joining the queue.": "Una pianificazione che si ripresenta più in fretta di quanto la sua chat riesca a rispondere accumulerebbe arretrati per sempre. Oltre questo limite, un'esecuzione viene saltata e lo segnala sulla pianificazione invece di mettersi in coda.",
    "Check for due work every": "Controlla il lavoro in scadenza ogni",
    "Fifty schedules due at nine o'clock must not open fifty replies against one endpoint. The rest wait their turn rather than being dropped.": "Cinquanta pianificazioni in scadenza alle nove non devono aprire cinquanta risposte sullo stesso endpoint. Le altre aspettano il loro turno invece di essere scartate.",
    "How often it looks": "Ogni quanto controlla",
    "Let scheduled work run": "Consenti l'esecuzione del lavoro pianificato",
    "Nothing may repeat faster than": "Niente può ripetersi più spesso di",
    "Refused at the point of creation, with the reason. Existing schedules over a lowered limit keep running; only new ones are refused.": "Rifiutata al momento della creazione, con il motivo. Le pianificazioni esistenti oltre un limite abbassato continuano a funzionare; vengono rifiutate solo quelle nuove.",
    "Runs at once": "Esecuzioni contemporanee",
    "Schedule work": "Pianifica lavoro",
    "Scheduled": "Pianificato",
    "Schedules per person": "Pianificazioni per persona",
    "Seconds. A floor on how often one schedule may come round. Raise it if people are setting things to run more often than the work takes.": "Secondi. Un minimo per la frequenza con cui una pianificazione può ripresentarsi. Alzalo se le persone impostano cose da eseguire più spesso di quanto duri il lavoro.",
    "Seconds. This is how late a run can be, not how often anything happens: the finest a schedule can be set to is one minute, so anything under that buys nothing.": "Secondi. È quanto può essere in ritardo un'esecuzione, non quanto spesso succede qualcosa: l'intervallo più fine impostabile per una pianificazione è un minuto, quindi qualunque valore inferiore non serve a nulla.",
    "Turns that may pile up in one chat": "Turni che possono accumularsi in una chat",
    "What it may spend": "Quanto può spendere",
    "A ceiling — a model asking for more gets this.": "Un tetto — un modello che ne chiede di più ottiene questo.",
    "API URL": "URL dell'API",
    "Allow fetching addresses on this machine and this network": "Consenti di recuperare indirizzi su questa macchina e su questa rete",
    "Change only for a self-hosted Firecrawl.": "Da cambiare solo per un Firecrawl self-hosted.",
    "DuckDuckGo region": "Regione DuckDuckGo",
    "Firecrawl": "Firecrawl",
    "Instance URL": "URL dell'istanza",
    "Let a model fetch a page itself": "Lascia che un modello recuperi una pagina da sé",
    "Lets a model look things up while it answers. It is offered as a tool the model chooses to call, so nothing changes for a question that does not need it — and it is only offered to models marked as supporting tools, because sending a tool list to one that does not fails the whole request.": "Permette a un modello di cercare informazioni mentre risponde. È offerto come uno strumento che il modello sceglie di chiamare, quindi nulla cambia per una domanda che non ne ha bisogno — e viene offerto solo ai modelli contrassegnati come compatibili con gli strumenti, perché inviare un elenco di strumenti a uno che non li supporta fa fallire l'intera richiesta.",
    "Link": "Link",
    "Offer web search to models that support tools": "Offri la ricerca web ai modelli che supportano gli strumenti",
    "Only used when SearXNG is the chosen provider. Your own instance, so no third party sees the queries.": "Usato solo quando il fornitore scelto è SearXNG. La tua istanza, quindi nessuna terza parte vede le ricerche.",
    "Provider": "Fornitore",
    "Results per search": "Risultati per ricerca",
    "Safe search": "Ricerca sicura",
    "Saving links": "Salvataggio dei link",
    "SearXNG": "SearXNG",
    "Search settings saved.": "Impostazioni di ricerca salvate.",
    "Try it": "Provalo",
    "http://127.0.0.1:8888": "http://127.0.0.1:8888",
    "https://api.firecrawl.dev": "https://api.firecrawl.dev",
    "mallorn tree": "mallorn",
    "no setup": "nessuna configurazione",
    "wt-wt": "wt-wt",
    "Add": "Aggiungi",
    "Add a suggestion": "Aggiungi un suggerimento",
    "Delete suggestion": "Elimina suggerimento",
    "No suggestions": "Nessun suggerimento",
    "One line under the name, saying what it is for.": "Una riga sotto il nome, che dice a cosa serve.",
    "Order on the screen, lowest first.": "Ordine sullo schermo, prima il più basso.",
    "Prompt": "Prompt",
    "Sent as the first message when the card is clicked.": "Inviato come primo messaggio quando si fa clic sulla scheda.",
    "Sent as the first message. Nothing is added to it, so a prompt that needs material should ask for it.": "Inviato come primo messaggio. Non vi si aggiunge nulla, quindi un prompt che ha bisogno di materiale deve chiederlo.",
    "Show this one": "Mostra questo",
    "Summarise a document": "Riassumi un documento",
    "The heading on the card.": "Il titolo della scheda.",
    "The new-chat screen shows its empty state instead.": "La schermata della nuova chat mostra invece il suo stato vuoto.",
    "What it is for, in one line.": "A cosa serve, in una riga.",
    "below the cut": "oltre il limite",
    "hidden": "nascosto",
    "- Check the weather rather than guessing at it.": "- Controlla il meteo invece di tirare a indovinare.",
    "Accept: application/json": "Accept: application/json",
    "All tools": "Tutti gli strumenti",
    "Arguments": "Argomenti",
    "Body": "Corpo",
    "Dotted; a number indexes a list. Leave empty for the whole document. A path that leads nowhere gives the whole document rather than nothing.": "Separato da punti; un numero indicizza un elenco. Lascia vuoto per l'intero documento. Un percorso che non porta da nessuna parte restituisce l'intero documento invece di niente.",
    "Headers": "Intestazioni",
    "Ignored for GET. Placeholders are escaped for JSON, so a value cannot end the string it sits in and add a field.": "Ignorato per GET. I segnaposto vengono sottoposti a escape per JSON, così un valore non può chiudere la stringa in cui si trova e aggiungere un campo.",
    "Ignored while the tool is available to everyone.": "Ignorato finché lo strumento è disponibile per tutti.",
    "Leave the second unticked unless this tool points at something on your own network. It is what stops a tool being aimed at this server, a router, or a cloud metadata endpoint.": "Lascia la seconda senza spunta a meno che questo strumento non punti a qualcosa sulla tua rete. È ciò che impedisce di puntare uno strumento contro questo server, un router o un endpoint di metadati cloud.",
    "Look up the current weather for a city.": "Consulta il meteo attuale di una città.",
    "Method": "Metodo",
    "Most characters to keep": "Numero massimo di caratteri da conservare",
    "Parameters": "Parametri",
    "Path into the JSON": "Percorso nel JSON",
    "Placeholders are filled from the arguments and escaped, so a value cannot add a path segment or a query of its own. The scheme and host must be written out — they cannot come from an argument.": "I segnaposto vengono compilati dagli argomenti e sottoposti a escape, così un valore non può aggiungere un proprio segmento di percorso o una propria query. Lo schema e l'host vanno scritti per esteso — non possono venire da un argomento.",
    "Read the response as": "Leggi la risposta come",
    "Sent to the model verbatim. This is the whole basis on which it decides whether to call this tool, so say what it does and when it is the right thing to use.": "Inviato al modello alla lettera. È l'unica base su cui decide se chiamare questo strumento, quindi di' cosa fa e quando è la cosa giusta da usare.",
    "Shown in the transcript when the model uses it.": "Mostrato nella trascrizione quando il modello lo usa.",
    "Spent out of the context window on every call. The rest is cut off, and the model is told so.": "Sottratto alla finestra di contesto a ogni chiamata. Il resto viene tagliato e il modello ne viene informato.",
    "The answer": "La risposta",
    "The call": "La chiamata",
    "URL": "URL",
    "Uncheck to restrict this tool to chosen groups. Administrators always have access.": "Togli la spunta per limitare questo strumento ai gruppi scelti. Gli amministratori hanno sempre accesso.",
    "Weather": "Meteo",
    "What it is": "Che cos'è",
    "data.items.0.title": "data.items.0.title",
    "weather": "weather",
    "Custom tools": "Strumenti personalizzati",
    "Search tools": "Cerca strumenti",
    "Search tools…": "Cerca strumenti…",
    "last call failed": "ultima chiamata fallita",
    "%(want)s in %(label)s": "%(want)s in %(label)s",
    "An update has been requested and is waiting for the helper to pick it up. The service restarts when it does.": "È stato richiesto un aggiornamento, in attesa che il servizio di aggiornamento lo prenda in carico. Il servizio si riavvia quando succede.",
    "Applying an update": "Applicazione di un aggiornamento",
    "Automatic updates": "Aggiornamenti automatici",
    "Check every (hours)": "Controlla ogni (ore)",
    "Check for releases on a schedule and install the ones the policy allows — only when nothing is running and nobody has been active for a while, and always after a backup. Off by default.": "Cerca nuove versioni a intervalli regolari e installa quelle consentite dalla politica — solo quando nulla è in esecuzione e nessuno è attivo da un po', e sempre dopo un backup. Disattivato per impostazione predefinita.",
    "Checkout": "Checkout",
    "Commit": "Commit",
    "Every release": "Ogni versione",
    "Every restart ends every open terminal session — a command still running on the far side is cut off. A reply being written is saved with whatever it has.": "Ogni riavvio chiude tutte le sessioni di terminale aperte — un comando ancora in esecuzione sulla macchina remota viene interrotto. Una risposta in fase di scrittura viene salvata con ciò che contiene.",
    "Fixes and features": "Correzioni e funzionalità",
    "Fixes only": "Solo correzioni",
    "Agent specification shared with the LLeMbas CLI: %(have)s here": "Specifica dell'agente condivisa con la CLI di LLeMbas: %(have)s qui",
    "Hold new replies after (minutes)": "Trattieni le nuove risposte dopo (minuti)",
    "Idle for (minutes)": "Inattivo da (minuti)",
    "If it is never idle, new replies wait so the running ones can finish. 0: never hold.": "Se non è mai inattivo, le nuove risposte attendono perché quelle in corso possano finire. 0: non trattenere mai.",
    "Install automatically": "Installa automaticamente",
    "Judged on the newest release, because that is the one installed. A new major version is never installed automatically.": "Valutato sulla versione più recente, perché è quella che viene installata. Una nuova versione principale non viene mai installata automaticamente.",
    "Last checked %(when)s UTC.": "Ultimo controllo %(when)s UTC.",
    "Never": "Mai",
    "New replies are held until it is done.": "Le nuove risposte vengono trattenute finché non ha finito.",
    "Nobody opened a page or sent anything for this long.": "Nessuno ha aperto una pagina o inviato qualcosa per questo tempo.",
    "Nothing known about the remote yet. Check it above.": "Ancora nulla di noto sul repository remoto. Controllalo qui sopra.",
    "Nothing released": "Nessuna versione pubblicata",
    "Nothing to apply": "Niente da applicare",
    "Now": "Ora",
    "Only between": "Solo tra",
    "Replies being written are saved with what they have; open terminals are cut off. A backup is taken first.": "Le risposte in fase di scrittura vengono salvate con ciò che contengono; i terminali aperti vengono interrotti. Prima viene fatto un backup.",
    "Running": "In esecuzione",
    "Server time. Empty: any time.": "Ora del server. Vuoto: a qualsiasi ora.",
    "Still: %(what)s.": "Ancora: %(what)s.",
    "Files of this installation were changed by hand, and updating discards those changes. Nothing here is meant to be edited in place, so this usually means somebody was trying something out on the server.": "Alcuni file di questa installazione sono stati modificati a mano, e l'aggiornamento scarta quelle modifiche. Niente qui è pensato per essere modificato sul posto, quindi di solito significa che qualcuno stava provando qualcosa sul server.",
    "This was not installed from a git checkout — a container image, or a wheel — so there is nothing here to compare or update. Pull a new image instead.": "Questa non è stata installata da un checkout git — ma da un'immagine container o da un wheel — quindi qui non c'è nulla da confrontare o aggiornare. Scarica invece una nuova immagine.",
    "Update now": "Aggiorna ora",
    "Update now?": "Aggiornare ora?",
    "Update to %(label)s when idle": "Aggiorna a %(label)s quando inattivo",
    "Version": "Versione",
    "Waiting to install %(label)s.": "In attesa di installare %(label)s.",
    "Withdraw the request": "Ritira la richiesta",
    "nothing released yet": "ancora nessuna versione pubblicata",
    "uncommitted changes": "modifiche non committate",
    "up to date": "aggiornato",
    "Active": "Attivo",
    "An administrator bypasses every permission and every quota below.": "Un amministratore scavalca tutti i permessi e tutte le quote qui sotto.",
    "Counted from the first of the month, UTC. Recorded for every reply including one that was stopped or failed — an endpoint charges for tokens it generated whether or not anybody wanted them.": "Conteggiato dal primo del mese, UTC. Registrato per ogni risposta, anche per una interrotta o fallita — un endpoint addebita i token che ha generato, che qualcuno li volesse o no.",
    "Changed on the group's own page.": "Si cambia nella pagina del gruppo.",
    "Groups": "Gruppi",
    "Images": "Immagini",
    "In no group. They get the baseline and nothing more.": "In nessun gruppo. Riceve la base e niente di più.",
    "Kind": "Tipo",
    "Last used": "Ultimo utilizzo",
    "Limits in force": "Limiti in vigore",
    "Model access is separate from permissions: a permission says what somebody may do, this says what they may do it with.": "L'accesso ai modelli è separato dai permessi: un permesso dice cosa qualcuno può fare, questo dice con cosa può farlo.",
    "Models they can use": "Modelli che può usare",
    "New password": "Nuova password",
    "None.": "Nessuno.",
    "None. They cannot start a chat at all.": "Nessuno. Non può avviare alcuna chat.",
    "Password and removal": "Password e rimozione",
    "Replies": "Risposte",
    "Reset password": "Reimposta password",
    "Revoke": "Revoca",
    "Revoke this token?": "Revocare questo token?",
    "Role": "Ruolo",
    "Scopes": "Ambiti",
    "The API tokens this account made and the LLeMbas CLIs it signed in. Each acts as this account, with only its scopes. Revoking one deletes it and signs out whatever holds it at once.": "I token API creati da questo account e le LLeMbas CLI con cui ha effettuato l'accesso. Ognuno agisce come questo account, con i soli suoi ambiti. Revocarne uno lo elimina e disconnette subito ciò che lo detiene.",
    "This month": "Questo mese",
    "Tokens": "Token",
    "Tokens and devices": "Token e dispositivi",
    "Turning this off signs them out everywhere at once, rather than waiting for a cookie to expire.": "Disattivarlo disconnette la persona ovunque all'istante, invece di aspettare che scada un cookie.",
    "What this account can do": "Cosa può fare questo account",
    "Whatever holds %(name)s is signed out at once.": "Qualunque cosa detenga %(name)s viene disconnessa all'istante.",
    "device": "dispositivo",
    "linked now": "collegato ora",
    "never": "mai",
    "not granted": "non concesso",
    "personal": "personale",
    "Add an account": "Aggiungi un account",
    "Email": "Email",
    "Password": "Password",
    "Search by name or email…": "Cerca per nome o email…",
    "Search users": "Cerca utenti",
    "Tokens this month": "Token questo mese",
    "Without going through registration — useful when sign-up is closed.": "Senza passare dalla registrazione — utile quando la registrazione è chiusa.",
    "admin": "amministratore",
    "pending": "in attesa",
    "ComfyUI API format": "Formato API di ComfyUI",
    "Lowercase letters, digits, hyphens and underscores. This is what the model writes when it picks this workflow.": "Lettere minuscole, cifre, trattini e trattini bassi. È ciò che il modello scrive quando sceglie questo workflow.",
    "Name the model uses": "Nome usato dal modello",
    "Offer this workflow": "Offri questo workflow",
    "Photographic and slow. Best for people, interiors and product shots at 1024px.": "Fotografico e lento. Ideale per persone, interni e foto di prodotto a 1024px.",
    "Required.": "Obbligatorio.",
    "SDXL, photographic": "SDXL, fotografico",
    "Shown to you, in the list.": "Mostrato a te, nell'elenco.",
    "The placeholders": "I segnaposto",
    "The workflow": "Il workflow",
    "sdxl-photo": "sdxl-photo",
    "All places": "Tutte le posizioni",
    "No directories here.": "Nessuna cartella qui.",
    "Not trusted on the device": "Non attendibile sul dispositivo",
    "Places on this device": "Posizioni su questo dispositivo",
    "The device will not open a session here.": "Il dispositivo non aprirà una sessione qui.",
    "This device offers no directories: its remote roots are empty or missing.": "Questo dispositivo non offre cartelle: le sue radici remote sono vuote o mancanti.",
    "Up a level": "Su di un livello",
    "Sign in": "Accedi",
    "At least 8 characters.": "Almeno 8 caratteri.",
    "Nobody has claimed this instance yet. The first account becomes its administrator.": "Nessuno ha ancora rivendicato questa istanza. Il primo account ne diventa l'amministratore.",
    "Copy code": "Copia codice",
    "Dismiss": "Chiudi",
    "Canvas": "Canvas",
    "Opening…": "Apertura…",
    "Cancel": "Annulla",
    "/ for commands": "/ per i comandi",
    "A temporary chat reads and changes nothing. Keep it to choose another mode.": "Una chat temporanea non legge e non modifica nulla. Mantienila per scegliere un'altra modalità.",
    "Always allowed here": "Sempre consentito qui",
    "Approval mode": "Modalità di approvazione",
    "Ask me about these again": "Chiedimi di nuovo per questi",
    "Attach": "Allega",
    "Choose the directory this chat works in": "Scegli la cartella in cui lavora questa chat",
    "Dictate a message": "Detta un messaggio",
    "Drop to attach": "Rilascia per allegare",
    "Fetch a page and attach its text": "Recupera una pagina e allegane il testo",
    "File": "File",
    "Image": "Immagine",
    "Message": "Messaggio",
    "PDF, text, code": "PDF, testo, codice",
    "Project directory": "Cartella del progetto",
    "Reasoning effort": "Sforzo di ragionamento",
    "Send": "Invia",
    "Sent only to vision models": "Inviato solo ai modelli con visione",
    "Skills": "Abilità",
    "Edit message": "Modifica messaggio",
    "Rewind and send": "Torna indietro e invia",
    "Rewind the conversation": "Riavvolgi la conversazione",
    "editing": "in modifica",
    "Close inspector": "Chiudi ispettore",
    "Request inspector": "Ispettore della richiesta",
    "Last reply": "Ultima risposta",
    "None is being sent.": "Non ne viene inviato nessuno.",
    "None. A model has to be marked as supporting tools, the user needs the permission, and the tool itself has to be turned on.": "Nessuno. Un modello deve essere contrassegnato come compatibile con gli strumenti, l'utente deve avere il permesso e lo strumento stesso deve essere attivato.",
    "Nothing has been answered in this chat yet.": "In questa chat non è ancora stato risposto nulla.",
    "Rebuilt now against the current configuration. This is not a recording of the request that produced the last reply — if a prompt or a setting has changed since, this shows what would be sent today.": "Ricostruito ora in base alla configurazione attuale. Non è una registrazione della richiesta che ha prodotto l'ultima risposta — se da allora è cambiato un prompt o un'impostazione, questo mostra ciò che verrebbe inviato oggi.",
    "Request body": "Corpo della richiesta",
    "System message": "Messaggio di sistema",
    "This chat": "Questa chat",
    "complete": "completato",
    "error": "errore",
    "estimated": "stimato",
    "writing": "in scrittura",
    "Allow runs what is in the box. It is not checked against this chat's rules again — you typed it.": "Consenti esegue ciò che c'è nel campo. Non viene ricontrollato rispetto alle regole di questa chat — l'hai scritto tu.",
    "Change this before it runs": "Modificalo prima che venga eseguito",
    "Something else": "Altro",
    "The model is asking you": "Il modello ti chiede",
    "Why not, and what to do instead": "Perché no, e cosa fare invece",
    "Why not, and what to do instead…": "Perché no, e cosa fare invece…",
    "Your own answer…": "La tua risposta…",
    "A page to read": "Una pagina da leggere",
    "Already in this chat": "Già in questa chat",
    "Fetch this page": "Recupera questa pagina",
    "Background job": "Attività in background",
    "Continue": "Continua",
    "Continue from where it stopped": "Continua da dove si è fermata",
    "Copy message": "Copia messaggio",
    "Discard": "Scarta",
    "Discard this message?": "Scartare questo messaggio?",
    "Edit and retry from here": "Modifica e riprova da qui",
    "Files the device changed are not undone": "I file modificati dal dispositivo non vengono ripristinati",
    "Read this reply aloud": "Leggi ad alta voce questa risposta",
    "Regenerate reply": "Rigenera risposta",
    "Send now": "Invia ora",
    "Thinking": "Ragionamento",
    "Typed in the terminal on the device; this chat shows the same session": "Digitato nel terminale del dispositivo; questa chat mostra la stessa sessione",
    "Written by": "Scritto da",
    "in the terminal": "nel terminale",
    "Choose a model": "Scegli un modello",
    "Context window": "Finestra di contesto",
    "Filter models": "Filtra modelli",
    "Filter models…": "Filtra modelli…",
    "In another data group than this chat (%(group)s). Start a new chat to use them:": "In un gruppo di dati diverso da quello di questa chat (%(group)s). Avvia una nuova chat per usarli:",
    "Loaded": "Caricato",
    "Loading": "Caricamento",
    "No model matches that.": "Nessun modello corrisponde.",
    "Sees images": "Vede le immagini",
    "Carry it out": "Eseguilo",
    "Switches to Edit — commands still ask.": "Passa alla modalità Edit — i comandi chiedono ancora.",
    "What was found": "Cosa è stato trovato",
    "Auto: copy": "Auto: copia",
    "Auto: off": "Auto: niente",
    "Auto: send": "Auto: invia",
    "Close terminal": "Chiudi terminale",
    "Connecting…": "Connessione in corso…",
    "Copy the last command and its output": "Copia l'ultimo comando e il suo output",
    "Put the last command and its output into the message box": "Metti l'ultimo comando e il suo output nella casella del messaggio",
    "Resize the terminal": "Ridimensiona il terminale",
    "Send to chat": "Invia alla chat",
    "Terminal": "Terminale",
    "What to do when a command finishes": "Cosa fare quando un comando termina",
    "What to do with each command you run": "Cosa fare con ogni comando che esegui",
    "the device": "il dispositivo",
    "Carried on after the instance restarted": "Ripresa dopo il riavvio dell'istanza",
    "These are no longer sent to the model; a summary of them goes instead. They are kept here so nothing is lost.": "Questi non vengono più inviati al modello; al loro posto va un riassunto. Sono conservati qui perché nulla vada perso.",
    "No output.": "Nessun output.",
    "Nothing was found.": "Non è stato trovato nulla.",
    "Show the whole change": "Mostra l'intera modifica",
    "The generated image": "L'immagine generata",
    "edited by you": "modificato da te",
    "failed": "fallito",
    "Compacted": "Compattato",
    "Earlier turns are summarised. They are still in the transcript; they just stop being sent.": "I turni precedenti sono riassunti. Sono ancora nella trascrizione; semplicemente smettono di essere inviati.",
    "In the window now": "Nella finestra ora",
    "Of which sent": "Di cui inviati",
    "Of which written": "Di cui scritti",
    "Spent in total": "Speso in totale",
    "Window size": "Dimensione della finestra",
    "Chat": "Chat",
    "Chat settings": "Impostazioni della chat",
    "Compact": "Compatta",
    "Inspect this chat": "Ispeziona questa chat",
    "Keep this chat": "Mantieni questa chat",
    "Leave a field empty to let the provider decide. Values outside the allowed range are ignored rather than clamped.": "Lascia un campo vuoto per lasciar decidere il fornitore. I valori fuori dall'intervallo consentito vengono ignorati invece che riportati nei limiti.",
    "Makes it an ordinary chat that can save. Otherwise it is deleted %(after)s.": "La rende una chat normale che può salvare. Altrimenti viene eliminata %(after)s.",
    "Max tokens": "Token max",
    "No models available": "Nessun modello disponibile",
    "Open a shell on %(device)s": "Apri una shell su %(device)s",
    "Rename chat": "Rinomina chat",
    "Start a temporary chat: not listed, saves nothing, and deleted %(after)s.": "Avvia una chat temporanea: non elencata, non salva nulla, ed eliminata %(after)s.",
    "Starting a temporary chat. Click to go back to a normal one.": "Avvio di una chat temporanea. Fai clic per tornare a una normale.",
    "Summarise the earlier turns so they stop costing context": "Riassumi i turni precedenti perché smettano di consumare contesto",
    "Temperature": "Temperatura",
    "Temporary chat": "Chat temporanea",
    "Temporary · read-only": "Temporanea · sola lettura",
    "Top-p": "Top-p",
    "What would you ask?": "Cosa vorresti chiedere?",
    "Windows": "Finestre",
    "device missing": "dispositivo mancante",
    "A program on another machine is asking to use this instance as you.": "Un programma su un'altra macchina chiede di usare questa istanza a tuo nome.",
    "Approve": "Approva",
    "Asked from": "Richiesto da",
    "Back to your settings": "Torna alle tue impostazioni",
    "Deny": "Nega",
    "Device": "Dispositivo",
    "It may": "Può",
    "Machine": "Macchina",
    "Program": "Programma",
    "Sign in a device": "Fai accedere un dispositivo",
    "That code is not waiting for anybody. It may have expired — codes last ten minutes — or been used already.": "Quel codice non è atteso da nessuno. Potrebbe essere scaduto — i codici durano dieci minuti — o essere già stato usato.",
    "The code the device shows": "Il codice mostrato dal dispositivo",
    "Your account may not sign devices in. Ask an administrator for the “Use the API” permission.": "Il tuo account non può far accedere dispositivi. Chiedi a un amministratore il permesso “Usare l'API”.",
    "A folder inside another inherits its system prompt where it has none of its own.": "Una cartella dentro un'altra ne eredita il prompt di sistema quando non ne ha uno proprio.",
    "A folder set to one kind shows on only that side of the sidebar's switch, and opens the new-chat screen already on that fork.": "Una cartella impostata su un tipo compare solo da quel lato dell'interruttore della barra laterale, e apre la schermata della nuova chat già su quel ramo.",
    "Agent chat": "Chat agente",
    "Folder name": "Nome della cartella",
    "For you, not for any model. It is never sent anywhere.": "Per te, non per un modello. Non viene mai inviato da nessuna parte.",
    "Inside": "Dentro",
    "Leave empty to fall through to the model's prompt, then the instance's.": "Lascia vuoto per ricadere sul prompt del modello, poi su quello dell'istanza.",
    "No opinion": "Nessuna preferenza",
    "Nothing — a folder at the top": "Niente — una cartella al primo livello",
    "Precedence, not concatenation: chat, then folder, then model, then instance. The most specific one wins outright.": "Precedenza, non concatenazione: chat, poi cartella, poi modello, poi istanza. Vince del tutto il più specifico.",
    "Starting values: copied onto a chat when it is created, and the chat's own from then on. Anything chosen on the new-chat screen wins over these.": "Valori iniziali, copiati in una chat quando viene creata e poi suoi. Qualunque cosa scelta nella schermata della nuova chat prevale su questi.",
    "Used by every chat in this folder, and by folders nested inside it, unless the chat has a prompt of its own. Read each time a reply is built rather than copied when a chat is made, so editing this reaches the chats already here.": "Usato da ogni chat in questa cartella, e dalle cartelle annidate al suo interno, a meno che la chat non abbia un prompt proprio. Letto ogni volta che si costruisce una risposta invece che copiato quando si crea una chat, quindi modificarlo raggiunge anche le chat già presenti.",
    "What a new chat starts as": "Come inizia una nuova chat",
    "What this folder is for.": "A cosa serve questa cartella.",
    "Library": "Libreria",
    "Try again": "Riprova",
    "Delete chat": "Elimina chat",
    "New reply": "Nuova risposta",
    "Delete folder": "Elimina cartella",
    "Empty": "Vuota",
    "Folder settings": "Impostazioni della cartella",
    "New chat here": "Nuova chat qui",
    "New chat in this folder": "Nuova chat in questa cartella",
    "Rename folder": "Rinomina cartella",
    "New folder": "Nuova cartella",
    "Close sidebar": "Chiudi barra laterale",
    "Toggle sidebar": "Mostra o nascondi la barra laterale",
    "Which chats to show": "Quali chat mostrare",
    "Endpoint default": "Predefinito dell'endpoint",
    "Admin settings": "Impostazioni di amministrazione",
    "Chats": "Chat",
    "Install as an app": "Installa come app",
    "Sign out": "Esci",
    "At": "Alle",
    "Check whether the build is passing and summarise anything that broke since last week.": "Controlla se la build passa e riassumi tutto ciò che si è rotto dalla settimana scorsa.",
    "Days of the month, if you want it narrower. Optional.": "Giorni del mese, se vuoi restringere. Facoltativo.",
    "Every so often": "A intervalli",
    "Leave all of them unticked for every day.": "Lasciali tutti senza spunta per ogni giorno.",
    "Monday build check": "Controllo della build del lunedì",
    "Number of runs. Leave it at 0 to keep going until you stop it.": "Numero di esecuzioni. Lascia 0 per continuare finché non la fermi.",
    "On particular days": "In giorni particolari",
    "On these days": "In questi giorni",
    "Once": "Una volta",
    "One or more times, separated by commas. These are wall-clock times: 09:00 stays 09:00 when the clocks change.": "Uno o più orari, separati da virgole. Sono orari dell'orologio locale: 09:00 resta 09:00 al cambio dell'ora.",
    "Only on these dates": "Solo in queste date",
    "Optional. Nothing runs after this date.": "Facoltativo. Dopo questa data non viene eseguito nulla.",
    "Or stop on": "Oppure fermati il",
    "Repeat every": "Ripeti ogni",
    "Starting": "A partire dal",
    "Stop after": "Fermati dopo",
    "What should happen": "Cosa deve succedere",
    "What this appears as in the list.": "Come appare nell'elenco.",
    "Written for a model that will read it with no conversation around it, so say the whole thing. Nobody will be there to answer a question about it.": "Scritto per un modello che lo leggerà senza alcuna conversazione intorno, quindi di' tutto. Non ci sarà nessuno a rispondere a una domanda in merito.",
    "Run it now without using up the next scheduled run": "Eseguila ora senza consumare la prossima esecuzione pianificata",
    "This chat belonged to a schedule that has been removed. It is kept as a record of what was done.": "Questa chat apparteneva a una pianificazione che è stata rimossa. Viene conservata come traccia di ciò che è stato fatto.",
    "Nothing scheduled": "Niente di pianificato",
    "Set something to run later — a daily summary, a check every Monday morning, a reminder in an hour.": "Imposta qualcosa da eseguire più tardi — un riepilogo giornaliero, un controllo ogni lunedì mattina, un promemoria tra un'ora.",
    "Work that runs on its own, whether or not you are here. Each one has its own chat, and replies into it every time it comes round.": "Lavoro che si esegue da solo, che tu ci sia o no. Ognuna ha la propria chat e vi risponde ogni volta che si ripresenta.",
    "files a report": "archivia un report",
    "set up for you": "impostata per te",
    "Every Monday morning, check whether the build is passing and write me a report.": "Ogni lunedì mattina, controlla se la build passa e scrivimi un report.",
    "Say it in your own words": "Dillo con parole tue",
    "%(name)s loses access at once, and has to log in again.": "%(name)s perde subito l'accesso e deve accedere di nuovo.",
    "A group of your own, for keeping one provider away from the rest of your data. Nobody else can see it.": "Un gruppo tutto tuo, per tenere un fornitore lontano dal resto dei tuoi dati. Nessun altro può vederlo.",
    "A register, not a character: how answers sound, never what they say.": "Un registro, non un personaggio: come suonano le risposte, mai cosa dicono.",
    "A reply, a filed report or a scheduled run arriving while you are looking at something else. In the page always; from the browser as well if you allow it here.": "Una risposta, un report archiviato o un'esecuzione pianificata che arriva mentre stai guardando altro. Sempre nella pagina; anche dal browser se lo consenti qui.",
    "API tokens": "Token API",
    "Add one": "Aggiungine uno",
    "Available to you": "Disponibili per te",
    "Change password": "Cambia password",
    "Checking what this browser allows…": "Verifica di cosa consente questo browser…",
    "Confirm new password": "Conferma la nuova password",
    "Connect a machine": "Collega una macchina",
    "Create": "Crea",
    "Current password": "Password attuale",
    "Custom instructions": "Istruzioni personalizzate",
    "Data": "Dati",
    "Default": "Predefinito",
    "Default model": "Modello predefinito",
    "Delete all chats": "Elimina tutte le chat",
    "Delete all chats?": "Eliminare tutte le chat?",
    "Delete this": "Elimina questo",
    "Delete your own data and begin again. None of this can be undone, and nothing here touches anybody else's data. Your account, password and settings stay as they are.": "Elimina i tuoi dati e ricomincia. Niente di tutto questo può essere annullato, e niente qui tocca i dati di altri. Il tuo account, la password e le impostazioni restano come sono.",
    "Dictation": "Dettatura",
    "Every chat you own — archived, temporary and scheduled ones too — with its files, and your folders. A schedule that posts into a chat stops, since its chat is gone.": "Ogni chat di tua proprietà — comprese quelle archiviate, temporanee e pianificate — con i suoi file, e le tue cartelle. Una pianificazione che pubblica in una chat si ferma, perché la sua chat non c'è più.",
    "Expires": "Scade",
    "Follow the instance (%(group)s)": "Segui l'istanza (%(group)s)",
    "For a script or a program of your own: send one as Authorization: Bearer to /v1 on this instance, an OpenAI-compatible API over your models. The value is shown once, when it is made.": "Per uno script o un programma tuo: invialo come Authorization: Bearer a /v1 su questa istanza, un'API compatibile con OpenAI sopra i tuoi modelli. Il valore viene mostrato una sola volta, quando viene creato.",
    "Forget": "Dimentica",
    "Forget everything models remember": "Dimentica tutto ciò che i modelli ricordano",
    "Forget everything?": "Dimenticare tutto?",
    "Forget this": "Dimentica questo",
    "Forget this?": "Dimenticare questo?",
    "Full reset": "Ripristino completo",
    "How you want to be helped, and in what voice. It goes to every model after the system prompt, here and in the LLeMbas CLI signed in as you. Leave both empty to send nothing.": "Come vuoi essere aiutato, e con quale voce. Va a ogni modello dopo il prompt di sistema, qui e nella LLeMbas CLI connessa a tuo nome. Lascia vuoti entrambi per non inviare nulla.",
    "In 30 days": "Tra 30 giorni",
    "In 90 days": "Tra 90 giorni",
    "In a year": "Tra un anno",
    "In my own words": "Con parole mie",
    "In the order an administrator arranged them.": "Nell'ordine scelto da un amministratore.",
    "Install the LLeMbas CLI on it:": "Installa la LLeMbas CLI sulla macchina:",
    "Installing needs a secure connection — HTTPS with a certificate this device trusts, or localhost — and some browsers never offer it. On iOS, use Share → Add to Home Screen.": "L'installazione richiede una connessione sicura — HTTPS con un certificato di cui questo dispositivo si fida, oppure localhost — e alcuni browser non la offrono mai. Su iOS, usa Condividi → Aggiungi alla schermata Home.",
    "It dials out to this instance; nothing on your machine listens. It decides which directories and modes remote work may use, whatever is asked here.": "È lei a collegarsi a questa istanza; sulla tua macchina non resta in ascolto nulla. Decide lei quali cartelle e modalità può usare il lavoro remoto, qualunque cosa venga chiesta qui.",
    "Kept per browser, because the permission is. Nothing is shown while you are looking at the page — the toast is there for that.": "Conservato per browser, perché lo è anche il permesso. Mentre stai guardando la pagina non viene mostrato nulla — per quello c'è la notifica nella pagina.",
    "Leave empty to use the instance default.": "Lascia vuoto per usare il predefinito dell'istanza.",
    "Make a token": "Crea un token",
    "No models are available to you yet.": "Non hai ancora modelli disponibili.",
    "Nothing to delete.": "Niente da eliminare.",
    "Nothing yet. A model with the memory tool adds to this when you tell it something worth keeping.": "Ancora niente. Un modello con lo strumento memoria aggiunge qualcosa qui quando gli dici qualcosa che vale la pena ricordare.",
    "Notifications": "Notifiche",
    "Only replies that arrive while you are looking at the chat.": "Solo le risposte che arrivano mentre stai guardando la chat.",
    "Overrides what the administrator chose, for you only.": "Sostituisce la scelta dell'amministratore, solo per te.",
    "Personality": "Personalità",
    "Prefers metric units and a 24-hour clock.": "Preferisce le unità metriche e l'orologio a 24 ore.",
    "RESET": "ELIMINA",
    "Read each reply aloud as it finishes": "Leggi ad alta voce ogni risposta appena termina",
    "Reading replies aloud": "Lettura ad alta voce delle risposte",
    "Reads: %(group)s": "Legge: %(group)s",
    "Remember": "Ricorda",
    "Runs in its own window, without browser chrome. Everything still comes from your server — there is no offline mode beyond a page saying so.": "Si apre in una finestra propria, senza l'interfaccia del browser. Tutto arriva comunque dal tuo server — non c'è una modalità offline, a parte una pagina che lo dice.",
    "Save audio preferences": "Salva le preferenze audio",
    "Saved to this browser and to your account, so it follows you.": "Salvato in questo browser e nel tuo account, così ti segue.",
    "Session": "Sessione",
    "Set by the administrator. Changing it for yourself needs the permission to manage your own data groups.": "Impostato dall'amministratore. Cambiarlo per te richiede il permesso di gestire i tuoi gruppi di dati.",
    "Settings sections": "Sezioni delle impostazioni",
    "Sign a device in": "Fai accedere un dispositivo",
    "Sign it in to this instance, and approve the code it shows here:": "Fallo accedere a questa istanza e approva qui il codice che mostra:",
    "Sign this device out?": "Disconnettere questo dispositivo?",
    "Something worth remembering": "Qualcosa che vale la pena ricordare",
    "Start over": "Ricomincia da capo",
    "Start over completely?": "Ricominciare completamente da capo?",
    "That is not a timezone this server knows about.": "Questo non è un fuso orario che il server conosce.",
    "The code the device shows. You see what it asks for before anything is approved.": "Il codice mostrato dal dispositivo. Vedi cosa chiede prima che venga approvato qualsiasi cosa.",
    "The interface only. Models answer in the language you write to them in, whatever this says.": "Solo l'interfaccia. I modelli rispondono nella lingua in cui scrivi loro, qualunque cosa dica questa impostazione.",
    "The microphone needs HTTPS or localhost — browsers do not grant it over plain HTTP.": "Il microfono richiede HTTPS o localhost — i browser non lo concedono su HTTP semplice.",
    "Theme": "Tema",
    "This deletes %(what)s. It cannot be undone.": "Questo elimina %(what)s. Non si può annullare.",
    "Timezone": "Fuso orario",
    "To run agent chats on it from here, allow it in its config (~/.config/lembas/config.yaml) and start the service:": "Per eseguirci chat agente da qui, consentilo nella sua configurazione (~/.config/lembas/config.yaml) e avvia il servizio:",
    "Turn on notifications": "Attiva le notifiche",
    "Type %(word)s to confirm": "Scrivi %(word)s per confermare",
    "Use the instance default": "Usa il predefinito dell'istanza",
    "Used when the personality is “In my own words”.": "Usato quando la personalità è “Con parole mie”.",
    "Voice": "Voce",
    "What a new chat starts with. Existing chats keep their model.": "Con cosa inizia una nuova chat. Le chat esistenti mantengono il loro modello.",
    "What should a model know about you, and how should it answer?": "Cosa dovrebbe sapere un modello di te, e come dovrebbe rispondere?",
    "What this memory says": "Cosa dice questa memoria",
    "What time a model is told it is, and the zone anything you schedule runs in. Leave it unset to follow the server.": "Che ora viene detta a un modello, e il fuso in cui viene eseguito tutto ciò che pianifichi. Lascialo non impostato per seguire il server.",
    "What you can do": "Cosa puoi fare",
    "What you see the interface in. Saved to your account rather than to this browser, so it follows you — and it overrides whatever the instance is set to.": "La lingua in cui vedi l'interfaccia. Salvata nel tuo account invece che in questo browser, così ti segue — e prevale su qualunque impostazione dell'istanza.",
    "Which group each connection reads": "Quale gruppo legge ogni connessione",
    "Your choice applies to you alone. Following the instance keeps up with whatever the administrator sets. Moving a connection moves no data: from then on it reads the other group, and your chats on it that were started in the old group can no longer use it.": "La tua scelta vale solo per te. Seguire l'istanza si adegua a ciò che imposta l'amministratore. Spostare una connessione non sposta alcun dato: da quel momento legge l'altro gruppo, e le tue chat su di essa iniziate nel vecchio gruppo non possono più usarla.",
    "Your data groups": "I tuoi gruppi di dati",
    "Your memories, and what each model has made of you — the two lists on the Memory tab.": "Le tue memorie, e ciò che ogni modello ha capito di te — i due elenchi nella scheda Memoria.",
    "Your own words": "Parole tue",
    "Your password": "La tua password",
    "Your settings": "Le tue impostazioni",
    "Your timezone": "Il tuo fuso orario",
    "chats": "chat",
    "expired": "scaduto",
    "expires %(when)s": "scade il %(when)s",
    "folders": "cartelle",
    "last used %(when)s": "ultimo utilizzo %(when)s",
    "memories": "memorie",
    "messages": "messaggi",
    "never used": "mai usato",
    "nothing": "niente",
    "remembered": "ricordato",
    "revoked": "revocato",
    "schedules": "pianificazioni",
    "yours": "tuo",
    "Copy it now. It is shown this once and cannot be shown again; if it is lost, revoke it and make another.": "Copialo ora. Viene mostrato solo questa volta e non potrà essere mostrato di nuovo; se va perso, revocalo e creane un altro.",
    "Done": "Fatto",
    "Send it as Authorization: Bearer … to /v1 on this instance.": "Invialo come Authorization: Bearer … a /v1 su questa istanza.",
    "Token": "Token",
    "Your new token": "Il tuo nuovo token",
    "No expiry": "Nessuna scadenza",
    "A panel beside an agent chat holding an interactive shell on the linked device, when the device allows it (remote.terminal: true). What somebody types there is theirs: the modes govern the model, not the person at the keyboard. The model cannot see the panel; sending it something is a button they press.": "Un pannello accanto a una chat agente con una shell interattiva sul dispositivo collegato, se il dispositivo lo consente (remote.terminal: true). Ciò che qualcuno vi digita è suo: le modalità governano il modello, non la persona alla tastiera. Il modello non vede il pannello; inviargli qualcosa è un pulsante da premere.",
    "An agent chat runs on a linked LLeMbas CLI: the CLI on somebody's machine does the work, under its own limits (its remote: roots and modes), and this instance shows it and passes on what is typed here. Nothing runs on this server. What you decide here is whether the feature exists, how long an approval waits, and the terminal panel.": "Una chat agente gira su un LLeMbas CLI collegato: il lavoro lo fa il CLI sul computer di qualcuno, entro i propri limiti (le sue radici remote: e le sue modalità), e questa istanza lo mostra e gli passa ciò che viene scritto qui. Su questo server non gira nulla. Qui si decide se la funzione esiste, quanto attende un'approvazione e il pannello del terminale.",
    "People also need the permission “%(permission)s”.": "Serve anche il permesso «%(permission)s».",
    "Shells open right now: %(n)s": "Shell aperte ora: %(n)s",
    "This device's LLeMbas CLI is too old to list its directories. Type the path below.": "Il LLeMbas CLI di questo dispositivo è troppo vecchio per elencare le sue cartelle. Scrivi il percorso qui sotto.",
}

# --- 2.2.0: the strings added in 2.2.0 ---------------------------------------------------------
MESSAGES.update(
    {
        "1 model": "1 modello",
        "%(n)s models": "modelli: %(n)s",
        "Test & refresh": "Prova e aggiorna",
        "Currently <code>%(masked)s</code>. Leave the dots alone to keep it, or clear the field to remove the key entirely.": "Attualmente <code>%(masked)s</code>. Lascia i puntini come sono per conservarla, o svuota il campo per rimuovere del tutto la chiave.",
        "No key is stored for this endpoint.": "Nessuna chiave memorizzata per questo endpoint.",
        "Only used by image generation's Preserve VRAM, to free this endpoint's memory while ComfyUI works. llama-swap answers <code>GET /unload</code>. Leave it empty for anything on another machine — its memory is not the memory being freed, and it would be an unexplained request.": "Usato solo dall'opzione Preserva VRAM della generazione di immagini, per liberare la memoria di questo endpoint mentre lavora ComfyUI. llama-swap risponde a <code>GET /unload</code>. Lascialo vuoto per qualsiasi cosa su un'altra macchina — la sua memoria non è quella che viene liberata, e sarebbe una richiesta inspiegabile.",
        "One <code>Name: value</code> per line, sent with every request to this endpoint. OpenRouter reads <code>HTTP-Referer</code> and <code>X-Title</code> and attributes your usage with them. Leave it empty unless an endpoint has asked for something.": "Una riga <code>Name: value</code> per riga, inviata con ogni richiesta a questo endpoint. OpenRouter legge <code>HTTP-Referer</code> e <code>X-Title</code> e con questi attribuisce il tuo consumo. Lascia vuoto a meno che un endpoint non abbia chiesto qualcosa.",
        "Last checked %(when)s UTC": "Ultimo controllo %(when)s UTC",
        "Never checked": "Mai controllata",
        "Delete the connection “%(name)s”? Existing chats keep their history.": "Eliminare la connessione “%(name)s”? Le chat esistenti conservano la loro cronologia.",
        "Groups & permissions": "Gruppi e permessi",
        "1 tool": "1 strumento",
        "%(n)s tools": "strumenti: %(n)s",
        "Edit": "Modifica",
        "Put the built-in wording back in this box? Your edit is lost, but nothing is saved until you press Save settings.": "Rimettere in questo campo il testo predefinito? La tua modifica va persa, ma non viene salvato nulla finché non premi Salva le impostazioni.",
        "— only appears when %(names)s has something in it.": "— compare solo quando %(names)s contiene qualcosa.",
        "Leave the box empty to leave this out of the prompt entirely.": "Lascia il campo vuoto per togliere del tutto questa parte dal prompt.",
        "The preamble is %(chars)s characters and the cap is %(limit)s. Everything past the cap is cut off before it reaches the model.": "Il preambolo è di %(chars)s caratteri e il tetto è %(limit)s. Tutto ciò che supera il tetto viene tagliato prima di arrivare al modello.",
        "%(chars)s of %(limit)s characters before the authored prompt.": "%(chars)s di %(limit)s caratteri prima del prompt scritto.",
        "The instance prompt is shown below the line; a model or chat prompt would replace it, never stack with it.": "Il prompt dell'istanza è mostrato sotto la linea; un prompt del modello o della chat lo sostituirebbe, senza mai sommarsi a esso.",
        "No instance prompt is set, so nothing follows the preamble.": "Non è impostato alcun prompt dell'istanza, quindi dopo il preambolo non segue nulla.",
        "%(name)s answered.": "%(name)s ha risposto.",
        "People also need the permission “%(permission)s” and a linked LLeMbas CLI (Settings → Devices).": "Le persone hanno bisogno anche del permesso “%(permission)s” e di una LLeMbas CLI collegata (Impostazioni → Dispositivi).",
        "Seconds with nobody watching <em>and</em> nothing typed. Closing the panel does not end the session — a build carries on and is still there on the way back — so this is what eventually ends one.": "Secondi in cui nessuno guarda <em>e</em> nulla viene scritto. Chiudere il pannello non termina la sessione — una build continua ed è ancora lì al ritorno — quindi è questo che alla fine la termina.",
        "<strong>Asking another model a question uses the same switch and the same allowance below</strong>, because it costs the same thing: one reply setting another reply going. Which people may do it is a separate permission — <strong>%(permission)s</strong> — and which models may is a switch on each model's own page.": "<strong>Fare una domanda a un altro modello usa lo stesso interruttore e la stessa quota qui sotto</strong>, perché costa la stessa cosa: una risposta che ne avvia un'altra. Chi può farlo è un permesso a parte — <strong>%(permission)s</strong> — e quali modelli possono farlo è un interruttore nella pagina di ciascun modello.",
        'People also need the <strong>%(permission)s</strong> permission, and the model needs the <strong>%(capability)s</strong> capability. Off by default: a reply that spawns subagents spends model time multiplicatively, and on one local endpoint four at once is four times the queue rather than four times the speed.': 'Le persone hanno bisogno anche del permesso <strong>%(permission)s</strong>, e il modello della capacità <strong>%(capability)s</strong>. Disattivato per impostazione predefinita: una risposta che genera sottoagenti consuma tempo di modello in modo moltiplicativo, e su un solo endpoint locale quattro alla volta sono quattro volte la coda, non quattro volte la velocità.',
        'Seconds. Past it the subagent is <em>stopped</em>, not abandoned: what it had written is kept and handed back with a note saying it is partial.': 'Secondi. Oltre questo limite lo sottoagente viene <em>fermato</em>, non abbandonato: ciò che aveva scritto viene conservato e restituito con una nota che dice che è parziale.',
        "Add and load models": "Aggiungi e carica i modelli",
        "Extraction and search": "Estrazione e ricerca",
        "One extension per line, <code>.env</code> or <code>env</code>. Only needed to pick a media type — whether the bytes decode as text is what actually decides, so an unlisted extension already works.": "Un'estensione per riga, <code>.env</code> o <code>env</code>. Serve solo a scegliere un tipo di media — a decidere davvero è se i byte si decodificano come testo, quindi anche un'estensione non elencata funziona già.",
        "Keyword search finds a document that uses your words. This finds one that means the same thing — <em>\"how do I get in\"</em> reaching a note about passwords. Both run and the two rankings are fused, so nothing that keyword search found is lost.": "La ricerca per parole chiave trova un documento che usa le tue parole. Questa ne trova uno che significa la stessa cosa — <em>\"come entro\"</em> che arriva a una nota sulle password. Vengono eseguite entrambe e le due classifiche si fondono, quindi non si perde nulla di ciò che ha trovato la ricerca per parole chiave.",
        "No model is marked as producing embeddings. Tick <strong>%(capability)s</strong> on one under <a href=\"/admin/models\">Models</a> — usually a small dedicated model such as <code>nomic-embed-text</code> or <code>bge-m3</code>, not a chat model.": "Nessun modello è segnato come produttore di embedding. Spunta <strong>%(capability)s</strong> su uno di essi in <a href=\"/admin/models\">Modelli</a> — di solito un piccolo modello dedicato come <code>nomic-embed-text</code> o <code>bge-m3</code>, non un modello di chat.",
        "<code>%(model)s</code> is selected but is not available — its model or its connection has gone, or it is no longer marked for embeddings. Search has fallen back to keywords.": "<code>%(model)s</code> è selezionato ma non è disponibile — il suo modello o la sua connessione non ci sono più, o non è più segnato per gli embedding. La ricerca è tornata alle parole chiave.",
        "<strong>%(none)s</strong> is not a degraded mode: it is the keyword search this has always had, with nothing stored and nothing sent anywhere. Changing the model changes what a vector means, so anything already indexed is ignored until it is rebuilt.": "<strong>%(none)s</strong> non è una modalità ridotta: è la ricerca per parole chiave che c'è sempre stata, senza memorizzare nulla e senza inviare nulla da nessuna parte. Cambiare il modello cambia il significato di un vettore, quindi tutto ciò che è già indicizzato viene ignorato finché non viene ricostruito.",
        "Instance mode": "Modalità dell'istanza",
        "What this instance is": "Cos'è questa istanza",
        "Full": "Completa",
        "API only": "Solo API",
        "This is the interface only. Models answer in whatever language you write to them in, which is a line you can edit under <a href=\"/admin/prompts\">Prompts</a>.": "Riguarda solo l'interfaccia. I modelli rispondono nella lingua in cui scrivi loro, ed è una riga che puoi modificare in <a href=\"/admin/prompts\">Prompt</a>.",
        "Percent of the model's context length. <code>0</code> turns automatic compaction off; the button in each chat still works. Nothing happens for a model whose context length is unset under <a href=\"/admin/models\">Models</a> — that is \"unknown\", not \"small\", and this will not act on a number nobody supplied. The wording of the summary is under <a href=\"/admin/prompts\">Prompts</a>.": "Percentuale della lunghezza del contesto del modello. <code>0</code> disattiva la compattazione automatica; il pulsante in ogni chat funziona comunque. Non succede nulla per un modello la cui lunghezza del contesto non è impostata in <a href=\"/admin/models\">Modelli</a> — significa \"sconosciuta\", non \"piccola\", e qui non si agisce su un numero che nessuno ha fornito. Il testo del riassunto è in <a href=\"/admin/prompts\">Prompt</a>.",
        "All groups": "Tutti i gruppi",
        "A group only ever <em>adds</em>. Anything already in the baseline is shown below as such, so a tick here that changes nothing looks like one.": "Un gruppo può solo <em>aggiungere</em>. Tutto ciò che è già nella base è indicato qui sotto come tale, così una spunta che non cambia nulla lo dà a vedere.",
        "Resolved across a person's groups by <strong>maximum</strong> — the union rule applied to numbers, so a second group can only grant more.": "Risolto tra i gruppi di una persona con il <strong>massimo</strong> — la regola dell'unione applicata ai numeri, così un secondo gruppo può solo concedere di più.",
        "<strong>Leave a box empty</strong> for “no opinion”, and use <strong>0</strong> for “no limit”, which beats any number another group sets. Administrators are unlimited whatever is here.": "<strong>Lascia vuoto un campo</strong> per “nessuna preferenza”, e usa <strong>0</strong> per “nessun limite”, che batte qualsiasi numero impostato da un altro gruppo. Gli amministratori non hanno limiti, qualunque cosa ci sia qui.",
        "Delete %(name)s? Its members keep their accounts.": "Eliminare %(name)s? I suoi membri conservano i loro account.",
        "Delete this group": "Elimina questo gruppo",
        "Permissions are a <strong>union</strong>: everyone starts with the baseline below, and each group they belong to can add more. A group never takes something away, so being in a second group can only widen what someone can do — which is what keeps “why can this person not do X?” answerable without simulating every group they are in. Administrators bypass all of it.": "I permessi sono un'<strong>unione</strong>: tutti partono dalla base qui sotto, e ogni gruppo di cui fanno parte può aggiungerne altri. Un gruppo non toglie mai nulla, quindi far parte di un secondo gruppo può solo ampliare ciò che una persona può fare — ed è questo che permette di rispondere a “perché questa persona non può fare X?” senza simulare ogni gruppo in cui si trova. Gli amministratori scavalcano tutto questo.",
        "1 member": "1 membro",
        "%(n)s members": "membri: %(n)s",
        "+1 permission": "+1 permesso",
        "+%(n)s permissions": "permessi: +%(n)s",
        "Create group": "Crea gruppo",
        "Currently <code>%(masked)s</code>. Leave the dots alone to keep it, or clear the field to remove it.": "Attualmente <code>%(masked)s</code>. Lascia i puntini come sono per conservarla, o svuota il campo per rimuoverla.",
        "Remote servers speaking the Model Context Protocol over HTTP. Their tools are offered beside the built-in ones to models marked <strong>%(mcp)s</strong>. The list of tools is discovered and cached — press <strong>%(button)s</strong> after adding one, and again whenever the server changes.": "Server remoti che parlano il Model Context Protocol su HTTP. I loro strumenti vengono offerti accanto a quelli integrati ai modelli segnati <strong>%(mcp)s</strong>. L'elenco degli strumenti viene rilevato e messo in cache — premi <strong>%(button)s</strong> dopo averne aggiunto uno, e di nuovo ogni volta che il server cambia.",
        "Add a server": "Aggiungi un server",
        "New server": "Nuovo server",
        "New MCP server": "Nuovo server MCP",
        "Last contacted unsuccessfully: %(error)s": "Ultimo contatto non riuscito: %(error)s",
        "Prefixed onto every tool name this server offers, so that two servers both exposing <code>search</code> do not collide.": "Anteposto al nome di ogni strumento offerto da questo server, così due server che espongono entrambi <code>search</code> non si scontrano.",
        "One <code>Name: value</code> per line.": "Una riga <code>Name: value</code> per riga.",
        "Encrypted at rest and never shown again.": "Cifrato a riposo e mai più mostrato.",
        "%(name)s on the server": "%(name)s sul server",
        "Nothing discovered yet. Save, then press <strong>%(button)s</strong> on the <a href=\"/admin/mcp\">list</a>.": "Ancora nulla rilevato. Salva, poi premi <strong>%(button)s</strong> nell'<a href=\"/admin/mcp\">elenco</a>.",
        "Added to the system message whenever any tool from this server is offered. One piece of guidance for the server, not one per tool — the tools carry their own descriptions.": "Aggiunto al messaggio di sistema ogni volta che viene offerto uno strumento di questo server. Un'unica indicazione per il server, non una per strumento — gli strumenti hanno le loro descrizioni.",
        "<strong>Someone has overridden this wording under <a href=\"/admin/prompts\">Prompts</a></strong> — that is what the model sees, not this.": "<strong>Qualcuno ha sovrascritto questo testo in <a href=\"/admin/prompts\">Prompt</a></strong> — il modello vede quello, non questo.",
        "Tick the second only for a server on your own network. It is what stops this being aimed at %(brand)s itself, a router, or a metadata endpoint.": "Spunta la seconda solo per un server sulla tua rete. È ciò che impedisce di puntarlo contro %(brand)s stesso, un router o un endpoint di metadati.",
        "No groups yet — <a href=\"/admin/groups\">create one</a> to restrict access.": "Ancora nessun gruppo — <a href=\"/admin/groups\">creane uno</a> per limitare l'accesso.",
        "Add server": "Aggiungi server",
        "Back to all servers": "Torna a tutti i server",
        "Delete the server “%(name)s”? Chats that used its tools keep their transcripts.": "Eliminare il server “%(name)s”? Le chat che hanno usato i suoi strumenti conservano le loro trascrizioni.",
        "%(n)s of %(total)s": "%(n)s di %(total)s",
        "via %(connection)s": "tramite %(connection)s",
        "default model": "modello predefinito",
        "Make default": "Rendi predefinito",
        "Upload image": "Carica immagine",
        "Place in the picker, 1–%(total)s. Typing a number is the workable way to move a model a long distance.": "Posizione nel selettore, 1–%(total)s. Scrivere un numero è il modo pratico per spostare un modello molto lontano.",
        "Detect from the endpoint": "Rileva dall'endpoint",
        "The vocabulary is <strong>not the same for every model</strong>, and sending one a model does not know is not ignored — it is rendered into the model's chat template, which raises and fails the whole reply. gpt-oss takes <span class=\"mono\">low/medium/high</span>; Bonsai takes <span class=\"mono\">low/medium/xhigh</span> and refuses <span class=\"mono\">high</span>; OpenAI has added <span class=\"mono\">minimal</span>, <span class=\"mono\">xhigh</span> and <span class=\"mono\">max</span> at various points.": "Il vocabolario <strong>non è lo stesso per ogni modello</strong>, e un valore che un modello non conosce non viene ignorato — finisce nel template di chat del modello, che solleva un errore e fa fallire l'intera risposta. gpt-oss accetta <span class=\"mono\">low/medium/high</span>; Bonsai accetta <span class=\"mono\">low/medium/xhigh</span> e rifiuta <span class=\"mono\">high</span>; OpenAI ha aggiunto <span class=\"mono\">minimal</span>, <span class=\"mono\">xhigh</span> e <span class=\"mono\">max</span> in vari momenti.",
        "Tick none and the common three are offered, which is right for almost everything. If an endpoint ever refuses one anyway, that reply is retried without it and this list corrects itself — so this is worth setting by hand only to save that one round trip.": "Se non spunti nulla vengono offerti i tre comuni, che va bene quasi sempre. Se un endpoint ne rifiuta comunque uno, quella risposta viene ritentata senza e questo elenco si corregge da solo — quindi vale la pena impostarlo a mano solo per risparmiare quel singolo andata e ritorno.",
        "A <em>starting value</em>, not a per-request setting: it is copied onto a chat when the chat is created and when somebody switches to this model, and from then on the chat's own value is what is sent. Changing it here therefore does nothing to chats that already exist. The composer's picker shows whichever level is actually in force, so what somebody sees there is what goes out. Anyone can change it per chat with <span class=\"mono\">/effort</span>, and the control only appears on a model marked <strong>Reasoning</strong> above.": "Un <em>valore iniziale</em>, non un'impostazione per richiesta: viene copiato su una chat quando la chat viene creata e quando qualcuno passa a questo modello, e da lì in poi si invia il valore della chat stessa. Cambiarlo qui quindi non ha effetto sulle chat che esistono già. Il selettore dell'area di scrittura mostra il livello effettivamente in vigore, quindi ciò che si vede lì è ciò che viene inviato. Chiunque può cambiarlo per chat con <span class=\"mono\">/effort</span>, e il controllo compare solo su un modello segnato <strong>Ragionamento</strong> qui sopra.",
        "Shown in the chat settings panel and your users' settings — and, if any model here may ask another one a question, read by those models too.": "Mostrato nel pannello delle impostazioni della chat e nelle impostazioni dei tuoi utenti — e, se qui un modello può fare domande a un altro, letto anche da quei modelli.",
        "No instance prompt is set.": "Non è impostato alcun prompt dell'istanza.",
        "Leave empty to fall back to the instance prompt shown above.": "Lascia vuoto per ricadere sul prompt dell'istanza mostrato qui sopra.",
        "Leave empty to send no system prompt.": "Lascia vuoto per non inviare alcun prompt di sistema.",
        "Built-in tools": "Strumenti integrati",
        "What this model is given, as opposed to what it is capable of. None of it applies unless <strong>tools</strong> is ticked above. Each one is also subject to the instance being configured for it and to the reader's own permissions — this only decides whether it is offered to <em>this</em> model.": "Ciò che questo modello riceve, a differenza di ciò di cui è capace. Niente di tutto questo vale se <strong>tools</strong> non è spuntato qui sopra. Ognuno dipende anche dal fatto che l'istanza sia configurata per esso e dai permessi di chi legge — qui si decide solo se viene offerto a <em>questo</em> modello.",
        "Back to all models": "Torna a tutti i modelli",
        "No models yet. <a href=\"/admin/connections\">Add a connection</a> and run “%(button)s”.": "Ancora nessun modello. <a href=\"/admin/connections\">Aggiungi una connessione</a> ed esegui “%(button)s”.",
        "Clear": "Svuota",
        "Select %(name)s": "Seleziona %(name)s",
        "Showing %(first)s–%(last)s of %(matched)s": "Mostrati %(first)s–%(last)s di %(matched)s",
        "(filtered from %(total)s)": "(filtrati da %(total)s)",
        "Page %(page)s of %(pages)s": "Pagina %(page)s di %(pages)s",
        "Everything %(brand)s puts in front of a model on its own: what day it is, how to use each tool, what it has been asked to remember. These sit above whichever system prompt was authored for the instance, the model or the chat — that prompt still wins where the two disagree. Clear a box to leave that piece out altogether; press <strong>%(use_default)s</strong> to put the built-in wording back.": "Tutto ciò che %(brand)s mette davanti a un modello di sua iniziativa: che giorno è, come usare ogni strumento, cosa gli è stato chiesto di ricordare. Queste parti stanno sopra il prompt di sistema scritto per l'istanza, il modello o la chat — e dove i due non concordano vince comunque quel prompt. Svuota un campo per togliere del tutto quella parte; premi <strong>%(use_default)s</strong> per rimettere il testo predefinito.",
        "Everything above is cut off past this. <code>0</code> means the built-in %(default)s. It is a backstop against a large skill index or memory list quietly eating the context window, not a budget to tune.": "Tutto ciò che sta sopra viene tagliato oltre questo limite. <code>0</code> significa il valore integrato, %(default)s. È una rete di sicurezza perché un grande indice di abilità o un lungo elenco di memorie non si mangi in silenzio la finestra di contesto, non un budget da regolare.",
        "Write these in double braces. Anything in double braces that is not on this list is left exactly as you typed it — variable names are lowercase letters, digits and underscores, so <code>{\"total\": 1}</code> and <code>${PATH}</code> are never mistaken for one. A variable with nothing in it takes its whole line with it, so a section never appears empty.": "Si scrivono tra doppie graffe. Tutto ciò che è tra doppie graffe e non è in questo elenco resta esattamente come l'hai scritto — i nomi delle variabili sono lettere minuscole, cifre e trattini bassi, quindi <code>{\"total\": 1}</code> e <code>${PATH}</code> non vengono mai scambiati per una variabile. Una variabile vuota si porta via l'intera riga, così una sezione non compare mai vuota.",
        "Only reaches the prompt with <code>agent</code> ticked below. The machine, directory and plan shown there are samples.": "Arriva nel prompt solo con <code>agent</code> spuntato qui sotto. La macchina, la cartella e il piano mostrati lì sono di esempio.",
        "Refresh": "Aggiorna",
        "A <strong>schedule</strong> runs a piece of work because time has passed rather than because somebody asked just now — a daily summary, a check every Monday, a reminder in an hour. Each one has its own chat and replies into it, or files a report. People make their own under <strong>%(scheduled)s</strong>; what you decide here is whether the feature exists and what it may spend.": "Una <strong>pianificazione</strong> esegue un lavoro perché è passato del tempo, non perché qualcuno l'ha appena chiesto — un riepilogo giornaliero, un controllo ogni lunedì, un promemoria tra un'ora. Ognuna ha la sua chat e vi risponde, oppure archivia un report. Le persone creano le proprie in <strong>%(scheduled)s</strong>; qui decidi tu se la funzione esiste e quanto può spendere.",
        "This is the one thing here that spends model time with nobody watching. A schedule pointed at a chat that can run commands would run them unattended, so a scheduled task is never an agent chat — but everything else a model can reach, it can reach on a timer. Give <strong>%(permission)s</strong> under %(groups)s to the people who should have it; it is off for everybody by default.": "È l'unica cosa qui che consuma tempo di modello senza che nessuno guardi. Una pianificazione puntata su una chat che può eseguire comandi li eseguirebbe senza sorveglianza, quindi un'attività pianificata non è mai una chat agente — ma tutto il resto che un modello può raggiungere, può raggiungerlo a tempo. Assegna <strong>%(permission)s</strong> in %(groups)s alle persone che devono averlo; per impostazione predefinita non ce l'ha nessuno.",
        "Off by default. Turning this off stops everything firing and deletes nothing — schedules keep their place and resume when it is turned back on.": "Disattivato per impostazione predefinita. Disattivarlo ferma ogni esecuzione e non elimina nulla — le pianificazioni restano al loro posto e riprendono quando lo riattivi.",
        "There is 1 schedule on this instance, %(active)s of them not paused.": "Su questa istanza c'è 1 pianificazione; non in pausa: %(active)s.",
        "There are %(total)s schedules on this instance, %(active)s of them not paused.": "Pianificazioni su questa istanza: %(total)s; non in pausa: %(active)s.",
        "Who may use it is the permission <strong>%(permission)s</strong>, under %(groups)s.": "Chi può usarlo lo decide il permesso <strong>%(permission)s</strong>, in %(groups)s.",
        "<code>wt-wt</code> is no region at all. <code>uk-en</code>, <code>de-de</code> and so on bias results to a country.": "<code>wt-wt</code> significa nessuna regione. <code>uk-en</code>, <code>de-de</code> e così via orientano i risultati verso un paese.",
        "A stock SearXNG refuses JSON. Add <code>- json</code> under <code>search.formats</code> in its <code>settings.yml</code> and restart it, or every search will fail with that message.": "Un SearXNG non modificato rifiuta il JSON. Aggiungi <code>- json</code> sotto <code>search.formats</code> nel suo <code>settings.yml</code> e riavvialo, altrimenti ogni ricerca fallirà con quel messaggio.",
        "Applies to the composer's <strong>%(link)s</strong> option and to anything the model fetches: %(brand)s retrieves the page and keeps its text.": "Vale per l'opzione <strong>%(link)s</strong> dell'area di scrittura e per tutto ciò che il modello recupera: %(brand)s scarica la pagina e ne conserva il testo.",
        "Offers the <code>web_fetch</code> tool, so a model can read an address it found in a search result or was given. Turning this off leaves the composer's Link option working: that one is somebody's instruction, while this is the model choosing an address — possibly one it read in a page it had just fetched.": "Offre lo strumento <code>web_fetch</code>, così un modello può leggere un indirizzo trovato in un risultato di ricerca o ricevuto. Disattivandolo, l'opzione Link dell'area di scrittura continua a funzionare: quella è un'istruzione di una persona, mentre questo è il modello che sceglie un indirizzo — magari uno letto in una pagina appena recuperata.",
        "Off by default, and worth leaving off. This server can reach your router, your other services and %(brand)s itself; the address to fetch can come from a model, which can be talked into things by a web page it just read. Turn this on only if you actually want to archive pages from your own network.": "Disattivato per impostazione predefinita, ed è meglio lasciarlo così. Questo server può raggiungere il tuo router, gli altri tuoi servizi e %(brand)s stesso; l'indirizzo da recuperare può venire da un modello, che una pagina web appena letta può convincere a fare di tutto. Attivalo solo se vuoi davvero archiviare pagine della tua rete.",
        "Runs a real search against the <em>saved</em> settings, which is what a chat would do. Save first if you have just changed something.": "Esegue una ricerca vera con le impostazioni <em>salvate</em>, come farebbe una chat. Se hai appena cambiato qualcosa, salva prima.",
        "Search": "Cerca",
        "Cards on the new-chat screen. Clicking one sends its prompt straight away, so each has to work on its own — write one that asks for whatever it needs, and the first reply becomes the right question rather than a guess. The first %(n)s enabled ones are shown, in this order.": "Schede nella schermata di nuova chat. Un clic invia subito il loro prompt, quindi ognuna deve funzionare da sola — scrivine una che chieda tutto ciò di cui ha bisogno, e la prima risposta diventa la domanda giusta invece di un tentativo a caso. Vengono mostrate le prime %(n)s attive, in quest'ordine.",
        "Only the first %(n)s are shown": "Vengono mostrate solo le prime %(n)s",
        "Delete the suggestion “%(name)s”?": "Eliminare il suggerimento “%(name)s”?",
        "%(n)s is the limit. Delete one to add another.": "Il limite è %(n)s. Eliminane uno per aggiungerne un altro.",
        "New tool": "Nuovo strumento",
        "The name the model calls, and the key its guidance is stored under. Lowercase letters, digits, hyphens and underscores.": "Il nome che il modello chiama, e la chiave sotto cui sono memorizzate le sue indicazioni. Lettere minuscole, cifre, trattini e trattini bassi.",
        "Changing it starts its guidance afresh.": "Cambiarlo fa ripartire da zero le sue indicazioni.",
        "A JSON Schema object. Each property becomes a <code>{{name}}</code> you can use below, and a <code>description</code> on each one is worth writing — the model reads those too.": "Un oggetto JSON Schema. Ogni proprietà diventa un <code>{{name}}</code> che puoi usare qui sotto, e vale la pena scrivere una <code>description</code> per ciascuna — il modello legge anche quelle.",
        "One <code>Name: value</code> per line. Placeholders work here too.": "Una riga <code>Name: value</code> per riga. Anche qui funzionano i segnaposto.",
        "Encrypted at rest and never shown again. It is dropped if the endpoint redirects to another host.": "Cifrato a riposo e mai più mostrato. Viene scartato se l'endpoint reindirizza a un altro host.",
        "Added to the system message whenever this tool is offered, and nowhere else. Start a line with <code>- </code> and it joins the list of tool instructions. Optional: the description above is what makes the tool usable, this is for habits.": "Aggiunto al messaggio di sistema ogni volta che questo strumento viene offerto, e da nessun'altra parte. Inizia una riga con <code>- </code> e si unisce all'elenco delle istruzioni sugli strumenti. Facoltativo: è la descrizione qui sopra a rendere usabile lo strumento, questo è per le abitudini.",
        "Create tool": "Crea strumento",
        "Back to all tools": "Torna a tutti gli strumenti",
        "Delete the tool “%(name)s”? Chats that used it keep their transcripts.": "Eliminare lo strumento “%(name)s”? Le chat che lo hanno usato conservano le loro trascrizioni.",
        "Calls the <em>saved</em> tool once, so what you see here is what a chat would get. Nothing is sent to a model.": "Chiama una volta lo strumento <em>salvato</em>, quindi ciò che vedi qui è ciò che riceverebbe una chat. Al modello non viene inviato nulla.",
        "Run once": "Esegui una volta",
        "HTTP calls a model can make while it answers. Each one is offered to models marked <strong>%(custom)s</strong>, to people who have the permission, and — if it is restricted — only to the groups you choose. The model decides <em>when</em> to call it from the description you write, so write that as if explaining to a colleague what the tool is for.": "Chiamate HTTP che un modello può fare mentre risponde. Ognuna è offerta ai modelli segnati <strong>%(custom)s</strong>, alle persone che hanno il permesso e — se è limitata — solo ai gruppi che scegli. <em>Quando</em> chiamarla lo decide il modello in base alla descrizione che scrivi, quindi scrivila come se spiegassi a un collega a cosa serve lo strumento.",
        "No tools yet. <a href=\"/admin/tools/new\">Define one</a> — a name, a description, and a URL with <code>{{placeholders}}</code> in it.": "Ancora nessuno strumento. <a href=\"/admin/tools/new\">Definiscine uno</a> — un nome, una descrizione e un URL con dentro dei <code>{{placeholders}}</code>.",
        "This host follows the <strong>stable</strong> channel — the newest release tag.": "Questo host segue il canale <strong>stable</strong> — il tag di versione più recente.",
        "This host follows the <strong>edge</strong> channel — the tip of <code>%(branch)s</code>, which is whatever was pushed most recently and may be half finished.": "Questo host segue il canale <strong>edge</strong> — la punta di <code>%(branch)s</code>, cioè ciò che è stato pushato più di recente, e può essere a metà.",
        "Checking reaches the remote; opening this page does not.": "Il controllo contatta il remoto; aprire questa pagina no.",
        "reports %(version)s": "riporta %(version)s",
        "This is tagged <strong>%(tag)s</strong> but reports version <strong>%(version)s</strong>. A tag cut before the version bump names a release nobody can identify afterwards.": "Questo ha il tag <strong>%(tag)s</strong> ma riporta la versione <strong>%(version)s</strong>. Un tag creato prima dell'aumento di versione nomina una versione che poi nessuno sa identificare.",
        "Check the remote": "Controlla il remoto",
        "Available": "Disponibile",
        "1 commit behind": "1 commit indietro",
        "%(n)s commits behind": "commit indietro: %(n)s",
        "Nothing on <code>%(branch)s</code> has been tagged as a release yet, so the stable channel has nothing to offer. Switch this host to <code>edge</code> in <code>lembas.env</code> to follow the branch instead.": "Su <code>%(branch)s</code> non è ancora stato taggato nulla come versione, quindi il canale stabile non ha niente da offrire. Passa questo host a <code>edge</code> in <code>lembas.env</code> per seguire invece il branch.",
        "<strong>%(label)s</strong> is what is running.": "È in esecuzione <strong>%(label)s</strong>.",
        "1 commit between": "1 commit di differenza",
        "%(n)s commits between": "commit di differenza: %(n)s",
        "This page follows <strong>%(channel)s</strong> but the update helper on this host was installed for <strong>%(helper)s</strong> — so the button would deploy the second, not the first. They are set in two places (<code>lembas.env</code> and the systemd unit); re-run the installer with <code>INSTALL_UPDATE_HELPER=1</code> and the channel you want, which writes both.": "Questa pagina segue <strong>%(channel)s</strong> ma l'helper di aggiornamento su questo host è stato installato per <strong>%(helper)s</strong> — quindi il pulsante distribuirebbe il secondo, non il primo. Si impostano in due posti (<code>lembas.env</code> e l'unità systemd); esegui di nuovo l'installer con <code>INSTALL_UPDATE_HELPER=1</code> e il canale che vuoi, che li scrive entrambi.",
        "This host has the update helper installed, so the button below asks it to update: a system service picks the request up and runs as root. It always installs the <strong>%(channel)s</strong> channel — the button cannot be made to install anything else.": "Su questo host è installato l'helper di aggiornamento, quindi il pulsante qui sotto gli chiede di aggiornare: un servizio di sistema raccoglie la richiesta e viene eseguito come root. Installa sempre il canale <strong>%(channel)s</strong> — con il pulsante non si può far installare nient'altro.",
        "The update helper is <strong>not installed on this host</strong>, so there is no button. That is the honest default: the service runs as an unprivileged account and cannot restart itself, and a web application that <em>can</em> is one whose worst day is much worse. Run this instead: <code>%(command)s</code>": "L'helper di aggiornamento <strong>non è installato su questo host</strong>, quindi non c'è alcun pulsante. È l'impostazione predefinita onesta: il servizio gira con un account non privilegiato e non può riavviarsi da solo, e un'applicazione web che <em>può</em> farlo ha giornate peggiori molto peggiori. Esegui invece questo: <code>%(command)s</code>",
        "To install it, re-run the installer with <code>INSTALL_UPDATE_HELPER=1</code>. Doing so means anybody who can administer this web interface can deploy the <code>%(channel)s</code> channel — which is the point, and worth deciding on purpose rather than arriving at.": "Per installarlo, esegui di nuovo l'installer con <code>INSTALL_UPDATE_HELPER=1</code>. Così chiunque possa amministrare questa interfaccia web può distribuire il canale <code>%(channel)s</code> — che è proprio lo scopo, e vale la pena deciderlo di proposito invece di ritrovarcisi.",
        "All users": "Tutti gli utenti",
        "Nothing is changed on this page. Each permission is set in the <a href=\"/admin/groups\">baseline</a> or in a group; what this page adds is the <em>source</em>: where each one came from.": "In questa pagina non si cambia nulla. Ogni permesso si imposta nella <a href=\"/admin/groups\">base</a> o in un gruppo; ciò che questa pagina aggiunge è la <em>provenienza</em>: da dove viene ciascuno.",
        "being an administrator": "essere amministratore",
        "the baseline": "la base",
        "from %(sources)s": "da %(sources)s",
        "%(prompt)s prompt, %(written)s written": "prompt: %(prompt)s, scritti: %(written)s",
        "%(month)s this month, %(today)s today": "questo mese: %(month)s, oggi: %(today)s",
        "limit %(n)s a day": "limite %(n)s al giorno",
        "Resolved across their groups by <strong>maximum</strong> — the union rule applied to numbers, so a second group can only ever grant more. Zero means no limit and wins outright, because a group saying “unlimited” must not count for less than one saying “a million”.": "Risolto tra i suoi gruppi con il <strong>massimo</strong> — la regola dell'unione applicata ai numeri, così un secondo gruppo può solo concedere di più. Zero significa nessun limite e vince senz'altro, perché un gruppo che dice “illimitato” non deve contare meno di uno che dice “un milione”.",
        "no limit": "nessun limite",
        "Delete this account": "Elimina questo account",
        "Every account on this instance. Open one to see what it can actually do and where each of those permissions came from. Group membership is changed on the <a href=\"/admin/groups\">group's</a> own page.": "Ogni account di questa istanza. Aprine uno per vedere cosa può fare davvero e da dove viene ciascuno di quei permessi. L'appartenenza ai gruppi si cambia nella pagina del <a href=\"/admin/groups\">gruppo</a>.",
        "Nobody matches that.": "Nessun risultato.",
        "No accounts yet.": "Ancora nessun account.",
        "%(n)s accounts": "account: %(n)s",
        "Create account": "Crea account",
        "New workflow": "Nuovo workflow",
        "The only thing the model has to choose with, so say what this is <em>for</em> rather than what it contains. It never sees the graph.": "È l'unica cosa con cui il modello può scegliere, quindi di' <em>a cosa serve</em> invece di cosa contiene. Il grafo non lo vede mai.",
        "Export this from ComfyUI with <strong>Export (API)</strong>, not Save — the two formats are different and only the API one can be submitted.": "Esportalo da ComfyUI con <strong>Export (API)</strong>, non con Save — i due formati sono diversi e solo quello API può essere inviato.",
        "Then put a placeholder where each value goes. A placeholder that is the <em>whole</em> value keeps its type, so <code>\"steps\": {{steps}}</code> sends the number 20 rather than the text “20”; one inside a longer string is substituted as text, so <code>\"{{prompt}}, masterpiece\"</code> works. Anything you leave out takes its default.": "Poi metti un segnaposto dove va ciascun valore. Un segnaposto che è l'<em>intero</em> valore mantiene il suo tipo, quindi <code>\"steps\": {{steps}}</code> invia il numero 20 e non il testo “20”; uno dentro una stringa più lunga viene sostituito come testo, quindi <code>\"{{prompt}}, masterpiece\"</code> funziona. Tutto ciò che ometti prende il suo valore predefinito.",
        "Every hole a template may carry, what it fills, and what it resolves to right now. <code>{{prompt}}</code> is required — without it every image would be the same one, whatever anybody typed.": "Ogni spazio che un template può contenere, cosa riempie e a cosa si risolve in questo momento. <code>{{prompt}}</code> è obbligatorio — senza, ogni immagine sarebbe la stessa, qualunque cosa uno scriva.",
        "Two of these are not spelled the way ComfyUI spells them, which is the mistake that costs an afternoon: <code>{{model}}</code> fills <code>ckpt_name</code> and <code>{{sampler}}</code> fills <code>sampler_name</code>.": "Due di questi non si scrivono come li scrive ComfyUI, ed è l'errore che costa un pomeriggio: <code>{{model}}</code> riempie <code>ckpt_name</code> e <code>{{sampler}}</code> riempie <code>sampler_name</code>.",
        "The right-hand column is what an omitted placeholder resolves to today — the instance defaults from the image settings page, falling back to the built-in floor. A model may override any of them except <code>{{batch}}</code>, which is yours alone.": "La colonna di destra mostra a cosa si risolve oggi un segnaposto omesso — i predefiniti dell'istanza dalla pagina delle impostazioni delle immagini, con il minimo integrato come ripiego. Un modello può sovrascriverne uno qualsiasi tranne <code>{{batch}}</code>, che spetta solo a te.",
        "Add workflow": "Aggiungi workflow",
        "Back": "Indietro",
        "Delete the workflow “%(name)s”? Chats that used it fall back to the default.": "Eliminare il workflow “%(name)s”? Le chat che lo usavano tornano al predefinito.",
        "Set up %(name)s": "Configura %(name)s",
        "Create administrator account": "Crea l'account amministratore",
        "%(name)s — a web UI for your language models.": "%(name)s — un'interfaccia web per i tuoi modelli linguistici.",
        "%(n)s page": "%(n)s pagina",
        "%(n)s pages": "pagine: %(n)s",
        "truncated": "troncato",
        "Remove %(name)s": "Rimuovi %(name)s",
        "On the device": "Sul dispositivo",
        "Send a message…": "Scrivi un messaggio…",
        "Ask anything…": "Chiedi qualsiasi cosa…",
        "Effort and subagents": "Sforzo e sottoagenti",
        "Tools and skills": "Strumenti e abilità",
        "Waiting for you to confirm it on your phone…": "In attesa della conferma sul telefono…",
        "Confirm it on your phone, in the app. It is not done until you do.": "Confermalo sul telefono, nell’app. Finché non lo fai, non succede nulla.",
        "Decline": "Rifiuta",
        "What to draw…": "Cosa disegnare…",
        "The reply to the next message is a picture drawn from it.": "La risposta al prossimo messaggio è un’immagine disegnata a partire da esso.",
        "Enter to send, Shift+Enter for a new line. %(commands)s, @ for files.": "Enter per inviare, Shift+Enter per andare a capo. %(commands)s, @ per i file.",
        "Drag files in, or paste an image.": "Trascina qui i file, o incolla un'immagine.",
        "<strong>%(model)s has no vision</strong>, so images will not be sent — documents still will.": "<strong>%(model)s non ha la visione</strong>, quindi le immagini non verranno inviate — i documenti sì.",
        "Switched on the device; this chat sends no model while it runs on this one": "Cambiato sul dispositivo; finché gira su questo, la chat non invia alcun modello",
        "on the device: %(ref)s": "sul dispositivo: %(ref)s",
        "Rewind here? The %(n)s message after this one will be deleted.": "Tornare qui? Verrà eliminato %(n)s messaggio dopo questo.",
        "Rewind here? The %(n)s messages after this one will be deleted.": "Tornare qui? I messaggi dopo questo verranno eliminati: %(n)s.",
        "Send again": "Invia di nuovo",
        "%(n)s later message will be discarded.": "%(n)s messaggio successivo verrà scartato.",
        "%(n)s later messages will be discarded.": "Messaggi successivi che verranno scartati: %(n)s.",
        "Inspector": "Ispettore",
        "Context": "Contesto",
        "%(n)s tokens": "token: %(n)s",
        "not set — <a href=\"/admin/models/%(id)s/edit\">set it</a>": "non impostata — <a href=\"/admin/models/%(id)s/edit\">impostala</a>",
        "not set": "non impostata",
        "Lifetime": "Durata",
        "temporary": "temporanea",
        "%(sent)s in, %(received)s out": "%(sent)s in entrata, %(received)s in uscita",
        "not reported": "non riportato",
        "Elapsed": "Durata",
        "Tool calls": "Chiamate agli strumenti",
        "Rounds": "Turni",
        "State": "Stato",
        "It says:": "Dice:",
        "recommended": "consigliato",
        "Answer": "Rispondi",
        "Send answers": "Invia le risposte",
        "All of them at once. Leave any blank to skip it.": "Tutte insieme. Lasciane vuota una qualsiasi per saltarla.",
        "Leave any blank to skip it.": "Lasciala vuota per saltarla.",
        "The plan": "Il piano",
        "How to carry it out": "Come eseguirlo",
        "Approve, and let it edit": "Approva, e lascialo modificare",
        "Edit mode: it asks only before running commands.": "Modalità Edit: chiede solo prima di eseguire comandi.",
        "Approve, and ask me each time": "Approva, e chiedimi ogni volta",
        "Manual mode: every change waits for you.": "Modalità Manual: ogni modifica aspetta te.",
        "Revise": "Rivedi",
        "What to change": "Cosa cambiare",
        "What to change in the plan…": "Cosa cambiare nel piano…",
        "Send it back": "Rimandalo indietro",
        "It says: %(purpose)s": "Dice: %(purpose)s",
        "Nothing matches “%(q)s”.": "Nessun risultato per “%(q)s”.",
        "Nothing to mention yet.": "Ancora niente da menzionare.",
        "view extracted text": "vedi il testo estratto",
        "Attached in the terminal; the file is on the device": "Allegato nel terminale; il file è sul dispositivo",
        "%(kb)s KB": "%(kb)s KB",
        "on the device": "sul dispositivo",
        "Waiting to be sent": "In attesa di invio",
        "A message that is still waiting cannot be edited. Send it or discard it.": "Un messaggio ancora in attesa non può essere modificato. Invialo o scartalo.",
        "The computer has this message and takes it in with its next turn.": "Il computer ha questo messaggio e lo accoglierà al suo prossimo turno.",
        "It is not known whether this reached the computer. Send it again, or discard it.": "Non si sa se questo messaggio abbia raggiunto il computer. Invialo di nuovo o scartalo.",
        "Estimated.": "Stimato.",
        "What the conversation now occupies: %(n)s of %(limit)s tokens (%(percent)s%%)": "Quanto occupa ora la conversazione: %(n)s di %(limit)s token (%(percent)s%%)",
        "What the conversation now occupies: %(n)s tokens; the window's size is not known": "Quanto occupa ora la conversazione: token: %(n)s; la dimensione della finestra non è nota",
        "in context": "nel contesto",
        "Estimated: this endpoint reports no token counts.": "Stimato: questo endpoint non riporta il numero di token.",
        "What this reply cost: %(sent)s in, %(received)s out, the prompt paid for once in each of %(n)s rounds of tool calls": "Quanto è costata questa risposta: %(sent)s in entrata, %(received)s in uscita; il prompt è stato pagato una volta in ogni turno di chiamate agli strumenti (turni: %(n)s)",
        "What this reply cost: %(sent)s in, %(received)s out": "Quanto è costata questa risposta: %(sent)s in entrata, %(received)s in uscita",
        "%(n)s processed": "elaborati: %(n)s",
        "The reply took %(total)s s, %(thinking)s s of it thinking": "La risposta ha richiesto %(total)s s, di cui %(thinking)s s di ragionamento",
        "The reply took %(total)s s": "La risposta ha richiesto %(total)s s",
        "thought %(time)s": "ha ragionato %(time)s",
        "%(n)s tokens in %(ms)s ms": "token: %(n)s in %(ms)s ms",
        "Switch this chat to Edit mode and carry out this plan? Every command will still be shown to you before it runs.": "Passare questa chat alla modalità Edit ed eseguire questo piano? Ogni comando ti verrà comunque mostrato prima di essere eseguito.",
        "Carry out this plan": "Esegui questo piano",
        "Close chat settings": "Chiudi le impostazioni della chat",
        "Switched off here only. What is on to begin with is your default for this model, in Settings → Models.": "Disattivato solo qui. Ciò che è attivo all'inizio è il tuo predefinito per questo modello, in Impostazioni → Modelli.",
        "Instructions that apply to every message in this chat.": "Istruzioni che valgono per ogni messaggio di questa chat.",
        "Leave empty to use the folder prompt shown above.": "Lascia vuoto per usare il prompt della cartella mostrato qui sopra.",
        "Leave empty to use the model prompt shown above.": "Lascia vuoto per usare il prompt del modello mostrato qui sopra.",
        "Leave empty to use the instance prompt shown above.": "Lascia vuoto per usare il prompt dell'istanza mostrato qui sopra.",
        "Overrides the model and instance prompts for this chat only.": "Sostituisce i prompt del modello e dell'istanza solo per questa chat.",
        "Your defaults per model": "I tuoi predefiniti per modello",
        "Thought %(label)s": "Ha ragionato %(label)s",
        "Thought": "Ha ragionato",
        "Nothing has been run in this shell yet.": "In questa shell non è ancora stato eseguito nulla.",
        "The previous command (Ctrl+Shift+↑)": "Il comando precedente (Ctrl+Shift+↑)",
        "The previous command": "Il comando precedente",
        "The next command (Ctrl+Shift+↓)": "Il comando successivo (Ctrl+Shift+↓)",
        "The next command": "Il comando successivo",
        "%(n)s earlier messages, summarised": "Messaggi precedenti, riassunti: %(n)s",
        "Web search failed": "Ricerca web fallita",
        "Searched the web for “%(query)s”": "Cercato sul web “%(query)s”",
        "Searched the web": "Cercato sul web",
        "%(tool)s failed": "%(tool)s: fallito",
        "%(n)s result": "%(n)s risultato",
        "%(n)s results": "risultati: %(n)s",
        "%(n)s tokens — %(percent)s%% of %(limit)s": "token: %(n)s — %(percent)s%% di %(limit)s",
        "Nothing yet.": "Ancora niente.",
        "Not recorded for %(model)s, so there is no percentage and this chat will never compact itself.": "Non registrata per %(model)s, quindi non c'è una percentuale e questa chat non si compatterà mai da sola.",
        "Not recorded for this model, so there is no percentage and this chat will never compact itself.": "Non registrata per questo modello, quindi non c'è una percentuale e questa chat non si compatterà mai da sola.",
        "Set it under <a href=\"/admin/models\">Models</a>.": "Impostala in <a href=\"/admin/models\">Modelli</a>.",
        "%(n)s tokens across %(replies)s reply": "token: %(n)s in %(replies)s risposta",
        "%(n)s tokens across %(replies)s replies": "token: %(n)s, risposte: %(replies)s",
        "%(n)s tokens/second": "%(n)s token/secondo",
        "New chat": "Nuova chat",
        "What should this chat be called?": "Come deve chiamarsi questa chat?",
        "Add an OpenAI-compatible connection and %(name)s will load its models.": "Aggiungi una connessione compatibile con OpenAI e %(name)s caricherà i suoi modelli.",
        "No model connections have been set up yet. Ask an administrator.": "Non è ancora stata configurata alcuna connessione ai modelli. Chiedi a un amministratore.",
        "Set up a connection": "Configura una connessione",
        "Approve only a device you are signing in yourself, right now. It keeps access until you revoke it under Settings → Devices.": "Approva solo un dispositivo a cui stai facendo accedere tu stesso, adesso. Mantiene l'accesso finché non lo revochi in Impostazioni → Dispositivi.",
        "Back to your chats": "Torna alle tue chat",
        "Nothing found": "Non è stato trovato nulla",
        "Offline": "Offline",
        "%(name)s answers from your server, so there is nothing to read until it can be reached again.": "%(name)s risponde dal tuo server, quindi non c'è niente da leggere finché non è di nuovo raggiungibile.",
        "Restore chat": "Ripristina chat",
        "Archive chat": "Archivia chat",
        "Put this chat back in the list": "Rimetti questa chat nell'elenco",
        "Hide this chat without deleting it": "Nascondi questa chat senza eliminarla",
        "Delete “%(title)s”? This cannot be undone.": "Eliminare “%(title)s”? Non si può annullare.",
        "What should this folder be called?": "Come deve chiamarsi questa cartella?",
        "Delete the folder “%(name)s”? Chats inside it are kept.": "Eliminare la cartella “%(name)s”? Le chat al suo interno vengono conservate.",
        "Pinned models": "Modelli fissati",
        "Agent chats run on a machine with the LLeMbas CLI, signed in to this instance and linked. None is linked now.": "Le chat agente girano su una macchina con la LLeMbas CLI, connessa a questa istanza e collegata. Al momento non ce n'è nessuna collegata.",
        "Settings → Devices": "Impostazioni → Dispositivi",
        "offline": "offline",
        "New agent chat on %(device)s": "Nuova chat agente su %(device)s",
        "No agent chats yet. Nothing is stirring out there.": "Ancora nessuna chat agente. Là fuori non si muove nulla.",
        "No chats yet. The road begins here.": "Ancora nessuna chat. La strada comincia qui.",
        "Archived": "Archiviate",
        "Instance default — %(voice)s": "Predefinita dell'istanza — %(voice)s",
        "%(voice)s (not currently offered)": "%(voice)s (al momento non offerta)",
        "Devices": "Dispositivi",
        "Leave the date empty for a repeating schedule and it begins now. Times are %(timezone)s.": "Lascia vuota la data per una pianificazione ricorrente e inizierà subito. Gli orari sono in %(timezone)s.",
        "next %(when)s": "prossima: %(when)s",
        "run %(n)s times": "esecuzioni: %(n)s",
        "%a %-d %b, %H:%M": "%A %-d %B, %H:%M",
        "Paused.": "In pausa.",
        "Next run %(when)s.": "Prossima esecuzione: %(when)s.",
        "Nothing left to run.": "Non resta niente da eseguire.",
        "Run %(n)s times so far.": "Esecuzioni finora: %(n)s.",
        "Files a report each time.": "Archivia un report ogni volta.",
        "Run now": "Esegui ora",
        "Pause": "Metti in pausa",
        "Resume": "Riprendi",
        "Open its chat": "Apri la sua chat",
        "Remove schedule": "Rimuovi pianificazione",
        "New scheduled task": "Nuova attività pianificata",
        "What do you want to schedule?": "Cosa vuoi pianificare?",
        "Times are read as %(timezone)s. Say how often, and what should happen.": "Gli orari si intendono in %(timezone)s. Di' quanto spesso, e cosa deve succedere.",
        "Work it out": "Elabora",
        "This will run <strong>%(summary)s</strong>. Check it below and change anything that is not what you meant.": "Verrà eseguita <strong>%(summary)s</strong>. Controlla qui sotto e cambia tutto ciò che non è come intendevi.",
        "Schedule it": "Pianifica",
        "Appearance": "Aspetto",
        "Security": "Sicurezza",
        "Language saved.": "Lingua salvata.",
        "Timezone saved.": "Fuso orario salvato.",
        "That language is not offered here.": "Questa lingua non è disponibile qui.",
        "Switched off from the LLeMbas CLI: nothing is sent. Saving here switches it on again.": "Disattivato dalla LLeMbas CLI: non viene inviato nulla. Salvare qui lo riattiva.",
        "Administrator": "Amministratore",
        "Member": "Membro",
        "You are an administrator, so every permission applies.": "Sei un amministratore, quindi valgono tutti i permessi.",
        "From the instance baseline plus whatever your groups add.": "Dalla base dell'istanza, più ciò che aggiungono i tuoi gruppi.",
        "allowed": "consentito",
        "not allowed": "non consentito",
        "Which tools a model may use with you, and how hard a reasoning model thinks when a chat starts. These apply to you only, can only narrow what this instance allows, and a chat's own settings still win.": "Quali strumenti un modello può usare con te, e quanto ragiona un modello di ragionamento all'inizio di una chat. Valgono solo per te, possono solo restringere ciò che questa istanza consente, e le impostazioni della chat stessa vincono comunque.",
        "%(n)s tools off": "strumenti disattivati: %(n)s",
        "effort %(level)s": "sforzo %(level)s",
        "Unticked ones are not offered to this model when you chat with it. Only what this instance already offers you is listed.": "Quelli senza spunta non vengono offerti a questo modello quando chatti con lui. È elencato solo ciò che questa istanza ti offre già.",
        "This model is offered no tools here.": "A questo modello qui non è offerto alcuno strumento.",
        "As the instance sets it (%(level)s)": "Come lo imposta l'istanza (%(level)s)",
        "Where a new chat with this model starts. Change it in the chat for that chat only.": "Il livello da cui parte una nuova chat con questo modello. Cambialo nella chat per quella chat soltanto.",
        "Follow the instance (%(language)s)": "Segui l'istanza (%(language)s)",
        "dark": "scuro",
        "light": "chiaro",
        "Follow the server (%(zone)s)": "Segui il server (%(zone)s)",
        "Saved. It is %(time)s where you are.": "Salvato. Da te sono le %(time)s.",
        "It is currently %(time)s where you are.": "Da te ora sono le %(time)s.",
        "Install": "Installa",
        "The voice list could not be read: %(error)s": "Impossibile leggere l'elenco delle voci: %(error)s",
        "%(n)s available.": "Disponibili: %(n)s.",
        "An ISO code such as <code>en</code> or <code>sk</code>. Empty lets the server work it out, which is usually best.": "Un codice ISO come <code>en</code> o <code>sk</code>. Se vuoto, è il server a capirla, che di solito è la cosa migliore.",
        "What models remember about you": "Cosa ricordano di te i modelli",
        "One fact per record, at most %(n)s characters. Never put a password or a key here — it is sent to the model with every message.": "Un fatto per voce, al massimo %(n)s caratteri. Non mettere mai qui una password o una chiave — viene inviata al modello con ogni messaggio.",
        "That connection no longer exists.": "Questa connessione non esiste più.",
        "The base URL must start with http:// or https://": "L'URL di base deve iniziare con http:// o https://",
        "%(name)s: found 1 model.": "%(name)s: trovato 1 modello.",
        "%(name)s: found %(count)s models.": "%(name)s: modelli trovati: %(count)s.",
        "Spoke the test phrase: %(size)s bytes of audio.": "Frase di prova pronunciata: %(size)s byte di audio.",
        "Heard \"%(text)s\".": "Sentito \"%(text)s\".",
        "Heard nothing, as expected.": "Non si è sentito nulla, come previsto.",
        "The endpoint answered. %(heard)s": "L'endpoint ha risposto. %(heard)s",
        "No such data group.": "Questo gruppo di dati non esiste.",
        "A data group needs a name.": "Un gruppo di dati ha bisogno di un nome.",
        "Extraction saved.": "Estrazione salvata.",
        "Search saved.": "Ricerca salvata.",
        "Search saved. Rebuild the index to use the new model.": "Ricerca salvata. Ricostruisci l'indice per usare il nuovo modello.",
        "Found 1 checkpoint, %(samplers)s samplers and %(schedulers)s schedulers.": "Trovato 1 checkpoint; sampler: %(samplers)s, scheduler: %(schedulers)s.",
        "Found %(checkpoints)s checkpoints, %(samplers)s samplers and %(schedulers)s schedulers.": "Trovati checkpoint: %(checkpoints)s, sampler: %(samplers)s, scheduler: %(schedulers)s.",
        "That workflow no longer exists.": "Questo workflow non esiste più.",
        "A workflow needs a name.": "Un workflow ha bisogno di un nome.",
        "The name the model uses must be lowercase letters, digits, hyphens or underscores, and start with a letter or digit.": "Il nome usato dal modello deve contenere solo lettere minuscole, cifre, trattini o trattini bassi, e iniziare con una lettera o una cifra.",
        "There is already a workflow called “%(slug)s”.": "Esiste già un workflow chiamato “%(slug)s”.",
        "Paste the workflow, in ComfyUI's API format.": "Incolla il workflow, nel formato API di ComfyUI.",
        "That is not valid JSON: %(error)s": "Non è un JSON valido: %(error)s",
        "A ComfyUI API workflow is a JSON object keyed by node id. Use “Export (API)” in ComfyUI rather than “Save”.": "Un workflow API di ComfyUI è un oggetto JSON con chiavi per id di nodo. In ComfyUI usa “Export (API)” invece di “Save”.",
        "The workflow never uses %(placeholder)s, so every image would be the same. Put it where the text prompt goes.": "Il workflow non usa mai %(placeholder)s, quindi ogni immagine sarebbe la stessa. Mettilo dove va il prompt di testo.",
        "Unknown placeholder %(placeholder)s.": "Segnaposto sconosciuto %(placeholder)s.",
        "Added %(name)s.": "Aggiunto: %(name)s.",
        "Deleted %(name)s.": "Eliminato: %(name)s.",
        "Saved %(name)s.": "Salvato: %(name)s.",
        "Fetch a page": "Recupera una pagina",
        "Ask the reader": "Domande a chi legge",
        "That model no longer exists.": "Questo modello non esiste più.",
        "All": "Tutti",
        "Enabled": "Attivi",
        "Disabled": "Disattivati",
        "Restricted": "Limitati",
        "%(n)s model(s) updated.": "Modelli aggiornati: %(n)s.",
        "This model's template accepts: %(efforts)s.": "Il template di questo modello accetta: %(efforts)s.",
        "The endpoint gave up its chat template, but nothing in it names a set of reasoning efforts. Either this model does not take one, or it accepts anything and never checks.": "L'endpoint ha fornito il suo template di chat, ma niente al suo interno indica un insieme di sforzi di ragionamento. O questo modello non ne accetta, o accetta qualsiasi cosa senza mai controllare.",
        "This endpoint does not publish its chat template, so there is nothing to read. llama.cpp does; OpenAI and vLLM do not.": "Questo endpoint non pubblica il suo template di chat, quindi non c'è niente da leggere. llama.cpp lo pubblica; OpenAI e vLLM no.",
        "Now the default model.": "Ora è il modello predefinito.",
        "Image updated.": "Immagine aggiornata.",
        "Image removed.": "Immagine rimossa.",
        "No such image.": "Questa immagine non esiste.",
        "An ordinary chat": "Una chat normale",
        "A scheduled task, running unattended": "Un'attività pianificata, eseguita senza sorveglianza",
        'A subagent sent by another model': 'Uno sottoagente mandato da un altro modello',
        "%(provider)s returned 1 result.": "%(provider)s ha restituito 1 risultato.",
        "%(provider)s returned %(n)s results.": "%(provider)s — risultati: %(n)s.",
        "That suggestion no longer exists.": "Questo suggerimento non esiste più.",
        "A suggestion needs a name.": "Un suggerimento ha bisogno di un nome.",
        "That is already %(n)s, which is plenty.": "Sono già %(n)s, e bastano.",
        "Text — HTML reduced to prose": "Testo — HTML ridotto a prosa",
        "JSON — parsed, narrowed by the path below": "JSON — analizzato, ristretto dal percorso qui sotto",
        "Raw — exactly as it arrived": "Grezzo — esattamente come è arrivato",
        "None — this endpoint needs no credential": "Nessuna — questo endpoint non richiede credenziali",
        "Bearer token in a header": "Token Bearer in un'intestazione",
        "The header named below, verbatim": "L'intestazione indicata qui sotto, alla lettera",
        "A query parameter named below": "Un parametro di query indicato qui sotto",
        "That tool no longer exists.": "Questo strumento non esiste più.",
        "A tool needs a name.": "Uno strumento ha bisogno di un nome.",
        "The identifier must be lowercase letters, digits, hyphens or underscores, start with a letter or digit, and be at most 48 characters. It is the name the model calls.": "L'identificatore deve contenere solo lettere minuscole, cifre, trattini o trattini bassi, iniziare con una lettera o una cifra, ed essere lungo al massimo 48 caratteri. È il nome che il modello chiama.",
        "“%(slug)s” is the name of a built-in tool. Choose another.": "“%(slug)s” è il nome di uno strumento integrato. Scegline un altro.",
        "There is already a tool called “%(slug)s”.": "Esiste già uno strumento chiamato “%(slug)s”.",
        "%(method)s is not a method this can send.": "%(method)s non è un metodo che si possa inviare da qui.",
        "The parameters are not valid JSON: %(error)s": "I parametri non sono un JSON valido: %(error)s",
        "The parameters must be a JSON object whose \"type\" is \"object\".": "I parametri devono essere un oggetto JSON il cui \"type\" è \"object\".",
        "Arguments must be a JSON object.": "Gli argomenti devono essere un oggetto JSON.",
        "Those arguments are not a JSON object: %(error)s": "Questi argomenti non sono un oggetto JSON: %(error)s",
        "That server no longer exists.": "Questo server non esiste più.",
        "A server needs a name.": "Un server ha bisogno di un nome.",
        "The identifier must be lowercase letters, digits, hyphens or underscores, and at most 24 characters. It prefixes every tool name this server offers.": "L'identificatore deve contenere solo lettere minuscole, cifre, trattini o trattini bassi, ed essere lungo al massimo 24 caratteri. Precede il nome di ogni strumento offerto da questo server.",
        "There is already a server called “%(slug)s”.": "Esiste già un server chiamato “%(slug)s”.",
        "Added %(name)s, but it could not be reached: %(error)s": "%(name)s aggiunto, ma non è stato possibile raggiungerlo: %(error)s",
        "Added %(name)s — %(count)s tool(s).": "%(name)s aggiunto — strumenti: %(count)s.",
        "%(name)s: found 1 tool.": "%(name)s: trovato 1 strumento.",
        "%(name)s: found %(count)s tools.": "%(name)s: strumenti trovati: %(count)s.",
        "The update helper is not installed on this host.": "L'helper di aggiornamento non è installato su questo host.",
        "Request withdrawn.": "Richiesta ritirata.",
        "That user no longer exists.": "Questo utente non esiste più.",
        "That group no longer exists.": "Questo gruppo non esiste più.",
        "That email is already registered.": "Questa email è già registrata.",
        "Created %(email)s.": "Creato: %(email)s.",
        "That is the only administrator. Promote someone else first.": "È l'unico amministratore. Promuovi prima qualcun altro.",
        "Saved %(email)s.": "Salvato: %(email)s.",
        "You cannot delete your own account.": "Non puoi eliminare il tuo account.",
        "That is the only administrator.": "È l'unico amministratore.",
        "Deleted %(email)s.": "Eliminato: %(email)s.",
        "A group needs a name.": "Un gruppo ha bisogno di un nome.",
        "A group with that name already exists.": "Esiste già un gruppo con questo nome.",
        "Created %(name)s.": "Creato: %(name)s.",
        "Default permissions saved.": "Permessi predefiniti salvati.",
        "Dictation is not enabled on this instance.": "La dettatura non è attiva su questa istanza.",
        "That recording is too long.": "Questa registrazione è troppo lunga.",
        "The recording was empty.": "La registrazione era vuota.",
        "Read-aloud is not enabled on this instance.": "La lettura ad alta voce non è attiva su questa istanza.",
        "There is nothing to read out.": "Non c'è niente da leggere ad alta voce.",
        "That chat no longer exists.": "Questa chat non esiste più.",
        "That message no longer exists.": "Questo messaggio non esiste più.",
        "Too many failed attempts. Try again in %(seconds)s seconds.": "Troppi tentativi falliti. Riprova tra %(seconds)s secondi.",
        "That email and password do not match.": "Email e password non corrispondono.",
        "This account has been deactivated. Ask an administrator.": "Questo account è stato disattivato. Chiedi a un amministratore.",
        "Registration is closed. Ask an administrator for an account.": "La registrazione è chiusa. Chiedi un account a un amministratore.",
        "Please enter a name.": "Inserisci un nome.",
        "Please enter a valid email address.": "Inserisci un indirizzo email valido.",
        "An account with that email already exists.": "Esiste già un account con questa email.",
        "This chat runs on a device, which keeps its own history. Send a new message instead.": "Questa chat gira su un dispositivo, che tiene la propria cronologia. Invia invece un nuovo messaggio.",
        "The inspector is restricted to administrators.": "L'ispettore è riservato agli amministratori.",
        "Wait for the current reply to finish, then compact.": "Aspetta che la risposta in corso finisca, poi compatta.",
        "There is nothing here to summarise yet.": "Qui non c'è ancora niente da riassumere.",
        "Not compacted: %(error)s": "Non compattata: %(error)s",
        "The device returned no summary, so nothing changed.": "Il dispositivo non ha restituito alcun riassunto, quindi non è cambiato nulla.",
        "Compaction is turned off: its prompt is empty under Admin → Prompts.": "La compattazione è disattivata: il suo prompt è vuoto in Amministrazione → Prompt.",
        "This chat has no model that can summarise it -- pick one in the composer first.": "Questa chat non ha un modello che possa riassumerla -- scegline prima uno nell'area di scrittura.",
        "Could not compact: %(error)s": "Impossibile compattare: %(error)s",
        "The model returned no summary, so nothing changed.": "Il modello non ha restituito alcun riassunto, quindi non è cambiato nulla.",
        "Say what to turn on or off.": "Indica cosa attivare o disattivare.",
        "Too many things switched off.": "Troppe cose disattivate.",
        "You already have 1 reply being written, which is this account's limit. Wait for one to finish.": "Hai già 1 risposta in scrittura, che è il limite di questo account. Aspetta che finisca.",
        "You already have %(n)s replies being written, which is this account's limit. Wait for one to finish.": "Risposte già in scrittura: %(n)s, che è il limite di questo account. Aspetta che una finisca.",
        "There are already %(n)s messages waiting to be sent.": "Messaggi già in attesa di invio: %(n)s.",
        "A background job's message cannot be edited.": "Il messaggio di un'attività in background non si può modificare.",
        "A message cannot be empty.": "Un messaggio non può essere vuoto.",
        "Wait for the current reply to finish, or stop it.": "Aspetta che la risposta in corso finisca, o fermala.",
        "There is no plan on that message.": "Su quel messaggio non c'è alcun piano.",
        "That message is not waiting to be sent.": "Quel messaggio non è in attesa di invio.",
        "That question is no longer waiting for an answer.": "Quella domanda non aspetta più una risposta.",
        "This chat will not ask about 1 more action. Clear that from the menu beside the composer.": "Questa chat non chiederà più per 1 altra azione. Puoi annullarlo dal menu accanto all'area di scrittura.",
        "This chat will not ask about %(n)s more actions. Clear that from the menu beside the composer.": "Azioni per cui questa chat non chiederà più: %(n)s. Puoi annullarlo dal menu accanto all'area di scrittura.",
        "Allowed once. A command line that runs more than one thing cannot be stored as a rule, so this chat will ask again.": "Consentito una volta. Una riga di comando che esegue più di una cosa non può essere salvata come regola, quindi questa chat chiederà di nuovo.",
        "A chat's connection is fixed when it is created. Start a new chat to work somewhere else.": "La connessione di una chat viene fissata alla sua creazione. Avvia una nuova chat per lavorare altrove.",
        "You may not change the model for a chat.": "Non hai il permesso di cambiare il modello di una chat.",
        "That model is in another data group than this chat (%(group)s), so it cannot be given this chat's history. Start a new chat with it instead.": "Quel modello è in un gruppo di dati diverso da questa chat (%(group)s), quindi non gli si può consegnare la cronologia di questa chat. Avvia invece una nuova chat con quel modello.",
        "That model is not available to you.": "Quel modello non è disponibile per te.",
        "You may not set a system prompt.": "Non hai il permesso di impostare un prompt di sistema.",
        "You may not change sampling parameters.": "Non hai il permesso di cambiare i parametri di campionamento.",
        "That reply no longer exists.": "Questa risposta non esiste più.",
        "This area is restricted to administrators.": "Quest'area è riservata agli amministratori.",
        "You do not have permission to do that.": "Non hai il permesso di farlo.",
        "No such device.": "Questo dispositivo non esiste.",
        "That file no longer exists.": "Questo file non esiste più.",
        "That file is part of a sent message.": "Questo file fa parte di un messaggio inviato.",
        "That file is no longer on disk.": "Questo file non è più sul disco.",
        "That folder no longer exists.": "Questa cartella non esiste più.",
        "Folders cannot be nested more than %(n)s deep.": "Le cartelle non si possono annidare oltre %(n)s livelli.",
        "A folder cannot be moved inside itself.": "Una cartella non può essere spostata dentro sé stessa.",
        "Memory added.": "Memoria aggiunta.",
        "That memory no longer exists.": "Questa memoria non esiste più.",
        "Memory updated.": "Memoria aggiornata.",
        "Memory removed.": "Memoria rimossa.",
        "You cannot manage folders.": "Non puoi gestire le cartelle.",
        "Default model updated.": "Modello predefinito aggiornato.",
        "Saved for %(model)s.": "Salvato per %(model)s.",
        "Audio preferences updated.": "Preferenze audio aggiornate.",
        "Your current password is not correct.": "La password attuale non è corretta.",
        "The new passwords do not match.": "Le nuove password non corrispondono.",
        "That is already your password.": "È già la tua password.",
        "You may not manage your own data groups.": "Non hai il permesso di gestire i tuoi gruppi di dati.",
        "Data groups updated.": "Gruppi di dati aggiornati.",
        "Data group created.": "Gruppo di dati creato.",
        "Personalisation is off here.": "La personalizzazione qui è disattivata.",
        "Personalisation saved.": "Personalizzazione salvata.",
        "There is no model configured to work this out, so fill it in yourself.": "Non c'è alcun modello configurato per elaborarlo, quindi compilalo tu.",
        "That schedule is not available.": "Questa pianificazione non è disponibile.",
        "The shell exited.": "La shell è terminata.",
        "This terminal was closed after sitting idle.": "Questo terminale è stato chiuso dopo un periodo di inattività.",
        "LLeMbas restarted, so this shell was closed.": "LLeMbas si è riavviato, quindi questa shell è stata chiusa.",
        "The connection behind this terminal was closed.": "La connessione dietro questo terminale è stata chiusa.",
        "The connection to the machine was lost.": "La connessione con la macchina si è interrotta.",
        "You do not have permission to open a terminal.": "Non hai il permesso di aprire un terminale.",
        "This is an ordinary chat, so it has no machine to open a shell on.": "Questa è una chat normale, quindi non ha una macchina su cui aprire una shell.",
        "The terminal is switched off on this instance.": "Il terminale è disattivato su questa istanza.",
        "That device is not yours.": "Questo dispositivo non è tuo.",
        "%(device)s is not linked right now.": "%(device)s non è collegato in questo momento.",
        "This chat is not on a linked device, so it has no shell to open.": "Questa chat non è su un dispositivo collegato, quindi non ha una shell da aprire.",
        "The shell could not be started.": "Impossibile avviare la shell.",
        "Reconnecting: output arrived faster than this window could draw it.": "Riconnessione: l'output arrivava più in fretta di quanto questa finestra riuscisse a disegnarlo.",
        "This terminal closed.": "Questo terminale si è chiuso.",
        "There is no such token.": "Questo token non esiste.",
        "Something went wrong.": "Qualcosa è andato storto.",
        "Password must be at least %(n)s characters.": "La password deve avere almeno %(n)s caratteri.",
        "Start chats": "Avviare chat",
        "Create new conversations.": "Creare nuove conversazioni.",
        "Delete chats": "Eliminare chat",
        "Delete their own conversations.": "Eliminare le proprie conversazioni.",
        "Set system prompts": "Impostare prompt di sistema",
        "Give an individual chat its own system prompt.": "Dare a una singola chat il suo prompt di sistema.",
        "Adjust sampling": "Regolare il campionamento",
        "Change temperature, top-p and similar per chat.": "Cambiare temperatura, top-p e simili per ogni chat.",
        "Choose the model": "Scegliere il modello",
        "Switch a chat to a different model. Without this, chats use the default.": "Passare una chat a un altro modello. Senza questo permesso, le chat usano il predefinito.",
        "Manage folders": "Gestire le cartelle",
        "Create, rename, nest and delete folders.": "Creare, rinominare, annidare ed eliminare cartelle.",
        "Attach files": "Allegare file",
        "Attach images, PDFs and text files to a message. Images only reach models marked as having vision.": "Allegare a un messaggio immagini, PDF e file di testo. Le immagini arrivano solo ai modelli segnati come dotati di visione.",
        "Search the web": "Cercare sul web",
        "Let a model look things up while it answers. Only offered to models marked as supporting tools, and only when web search is configured.": "Un modello può cercare informazioni mentre risponde. Offerto solo ai modelli segnati come compatibili con gli strumenti, e solo quando la ricerca web è configurata.",
        "Let a model retrieve one web page and read it, given its address. Addresses on this machine and this network are refused unless an administrator has allowed them.": "Un modello può recuperare una pagina web dal suo indirizzo e leggerla. Gli indirizzi su questa macchina e su questa rete vengono rifiutati, a meno che un amministratore non li abbia consentiti.",
        "Generate images": "Generare immagini",
        "Let a model draw a picture and show it in the conversation. Only offered when an image generator has been configured, and every generation spends time on whatever machine is running it.": "Un modello può disegnare un'immagine e mostrarla nella conversazione. Offerto solo quando è configurato un generatore di immagini, e ogni generazione consuma tempo sulla macchina che la esegue.",
        "Use custom tools": "Usare strumenti personalizzati",
        "Let a model call the HTTP tools an administrator has defined. Which ones depends on the groups each tool is restricted to.": "Un modello può chiamare gli strumenti HTTP definiti da un amministratore. Quali, dipende dai gruppi a cui è limitato ciascuno strumento.",
        "Use MCP servers": "Usare server MCP",
        "Let a model call tools from the MCP servers an administrator has added. Which ones depends on the groups each server is restricted to.": "Un modello può chiamare gli strumenti dei server MCP aggiunti da un amministratore. Quali, dipende dai gruppi a cui è limitato ciascun server.",
        "Let them start agent chats on a LLeMbas CLI they have linked: its model reads files, writes files and runs commands on that machine, within the CLI's own limits and the chat's mode. Nothing runs on this server.": "Avviare chat agente su una LLeMbas CLI collegata: il suo modello legge file, scrive file ed esegue comandi su quella macchina, entro i limiti della CLI stessa e la modalità della chat. Su questo server non viene eseguito nulla.",
        "Open an interactive shell on their linked device, from inside an agent chat, where the device allows it. What they type there is theirs: the chat's mode governs the model, not the person at the keyboard.": "Aprire una shell interattiva sul proprio dispositivo collegato, dall'interno di una chat agente, dove il dispositivo lo consente. Ciò che vi si scrive è responsabilità di chi scrive: la modalità della chat governa il modello, non la persona alla tastiera.",
        'Let a model hand a self-contained piece of work to a second one that runs on its own and reports back — reading and searching in parallel rather than one thing at a time. A subagent cannot ask questions, cannot spawn subagents of its own, and can only do what this chat could already do without stopping to ask.': 'Un modello può affidare un lavoro autonomo a un secondo modello che lavora per conto suo e riferisce — leggendo e cercando in parallelo invece che una cosa alla volta. Uno sottoagente non può fare domande, non può generare sottoagenti propri e può fare solo ciò che questa chat poteva già fare senza fermarsi a chiedere.',
        "Be asked questions": "Ricevere domande",
        "Let a model stop mid-reply and ask you something, with answers to pick from or a box to write your own.": "Un modello può fermarsi a metà risposta e chiederti qualcosa, con risposte tra cui scegliere o un campo per scrivere la tua.",
        "Set things to run later, on their own — once, or on a repeating timetable. This spends model time with nobody at the keyboard, so it is a capability chosen on purpose rather than one everybody has.": "Impostare cose da eseguire più tardi, da sole — una volta, o con un calendario ricorrente. Consuma tempo di modello senza nessuno alla tastiera, quindi è una capacità concessa di proposito, non una che hanno tutti.",
        "Dictate messages": "Dettare messaggi",
        "Speak a message instead of typing it. Needs a transcription endpoint.": "Pronunciare un messaggio invece di scriverlo. Richiede un endpoint di trascrizione.",
        "Play replies aloud": "Ascoltare le risposte ad alta voce",
        "Have a reply read out. Needs a speech endpoint.": "Farsi leggere una risposta. Richiede un endpoint di sintesi vocale.",
        "Use the library": "Usare la libreria",
        "Remember things": "Ricordare cose",
        "Let a model record short facts about this user, shown to it on every turn.": "Un modello può registrare brevi fatti su questo utente, che gli vengono mostrati a ogni turno.",
        "Use and write skills": "Usare e scrivere abilità",
        "Let a model follow saved instructions, and write new ones. Every change is recorded and can be rolled back.": "Un modello può seguire istruzioni salvate, e scriverne di nuove. Ogni modifica viene registrata e si può annullare.",
        "Record memories": "Registrare memorie",
        "Let a model add and forget short facts about this person. Without it, the memories it already has are still shown to it every turn.": "Un modello può aggiungere e dimenticare brevi fatti su questa persona. Senza questo permesso, le memorie che ha già gli vengono comunque mostrate a ogni turno.",
        "Write skills": "Scrivere abilità",
        "Let a model write new skills and change existing ones. Without it, it follows the skills that are there and cannot add to them — which is the setting for an instance whose skills are curated by hand.": "Un modello può scrivere nuove abilità e modificare quelle esistenti. Senza questo permesso segue le abilità che ci sono e non può aggiungerne — che è l'impostazione per un'istanza le cui abilità sono curate a mano.",
        "Manage their own data groups": "Gestire i propri gruppi di dati",
        "Make personal data groups, choose which of them each connection reads for this person, and move their own records between groups.": "Creare gruppi di dati personali, scegliere quale di essi legge ogni connessione per questa persona, e spostare i propri record tra i gruppi.",
        "Use the API": "Usare l'API",
        "Make API tokens and sign devices in (the LLeMbas CLI's /login): their own models through /v1, as themselves, counted in their usage.": "Creare token API e far accedere dispositivi (il /login della CLI di LLeMbas): i propri modelli tramite /v1, a proprio nome, conteggiati nel proprio consumo.",
        "See who signed in, who changed what and which devices were signed in, across the instance.": "Vedere chi ha effettuato l'accesso, chi ha cambiato cosa e quali dispositivi hanno effettuato l'accesso, su tutta l'istanza.",
        "Workspace": "Spazio di lavoro",
        "Agent": "Agente",
        "API": "API",
        "Tools a model may use": "Strumenti che un modello può usare",
        "Agents, devices and the API": "Agenti, dispositivi e API",
        "Scheduling and reports": "Pianificazione e report",
        "Other people": "Altre persone",
        "Start new chats.": "Avviare nuove chat.",
        "Delete your own chats.": "Eliminare le proprie chat.",
        "Give a chat its own system prompt.": "Dare a una chat il suo prompt di sistema.",
        "Change temperature, top-p and the like for a chat.": "Cambiare temperatura, top-p e simili per una chat.",
        "Switch a chat to another model.": "Passare una chat a un altro modello.",
        "Attach images, PDFs and text files to a message.": "Allegare a un messaggio immagini, PDF e file di testo.",
        "Look things up on the web while answering.": "Cercare sul web mentre risponde.",
        "Read a web page from its address.": "Leggere una pagina web dal suo indirizzo.",
        "Draw pictures in the conversation.": "Disegnare immagini nella conversazione.",
        "Call the HTTP tools an administrator has defined.": "Chiamare gli strumenti HTTP definiti da un amministratore.",
        "Use tools from the MCP servers an administrator has added.": "Usare gli strumenti dei server MCP aggiunti da un amministratore.",
        'Hand a self-contained task to a subagent.': 'Affidare un compito autonomo a uno sottoagente.',
        "Stop mid-reply and ask you a question.": "Fermarsi a metà risposta e farti una domanda.",
        "Start agent chats on a LLeMbas CLI you have linked.": "Avviare chat agente su una LLeMbas CLI che hai collegato.",
        "Open a shell on your linked device from an agent chat.": "Aprire una shell sul tuo dispositivo collegato da una chat agente.",
        "Make API tokens and sign the LLeMbas CLI in as you.": "Creare token API e far accedere la LLeMbas CLI a tuo nome.",
        "Set work to run later, once or on a timetable.": "Impostare lavoro da eseguire più tardi, una volta o secondo un calendario.",
        "Speak a message instead of typing it.": "Pronunciare un messaggio invece di scriverlo.",
        "Have replies read aloud.": "Farsi leggere le risposte ad alta voce.",
        "Let a model see what it remembers about you.": "Un modello può vedere cosa ricorda di te.",
        "Let a model add and forget facts about you.": "Un modello può aggiungere e dimenticare fatti su di te.",
        "Let a model follow your saved skills.": "Un modello può seguire le abilità che hai salvato.",
        "Let a model write and change skills.": "Un modello può scrivere e modificare abilità.",
        "Make your own data groups and choose what each connection reads.": "Creare i propri gruppi di dati e scegliere cosa legge ogni connessione.",
        "Read the instance's audit log.": "Leggere il registro di audit dell'istanza.",
        "Everything is shown to you before it happens.": "Ti viene mostrato tutto prima che accada.",
        "Files are read and written freely; commands are shown to you first.": "I file vengono letti e scritti liberamente; i comandi ti vengono mostrati prima.",
        "Nothing is shown to you first. Only for work you would do yourself.": "Non ti viene mostrato niente prima. Solo per lavori che faresti tu stesso.",
        "Reads freely, changes nothing, and finishes by proposing a plan.": "Legge liberamente, non cambia nulla, e alla fine propone un piano.",
        "A terminal opens only on a linked LLeMbas CLI device.": "Un terminale si apre solo su un dispositivo LLeMbas CLI collegato.",
        "This instance already has as many terminals open as it allows. Close one, or ask an administrator to raise the limit.": "Questa istanza ha già aperti tutti i terminali che consente. Chiudine uno, o chiedi a un amministratore di alzare il limite.",
        "No audio endpoint has been configured.": "Non è stato configurato alcun endpoint audio.",
        "The transcription endpoint returned no text.": "L'endpoint di trascrizione non ha restituito alcun testo.",
        "The endpoint returned a response that was not JSON.": "L'endpoint ha restituito una risposta che non era JSON.",
        "Waybread for the long road of thought.": "Pan di via per la lunga strada del pensiero.",
        "Speak friend and enter.": "Di' amico, ed entra.",
        "No road from here": "Da qui non c'è strada",
        "The Road goes ever on and on — but not without a connection.": "La Strada va sempre avanti — ma non senza una connessione.",
        "Speak friend and enter. This door is not yours to open.": "Di' amico, ed entra. Questa porta, però, non tocca a te aprirla.",
        "Not all those who wander are lost. This page, however, is.": "Non tutti quelli che vagano sono perduti. Questa pagina, però, sì.",
        "The Road goes ever on, but this stretch of it has washed out.": "La Strada va sempre avanti, ma questo tratto è stato portato via dall'acqua.",
        "This chat has no model selected.": "Questa chat non ha alcun modello selezionato.",
        "No enabled connection currently offers the model '%(model)s'. Pick another model for this chat.": "Nessuna connessione attiva offre al momento il modello '%(model)s'. Scegli un altro modello per questa chat.",
        "This chat belongs to the data group %(chat_group)s, and its model is now in %(model_group)s, so it cannot be sent this chat's history. Pick a model in %(chat_group)s, or start a new chat.": "Questa chat appartiene al gruppo di dati %(chat_group)s, e il suo modello ora è in %(model_group)s, quindi non gli si può inviare la cronologia di questa chat. Scegli un modello in %(chat_group)s, o avvia una nuova chat.",
        "The default group cannot be deleted.": "Il gruppo predefinito non può essere eliminato.",
        "%(n)s %(label)s": "%(label)s: %(n)s",
        "The group still holds %(listed)s. Move them out first.": "Il gruppo contiene ancora %(listed)s. Spostali prima altrove.",
        "This account cannot run agent chats.": "Questo account non può eseguire chat agente.",
        "This instance serves the API only; agent chats are switched off.": "Questa istanza serve solo l'API; le chat agente sono disattivate.",
        "Agent chats are switched off on this instance.": "Le chat agente sono disattivate su questa istanza.",
        "You no longer have permission to run agent chats.": "Non hai più il permesso di eseguire chat agente.",
        "This chat's device is no longer signed in as you.": "Il dispositivo di questa chat non è più connesso a tuo nome.",
        "Taking in what you just added…": "Elaborazione di ciò che hai appena aggiunto…",
        "The device reported an error.": "Il dispositivo ha segnalato un errore.",
        "That image's dimensions are implausibly large.": "Le dimensioni di questa immagine sono inverosimilmente grandi.",
        "That image could not be read. Is it corrupt?": "Impossibile leggere questa immagine. È danneggiata?",
        "That file is not text, and is not a format LLeMbas can read.": "Questo file non è testo, né un formato che LLeMbas sa leggere.",
        "That is not an image.": "Questa non è un'immagine.",
        "That file is empty.": "Questo file è vuoto.",
        "Files must be under %(mb)s MB.": "I file devono essere sotto i %(mb)s MB.",
        "Something went wrong while generating this reply.": "Qualcosa è andato storto durante la generazione di questa risposta.",
        "Summarising earlier messages…": "Riassunto dei messaggi precedenti…",
        "Your reply is ready.": "La tua risposta è pronta.",
        "Waiting for your answer…": "In attesa della tua risposta…",
        "Waiting for your answers…": "In attesa delle tue risposte…",
        "Waiting for you to allow %(tool)s…": "In attesa che tu consenta %(tool)s…",
        "Waiting for you to allow %(n)s actions…": "In attesa che tu consenta delle azioni: %(n)s…",
        "A memory cannot be empty.": "Una memoria non può essere vuota.",
        "There are already %(n)s memories, which is the limit, so nothing was saved. Do not remove one to make room — you are not shown all of them and would be guessing. Say that the limit has been reached, and put this in a note instead.": "Ci sono già %(n)s memorie, che è il limite, quindi non è stato salvato nulla. Non rimuoverne una per fare spazio — non le vedi tutte e andresti a indovinare. Di' che il limite è stato raggiunto, e metti invece questa informazione in una nota.",
        "A reply is still being written in one of your chats. Stop it, or wait for it to finish, and try again.": "In una delle tue chat si sta ancora scrivendo una risposta. Fermala, o aspetta che finisca, e riprova.",
        "%(n)s replies are still being written in your chats. Stop them, or wait for them to finish, and try again.": "Risposte ancora in scrittura nelle tue chat: %(n)s. Fermale, o aspetta che finiscano, e riprova.",
        "Your schedule “%(title)s” is running right now. Try again when it has finished.": "La tua pianificazione “%(title)s” è in esecuzione proprio ora. Riprova quando ha finito.",
        "That does not describe a time anything could run at. Say when it should happen — a date and time, or how often.": "Questo non descrive un momento in cui si possa eseguire qualcosa. Di' quando deve succedere — una data e un'ora, o quanto spesso.",
        "That schedule has no next run — its time has already passed.": "Questa pianificazione non ha una prossima esecuzione — il suo momento è già passato.",
        "You already have %(limit)s schedules, which is the most this instance allows. Remove one before adding another.": "Hai già %(limit)s pianificazioni, il massimo che questa istanza consente. Rimuovine una prima di aggiungerne un'altra.",
        "Start a session": "Inizia una sessione",
        "Open a fresh conversation with nothing assumed.": "Apri una conversazione nuova, senza presupposti.",
        "What can you do?": "Cosa sai fare?",
        "Have the model say which tools, instructions and limits it has.": "Fatti dire dal modello quali strumenti, istruzioni e limiti ha.",
        "Show me some code": "Mostrami un po' di codice",
        "See how the model writes, in a language of its own choosing.": "Guarda come scrive il modello, in un linguaggio scelto da lui.",
        "Tell me something": "Dimmi qualcosa",
        "A fact worth knowing, from a subject picked at random.": "Un fatto che vale la pena sapere, su un argomento scelto a caso.",
        "Fetching pages": "Recupero di pagine",
        "Asking you questions": "Farti domande",
        "Generating images": "Generazione di immagini",
        "Scheduling work": "Pianificazione del lavoro",
        'Sending subagents': 'Invio di sottoagenti',
        "Running commands": "Esecuzione di comandi",
        "Updating in a moment — try again shortly.": "Aggiornamento tra un attimo — riprova a breve.",
        "The backup before the update failed, so nothing was requested: %(error)s": "Il backup prima dell'aggiornamento è fallito, quindi non è stato richiesto nulla: %(error)s",
        "The file was empty.": "Il file era vuoto.",
        "Images must be under %(mb)s MB.": "Le immagini devono essere sotto i %(mb)s MB.",
        "That does not look like a PNG, JPEG, WEBP or GIF image.": "Non sembra un'immagine PNG, JPEG, WEBP o GIF.",
        "Switch to the light theme": "Passa al tema chiaro",
        "Switch to the dark theme": "Passa al tema scuro",
        "Copied": "Copiato",
        "Upload failed.": "Caricamento fallito.",
        "Attach a web page": "Allega una pagina web",
        "The page is fetched now and its text attached, so it will not change between writing this and sending it.": "La pagina viene recuperata ora e ne viene allegato il testo, così non cambia tra quando scrivi e quando invii.",
        "Fetch": "Recupera",
        "Close": "Chiudi",
        "Where this chat works on the device: its trusted places and anything in them. The device has the last word.": "Dove lavora questa chat sul dispositivo: le sue posizioni attendibili e tutto ciò che contengono. L'ultima parola spetta al dispositivo.",
        "Where this chat starts, and what a relative path is measured from. You can walk anywhere the account can reach.": "Dove inizia questa chat, e da dove si misura un percorso relativo. Puoi andare ovunque l'account possa arrivare.",
        "Path": "Percorso",
        "Use this directory": "Usa questa cartella",
        "Could not reach that machine.": "Impossibile raggiungere quella macchina.",
        "Already installed — you are using the installed app now.": "Già installata — stai usando ora l'app installata.",
        "This page is not a secure context, so the browser will not install it. That means plain http, or https with a certificate this device does not trust — a private or self-signed certificate has to be installed on the device before any browser will treat the site as secure.": "Questa pagina non è un contesto sicuro, quindi il browser non la installerà. Significa http semplice, o https con un certificato di cui questo dispositivo non si fida — un certificato privato o autofirmato va installato sul dispositivo prima che un browser tratti il sito come sicuro.",
        "The service worker could not be registered, so the browser will not offer an install. The usual cause is a certificate this device does not trust. The browser said: %(reason)s": "Non è stato possibile registrare il service worker, quindi il browser non proporrà l'installazione. Di solito la causa è un certificato di cui questo dispositivo non si fida. Il browser ha detto: %(reason)s",
        "This browser does not support installing. On iOS, use Share → Add to Home Screen.": "Questo browser non supporta l'installazione. Su iOS, usa Condividi → Aggiungi alla schermata Home.",
        "Everything this end is ready and your browser has not offered an install. Some never do — Firefox and desktop Safari — and Chrome will not offer one twice for the same app.": "Da questa parte è tutto pronto e il tuo browser non ha proposto l'installazione. Alcuni non lo fanno mai — Firefox e Safari desktop — e Chrome non la propone due volte per la stessa app.",
        "A new version is ready. Reload to use it.": "È pronta una nuova versione. Ricarica per usarla.",
        "Reload": "Ricarica",
        "Stop recording": "Ferma la registrazione",
        "Transcription failed.": "Trascrizione fallita.",
        "Nothing was heard in that recording.": "In quella registrazione non si è sentito nulla.",
        "The microphone needs HTTPS or localhost. This page is served over plain HTTP, so the browser will not grant it.": "Il microfono richiede HTTPS o localhost. Questa pagina è servita su HTTP semplice, quindi il browser non lo concede.",
        "That reply could not be read out.": "Impossibile leggere ad alta voce quella risposta.",
        "Open the command menu": "Apri il menu dei comandi",
        "Send, from anywhere on the page": "Invia, da qualsiasi punto della pagina",
        "Dictate": "Detta",
        "Read the last reply aloud": "Leggi ad alta voce l'ultima risposta",
        "Sidebar": "Barra laterale",
        "↑ in an empty box": "↑ in un campo vuoto",
        "Edit your last message": "Modifica il tuo ultimo messaggio",
        "Close what is open, or stop the reply": "Chiudi ciò che è aperto, o ferma la risposta",
        "Copy and paste inside the terminal": "Copia e incolla nel terminale",
        "Commands and keyboard shortcuts": "Comandi e scorciatoie da tastiera",
        "Tokens and context used by this chat": "Token e contesto usati da questa chat",
        "Usage": "Consumo",
        "Could not read this chat's usage.": "Impossibile leggere il consumo di questa chat.",
        "How hard a reasoning model should think": "Quanto deve ragionare un modello di ragionamento",
        "Approval mode: manual, edit, auto or plan": "Modalità di approvazione: manual, edit, auto o plan",
        "Modes: manual, edit, auto, plan.": "Modalità: manual, edit, auto, plan.",
        "“%(mode)s” is not a mode.": "“%(mode)s” non è una modalità.",
        "Mode set to %(mode)s.": "Modalità impostata su %(mode)s.",
        "Rename this chat": "Rinomina questa chat",
        "the new title": "il nuovo titolo",
        "Give it a title: /title Something.": "Dagli un titolo: /title Qualcosa.",
        "Renamed.": "Rinominata.",
        "Show or hide the terminal": "Mostra o nascondi il terminale",
        "Show or hide the request inspector": "Mostra o nascondi l'ispettore delle richieste",
        "Show or hide the sidebar": "Mostra o nascondi la barra laterale",
        "Draw a picture": "Disegna un'immagine",
        "what to draw": "cosa disegnare",
        "Say what to draw: /image a red bicycle in the rain.": "Di' cosa disegnare: /image una bicicletta rossa sotto la pioggia.",
        "Could not start the image.": "Impossibile avviare l'immagine.",
        "Start a new chat": "Avvia una nuova chat",
        "Start a temporary chat that saves nothing": "Avvia una chat temporanea che non salva nulla",
        "Carry on from where the reply stopped": "Riprendi da dove si è fermata la risposta",
        "There is no reply to continue yet.": "Non c'è ancora una risposta da continuare.",
        "Stop the reply being written": "Ferma la risposta in scrittura",
        "Nothing is being written.": "Non si sta scrivendo nulla.",
        "Your devices: the LLeMbas CLI signed in as you": "I tuoi dispositivi: la LLeMbas CLI connessa a tuo nome",
        "Your scheduled tasks": "Le tue attività pianificate",
        "Effort set to %(level)s.": "Sforzo impostato su %(level)s.",
        "Already summarising.": "Riassunto già in corso.",
        "Summarise everything before the last reply? The messages stay in the transcript; they just stop being sent to the model.": "Riassumere tutto ciò che precede l'ultima risposta? I messaggi restano nella trascrizione; smettono solo di essere inviati al modello.",
        "Compact this chat": "Compatta questa chat",
        "Summarising the earlier messages…": "Riassunto dei messaggi precedenti…",
        "Could not compact.": "Impossibile compattare.",
        "Could not compact this chat.": "Impossibile compattare questa chat.",
        "No command called “%(name)s”. It will be sent as a message.": "Nessun comando chiamato “%(name)s”. Verrà inviato come messaggio.",
        "Commands": "Comandi",
        "Commands and shortcuts": "Comandi e scorciatoie",
        "Keyboard": "Tastiera",
        "A message that starts with a slash but is not a command is sent as written. Type <span class='mono'>//</span> to start one with a literal slash.": "Un messaggio che inizia con una barra ma non è un comando viene inviato così com'è scritto. Scrivi <span class='mono'>//</span> per iniziarne uno con una barra letterale.",
        "↑↓ choose · Tab complete · Enter run · Esc dismiss": "↑↓ scegli · Tab completa · Enter esegui · Esc chiudi",
        "↑↓ choose · Enter attach · Esc dismiss": "↑↓ scegli · Enter allega · Esc chiudi",
        "Esc dismiss": "Esc chiudi",
        "Could not attach that.": "Impossibile allegarlo.",
        "Choose a connection above, and this panel will open a shell on it.": "Scegli una connessione qui sopra, e questo pannello vi aprirà una shell.",
        "Could not connect. If this instance is behind a proxy, it may not be passing WebSocket upgrades through.": "Impossibile connettersi. Se questa istanza è dietro un proxy, potrebbe non lasciar passare gli upgrade a WebSocket.",
        "Connected. This shell is also open in another tab, and they share a size.": "Connesso. Questa shell è aperta anche in un'altra scheda, e le due condividono la dimensione.",
        "Connected.": "Connesso.",
        "Reconnecting…": "Riconnessione…",
        "The terminal could not be loaded.": "Impossibile caricare il terminale.",
        "This shell did not load the LLeMbas command markers, so there is no way to tell where the output of one command ends.": "Questa shell non ha caricato i marcatori di comando di LLeMbas, quindi non c'è modo di capire dove finisce l'output di un comando.",
        "Commands are no longer attached automatically.": "I comandi non vengono più allegati automaticamente.",
        "Every command you run will be put into the message box.": "Ogni comando che esegui verrà messo nel campo del messaggio.",
        "Every command you run will be sent as a message on its own.": "Ogni comando che esegui verrà inviato come messaggio a sé.",
        "Nothing to send: select some output first.": "Niente da inviare: seleziona prima un po' di output.",
        "Copied the last of the screen, as it appeared. This shell does not mark where commands begin.": "Copiata l'ultima parte dello schermo, così come appariva. Questa shell non segna dove iniziano i comandi.",
        "Copied.": "Copiato.",
        "Value": "Valore",
        "OK": "OK",
        "Model switched to %(model)s": "Modello cambiato in %(model)s",
        "%(n)s new arrivals": "Nuovi arrivi: %(n)s",
        "New message": "Nuovo messaggio",
        "Reply ready in “%(title)s”": "Risposta pronta in “%(title)s”",
        "This browser has no notifications to offer.": "Questo browser non ha notifiche da offrire.",
        "Notifications are blocked for this site in your browser's own settings, which is the only place that can be undone.": "Le notifiche per questo sito sono bloccate nelle impostazioni del tuo browser, che è l'unico posto in cui si può annullare.",
        "Left off — nothing was changed.": "Lasciate disattivate — non è cambiato nulla.",
        "Notifications on, including while LLeMbas is closed.": "Notifiche attive, anche quando LLeMbas è chiuso.",
        "Notifications on while LLeMbas is open.": "Notifiche attive mentre LLeMbas è aperto.",
        "Let LLeMbas tell you when a reply, a report or a scheduled run arrives while you are looking at something else?": "Vuoi che LLeMbas ti avvisi quando arriva una risposta, un report o un'esecuzione pianificata mentre stai guardando altro?",
        "Turn on": "Attiva",
        "Not now": "Non ora",
        "Turn off notifications": "Disattiva le notifiche",
        "Blocked for this site in your browser's settings, which is the only place that can be undone.": "Bloccate per questo sito nelle impostazioni del browser, che è l'unico posto in cui si può annullare.",
        "On in this browser. Nothing is shown while you are looking at the page.": "Attive in questo browser. Non viene mostrato nulla mentre stai guardando la pagina.",
        "Off in this browser.": "Disattivate in questo browser.",
        "Stop generating": "Ferma la generazione",
        "Send — it waits for its turn": "Invia — aspetta il suo turno",
        "Sent now, taken in at the reply's next step or after it": "Inviato ora, preso in carico al passo successivo della risposta o dopo",
        "the connection's own default": "il predefinito della connessione",
        "Choose a connection first — there is nothing to browse without one.": "Scegli prima una connessione — senza, non c'è niente da sfogliare.",
    }
)

# --- 2.2.0: Anthropic connections and provider names -------------------------------------------
MESSAGES.update(
    {
        "Provider name": "Nome del provider",
        "Type": "Tipo",
        "How clients such as the LLeMbas CLI name this connection's models: <code>provider/model</code>, for example <code>llama/bonsai</code>. Lowercase letters, digits and hyphens, unique among connections.": "Il nome con cui i client come LLeMbas CLI indicano i modelli di questa connessione: <code>provider/model</code>, per esempio <code>llama/bonsai</code>. Lettere minuscole, cifre e trattini, unico tra le connessioni.",
        "llama": "llama",
        "A provider name is 1 to 32 lowercase letters, digits and hyphens, and starts with a letter or a digit.": "Un nome di provider è fatto da 1 a 32 lettere minuscole, cifre e trattini, e inizia con una lettera o una cifra.",
        "The connection “%(name)s” already uses the provider name “%(provider)s”.": "La connessione «%(name)s» usa già il nome di provider «%(provider)s».",
    }
)

# --- 2.3.0: sidebar and search -------------------------------------------
MESSAGES.update(
    {
        "Which sessions to show on %(device)s": "Quali sessioni mostrare su %(device)s",
        "All sessions": "Tutte le sessioni",
        "Active sessions": "Sessioni attive",
        "Archived sessions": "Sessioni archiviate",
        "No archived sessions.": "Nessuna sessione archiviata.",
        "No active sessions.": "Nessuna sessione attiva.",
        "Search…": "Cerca…",
        "What to search": "Cosa cercare",
        "Chats & agent sessions": "Chat e sessioni agente",
        "Type a word or a phrase to search everything you have here.": "Scrivi una parola o una frase per cercare in tutto ciò che hai qui.",
        "Show all": "Mostra tutto",
        "archived": "archiviata",
        "Nothing matches “%(q)s”.": "Nulla corrisponde a “%(q)s”.",
    }
)

# --- 2.3.0: settings window and composer ---------------------------------
MESSAGES.update(
    {
        "Open as a page": "Apri come pagina",
    }
)

# --- 2.4.0: credits worth money, every AI service over the API, the phone folder menu ---
MESSAGES.update(
    {
        "More for the folder %(name)s": "Altro per la cartella %(name)s",
        "Price": "Prezzo",
        "Chat models answer through the API's chat completions; embedding models only through its embeddings. A model saved before this existed answers both until it is set.": "I modelli di chat rispondono tramite le chat completions dell'API; i modelli di embedding solo tramite i suoi embeddings. Un modello salvato prima di questa impostazione risponde a entrambi finché non viene impostato.",
        "Cost": "Costo",
    }
)

# --- 1.1: the agent's directory, picked from the ones already used ---------------
MESSAGES.update(
    {
        "Choose a directory": "Scegli una cartella",
        "Recent directories": "Cartelle recenti",
        "Browse…": "Sfoglia…",
        "Choose the directory this agent works in before sending.": "Prima di inviare, scegli la cartella in cui lavora questo agente.",
    }
)

MESSAGES.update(
    {
        "Local": "Locale",
        "This computer (%(host)s)": "Questo computer (%(host)s)",
        "This computer allows no folders yet. Add one in LLeMbas Desktop, or run <code>%(command)s</code>.": "Questo computer non consente ancora nessuna cartella. Aggiungine una in LLeMbas Desktop, oppure esegui <code>%(command)s</code>.",
        "This device allows no folders yet. Add one there in LLeMbas Desktop, or run <code>%(command)s</code> on it.": "Questo dispositivo non consente ancora nessuna cartella. Aggiungine una lì in LLeMbas Desktop, oppure eseguici <code>%(command)s</code>.",
    }
)

# --- 1.3: the plan in every chat, and Plan mode for a chat --------------------
MESSAGES.update(
    {
        "An older override, saved for <code>%(key)s</code> before it became part of this fragment — review it: it is no longer sent.": "Una modifica precedente, salvata per <code>%(key)s</code> prima che diventasse parte di questo frammento — rivedila: non viene più inviata.",
        "Mode": "Modalità",
        "Answers and acts as usual.": "Risponde e agisce come al solito.",
        "Normal": "Normale",
        "Approving ends Plan mode: the model carries the plan out in this reply, keeping it current above the message box.": "Approvare termina la modalità Plan: il modello esegue il piano in questa risposta e lo tiene aggiornato sopra la casella del messaggio.",
        "Carry out this plan? The model works through it in order, and the plan stays above the message box while it does.": "Eseguire questo piano? Il modello lo segue in ordine e il piano resta sopra la casella del messaggio nel frattempo.",
        "Show the whole plan": "Mostra tutto il piano",
        "This chat has no plan.": "Questa chat non ha un piano.",
        "Waiting for you to look at the plan…": "In attesa che tu guardi il piano…",
        "Ask it something back": "Fare una domanda a sua volta",
        "Your question for the model…": "La tua domanda per il modello…",
        "Keeping a plan": "Tenere un piano",
    }
)

# --- 1.6.0: background jobs, the helper panel, the subagent preamble ---
MESSAGES["A reply can hand a self-contained piece of work to a second model that runs on its own and reports back — several at once, which is what makes research fan out instead of queueing, and in the background, so the reply carries on and is told when the subagent is done. There are two kinds: explore, which reads and searches only, and general, which may also change things the chat itself may change. An agent chat's subagents run on its linked device instead, under the device's own limits."] = "Una risposta può affidare un lavoro autonomo a un secondo modello che lavora da solo e riferisce — più d'uno alla volta, ed è per questo che la ricerca si ramifica invece di mettersi in coda; e in secondo piano, così la risposta prosegue e viene avvisata quando lo sottoagente ha finito. Ne esistono due tipi: explore, che legge e cerca soltanto, e general, che può anche modificare ciò che la chat stessa può modificare. Gli sottoagenti di una chat agente girano invece sul suo dispositivo collegato, entro i limiti del dispositivo."
MESSAGES['%(job)s asks:'] = '%(job)s chiede:'
MESSAGES['Subagent'] = 'Sottoagente'
MESSAGES['Close the subagent panel'] = 'Chiudi il pannello dello sottoagente'
MESSAGES['Open a subagent from the strip above the composer to follow it here.'] = 'Apri uno sottoagente dalla striscia sopra il campo del messaggio per seguirlo qui.'
MESSAGES['subagent'] = 'sottoagente'
MESSAGES['Stop'] = 'Ferma'
MESSAGES['A message to the subagent'] = 'Un messaggio per lo sottoagente'
MESSAGES['Message the subagent — it reads it at its next step; a finished one is started again with it'] = 'Scrivi allo sottoagente — lo legge al passo successivo; uno terminato viene riavviato con esso'
MESSAGES['From the main agent'] = "Dall'agente principale"
MESSAGES['The task'] = 'Il compito'
MESSAGES['Working…'] = 'Al lavoro…'
MESSAGES['Background jobs'] = 'Lavori in secondo piano'
MESSAGES['Running for %(time)s'] = 'In corso da %(time)s'
MESSAGES['Follow this subagent'] = 'Segui questo sottoagente'
MESSAGES['Follow this subagent and message it'] = 'Segui questo sottoagente e scrivigli'
MESSAGES['Stop %(job)s'] = 'Ferma %(job)s'
MESSAGES['Stop this job'] = 'Ferma questo lavoro'
MESSAGES['Scheduled run'] = 'Esecuzione pianificata'
MESSAGES['The device did not answer in time.'] = 'Il dispositivo non ha risposto in tempo.'
MESSAGES['Not done: %(error)s'] = 'Non fatto: %(error)s'
MESSAGES['That job is not here any more.'] = "Quel lavoro non c'è più."
MESSAGES['Write something to send.'] = 'Scrivi qualcosa da inviare.'
MESSAGES["That subagent's conversation is gone, so it cannot be messaged."] = "La conversazione di quello sottoagente non c'è più, quindi non gli si può scrivere."
MESSAGES['running'] = 'in corso'
MESSAGES['done'] = 'finito'
MESSAGES['lost'] = 'perso'

# The app's door (/api/v2) and its notifications.
MESSAGES['Read and write your chats, as the web interface does'] = 'Leggere e scrivere le tue chat, come fa l’interfaccia web'
MESSAGES['A reply is waiting'] = 'Una risposta è in attesa'
MESSAGES['A reply is waiting for your answer.'] = 'Una risposta attende la tua risposta.'
MESSAGES['That push address cannot be used: it must be https and reachable from here.'] = 'Questo indirizzo di notifica non è utilizzabile: deve essere https e raggiungibile da qui.'

# Stopping a reply, and why the microphone did not open.
MESSAGES['Stopping…'] = 'Interruzione in corso…'
MESSAGES['The reply could not be stopped. Try again.'] = 'Impossibile interrompere la risposta. Riprova.'
MESSAGES["Microphone access was refused. Allow it for this site in the browser's address bar or site settings, then try again."] = "L'accesso al microfono è stato negato. Consentilo per questo sito dalla barra degli indirizzi o dalle impostazioni del sito nel browser, poi riprova."
MESSAGES['No microphone was found. Connect one, or check that the system can see it, then try again.'] = 'Nessun microfono trovato. Collegane uno o verifica che il sistema lo rilevi, poi riprova.'
MESSAGES['The microphone is in use by another application, or the system would not let the browser open it.'] = "Il microfono è usato da un'altra applicazione, oppure il sistema non ha permesso al browser di aprirlo."
MESSAGES['The microphone could not be opened (%(error)s).'] = 'Impossibile aprire il microfono (%(error)s).'
MESSAGES['Move to folder'] = 'Sposta nella cartella'
MESSAGES['Move'] = 'Sposta'
MESSAGES['No folder'] = 'Nessuna cartella'
MESSAGES['Order saved.'] = 'Ordine salvato.'
MESSAGES['Move %(name)s: drag, or use the arrow keys'] = 'Sposta %(name)s: trascina o usa i tasti freccia'
MESSAGES['Drag to put in order'] = 'Trascina per ordinare'
MESSAGES['That did not work.'] = 'Non ha funzionato.'
MESSAGES['That file is not here any more.'] = "Questo file non c'è più."
MESSAGES['That is not a path.'] = 'Questo non è un percorso.'
MESSAGES['That did not work: %(reason)s'] = 'Non ha funzionato: %(reason)s'
MESSAGES['Uploaded.'] = 'Caricato.'
MESSAGES['Nothing was uploaded.'] = 'Non è stato caricato nulla.'
MESSAGES['A folder needs a name without a slash.'] = 'Una cartella ha bisogno di un nome senza barra.'
MESSAGES['Folder made.'] = 'Cartella creata.'
MESSAGES['A name cannot be empty or hold a slash.'] = 'Un nome non può essere vuoto né contenere una barra.'
MESSAGES['Moved.'] = 'Spostato.'
MESSAGES['Moved to the trash.'] = 'Spostato nel cestino.'
MESSAGES['Restored.'] = 'Ripristinato.'
MESSAGES['That version is the current one again.'] = 'Quella versione è di nuovo quella attuale.'
MESSAGES['This file changed since you opened it. Reload it, or save anyway.'] = "Il file è cambiato da quando l'hai aperto. Ricaricalo o salva comunque."
MESSAGES['The files are back as they were.'] = "I file sono tornati com'erano."
MESSAGES['Nothing to put back.'] = "Non c'è niente da ripristinare."
MESSAGES['No access'] = 'Nessun accesso'
MESSAGES['Read only'] = 'Sola lettura'
MESSAGES['Read and write'] = 'Lettura e scrittura'
MESSAGES['Read, write and commit'] = 'Lettura, scrittura e commit'
MESSAGES['That data group no longer exists.'] = 'Quel gruppo di dati non esiste più.'
MESSAGES['What this chat may reach'] = 'A cosa può accedere questa chat'
MESSAGES['Tick what the chat may use, and how. Everything below a ticked folder comes with it unless you tick it differently. The chat never gets more than you have yourself, or more than its data group allows.'] = 'Spunta ciò che la chat può usare, e come. Tutto ciò che sta sotto una cartella spuntata viene con essa, a meno che tu non lo spunti diversamente. La chat non ottiene mai più di quanto hai tu, né più di quanto consente il suo gruppo di dati.'
MESSAGES["Back to the data group's preset."] = "Tornata all'impostazione del gruppo di dati."
MESSAGES['What a new chat in %(name)s starts with'] = 'Con cosa inizia una nuova chat in %(name)s'
MESSAGES['A new chat in this data group may reach what is ticked here, until somebody changes it for their chat. Nothing ticked means everything its person has.'] = 'Una nuova chat in questo gruppo di dati può accedere a ciò che è spuntato qui, finché qualcuno non lo cambia per la propria chat. Niente spuntato significa tutto ciò che ha la sua persona.'
MESSAGES['The most any chat in %(name)s may reach'] = 'Il massimo a cui può accedere qualsiasi chat in %(name)s'
MESSAGES['A ceiling: no chat in this data group goes above what is ticked here, whatever it is granted. Nothing ticked means no ceiling.'] = 'Un tetto: nessuna chat di questo gruppo di dati va oltre ciò che è spuntato qui, qualunque cosa le sia concessa. Niente spuntato significa nessun tetto.'
MESSAGES['Where you are'] = 'Dove sei'
MESSAGES['All files'] = 'Tutti i file'
MESSAGES['Files'] = 'File'
MESSAGES['%(n)s B'] = '%(n)s B'
MESSAGES['%(n)s KB'] = '%(n)s KB'
MESSAGES['%(n)s MB'] = '%(n)s MB'
MESSAGES['This chat has not changed any file that is still as it left it.'] = "Questa chat non ha cambiato alcun file che sia ancora come l'ha lasciato."
MESSAGES['Undoing puts these files back as they were before this chat changed them. Each is a new version, so this can be undone too.'] = "Annullare riporta questi file a com'erano prima che questa chat li cambiasse. Ognuno diventa una nuova versione, quindi anche questo si può annullare."
MESSAGES['restored'] = 'ripristinato'
MESSAGES['moved to the trash'] = 'nel cestino'
MESSAGES['changed since by someone else'] = 'cambiato poi da qualcun altro'
MESSAGES['Undo these changes'] = 'Annulla queste modifiche'
MESSAGES['an older version'] = 'una versione precedente'
MESSAGES['Open in Files'] = 'Apri in File'
MESSAGES['Download'] = 'Scarica'
MESSAGES['The page in %(name)s, sealed off from this application'] = 'La pagina in %(name)s, isolata da questa applicazione'
MESSAGES['This file is too large to show here.'] = 'Questo file è troppo grande per essere mostrato qui.'
MESSAGES['This is not a text file, so it is not shown here.'] = 'Non è un file di testo, quindi non viene mostrato qui.'
MESSAGES['Contents of %(name)s'] = 'Contenuto di %(name)s'
MESSAGES['Not here'] = 'Non è qui'
MESSAGES['Back to all files'] = 'Torna a tutti i file'
MESSAGES['What should the folder be called?'] = 'Come deve chiamarsi la cartella?'
MESSAGES['Upload'] = 'Carica'
MESSAGES['Trash'] = 'Cestino'
MESSAGES['Folders'] = 'Cartelle'
MESSAGES['Contents'] = 'Contenuto'
MESSAGES['Nothing here yet. Not even a hobbit hole.'] = 'Ancora niente qui. Nemmeno una caverna hobbit.'
MESSAGES['Size'] = 'Dimensione'
MESSAGES['Changed'] = 'Modificato'
MESSAGES['Actions'] = 'Azioni'
MESSAGES['read-only'] = 'sola lettura'
MESSAGES['mount'] = 'montaggio'
MESSAGES['More for %(name)s'] = 'Altro per %(name)s'
MESSAGES['Open'] = 'Apri'
MESSAGES['New name'] = 'Nuovo nome'
MESSAGES['Rename'] = 'Rinomina'
MESSAGES['Move “%(name)s” to the trash? It can be restored from there.'] = 'Spostare «%(name)s» nel cestino? Si può ripristinare da lì.'
MESSAGES['Move to the trash'] = 'Sposta nel cestino'
MESSAGES['The trash is empty.'] = 'Il cestino è vuoto.'
MESSAGES["Undo this chat's changes"] = 'Annulla le modifiche di questa chat'
MESSAGES['Versions'] = 'Versioni'
MESSAGES['by a chat'] = 'da una chat'
MESSAGES['Make this version the current one? The current one stays in the list.'] = "Rendere questa versione quella attuale? Quella attuale resta nell'elenco."
MESSAGES['Restore this version'] = 'Ripristina questa versione'
MESSAGES['current'] = 'attuale'
MESSAGES['Give %(path)s a level of its own'] = 'Dare a %(path)s un livello proprio'
MESSAGES['Show what is in %(path)s'] = "Mostra cosa c'è in %(path)s"
MESSAGES['Passage: not listed or readable; what is ticked inside is reached by its full path.'] = 'Passaggio: non elencato né leggibile; ciò che è spuntato dentro si raggiunge solo dal percorso completo.'
MESSAGES['As above: %(level)s'] = 'Come sopra: %(level)s'
MESSAGES['Level for %(path)s'] = 'Livello per %(path)s'
MESSAGES['Access'] = 'Accesso'
MESSAGES['Which rules'] = 'Quali regole'
MESSAGES['Preset'] = 'Predefinito'
MESSAGES['Ceiling'] = 'Tetto'
MESSAGES["These are this chat's own grants."] = 'Questi sono i permessi propri di questa chat.'
MESSAGES["This chat uses its data group's preset. Saving here gives it grants of its own."] = "Questa chat usa l'impostazione del suo gruppo di dati. Salvare qui le dà permessi propri."
MESSAGES['Another path'] = 'Un altro percorso'
MESSAGES['For a path not in the tree above.'] = "Per un percorso che non è nell'albero qui sopra."
MESSAGES['Level'] = 'Livello'
MESSAGES["Use the data group's preset"] = "Usa l'impostazione del gruppo di dati"
MESSAGES['Saving…'] = 'Salvataggio…'
MESSAGES['Not saved: the server could not be reached.'] = 'Non salvato: il server non è raggiungibile.'
MESSAGES['Changed meanwhile'] = 'Cambiato nel frattempo'
MESSAGES['Save anyway'] = 'Salva comunque'
MESSAGES['Not saved yet'] = 'Non ancora salvato'
MESSAGES['What it may reach'] = 'A cosa può accedere'
MESSAGES['Undo its file changes'] = 'Annulla le sue modifiche ai file'
MESSAGES['Files a chat may reach'] = 'File a cui una chat può accedere'
MESSAGES['The preset is what a new chat in this group may reach until its person changes it; the ceiling is the most any chat in it ever may.'] = "L'impostazione predefinita è ciò a cui può accedere una nuova chat di questo gruppo finché la sua persona non la cambia; il tetto è il massimo a cui qualsiasi chat del gruppo può mai accedere."
MESSAGES['%(failed)s did not answer (%(reason)s), so %(answered)s answered instead.'] = '%(failed)s non ha risposto (%(reason)s), quindi ha risposto %(answered)s al suo posto.'
MESSAGES['%(ms)s ms'] = '%(ms)s ms'
MESSAGES['%(name)s: balance read.'] = '%(name)s: saldo letto.'
MESSAGES['Add a fallback model'] = 'Aggiungi un modello di riserva'
MESSAGES['Add a fallback model…'] = 'Aggiungi un modello di riserva…'
MESSAGES['An admin key from the provider, used only to read what the account has spent. Never used for a reply; a reply never fails on it.'] = "Una chiave di amministrazione del fornitore, usata solo per leggere quanto ha speso l'account. Mai usata per una risposta; una risposta non fallisce mai per essa."
MESSAGES['Answering'] = 'Risponde'
MESSAGES['Answering with an error'] = 'Risponde con un errore'
MESSAGES['As detected'] = 'Come rilevato'
MESSAGES['As the provider reported it at %(when)s UTC.'] = 'Come riportato dal fornitore alle %(when)s UTC.'
MESSAGES['Balance at the provider'] = 'Saldo presso il fornitore'
MESSAGES['Billing key (optional)'] = 'Chiave di fatturazione (facoltativa)'
MESSAGES['Check balance'] = 'Controlla il saldo'
MESSAGES['Default currency'] = 'Valuta predefinita'
MESSAGES['Detect'] = 'Rileva'
MESSAGES['Detected: no'] = 'Rilevato: no'
MESSAGES['Detected: yes'] = 'Rilevato: sì'
MESSAGES['Fallback models'] = 'Modelli di riserva'
MESSAGES['Found:'] = 'Trovato:'
MESSAGES['Loading a model'] = 'Sta caricando un modello'
MESSAGES['No'] = 'No'
MESSAGES['Not checked yet'] = 'Non ancora controllato'
MESSAGES['Not detected'] = 'Non rilevato'
MESSAGES['Not read yet.'] = 'Non ancora letto.'
MESSAGES['Nothing at that address answered like a model server.'] = "Nulla a quell'indirizzo ha risposto come un server di modelli."
MESSAGES['Nothing reported.'] = 'Nulla riportato.'
MESSAGES['OpenAI-compatible (llama.cpp, llama-swap, vLLM, Ollama, LM Studio)'] = 'Compatibile con OpenAI (llama.cpp, llama-swap, vLLM, Ollama, LM Studio)'
MESSAGES["OpenRouter's answer had no credits in it."] = 'La risposta di OpenRouter non conteneva crediti.'
MESSAGES['Spent at the provider, last 30 days'] = 'Speso presso il fornitore, ultimi 30 giorni'
MESSAGES['The address could not be asked.'] = "Non è stato possibile interrogare l'indirizzo."
MESSAGES['The endpoint says %(n)s tokens (%(source)s). A number typed here wins over it; empty follows the endpoint.'] = "L'endpoint indica %(n)s token (%(source)s). Un numero scritto qui ha la precedenza; vuoto segue l'endpoint."
MESSAGES['The key was refused for this.'] = 'La chiave è stata rifiutata per questo.'
MESSAGES['The provider did not answer with a balance.'] = 'Il fornitore non ha risposto con un saldo.'
MESSAGES["The provider's own figure. A reply's cost here is this instance's estimate from the model's prices, or the provider's when it reports one."] = 'Il dato del fornitore stesso. Il costo di una risposta qui è la stima di questa istanza dai prezzi del modello, o quello del fornitore quando lo riporta.'
MESSAGES['This needs an admin key from the provider (the billing key).'] = 'Serve una chiave di amministrazione del fornitore (la chiave di fatturazione).'
MESSAGES['This provider has no balance to read.'] = 'Questo fornitore non ha un saldo da leggere.'
MESSAGES['Time to answer the last check'] = "Tempo di risposta dell'ultimo controllo"
MESSAGES["Tried in order when this model's connection cannot be reached, times out or answers with a server error, before anything of the reply was written — never on Stop or on a refused request. A reply from a fallback says which model answered, and keeps its cost. Only models in the same data group are tried. None listed: a failed reply fails, as it always has."] = 'Provati in ordine quando la connessione di questo modello non è raggiungibile, scade o risponde con un errore del server, prima che sia stato scritto qualcosa della risposta — mai su Interrompi o su una richiesta rifiutata. Una risposta di riserva dice quale modello ha risposto e ne tiene il costo. Si provano solo modelli dello stesso gruppo di dati. Nessuno in elenco: una risposta non riuscita fallisce, come sempre.'
MESSAGES['Unreachable'] = 'Non raggiungibile'
MESSAGES["What a new connection starts in, and what speech and picture prices are typed in. Each connection has its own currency for its models' prices (Connections). A reply keeps the currency it was priced in."] = 'Quella con cui parte una nuova connessione, e in cui si scrivono i prezzi di voce e immagini. Ogni connessione ha la propria valuta per i prezzi dei suoi modelli (Connessioni). Una risposta mantiene la valuta in cui è stata prezzata.'
MESSAGES["What this connection's model prices are typed in, and what a reply on one of them costs in."] = 'In cosa si scrivono i prezzi dei modelli di questa connessione, e in cosa costa una risposta su uno di essi.'
MESSAGES['What this model can do. <strong>reasoning</strong> shows the thinking block, <strong>vision</strong> lets images be sent, and <strong>tools</strong> is whether a tool list may be sent at all — turn it on for a model that does not support tool calling and every one of its replies fails. <strong>embeddings</strong> is the odd one out: it says this is not a chat model at all, but one that turns text into vectors, and it is what <a href="/admin/extraction">Extraction</a> picks from.'] = 'Cosa sa fare questo modello. <strong>reasoning</strong> mostra il blocco del ragionamento, <strong>vision</strong> permette di inviare immagini e <strong>tools</strong> dice se si può inviare un elenco di strumenti — attivalo su un modello che non supporta le chiamate agli strumenti e ogni sua risposta fallisce. <strong>embeddings</strong> è l\'eccezione: dice che non è un modello di chat, ma uno che trasforma il testo in vettori, ed è da qui che sceglie <a href="/admin/extraction">Estrazione</a>.'
MESSAGES['Where the endpoint says (llama.cpp, Ollama, LM Studio, OpenRouter and others do), it is filled in on every refresh; what you choose here always wins.'] = "Dove l'endpoint lo dice (llama.cpp, Ollama, LM Studio, OpenRouter e altri lo fanno), viene compilato a ogni aggiornamento; ciò che scegli qui vince sempre."
MESSAGES["With or without the trailing <code>/v1</code> — both are accepted. Empty takes the type's own address."] = "Con o senza il <code>/v1</code> finale: vanno bene entrambi. Vuoto prende l'indirizzo proprio del tipo."
MESSAGES['Yes'] = 'Sì'
MESSAGES['loading %(model)s'] = 'carica %(model)s'
MESSAGES['Invites'] = 'Inviti'
MESSAGES['The search index'] = "L'indice di ricerca"
MESSAGES['Files and chats are indexed as they change. A rebuild reads everything again — after changing the embedding model, or when a search misses something it should find.'] = 'File e chat vengono indicizzati man mano che cambiano. Una ricostruzione rilegge tutto: dopo aver cambiato il modello di embedding, o quando una ricerca non trova qualcosa che dovrebbe.'
MESSAGES['Waiting'] = 'In attesa'
MESSAGES['Failed'] = 'Non riusciti'
MESSAGES['Pieces'] = 'Frammenti'
MESSAGES['With a vector'] = 'Con vettore'
MESSAGES['The indexer is running.'] = "L'indicizzatore è in esecuzione."
MESSAGES['The indexer is not running.'] = "L'indicizzatore non è in esecuzione."
MESSAGES['Search by meaning is not available on this server (sqlite-vec is not installed); keywords still work.'] = 'La ricerca per significato non è disponibile su questo server (sqlite-vec non è installato); le parole chiave funzionano ancora.'
MESSAGES['Last error: %(error)s'] = 'Ultimo errore: %(error)s'
MESSAGES['The index could not be read.'] = "Impossibile leggere l'indice."
MESSAGES['Rebuild the index'] = "Ricostruisci l'indice"
MESSAGES['Logo'] = 'Logo'
MESSAGES["Shown where the instance's name is: the sidebar, the sign-in page, the empty pages. A PNG, JPEG or WebP of at most 512 KB, square looks best. The themes stay as they are."] = "Mostrato dove compare il nome dell'istanza: la barra laterale, la pagina di accesso, le pagine vuote. Un PNG, JPEG o WebP di al massimo 512 KB, meglio se quadrato. I temi restano come sono."
MESSAGES['The current logo'] = 'Il logo attuale'
MESSAGES['Logo image'] = 'Immagine del logo'
MESSAGES['Use the LLeMbas mark'] = 'Usa il marchio LLeMbas'
MESSAGES['Python in the browser'] = 'Python nel browser'
MESSAGES['Offer the python tool in chats'] = 'Offri lo strumento python nelle chat'
MESSAGES["Code runs in the person's own browser (Pyodide), never on this server, with only the files the chat hands it, and only while a page of that chat is open."] = 'Il codice viene eseguito nel browser della persona (Pyodide), mai su questo server, solo con i file che la chat gli passa e solo finché una pagina di quella chat è aperta.'
MESSAGES['Notifications when LLeMbas is closed'] = 'Notifiche quando LLeMbas è chiuso'
MESSAGES['Allow Web Push'] = 'Consenti Web Push'
MESSAGES["A browser's push goes through its maker's relay — Google's, Mozilla's or Apple's — so they learn that this server sent something, and when. What is sent says only that something is waiting, never what. Off, people still get notified while a LLeMbas page is open, and the apps are not affected."] = 'Il push di un browser passa per il servizio del suo produttore — Google, Mozilla o Apple — che così sa che questo server ha inviato qualcosa, e quando. Ciò che viene inviato dice solo che qualcosa è in attesa, mai cosa. Disattivato, le persone ricevono comunque avvisi finché una pagina di LLeMbas è aperta, e le app non ne risentono.'
MESSAGES['Nobody can sign up here on their own. Send a person an invite link: it works once, and stops working when it expires or is revoked.'] = 'Nessuno può registrarsi qui da solo. Manda un link di invito: funziona una volta e smette di funzionare quando scade o viene revocato.'
MESSAGES['The invite link'] = 'Il link di invito'
MESSAGES['Copy it now: it is not shown again. Send it to the person it is for.'] = 'Copialo ora: non verrà mostrato di nuovo. Mandalo alla persona a cui è destinato.'
MESSAGES['Copy'] = 'Copia'
MESSAGES['New invite'] = 'Nuovo invito'
MESSAGES['For one address (optional)'] = 'Per un indirizzo (facoltativo)'
MESSAGES['Then only that address can use it.'] = "Allora solo quell'indirizzo potrà usarlo."
MESSAGES['Joins as'] = 'Entra come'
MESSAGES['Organisation administrator'] = "Amministratore dell'organizzazione"
MESSAGES['An organisation administrator manages its folders and people, not the instance.'] = "Un amministratore dell'organizzazione gestisce le sue cartelle e persone, non l'istanza."
MESSAGES['Expires after'] = 'Scade dopo'
MESSAGES['1 day'] = '1 giorno'
MESSAGES['%(n)s days'] = '%(n)s giorni'
MESSAGES['Make the link'] = 'Crea il link'
MESSAGES['Waiting to be used'] = 'In attesa di essere usati'
MESSAGES['Anyone with the link'] = 'Chiunque abbia il link'
MESSAGES['Revoke this invite? Its link stops working at once.'] = 'Revocare questo invito? Il suo link smette subito di funzionare.'
MESSAGES['Join %(name)s'] = 'Unisciti a %(name)s'
MESSAGES['You are invited to %(org)s.'] = 'Sei invitato in %(org)s.'
MESSAGES['Create my account'] = 'Crea il mio account'
MESSAGES['Step 2 of 3: what this place is called. Next, a connection to your models.'] = 'Passo 2 di 3: come si chiama questo posto. Poi, una connessione ai tuoi modelli.'
MESSAGES['Organisation'] = 'Organizzazione'
MESSAGES['Your team, your company, or your own name. People you invite join it.'] = 'Il tuo team, la tua azienda o il tuo nome. Le persone che inviti vi entrano.'
MESSAGES['What a device asked to sign in here is told it is signing in to. Empty is LLeMbas.'] = 'Ciò che viene detto a un dispositivo che accede qui. Vuoto è LLeMbas.'
MESSAGES['Next: a connection'] = 'Avanti: una connessione'
MESSAGES['Skip for now'] = 'Salta per ora'
MESSAGES['Memory import'] = 'Importazione della memoria'
MESSAGES['Back to Memory'] = 'Torna a Memoria'
MESSAGES['Imported'] = 'Importati'
MESSAGES['Nothing.'] = 'Niente.'
MESSAGES['Left out'] = 'Esclusi'
MESSAGES['Export, import, forget'] = 'Esporta, importa, dimentica'
MESSAGES['Export'] = 'Esporta'
MESSAGES['Every data group'] = 'Tutti i gruppi di dati'
MESSAGES['A file you can import here or on another LLeMbas.'] = 'Un file da importare qui o su un altro LLeMbas.'
MESSAGES['Import'] = 'Importa'
MESSAGES['Into which data group'] = 'In quale gruppo di dati'
MESSAGES['The group of the same name'] = 'Il gruppo con lo stesso nome'
MESSAGES['A memory export from LLeMbas 1.7 or later. What cannot be taken is listed, with the reason.'] = "Un'esportazione della memoria da LLeMbas 1.7 o successivo. Ciò che non si può prendere è elencato, con il motivo."
MESSAGES['Forget every memory in this data group? This cannot be undone; export first if you may want them.'] = 'Dimenticare tutti i ricordi di questo gruppo di dati? Non si può annullare; esporta prima se potrebbero servirti.'
MESSAGES['Forget all'] = 'Dimentica tutto'
MESSAGES['Every memory in that data group, at once.'] = 'Tutti i ricordi di quel gruppo di dati, in una volta.'
MESSAGES['The logo can be at most 512 KB.'] = 'Il logo può essere al massimo di 512 KB.'
MESSAGES['The logo must be a PNG, JPEG or WebP image.'] = "Il logo deve essere un'immagine PNG, JPEG o WebP."
MESSAGES['Logo saved.'] = 'Logo salvato.'
MESSAGES['The LLeMbas mark is back.'] = 'Il marchio LLeMbas è tornato.'
MESSAGES['The index is being rebuilt.'] = "L'indice è in ricostruzione."
MESSAGES['This invite link is not valid.'] = 'Questo link di invito non è valido.'
MESSAGES['This invite has already been used.'] = 'Questo invito è già stato usato.'
MESSAGES['This invite has expired.'] = 'Questo invito è scaduto.'
MESSAGES['This invite is for another email address.'] = 'Questo invito è per un altro indirizzo email.'
MESSAGES['Only an administrator can invite.'] = 'Solo un amministratore può invitare.'
MESSAGES['That invite is not there any more.'] = "Quell'invito non c'è più."
MESSAGES['Invite revoked.'] = 'Invito revocato.'
MESSAGES['That data group is not one of yours.'] = 'Quel gruppo di dati non è tuo.'
MESSAGES['Forgotten.'] = 'Dimenticato.'
MESSAGES['There was nothing to forget.'] = "Non c'era niente da dimenticare."
MESSAGES['Settings'] = 'Impostazioni'
MESSAGES['Python is not switched on here.'] = 'Python non è attivo qui.'
MESSAGES['That file is too large to be a memory export.'] = "Quel file è troppo grande per essere un'esportazione della memoria."
MESSAGES['That file is not an export: it is not JSON.'] = "Quel file non è un'esportazione: non è JSON."
MESSAGES['That file is not a LLeMbas export.'] = "Quel file non è un'esportazione di LLeMbas."
MESSAGES['That export is format version %(theirs)s; this server reads version %(ours)s.'] = "Quell'esportazione è nella versione di formato %(theirs)s; questo server legge la versione %(ours)s."
MESSAGES["That is not a memory export; an administrator's export is imported elsewhere."] = "Questa non è un'esportazione della memoria; quella di un amministratore si importa altrove."
MESSAGES['That export has no items.'] = "Quell'esportazione non ha elementi."
MESSAGES['not an item'] = 'non è un elemento'
MESSAGES['not a memory (%(type)s)'] = 'non è un ricordo (%(type)s)'
MESSAGES['already remembered'] = 'già ricordato'
MESSAGES['Go to'] = 'Vai a'
MESSAGES['Go to a chat, a file, a model or a setting…'] = "Vai a una chat, un file, un modello o un'impostazione…"
MESSAGES['Commands…'] = 'Comandi…'
MESSAGES['Something new is waiting for you.'] = "C'è qualcosa di nuovo che ti aspetta."

# --- Import from 1.x and backups (2.0) ---
MESSAGES['%(count)s memories were left in the 1.x database; they come across only when asked for, into the account with the same email address.'] = "%(count)s ricordi sono rimasti nel database 1.x; arrivano solo se richiesti, nell'account con lo stesso indirizzo email."
MESSAGES['%(count)s values'] = '%(count)s valori'
MESSAGES['%(field)s did not open with the passphrase'] = '%(field)s non si è aperto con la passphrase'
MESSAGES['%(field)s was left out of the file (%(why)s)'] = '%(field)s manca nel file (%(why)s)'
MESSAGES['%(n)s notes, reports, skills and documents'] = '%(n)s note, report, abilità e documenti'
MESSAGES['%(name)s in the backup does not match its manifest.'] = '%(name)s nel backup non corrisponde al suo manifesto.'
MESSAGES['%(name)s in the backup failed its integrity check.'] = '%(name)s nel backup non ha superato il controllo di integrità.'
MESSAGES['%(path)s belongs to someone else; the import cannot write there.'] = "%(path)s appartiene a qualcun altro; l'importazione non può scriverci."
MESSAGES['%d %B %Y, %H:%M UTC'] = '%d %B %Y, %H:%M UTC'
MESSAGES['2.0 has no credits'] = 'la 2.0 non ha crediti'
MESSAGES['A backup from the list'] = "Un backup dall'elenco"
MESSAGES["A backup is one file: both databases, the uploaded files, and a manifest with every file's size and checksum. Taken while the instance runs, without stopping anything."] = "Un backup è un solo file: entrambi i database, i file caricati e un manifesto con dimensione e checksum di ogni file. Fatto mentre l'istanza è in funzione, senza fermare nulla."
MESSAGES['A restore is waiting: the backup of %(when)s (LLeMbas %(version)s). It is put in place when the service restarts; the data it replaces is kept in a pre-restore folder.'] = 'Un ripristino è in attesa: il backup del %(when)s (LLeMbas %(version)s). Viene messo al suo posto al riavvio del servizio; i dati che sostituisce restano in una cartella pre-restore.'
MESSAGES['Also bring memories across'] = 'Porta anche i ricordi'
MESSAGES["An administrator's export; a memory export is imported under Settings → Memory."] = "Un'esportazione dell'amministrazione; un'esportazione della memoria si importa in Impostazioni → Memoria."
MESSAGES['And the newest of each of the last this many weeks. Both 0 keeps every backup.'] = 'E il più recente di ciascuna delle ultime settimane, tante quante questo numero. Entrambi a 0 tengono ogni backup.'
MESSAGES['Back to Import'] = 'Torna a Importa'
MESSAGES['Back up every day'] = 'Fai un backup ogni giorno'
MESSAGES['Back up now'] = 'Fai un backup ora'
MESSAGES['Backed up: %(name)s'] = 'Backup fatto: %(name)s'
MESSAGES['Backups'] = 'Backup'
MESSAGES['Backups go to <code>%(dir)s</code> (set by <code>LEMBAS_BACKUP_DIR</code>).'] = 'I backup vanno in <code>%(dir)s</code> (impostato da <code>LEMBAS_BACKUP_DIR</code>).'
MESSAGES['Cancel the restore'] = 'Annulla il ripristino'
MESSAGES["Chats, attachments, connections and models are not imported from the 1.x database. Connections and models come from an administrator's export file."] = "Chat, allegati, connessioni e modelli non vengono importati dal database 1.x. Connessioni e modelli arrivano da un file di esportazione dell'amministrazione."
MESSAGES['Check and stage'] = 'Controlla e prepara'
MESSAGES['Choose a backup, or upload one.'] = 'Scegli un backup, o caricane uno.'
MESSAGES['Custom tool'] = 'Strumento personalizzato'
MESSAGES['Days to keep'] = 'Giorni da tenere'
MESSAGES['Delete this backup? It cannot be brought back.'] = 'Eliminare questo backup? Non si può recuperare.'
MESSAGES['Deleted.'] = 'Eliminato.'
MESSAGES['Document'] = 'Documento'
MESSAGES['Every 1.x account, a folder each'] = 'Ogni account 1.x, ciascuno nella sua cartella'
MESSAGES['Export file'] = 'File di esportazione'
MESSAGES['From an export file'] = 'Da un file di esportazione'
MESSAGES['From the 1.x database'] = 'Dal database 1.x'
MESSAGES['Image workflow'] = 'Flusso di immagini'
MESSAGES['Import the file'] = 'Importa il file'
MESSAGES['Import the library'] = 'Importa la libreria'
MESSAGES['Imported skills are files, not live skills yet: move one into <code>/skills/</code> or your own <code>skills/</code> folder to use it.'] = 'Le abilità importate per ora sono file, non abilità attive: spostane una in <code>/skills/</code> o nella tua cartella <code>skills/</code> per usarla.'
MESSAGES["In the server's time."] = "Nell'ora del server."
MESSAGES['Into the 2.0 account with the same email address only, as memories rather than files.'] = "Solo nell'account 2.0 con lo stesso indirizzo email, come ricordi e non come file."
MESSAGES['It failed: %(error)s'] = 'Non riuscito: %(error)s'
MESSAGES['Its passphrase (optional)'] = 'La sua passphrase (facoltativa)'
MESSAGES['Key'] = 'Chiave'
MESSAGES['Keys to enter again'] = 'Chiavi da reinserire'
MESSAGES['LLeMbas 2.0 started on a new database. What you want to keep from 1.x comes across here, by hand: the library from the old database, and the connections, models and services from an export file made on 1.7.'] = 'LLeMbas 2.0 è partito con un database nuovo. Quello che vuoi tenere dalla 1.x arriva qui, a mano: la libreria dal vecchio database, e connessioni, modelli e servizi da un file di esportazione fatto sulla 1.7.'
MESSAGES['Last run: %(day)s.'] = 'Ultima volta: %(day)s.'
MESSAGES['MCP server'] = 'Server MCP'
MESSAGES['None yet.'] = 'Ancora nessuno.'
MESSAGES['None: upload one instead'] = 'Nessuno: caricane uno'
MESSAGES['Note'] = 'Nota'
MESSAGES['Notes, reports, skills and knowledge from <code>lembas.db.old</code> become files in the home folder of the person you choose, under <code>Imported/</code>, private to them. The old file is only read. Running it again skips what is already there.'] = "Note, report, abilità e conoscenze da <code>lembas.db.old</code> diventano file nella cartella personale della persona che scegli, in <code>Imported/</code>, privati per lei. Il vecchio file viene solo letto. Rieseguirlo salta ciò che c'è già."
MESSAGES['Only the library of (optional)'] = 'Solo la libreria di (facoltativo)'
MESSAGES['Or a backup file'] = 'Oppure un file di backup'
MESSAGES['Passphrase'] = 'Passphrase'
MESSAGES['Passphrase for the secret key'] = 'Passphrase per la chiave segreta'
MESSAGES['Passphrase for the secret key (optional)'] = 'Passphrase per la chiave segreta (facoltativa)'
MESSAGES['Report'] = 'Report'
MESSAGES['Schedule'] = 'Pianificazione'
MESSAGES['Scheduled backups carry the secret key under this passphrase. Empty leaves it out. Keep the passphrase somewhere other than this server.'] = 'I backup pianificati contengono la chiave segreta sotto questa passphrase. Vuota la lascia fuori. Conserva la passphrase altrove, non su questo server.'
MESSAGES['Skill'] = 'Abilità'
MESSAGES['Stage this backup? At the next restart it replaces everything here.'] = 'Preparare questo backup? Al prossimo riavvio sostituisce tutto qui.'
MESSAGES['That account is not here.'] = "Quell'account non è qui."
MESSAGES['That backup is format version %(theirs)s; this server reads version %(ours)s.'] = 'Quel backup ha la versione di formato %(theirs)s; questo server legge la versione %(ours)s.'
MESSAGES['That backup is from LLeMbas %(theirs)s; only a backup from %(major)s.x can be restored here.'] = 'Quel backup è di LLeMbas %(theirs)s; qui si può ripristinare solo un backup della %(major)s.x.'
MESSAGES['That backup is not there any more.'] = "Quel backup non c'è più."
MESSAGES['That file carries no encrypted keys.'] = 'Quel file non contiene chiavi cifrate.'
MESSAGES['That file is not a LLeMbas 1.x database.'] = 'Quel file non è un database di LLeMbas 1.x.'
MESSAGES['That file is not a LLeMbas backup.'] = 'Quel file non è un backup di LLeMbas.'
MESSAGES["That file is too large to be an administrator's export."] = "Quel file è troppo grande per essere un'esportazione dell'amministrazione."
MESSAGES["That is not an administrator's export; memories are imported under Settings."] = "Questa non è un'esportazione dell'amministrazione; i ricordi si importano in Impostazioni."
MESSAGES['The 1.x database could not be read: %(error)s'] = 'Non è stato possibile leggere il database 1.x: %(error)s'
MESSAGES['The 1.x database has no account %(email)s.'] = "Il database 1.x non ha l'account %(email)s."
MESSAGES["The backup carries its secret key, but no passphrase was given: stored keys will open only if this instance's secret key is the one the backup was taken under."] = 'Il backup contiene la sua chiave segreta, ma non è stata data una passphrase: le chiavi salvate si apriranno solo se questa istanza ha la stessa chiave segreta con cui è stato fatto il backup.'
MESSAGES["The backup does not carry its secret key: stored keys will open only if this instance's secret key is the one the backup was taken under."] = 'Il backup non contiene la sua chiave segreta: le chiavi salvate si apriranno solo se questa istanza ha la stessa chiave segreta con cui è stato fatto il backup.'
MESSAGES['The backup failed: %(error)s'] = 'Il backup non è riuscito: %(error)s'
MESSAGES['The backup has no database in it.'] = "Nel backup non c'è alcun database."
MESSAGES['The backup holds a file its manifest does not name: %(name)s'] = 'Il backup contiene un file che il suo manifesto non nomina: %(name)s'
MESSAGES['The backup is checked and staged. It is put in place when the service restarts.'] = 'Il backup è controllato e preparato. Viene messo al suo posto al riavvio del servizio.'
MESSAGES["The backup is checked first: its manifest, every file's checksum, both databases' integrity, and that it is from this major version. Then it waits until the service restarts, and the data it replaces is moved aside, not deleted."] = "Il backup viene prima controllato: il manifesto, il checksum di ogni file, l'integrità di entrambi i database e che sia di questa versione principale. Poi aspetta il riavvio del servizio, e i dati che sostituisce vengono messi da parte, non cancellati."
MESSAGES['The backup is missing files its manifest names: %(names)s'] = 'Al backup mancano file che il suo manifesto nomina: %(names)s'
MESSAGES["The backup's manifest is damaged."] = 'Il manifesto del backup è danneggiato.'
MESSAGES['The database in the backup is not a 2.x database.'] = 'Il database nel backup non è un database 2.x.'
MESSAGES['The file 1.7 writes under Admin → Updates → Export the configuration: connections and their models, data groups, speech, web search, image generation, custom tools and MCP servers. Anything 2.0 has no place for is listed, with the reason.'] = 'Il file che la 1.7 scrive in Amministrazione → Aggiornamenti → Esporta la configurazione: connessioni e i loro modelli, gruppi di dati, voce, ricerca web, generazione di immagini, strumenti personalizzati e server MCP. Ciò che nella 2.0 non ha posto viene elencato, con il motivo.'
MESSAGES['The newest backup of each of the last this many days.'] = 'Il backup più recente di ciascuno degli ultimi giorni, tanti quanti questo numero.'
MESSAGES["The one chosen at export, if the file's keys were encrypted. Without one, the keys were left out and are listed to be entered again."] = "Quella scelta all'esportazione, se le chiavi del file sono state cifrate. Senza, le chiavi sono state lasciate fuori e vengono elencate da reinserire."
MESSAGES['The staged restore is cancelled.'] = 'Il ripristino preparato è annullato.'
MESSAGES['The time must be HH:MM, for example 03:00.'] = "L'ora deve essere HH:MM, per esempio 03:00."
MESSAGES['There is no 1.x database here (lembas.db.old) to import from.'] = "Qui non c'è un database 1.x (lembas.db.old) da cui importare."
MESSAGES['There is no <code>lembas.db.old</code> in the data directory. The update to 2.0 leaves the 1.x database there under that name; a new installation has none.'] = "Nella cartella dei dati non c'è <code>lembas.db.old</code>. L'aggiornamento alla 2.0 lascia lì il database 1.x con quel nome; una nuova installazione non ce l'ha."
MESSAGES["They go into this person's organisation, and only this person can see them until they share them."] = "Vanno nell'organizzazione di questa persona, e solo lei li vede finché non li condivide."
MESSAGES['This backup is zstd-compressed and the zstandard module is not installed here.'] = 'Questo backup è compresso con zstd e il modulo zstandard qui non è installato.'
MESSAGES["This file's keys are encrypted: enter the passphrase it was exported with."] = 'Le chiavi di questo file sono cifrate: inserisci la passphrase con cui è stato esportato.'
MESSAGES['This instance runs on a temporary secret key, so no backup carries one.'] = 'Questa istanza gira con una chiave segreta temporanea, quindi nessun backup ne contiene una.'
MESSAGES['Weeks to keep'] = 'Settimane da tenere'
MESSAGES["When the backup carries its secret key, the stored keys are re-encrypted for this instance. Without it, they open only if this instance's secret key is the one the backup was taken under."] = 'Se il backup contiene la sua chiave segreta, le chiavi salvate vengono cifrate di nuovo per questa istanza. Senza, si aprono solo se questa istanza ha la stessa chiave segreta con cui è stato fatto il backup.'
MESSAGES['Whose files they become'] = 'Di chi diventano i file'
MESSAGES["With more than one account, each one's files go into a folder named after it."] = 'Con più di un account, i file di ciascuno vanno in una cartella con il suo nome.'
MESSAGES["With one, the secret key goes into the backup, encrypted, and a restore on another machine can read the stored keys. Empty uses the schedule's passphrase, if one is set."] = "Con essa, la chiave segreta entra cifrata nel backup, e un ripristino su un'altra macchina può leggere le chiavi salvate. Vuota usa la passphrase della pianificazione, se ce n'è una."
MESSAGES['Worth knowing'] = 'Da sapere'
MESSAGES['Wrong passphrase for the secret key in this backup.'] = 'Passphrase errata per la chiave segreta di questo backup.'
MESSAGES["Wrong passphrase, or the file's encryption is damaged."] = 'Passphrase errata, oppure la cifratura del file è danneggiata.'
MESSAGES['a connection with the provider name %(provider)s is already here'] = "c'è già una connessione con il nome di provider %(provider)s"
MESSAGES['a data group of that name is already here'] = "c'è già un gruppo di dati con quel nome"
MESSAGES['already here'] = "c'è già"
MESSAGES['already imported'] = 'già importato'
MESSAGES['as %(type)s'] = 'come %(type)s'
MESSAGES['capabilities as set by hand'] = 'capacità impostate a mano'
MESSAGES['it could not be saved: %(error)s'] = 'non è stato possibile salvarlo: %(error)s'
MESSAGES['it failed in 1.x'] = 'non è riuscito nella 1.x'
MESSAGES['it has no model id'] = 'non ha un ID modello'
MESSAGES['it has no name'] = 'non ha un nome'
MESSAGES['it has no name or no http(s) address'] = 'non ha un nome o un indirizzo http(s)'
MESSAGES['its connection was not imported'] = 'la sua connessione non è stata importata'
MESSAGES["its name cannot be a skill's name"] = "il suo nome non può essere il nome di un'abilità"
MESSAGES['its prices were credits, which 2.0 does not have'] = 'i suoi prezzi erano in crediti, che la 2.0 non ha'
MESSAGES['neither the original file nor any extracted text is left'] = 'non resta né il file originale né testo estratto'
MESSAGES['no account with that email address here (%(count)s memories)'] = "qui non c'è un account con quell'indirizzo email (%(count)s ricordi)"
MESSAGES['no place here for: %(keys)s'] = "qui non c'è posto per: %(keys)s"
MESSAGES['not a server this release can use'] = 'non è un server che questa versione possa usare'
MESSAGES['not a tool this release can use'] = 'non è uno strumento che questa versione possa usare'
MESSAGES['not a workflow this release can use'] = 'non è un flusso che questa versione possa usare'
MESSAGES["the default group is this instance's own"] = 'il gruppo predefinito è quello di questa istanza'
MESSAGES['this release does not know what that is'] = 'questa versione non sa cosa sia'
MESSAGES['this release has no such settings'] = 'questa versione non ha impostazioni simili'
MESSAGES['unknown kind %(kind)s'] = 'tipo sconosciuto %(kind)s'
MESSAGES['user groups not here: %(names)s'] = 'gruppi di utenti che qui non ci sono: %(names)s'
MESSAGES['with %(count)s earlier versions'] = 'con %(count)s versioni precedenti'
# --- 2.0: files, memory and money in place of the library and credits ---------
MESSAGES["Its models read only this group's memories, and a chat started on one of them stays in it. Moving a connection does not move any data: it starts reading the other group."] = "I suoi modelli leggono solo le memorie di questo gruppo, e una chat iniziata su uno di essi vi resta. Spostare una connessione non sposta alcun dato: inizia a leggere l'altro gruppo."
MESSAGES["A subagent cannot ask anybody anything, so nothing in its chat can stop for approval. It therefore gets only what this chat could already do <em>without</em> asking: it reads and searches files and the web, and the general kind writes what the chat may write. It cannot send subagents of its own; it can message the main agent, and be messaged, while it works. <strong>%(mode)s</strong> is not inherited: a subagent's task text can have come from a page it read."] = "Uno sottoagente non può chiedere nulla a nessuno, quindi nulla nella sua chat può fermarsi per un'approvazione. Riceve perciò solo ciò che questa chat poteva già fare <em>senza</em> chiedere: legge e cerca nei file e sul web, e il tipo general scrive ciò che la chat può scrivere. Non può inviare sottoagenti propri; mentre lavora può scrivere all'agente principale e riceverne messaggi. <strong>%(mode)s</strong> non si eredita: il testo del compito di uno sottoagente può provenire da una pagina che ha letto."
MESSAGES["A data group keeps one provider's models away from the data another provider's models have been given. Every connection is in one group. Its models read only that group's memories and personalities, and a chat stays in the group it was started in."] = 'Un gruppo di dati tiene i modelli di un fornitore lontani dai dati affidati ai modelli di un altro. Ogni connessione appartiene a un gruppo. I suoi modelli leggono solo memorie e personalità di quel gruppo, e una chat resta nel gruppo in cui è stata iniziata.'
MESSAGES['Prices'] = 'Prezzi'
MESSAGES['API only switches off chats, agent chats, scheduled tasks and the MCP server; the API, device sign-in, Settings and Admin keep working.'] = "Solo API disattiva le chat, le chat agente, le attività pianificate e il server MCP; l'API, l'accesso dei dispositivi, le Impostazioni e l'Amministrazione continuano a funzionare."
MESSAGES['Several tools can be called in one round, so this is not a count of tools. Leave room for at least two: <code>search</code> finds a passage and <code>read</code> reads the file around it, so a ceiling of one leaves files searchable and not readable. <code>0</code> means no ceiling, which is how an agent chat already works — those are bounded under <a href="/admin/agents">Agents</a> by time and tokens instead.'] = 'In un turno si possono chiamare più strumenti, quindi questo non è un conteggio di strumenti. Lascia spazio per almeno due: <code>search</code> trova un passaggio e <code>read</code> legge il file intorno, quindi un tetto di uno lascia i file cercabili ma non leggibili. <code>0</code> significa nessun tetto, che è già il modo in cui funziona una chat agente — quelle sono limitate invece da tempo e token in <a href="/admin/agents">Agenti</a>.'
MESSAGES['A temporary chat is not listed in the sidebar, may read files and memories but cannot change anything — no files, memories, skills or schedules — and is deleted when its time is up. Keep this chat turns one into an ordinary chat.'] = 'Una chat temporanea non compare nella barra laterale, può leggere file e memorie ma non può cambiare nulla — niente file, memorie, abilità o pianificazioni — e viene eliminata quando il suo tempo è scaduto. “Mantieni questa chat” la trasforma in una chat normale.'
MESSAGES['%d %B %Y'] = '%-d %B %Y'
MESSAGES["What a reply on this model costs, in %(currency)s. Per million tokens, except per reply. Each reply's cost is worked out when it is written and kept with it, so a new price does not change old replies. Leave everything empty to make it free — a local model, say."] = 'Quanto costa una risposta di questo modello, in %(currency)s. Per milione di token, tranne il prezzo per risposta. Il costo di ogni risposta viene calcolato quando è scritta e conservato con essa, quindi un nuovo prezzo non cambia le risposte vecchie. Lascia tutto vuoto per renderlo gratuito, per esempio un modello locale.'
MESSAGES['Delete %(email)s? Their chats and folders go with them.'] = "Eliminare %(email)s? Le sue chat e cartelle se ne vanno con l'account."
MESSAGES['Their chats and folders go too.'] = 'Anche le sue chat e cartelle se ne vanno.'
MESSAGES['Tools, skills, prompt, sampling'] = 'Strumenti, abilità, prompt, campionamento'
MESSAGES['Not listed in the sidebar. It may read your files but saves nothing, and is deleted %(after)s.'] = 'Non compare nella barra laterale. Può leggere i tuoi file ma non salva nulla, e viene eliminata %(after)s.'
MESSAGES['This instance serves the API only; chats and scheduled tasks are switched off.'] = "Questa istanza serve solo l'API; chat e attività pianificate sono disattivate."
MESSAGES['Short facts, shown to every model you talk to on every turn — so they are few and short on purpose. Anything longer belongs in a file. Nothing here is shared with anyone else, ever.'] = 'Brevi fatti, mostrati a ogni modello con cui parli a ogni turno — per questo sono pochi e brevi di proposito. Tutto ciò che è più lungo va in un file. Niente di quanto è qui viene mai condiviso con nessun altro.'
MESSAGES['The LLeMbas CLI on your machines, signed in as you. Each uses your models, your memory and your usage, and an agent chat here runs on one of them — under its own limits — while it is linked.'] = 'La LLeMbas CLI sulle tue macchine, connessa a tuo nome. Ognuna usa i tuoi modelli, la tua memoria e il tuo consumo, e una chat agente qui viene eseguita su una di esse — entro i suoi limiti — finché è collegata.'
MESSAGES["A model reads only the memories of the data group its connection is in, and a chat stays in the group it was started in. Two providers in different groups never see each other's."] = "Un modello legge solo le memorie del gruppo di dati in cui si trova la sua connessione, e una chat resta nel gruppo in cui è stata iniziata. Due fornitori in gruppi diversi non vedono mai i dati l'uno dell'altro."
MESSAGES['Both of the above, and your schedules. Kept: your account, password, settings, groups, usage, and your files, which you delete from the file tree.'] = "Entrambi i precedenti, più le tue pianificazioni. Restano: il tuo account, la password, le impostazioni, i gruppi, il consumo e i tuoi file, che elimini dall'albero dei file."
MESSAGES['Read and write your memory'] = 'Leggere e scrivere la tua memoria'
MESSAGES['Keep memories and skills of their own.'] = 'Avere memorie e abilità proprie.'
MESSAGES['Keep memories and skills of your own.'] = 'Avere memorie e abilità tue.'
MESSAGES['Working with files'] = 'Lavoro con i file'
MESSAGES['Running Python'] = 'Esecuzione di Python'
MESSAGES['Recalling earlier results'] = 'Richiamo di risultati precedenti'
# --- Pyodide by download, apps beside devices (2.0) ---
MESSAGES['Pyodide %(version)s'] = 'Pyodide %(version)s'
MESSAGES['Downloading Pyodide'] = 'Download di Pyodide'
MESSAGES['Downloading: %(done)s of %(total)s'] = 'Download in corso: %(done)s di %(total)s'
MESSAGES['On this server: %(count)s files, %(size)s, each checked against its pinned SHA-256.'] = 'Su questo server: %(count)s file, %(size)s, ognuno verificato con il suo SHA-256 fissato.'
MESSAGES["Not on this server. Downloading fetches %(count)s files (%(size)s) once, from the Pyodide release's own address, and refuses them unless each matches the SHA-256 pinned in this version of LLeMbas. Nothing is loaded from anywhere else afterwards."] = "Non è su questo server. Il download recupera %(count)s file (%(size)s) una sola volta, dall'indirizzo proprio della release di Pyodide, e li rifiuta se uno non corrisponde allo SHA-256 fissato in questa versione di LLeMbas. Dopo non viene caricato nulla da nessun'altra parte."
MESSAGES['The last download was refused: %(why)s'] = "L'ultimo download è stato rifiutato: %(why)s"
MESSAGES['Remove Pyodide?'] = 'Rimuovere Pyodide?'
MESSAGES['The python tool is switched off, and its files are deleted from this server. It can be downloaded again.'] = 'Lo strumento python viene disattivato e i suoi file vengono eliminati da questo server. Si può scaricare di nuovo.'
MESSAGES['Download Pyodide'] = 'Scarica Pyodide'
MESSAGES['Pyodide is not on this server yet, so there is nothing to switch on.'] = "Pyodide non è ancora su questo server, quindi non c'è nulla da attivare."
MESSAGES['app'] = 'app'
MESSAGES['Its agent may'] = 'Il suo agente può'
MESSAGES['Apps'] = 'App'
MESSAGES['Sign this app out?'] = "Disconnettere quest'app?"
MESSAGES['Pyodide is already on this server.'] = 'Pyodide è già su questo server.'
MESSAGES['Downloading Pyodide.'] = 'Download di Pyodide in corso.'
MESSAGES['There is no Pyodide on this server to remove.'] = "Su questo server non c'è nessun Pyodide da rimuovere."
MESSAGES['Pyodide removed, and the python tool switched off.'] = 'Pyodide rimosso e lo strumento python disattivato.'
MESSAGES['The download was answered with %(status)s.'] = 'Il download ha ricevuto la risposta %(status)s.'
MESSAGES['%(name)s is larger than its pinned size.'] = '%(name)s è più grande della sua dimensione fissata.'
MESSAGES['%(name)s is not its pinned size.'] = '%(name)s non ha la sua dimensione fissata.'
MESSAGES['%(name)s does not match its pinned SHA-256.'] = '%(name)s non corrisponde al suo SHA-256 fissato.'
MESSAGES['The download failed: %(why)s'] = 'Il download non è riuscito: %(why)s'
MESSAGES['LLeMbas %(label)s, a new major version, is out. It is not offered here: moving to a new major version is done by hand.'] = 'È uscito LLeMbas %(label)s, una nuova versione principale. Qui non viene proposta: il passaggio a una nuova versione principale si fa a mano.'
MESSAGES['The update helper on this host was installed by an older release and does not keep to one major version: it would install a new major version as soon as one is out. Re-run the installer with <code>INSTALL_UPDATE_HELPER=1</code> to replace it.'] = "L'helper degli aggiornamenti su questo host è stato installato da una versione precedente e non resta su una sola versione principale: installerebbe una nuova versione principale appena uscita. Esegua di nuovo il programma di installazione con <code>INSTALL_UPDATE_HELPER=1</code> per sostituirlo."
MESSAGES['The update helper on this host would install %(label)s, a new major version. Re-run the installer with INSTALL_UPDATE_HELPER=1 to replace it; nothing was requested.'] = "L'helper degli aggiornamenti su questo host installerebbe %(label)s, una nuova versione principale. Esegua di nuovo il programma di installazione con INSTALL_UPDATE_HELPER=1 per sostituirlo; non è stato richiesto nulla."

# The explorer in the whole window, new files, and Run (2.0.0-beta.2).
MESSAGES['A file needs a name without a slash.'] = 'Un file ha bisogno di un nome senza barra.'
MESSAGES['Back to the current one'] = 'Torna a quella attuale'
MESSAGES['Back to your files'] = 'Torna ai tuoi file'
MESSAGES['Failed after %(s)s s'] = 'Non riuscito dopo %(s)s s'
MESSAGES['Finished in %(s)s s'] = 'Finito in %(s)s s'
MESSAGES['Home'] = 'Home'
MESSAGES['Make a file or a folder above, or drop files here to upload them.'] = 'Crea un file o una cartella qui sopra, o trascina qui dei file per caricarli.'
MESSAGES['New file'] = 'Nuovo file'
MESSAGES['Run'] = 'Esegui'
MESSAGES['Run %(name)s with Python in this browser'] = 'Esegui %(name)s con Python in questo browser'
MESSAGES['Run with Python (Pyodide), in this browser'] = 'Esegui con Python (Pyodide), in questo browser'
MESSAGES['Running…'] = 'In esecuzione…'
MESSAGES['Starting Python… (the first run downloads it)'] = 'Avvio di Python… (la prima esecuzione lo scarica)'
MESSAGES['Stopped'] = 'Fermato'
MESSAGES['There is already something called %(name)s here.'] = 'Qui c’è già qualcosa chiamato %(name)s.'
MESSAGES['What should the file be called? With its extension, such as notes.md.'] = 'Come deve chiamarsi il file? Con l’estensione, ad esempio notes.md.'
MESSAGES['folder'] = 'cartella'

# One way to say what an action did, and confirmations (2.0.0-beta.3).
MESSAGES['Not saved'] = 'Non salvato'
MESSAGES['Remove the uploaded logo and show the LLeMbas mark again?'] = 'Rimuovere il logo caricato e mostrare di nuovo il marchio LLeMbas?'
MESSAGES['Remove this model’s image? It gets its generated badge again.'] = 'Rimuovere l’immagine di questo modello? Riavrà il suo badge generato.'

# Teams: subagents that work together (2.0.0-beta.5, harness spec 3.2.0).
MESSAGES['Stop %(name)s'] = 'Ferma %(name)s'
MESSAGES['Stop %(name)s and the members under it? They leave the team.'] = 'Fermare %(name)s e i membri sotto di lui? Lasciano la squadra.'
MESSAGES['Room'] = 'Stanza'
MESSAGES['report'] = 'resoconto'
MESSAGES['Nothing has been said in the room yet.'] = 'Nella stanza non è ancora stato detto nulla.'
MESSAGES['That member is not on the team.'] = 'Questo membro non fa parte della squadra.'
MESSAGES["You may not change the team's size."] = 'Non hai il permesso di cambiare la dimensione della squadra.'
MESSAGES['Team size for new chats saved.'] = 'Dimensione della squadra per le nuove chat salvata.'
MESSAGES['working'] = 'al lavoro'
# The activity panel: context, outputs, background tasks and the team's room.
MESSAGES['Outputs'] = 'Risultati'
MESSAGES['No files written in this chat yet.'] = 'In questa chat non è ancora stato scritto alcun file.'
MESSAGES['Background tasks'] = 'Attività in background'
MESSAGES['Not measured.'] = 'Non misurato.'
MESSAGES['%(percent)s%% used'] = '%(percent)s%% usato'
MESSAGES['%(tokens)s tokens'] = '%(tokens)s token'
MESSAGES['window unknown'] = 'finestra sconosciuta'
MESSAGES['%(percent)s%% of the context window used'] = '%(percent)s%% della finestra di contesto usato'
MESSAGES['Counted by the model at the last reply; the categories are estimated.'] = 'Contato dal modello all’ultima risposta; le categorie sono stime.'
MESSAGES['Estimated: no reply has been counted yet.'] = 'Stima: nessuna risposta è stata ancora contata.'
MESSAGES['%(n)s tools offered.'] = '%(n)s strumenti offerti.'
MESSAGES['Activity'] = 'Attività'
MESSAGES['Close the activity panel'] = 'Chiudi il pannello attività'
MESSAGES['Loading…'] = 'Caricamento…'
MESSAGES['%(steps)s steps, %(tools)s tools'] = '%(steps)s passi, %(tools)s strumenti'
MESSAGES['Open its conversation'] = 'Apri la sua conversazione'
MESSAGES["Nothing runs in the background. Subagents, commands and a team's members show here while they work."] = 'Nulla è in esecuzione in background. Sottoagenti, comandi e membri di una squadra compaiono qui mentre lavorano.'
MESSAGES['Nothing running.'] = 'Nulla in esecuzione.'
MESSAGES['Team: %(size)s of %(max)s agents'] = 'Squadra: %(size)s di %(max)s agenti'
MESSAGES['Show %(n)s more'] = 'Mostra altri %(n)s'
MESSAGES['%(n)s finished'] = '%(n)s terminati'
MESSAGES['team member'] = 'membro della squadra'
MESSAGES['Open the activity panel'] = 'Apri il pannello attività'
MESSAGES['Context, outputs, background tasks and the plan'] = 'Contesto, risultati, attività in background e il piano'
MESSAGES['That agent is not here.'] = 'Quell’agente non è qui.'
MESSAGES['That agent is not running.'] = 'Quell’agente non è in esecuzione.'
MESSAGES['queued'] = 'in coda'
MESSAGES['waiting'] = 'in attesa'
MESSAGES['%(n)s queued'] = '%(n)s in coda'
MESSAGES['%(n)s waiting'] = '%(n)s in attesa'
MESSAGES['Messages'] = 'Messaggi'
MESSAGES['Memory and personal'] = 'Memoria e dati personali'
MESSAGES['Instruction files'] = 'File di istruzioni'
MESSAGES['MCP tools'] = 'Strumenti MCP'
MESSAGES['Since the last reply'] = 'Dall’ultima risposta'
MESSAGES['Compaction buffer'] = 'Riserva per la compattazione'
MESSAGES['Free space'] = 'Spazio libero'

# Effort levels and the thinking switch, requests at once (2.0.0-beta.5, harness spec 3.2.0).
MESSAGES['Can switch thinking off'] = 'Può disattivare il ragionamento'
MESSAGES['Tick this when the model\'s server turns thinking off for a request that sends <span class="mono">chat_template_kwargs.enable_thinking: false</span> — Qwen3 and Nemotron 3 models on llama.cpp, vLLM or SGLang. A chat then offers <em>off</em>, which sends exactly that and no effort. Without it there is no off: sending no effort leaves such a model thinking at its server\'s default.'] = 'Spunta questa casella quando il server del modello disattiva il ragionamento per una richiesta che invia <span class="mono">chat_template_kwargs.enable_thinking: false</span> — modelli Qwen3 e Nemotron 3 su llama.cpp, vLLM o SGLang. Una chat offre allora <em>disattivato</em>, che invia esattamente questo e nessuno sforzo. Senza, non c\'è disattivazione: senza sforzo inviato, un modello del genere ragiona secondo il valore predefinito del suo server.'
MESSAGES['Not set — medium where offered, else the first effort'] = 'Non impostato — medium dove offerto, altrimenti il primo sforzo'
MESSAGES['off — thinking switched off'] = 'disattivato — ragionamento disattivato'
MESSAGES["default — the model's own"] = 'predefinito — quello del modello'
MESSAGES['Sent two ways at once, because there is no one field that works: OpenAI and vLLM read <span class="mono">reasoning_effort</span>, while llama.cpp drops it silently and reads only <span class="mono">chat_template_kwargs</span> — which is the route by which it reaches gpt-oss. Both go out on every chat with a model marked <strong>Reasoning</strong>: not set here, a chat starts at medium where the model takes it, else at its first effort. <em>Off</em> sends only <span class="mono">enable_thinking: false</span>, and a model not marked <strong>Reasoning</strong> is sent no effort at all.'] = 'Inviato in due modi insieme, perché non c\'è un unico campo che funzioni: OpenAI e vLLM leggono <span class="mono">reasoning_effort</span>, mentre llama.cpp lo scarta in silenzio e legge solo <span class="mono">chat_template_kwargs</span> — che è la via per cui arriva a gpt-oss. Partono entrambi su ogni chat con un modello contrassegnato <strong>Reasoning</strong>: se qui non è impostato nulla, una chat parte da medium dove il modello lo accetta, altrimenti dal suo primo sforzo. <em>Disattivato</em> invia solo <span class="mono">enable_thinking: false</span>, e a un modello non contrassegnato <strong>Reasoning</strong> non viene inviato alcuno sforzo.'
MESSAGES['Requests at once'] = 'Richieste simultanee'
MESSAGES["How many requests the model's server answers at the same time — llama.cpp's slots, a vLLM batch. Empty is no limit, right for a hosted API. At 1 the model cannot be its own subagent, because the subagent would take the only slot and push out the conversation the server has cached, so the waiting reply would have to read it all again. Other models can still be its subagents."] = "Quante richieste il server del modello serve contemporaneamente — gli slot di llama.cpp, un batch di vLLM. Vuoto significa nessun limite, giusto per un'API ospitata. Con 1 il modello non può essere il proprio sottoagente, perché lo sottoagente prenderebbe l'unico slot e scaccerebbe la conversazione che il server ha in cache, e la risposta in attesa dovrebbe rileggere tutto. Altri modelli possono comunque essere suoi sottoagenti."
MESSAGES['Think before answering'] = 'Ragiona prima di rispondere'
MESSAGES['thinking off'] = 'ragionamento disattivato'
MESSAGES["This model offers no choice of effort. An administrator sets what it takes on the model's page."] = 'Questo modello non offre una scelta dello sforzo. Ciò che accetta lo imposta un amministratore nella pagina del modello.'
MESSAGES['Effort is %(level)s. /effort %(levels)s.'] = 'Lo sforzo è %(level)s. /effort %(levels)s.'
MESSAGES['“%(level)s” is not a level this model offers. Try %(levels)s.'] = '“%(level)s” non è un livello che questo modello offre. Prova %(levels)s.'
MESSAGES['Thinking switched off.'] = 'Ragionamento disattivato.'
MESSAGES['Models for scheduled work'] = 'Modelli per il lavoro pianificato'
MESSAGES["A run takes its schedule's own model when it is free, else the first free one of these, in this order. A model is free when it is hosted, when it has a slot nobody is using, or — on a server that holds one model at a time — when nothing is being answered there. When none is free, the run waits and tries again. People can untick any of these for their own runs."] = "Un'esecuzione usa il modello della sua pianificazione quando è libero, altrimenti il primo libero tra questi, in quest'ordine. Un modello è libero quando è ospitato, quando ha uno slot che nessuno usa oppure — su un server che tiene un modello alla volta — quando lì non si sta rispondendo a nulla. Se nessuno è libero, l'esecuzione attende e riprova. Ognuno può deselezionarne qualsiasi per le proprie esecuzioni."
MESSAGES['one model at a time'] = 'un modello alla volta'
MESSAGES['%(n)s at once'] = '%(n)s alla volta'
MESSAGES['no stated limit'] = 'nessun limite indicato'
MESSAGES['Order'] = 'Ordine'
MESSAGES['Tick the models scheduled work may use and number them in the order they are tried. With none ticked, a run uses its own model only.'] = "Seleziona i modelli che il lavoro pianificato può usare e numerali nell'ordine in cui vengono provati. Se non ne è selezionato nessuno, un'esecuzione usa solo il proprio modello."
MESSAGES['There are no chat models yet.'] = 'Non ci sono ancora modelli di chat.'
MESSAGES['History'] = 'Cronologia'
MESSAGES["Keep each run's record for"] = 'Conserva il registro di ogni esecuzione per'
MESSAGES["Days. Older runs are forgotten, and the chats of fresh runs with them; a schedule's current chat is kept."] = 'Giorni. Le esecuzioni più vecchie vengono dimenticate, e con esse le chat delle esecuzioni separate; la chat attuale di una pianificazione resta.'
MESSAGES['Or by its place in the month'] = 'Oppure in base alla posizione nel mese'
MESSAGES['Not used'] = 'Non usato'
MESSAGES['First'] = 'Primo'
MESSAGES['Second'] = 'Secondo'
MESSAGES['Third'] = 'Terzo'
MESSAGES['Fourth'] = 'Quarto'
MESSAGES['Fifth'] = 'Quinto'
MESSAGES['Last'] = 'Ultimo'
MESSAGES['Day'] = 'Giorno'
MESSAGES['day of the month'] = 'giorno del mese'
MESSAGES['The second Monday, the last Friday, the last day of the month. When set, it replaces the days and dates above.'] = "Il secondo lunedì, l'ultimo venerdì, l'ultimo giorno del mese. Se impostato, sostituisce i giorni e le date sopra."
MESSAGES['Show the next runs'] = 'Mostra le prossime esecuzioni'
MESSAGES['How it runs'] = 'Come viene eseguita'
MESSAGES['The first free one of your scheduling models'] = 'Il primo libero dei tuoi modelli per la pianificazione'
MESSAGES['Tried first. When it is busy answering someone, the next free model runs it instead.'] = 'Provato per primo. Se è occupato a rispondere a qualcuno, la esegue al suo posto il modello libero successivo.'
MESSAGES['Each run'] = 'Ogni esecuzione'
MESSAGES['A fresh chat is told what the previous run found.'] = "A una chat nuova viene detto cosa ha trovato l'esecuzione precedente."
MESSAGES["The model's own"] = 'Quello del modello'
MESSAGES['Used when the model that runs it offers it.'] = 'Usato quando il modello che la esegue lo offre.'
MESSAGES['When a run was missed'] = "Quando un'esecuzione è stata saltata"
MESSAGES['A run up to half its period late still runs; past that, this decides.'] = "Un'esecuzione in ritardo fino a metà del suo periodo viene ancora eseguita; oltre, decide questo."
MESSAGES['Still run when late by up to'] = 'Esegui ancora con un ritardo fino a'
MESSAGES['automatic'] = 'automatico'
MESSAGES['Minutes. Empty: half the time between runs, from 2 minutes to 2 hours.'] = 'Minuti. Vuoto: metà del tempo tra le esecuzioni, da 2 minuti a 2 ore.'
MESSAGES['Tools a run may use'] = "Strumenti che un'esecuzione può usare"
MESSAGES['Nobody is there to answer a question during a run, and a run never sets up schedules of its own.'] = "Durante un'esecuzione non c'è nessuno a rispondere a una domanda, e un'esecuzione non crea mai pianificazioni proprie."
MESSAGES['Last run'] = 'Ultima esecuzione'
MESSAGES['Paused'] = 'In pausa'
MESSAGES['This does not describe a time anything could run at yet.'] = 'Questo non descrive ancora un momento in cui qualcosa potrebbe essere eseguito.'
MESSAGES['%a %-d %b %Y, %H:%M'] = '%A %-d %B %Y, %H:%M'
MESSAGES['Times are %(timezone)s.'] = 'Orari in %(timezone)s.'
MESSAGES['It has not run yet.'] = 'Non è ancora stata eseguita.'
MESSAGES['missed ×%(n)s'] = 'saltate ×%(n)s'
MESSAGES['%(name)s was busy'] = '%(name)s era occupato'
MESSAGES['tries again at %(when)s'] = 'riprova alle %(when)s'
MESSAGES['Open the report'] = 'Apri il report'
MESSAGES['Older runs'] = 'Esecuzioni precedenti'
MESSAGES['%H:%M'] = '%H:%M'
MESSAGES['A run takes its own model when it is free, else the first free one of these, in this order. Untick the ones your runs should not use.'] = "Un'esecuzione usa il proprio modello quando è libero, altrimenti il primo libero tra questi, in quest'ordine. Deseleziona quelli che le tue esecuzioni non devono usare."
MESSAGES['Every run'] = 'A ogni esecuzione'
MESSAGES['A fresh chat each time'] = 'Una chat nuova ogni volta'
MESSAGES['One chat that keeps growing'] = "Un'unica chat che continua a crescere"
MESSAGES['Run once when it can'] = 'Eseguila una volta appena possibile'
MESSAGES['Skip it'] = 'Saltala'
MESSAGES['Earlier results'] = 'Risultati precedenti'
MESSAGES['Reading web pages'] = 'Lettura di pagine web'
MESSAGES['Pictures'] = 'Immagini'
MESSAGES['Monday'] = 'lunedì'
MESSAGES['Tuesday'] = 'martedì'
MESSAGES['Wednesday'] = 'mercoledì'
MESSAGES['Thursday'] = 'giovedì'
MESSAGES['Friday'] = 'venerdì'
MESSAGES['Saturday'] = 'sabato'
MESSAGES['Sunday'] = 'domenica'
MESSAGES['Nothing new'] = 'Niente di nuovo'
MESSAGES['Skipped'] = 'Saltata'
MESSAGES['Missed'] = 'Mancata'
MESSAGES['on time'] = 'puntuale'
MESSAGES['late'] = 'in ritardo'
MESSAGES['caught up'] = 'recuperata'
MESSAGES['run by hand'] = 'avviata a mano'
MESSAGES['Say what you want to happen.'] = "Di' cosa vuoi che succeda."
MESSAGES['That run is not available.'] = 'Questa esecuzione non è disponibile.'
MESSAGES['A scheduled task failed 3 times in a row. Pause it?'] = "Un'attività pianificata è fallita 3 volte di fila. Metterla in pausa?"
MESSAGES['A scheduled task failed.'] = "Un'attività pianificata è fallita."
MESSAGES['A scheduled task has finished.'] = "Un'attività pianificata è terminata."
MESSAGES['That model is not one you can use.'] = 'Questo modello non è tra quelli che puoi usare.'
MESSAGES['Planning'] = 'Pianificazione'

# --- 2.0.0-beta.7: Subagents (harness spec 3.3.0), the activity panel's compaction and tasks ---
MESSAGES.update(
    {
        'This model serves one request at a time: subagents need another model, on another server, named in the chat.': 'Questo modello serve una richiesta alla volta: i sottoagenti hanno bisogno di un altro modello, su un altro server, nominato nella chat.',
        '%(tokens)s until auto-compact': '%(tokens)s alla compattazione automatica',
        'Automatic compaction is off.': 'La compattazione automatica è disattivata.',
        'Tasks: %(n)s': 'Attività: %(n)s',
        'Finished': 'Terminati',
        '%(n)s running': '%(n)s in esecuzione',
    }
)

# --- 2.0.0 Unreleased: the Subagents setting as one Min/Max range; 1 is the agent alone ---
MESSAGES.update(
    {
        'Min': 'Min',
        'Max': 'Max',
        "Counted with this chat's own agent: 1 is the agent alone, no subagents; Max 4 is the agent and up to 3 subagents, which do the work while it leads them.": 'Conta anche l’agente della chat: 1 è l’agente da solo, senza sottoagenti; Max 4 è l’agente e fino a 3 sottoagenti, che fanno il lavoro mentre lui li guida.',
        "How many agents a new chat may have, counted with its own: 1 is the agent alone, no subagents; Max 4 is the agent and up to 3 subagents, working beside it while it leads them. With Min 2 or more it leads from the start. A subagent runs on the chat's own model, or on another only when you name it in the chat. Existing chats keep their own.": 'Quanti agenti può avere una nuova chat, contando il suo: 1 è l’agente da solo, senza sottoagenti; Max 4 è l’agente e fino a 3 sottoagenti, che lavorano accanto a lui mentre li guida. Con Min 2 o più guida fin dall’inizio. Un sottoagente gira sul modello della chat, o su un altro solo quando lo nomini nella chat. Le chat esistenti mantengono il loro.',
        "Max agents on a run, counted with its own: 1 is the agent alone, no subagents; 4 is the agent and up to 3 subagents. Only where its model can serve more than one request at once: a run's subagents run on its model, since nobody names another.": 'Max agenti su un’esecuzione, contando il suo: 1 è l’agente da solo, senza sottoagenti; 4 è l’agente e fino a 3 sottoagenti. Solo dove il suo modello può servire più di una richiesta alla volta: i sottoagenti di un’esecuzione girano sul suo modello, perché nessuno ne nomina un altro.',
        'Max agents in a chat': 'Max agenti in una chat',
        "Each subagent is a whole generation of its own. People choose Min and Max for a chat, counted with its own agent (1 is the agent alone, no subagents), up to this. Offered where some model can serve as a subagent: the chat's own, serving two requests at once, or another off its one-model server, named by the person in the chat. Nobody sets a subagent's model.": 'Ogni sottoagente è una generazione intera a sé. Le persone scelgono Min e Max per una chat, contando il suo agente (1 è l’agente da solo, senza sottoagenti), fino a questo valore. Offerto dove qualche modello può fare da sottoagente: quello della chat, se serve due richieste alla volta, o un altro fuori dal suo server a modello unico, nominato dalla persona nella chat. Nessuno imposta il modello di un sottoagente.',
        "Min and Max are 1 to %(cap)s, counted with the chat's own agent, and Min cannot be more than Max.": 'Min e Max vanno da 1 a %(cap)s, contando l’agente della chat, e Min non può superare Max.',
    }
)

# Progress (harness spec 3.4.0, progress.md): the shared texts every client
# draws a reply's phase with, keyed by the spec's English with its {{fields}}.
MESSAGES.update(
    {
        'Queued': 'In coda',
        'Queued: {{ahead}} ahead': 'In coda: {{ahead}} davanti',
        'Waiting for {{model}}: {{reason}}': 'In attesa di {{model}}: {{reason}}',
        'Loading {{model}}': 'Caricamento di {{model}}',
        'Reading the prompt: {{done}} / {{total}} tokens ({{percent}}%)': 'Lettura del prompt: {{done}} / {{total}} token ({{percent}}%)',
        'Reading the prompt': 'Lettura del prompt',
        'Writing: {{rate}} tok/s': 'Scrittura: {{rate}} tok/s',
        'Writing': 'Scrittura',
        'Running {{tool}}: {{what}}': 'Esecuzione di {{tool}}: {{what}}',
        'Running {{tool}}': 'Esecuzione di {{tool}}',
        'Waiting for you: {{what}}': 'In attesa di te: {{what}}',
        'Waiting for subagents: {{running}} running': 'In attesa dei subagenti: {{running}} al lavoro',
        'Compacting the conversation': 'Compattazione della conversazione',
        'Retrying in {{in}} s: {{reason}}': 'Nuovo tentativo tra {{in}} s: {{reason}}',
        'Stopped: {{reason}}': 'Fermato: {{reason}}',
        'Failed: {{reason}}': 'Non riuscito: {{reason}}',
        'it serves one request at a time and is answering another': 'serve una richiesta alla volta e ne sta servendo un’altra',
        'all its slots are in use': 'tutti i suoi posti sono occupati',
        'its server holds another model now': 'il suo server ha ora un altro modello',
        'allow {{tool}}?': 'consentire {{tool}}?',
        'an approval': 'un’approvazione',
        'a question': 'una domanda',
        'the plan': 'il piano',
        'by you': 'da te',
        'step limit': 'limite di passi',
        'budget': 'budget',
    }
)

# Subagents in agent chats (harness spec 3.4.0).
MESSAGES.update(
    {
        'Subagent %(name)s (%(id)s), %(position)s, asks:': 'Il subagente %(name)s (%(id)s), %(position)s, chiede:',
        'The computer this chat runs on does not run subagents: update its LLeMbas CLI.': 'Il computer su cui gira questa chat non esegue subagenti: aggiorna lì LLeMbas CLI.',
    }
)

# The subagent tree in the activity panel (harness spec 3.4.0).
MESSAGES.update(
    {
        'the main agent': 'l’agente principale',
        'Context used': 'Contesto usato',
        'Stop %(name)s and the subagents under it?': 'Fermare %(name)s e i subagenti sotto di esso?',
        'messages: %(n)s': 'messaggi: %(n)s',
        'findings: %(n)s': 'risultati: %(n)s',
        'Findings': 'Risultati',
        '%(size)s of %(max)s': '%(size)s di %(max)s',
        'Open slots: %(n)s': 'Posti liberi: %(n)s',
        'They run on the computer this chat runs on.': 'Girano sul computer su cui gira questa chat.',
        'Ended': 'Terminati',
        'No findings yet.': 'Ancora nessun risultato.',
        'No subagent with that id in this chat.': 'Nessun subagente con quell’id in questa chat.',
        'That is kept on the computer this chat runs on, which is not linked right now.': 'È conservato sul computer su cui gira questa chat, che ora non è collegato.',
        'Choose a directory, and the terminal opens there.': 'Scegli una cartella e il terminale si apre lì.',
        'waiting for a slot': 'in attesa di un posto',
        'finished': 'finito',
        'idle': 'inattivo',
        'paused: context full': 'in pausa: contesto pieno',
        'out of context': 'senza contesto',
    }
)

# Scheduled-run notifications: the full and the lock screen's version.
MESSAGES.update(
    {
        'Scheduled task': 'Attività pianificata',
        'Failed 3 times in a row. Pause it?': 'Non riuscita 3 volte di seguito. Metterla in pausa?',
        'Run again': 'Esegui di nuovo',
    }
)

# Monitor mode: a schedule that watches a web address.
MESSAGES.update(
    {
        'Only when this page changes': 'Solo quando questa pagina cambia',
        'Optional. Each run first looks at this address; when nothing changed since the last look, the run stops there and you are not told.': 'Facoltativo. Ogni esecuzione guarda prima questo indirizzo; se nulla è cambiato dall’ultima volta, l’esecuzione si ferma lì e non ricevi avvisi.',
        'Unchanged': 'Invariato',
        'Say which address to watch.': 'Indica quale indirizzo osservare.',
        'That address is too long.': 'Questo indirizzo è troppo lungo.',
        'Only http and https addresses can be watched.': 'Si possono osservare solo indirizzi http e https.',
    }
)

# Pinned chats.
MESSAGES.update(
    {
        'Pinned chats': 'Chat fissate',
        'Pin chat': 'Fissa la chat',
        'Unpin chat': 'Togli la chat dalle fissate',
    }
)

# /api/v2 parity: folders, language and theme.
MESSAGES.update(
    {
        'A folder needs a name.': 'Una cartella ha bisogno di un nome.',
        'That language is not offered.': 'Questa lingua non è disponibile.',
        'That theme is not offered.': 'Questo tema non è disponibile.',
    }
)

# Scheduled work on a linked computer (harness spec 3.5.0).
MESSAGES.update(
    {
        'Only a web address or a command can be watched.': 'Si può osservare solo un indirizzo web o un comando.',
        'Say which command to watch.': 'Indica quale comando osservare.',
        'That command is too long.': 'Quel comando è troppo lungo.',
        'A command is watched on a linked computer: choose the computer it runs on.': 'Un comando si osserva su un computer collegato: scegli il computer su cui viene eseguito.',
        'Say which computer to run it on.': 'Indica su quale computer eseguirlo.',
        'Only a linked computer can say "this" computer.': 'Solo un computer collegato può dire «questo» computer.',
        'That computer is not one of your linked computers.': 'Quel computer non è uno dei tuoi computer collegati.',
        'Say which folder on the computer, as a full path.': 'Indica la cartella sul computer come percorso completo.',
        'A scheduled run cannot use plan mode: nobody is there to approve a plan.': "Un'esecuzione pianificata non può usare la modalità piano: non c'è nessuno per approvare un piano.",
        'Choose Manual, Edit or Auto.': 'Scegli Manual, Edit o Auto.',
        "That computer's LLeMbas CLI is too old to run scheduled work. Update it.": 'Il LLeMbas CLI di quel computer è troppo vecchio per il lavoro pianificato. Aggiornalo.',
        'Where it runs': 'Dove viene eseguito',
        'Computer': 'Computer',
        'not linked now': 'non collegato ora',
        'does not accept scheduled work': 'non accetta lavoro pianificato',
        'Folder on the computer': 'Cartella sul computer',
        'A full path, inside a folder the computer allows remote work in.': 'Un percorso completo, dentro una cartella in cui il computer consente il lavoro remoto.',
        'Edit unless you choose otherwise; Auto runs commands without asking. The computer may lower it.': 'Edit, salvo diversa scelta; Auto esegue i comandi senza chiedere. Il computer può abbassarla.',
        'An approval waits (minutes)': "Un'approvazione attende (minuti)",
        'A command the run needs approved comes to your phone as a card. Unanswered by then, it counts as denied.': "Un comando che l'esecuzione deve far approvare arriva al tuo telefono come scheda. Senza risposta entro allora, conta come negato.",
        "Only when this command's output changes": "Solo quando cambia l'output di questo comando",
        'Optional, on the computer. Run in the folder before each run; when its output is the same as last time, the run stops there. A command the mode would ask about is refused.': "Facoltativo, sul computer. Eseguito nella cartella prima di ogni esecuzione; quando il suo output è uguale all'ultima volta, l'esecuzione si ferma lì. Un comando per cui la modalità chiederebbe viene rifiutato.",
        'The command may take (seconds)': 'Il comando può durare (secondi)',
        'Stopped after this; the run then fails.': "Poi viene fermato e l'esecuzione fallisce.",
        'a computer no longer signed in': 'un computer non più connesso',
        'Earlier messages': 'Messaggi precedenti',
        'Name one thing to attach: an attachment, a path or a URL.': 'Indica una sola cosa da allegare: un allegato, un percorso o un URL.',
        'That is not available to attach here.': 'Non è possibile allegarlo qui.',
        'That file is too large to attach.': 'Il file è troppo grande per essere allegato.',
        'End this shell': 'Termina questa shell',
        'Your open shells': 'Le tue shell aperte',
        'Reconnect': 'Riconnetti',
        'This shell was ended.': 'Questa shell è stata terminata.',
        "%(device)s does not open terminals. Switch it on there: in LLeMbas Desktop's settings, or with the LLeMbas CLI's remote.terminal setting.": "%(device)s non apre terminali. Attivalo lì: nelle impostazioni di LLeMbas Desktop o con l'impostazione remote.terminal di LLeMbas CLI.",
        'That shell is no longer open.': 'Quella shell non è più aperta.',
        'You already have as many terminals open as you may (%(n)s). End one first.': 'Hai già aperto tutti i terminali consentiti (%(n)s). Prima terminane uno.',
        'Disconnected.': 'Disconnesso.',
        'Reconnected. This is a new shell: the one before ended with the connection.': 'Riconnesso. Questa è una nuova shell: quella precedente è terminata con la connessione.',
        '%(why)s Press Reconnect to try again.': '%(why)s Premi Riconnetti per riprovare.',
        '%(why)s Trying again in %(n)s s…': '%(why)s Nuovo tentativo tra %(n)s s…',
        'just now': 'proprio ora',
        '%(n)s min': '%(n)s min',
        '%(n)s h': '%(n)s h',
        'End': 'Termina',
        'End the shell on %(device)s in %(dir)s': 'Termina la shell su %(device)s in %(dir)s',
        'End this shell?': 'Terminare questa shell?',
        'Whatever is running in it stops, and what it showed is gone.': 'Ciò che è in esecuzione si ferma e ciò che mostrava va perso.',
        'End shell': 'Termina shell',
        'The browser did not allow reading the clipboard. Use its own paste (the menu, or Shift+Insert).': 'Il browser non ha consentito la lettura degli appunti. Usa il suo incolla (il menu o Maiusc+Ins).',
        'running': 'in esecuzione',
        'not run': 'non eseguito',
        'Still running.': 'Ancora in esecuzione.',
        'Where this chat runs': 'Dove viene eseguita questa chat',
        'Folder': 'Cartella',
        'Allow once': 'Consenti una volta',
        'Always allow': 'Consenti sempre',
        'Deny, and say why': 'Nega e spiega perché',
        'Details': 'Dettagli',
        'Back to the report': 'Torna al rapporto',
        'Reports': 'Rapporti',
        'All schedules': 'Tutte le pianificazioni',
        'Unread only': 'Solo non letti',
        'No reports match.': 'Nessun rapporto corrisponde.',
        'No reports yet. A scheduled task files one when it has something to tell you.': 'Ancora nessun rapporto. Un’attività pianificata ne crea uno quando ha qualcosa da dirti.',
        'Unread': 'Non letto',
        'Important': 'Importante',
        'Continue this report as a conversation. It stays under Reports.': 'Continua questo rapporto come conversazione. Resta in Rapporti.',
        'Reply': 'Rispondi',
        'Delete this report? The conversation that continued it goes with it.': 'Eliminare questo rapporto? La conversazione che lo ha proseguito viene eliminata con esso.',
        'Open the conversation': 'Apri la conversazione',
        'Also save each report as a file': 'Salva ogni rapporto anche come file',
        'In your reports folder, as Markdown, beside the report under Reports.': 'Nella tua cartella dei rapporti, in Markdown, oltre al rapporto in Rapporti.',
        'Notify when': 'Notifica quando',
        'A report every time, also when nothing was found.': 'Un rapporto ogni volta, anche quando non è stato trovato nulla.',
        'When…': 'Quando…',
        'A report only when this holds; otherwise the run leaves one line in the history.': 'Un rapporto solo quando questo vale; altrimenti l’esecuzione lascia una riga nella cronologia.',
        'When to write a report': 'Quando scrivere un rapporto',
        'No report and no notification: each run is only a line in the history.': 'Nessun rapporto e nessuna notifica: ogni esecuzione è solo una riga nella cronologia.',
        'Also saved as a file in your reports folder': 'Salvati anche come file nella tua cartella dei rapporti',
        'Open the run': 'Apri l’esecuzione',
        'Open the file': 'Apri il file',
        'That report no longer exists.': 'Quel rapporto non esiste più.',
        'New report': 'Nuovo rapporto',
        'Stops it running and removes the chats its runs worked in. Its reports stay under Reports.': 'La ferma e rimuove le chat in cui hanno lavorato le sue esecuzioni. I suoi rapporti restano in Rapporti.',
        'Remove this schedule? It will stop running, and the chats of its runs are removed. Its reports stay.': 'Rimuovere questa pianificazione? Smetterà di essere eseguita e le chat delle sue esecuzioni saranno rimosse. I suoi rapporti restano.',
        'HTML pages in answers (experimental)': 'Pagine HTML nelle risposte (sperimentale)',
        'Let models add pages to their answers': 'Consenti ai modelli di aggiungere pagine alle risposte',
        'Can write HTML pages': 'Sa scrivere pagine HTML',
        'Pages in answers': 'Pagine nelle risposte',
        'Experimental. The model may add a small page — a chart, a diagram — to an answer, shown here in a sealed frame without scripts or network access.': 'Sperimentale. Il modello può aggiungere a una risposta una piccola pagina — un grafico, un diagramma — mostrata qui in una cornice sigillata, senza script né accesso alla rete.',
        'Pages in answers are switched off here.': 'Le pagine nelle risposte qui sono disattivate.',
        'Writing the page…': 'Scrittura della pagina…',
        'The page “%(title)s”, sealed off from this application': 'La pagina «%(title)s», isolata da questa applicazione',
        'This answer has a page: %(title)s': 'Questa risposta ha una pagina: %(title)s',
        'Open larger': 'Apri più grande',
        'View source': 'Mostra sorgente',
        'Pages in answers are not offered in this chat.': 'Le pagine nelle risposte non sono offerte in questa chat.',
        'New report: %(title)s': 'Nuovo rapporto: %(title)s',
        "A report's conversation stays with its report: it cannot be archived, pinned or moved.": 'La conversazione di un rapporto resta con il suo rapporto: non può essere archiviata, fissata o spostata.',
        "A model may then put a small page — a chart, a diagram, a table laid out with colour — into its answer, shown in a sealed frame at that place. This switch is all it takes: pages are then on in every chat, and a person can switch them off in a chat's settings. The page is shown without scripts and without any network access: HTML, CSS and drawings only. On a phone and in a terminal there is a one-line note in its place. Experimental: off by default, and it may change.": 'Un modello può allora inserire nella risposta una piccola pagina — un grafico, un diagramma, una tabella disposta con il colore — mostrata in quel punto in una cornice sigillata. Basta questo interruttore: le pagine sono allora attive in ogni chat, e una persona può disattivarle nelle impostazioni di una chat. La pagina è mostrata senza script e senza accesso alla rete: solo HTML, CSS e disegni. Su un telefono e in un terminale al suo posto c’è una nota di una riga. Sperimentale: disattivato per impostazione predefinita, e può cambiare.',
        'Tick this for a model that writes a working, self-contained page when asked — the larger models do, the small ones mostly do not. It matters where pages in answers are offered on chosen models only (<a href="/admin/general">General</a>): there an unticked model is simply not asked to. Where they are offered on all models, every model has them.': 'Spunta per un modello che, se richiesto, scrive una pagina funzionante e autonoma — i modelli più grandi ci riescono, i piccoli per lo più no. Conta dove le pagine nelle risposte sono offerte solo ai modelli scelti (<a href="/admin/general">Generale</a>): lì a un modello senza spunta semplicemente non viene chiesto. Dove sono offerte a tutti i modelli, ogni modello le ha.',
        'Which models may write pages': 'Quali modelli possono scrivere pagine',
        'Only the models marked “Can write HTML pages”': 'Solo i modelli contrassegnati «Sa scrivere pagine HTML»',
        'Pages are off: no model is offered them.': 'Le pagine sono disattivate: non sono offerte a nessun modello.',
        '%(able)s of %(all)s chat models are offered pages now.': 'Ora le pagine sono offerte a %(able)s modelli di chat su %(all)s.',
        'A model is marked on its own page, under <a href="/admin/models">Models</a>.': 'Un modello si contrassegna nella sua pagina, in <a href="/admin/models">Modelli</a>.',
        "Not available with this model: pages are offered only on models an administrator chose (Admin → General).": "Non disponibile con questo modello: le pagine sono offerte solo ai modelli scelti da un amministratore (Amministrazione → Generale).",
        'Not available in an agent chat.': 'Non disponibile in una chat con agente.',
        'Not available in this chat.': 'Non disponibile in questa chat.',
        'Open in viewer': 'Apri nel visualizzatore',
        'Run page': 'Esegui la pagina',
        'This page has scripts or other parts that only work when it runs, so it is not shown until you run it. It runs sealed off from LLeMbas.': 'Questa pagina ha script o altre parti che funzionano solo quando è in esecuzione, quindi non viene mostrata finché non la esegui. Viene eseguita isolata da LLeMbas.',
    }
)

MESSAGES.update(
    {
        "The provider has no balance to read with a model key and does not say what a reply cost: a cost here is this instance's estimate from the model's prices.": 'Il fornitore non ha un saldo leggibile con una chiave dei modelli e non dice quanto è costata una risposta: un costo qui è la stima di questa istanza dai prezzi del modello.',
        'Region': 'Regione',
        'As typed above': 'Come scritto sopra',
        "Fills the base URL, which stays editable. A key works only with the address of its own product and region; for a workspace's own host, change the host and keep the path.": "Compila l'URL di base, che resta modificabile. Una chiave funziona solo con l'indirizzo del proprio prodotto e della propria regione; per l'host proprio di uno spazio di lavoro, cambiate l'host e mantenete il percorso.",
        "This key does not look like one for this type: a plan's key starts with sk-sp-, a pay-as-you-go key does not. A key works only with its own product's address.": "Questa chiave non sembra di questo tipo: la chiave di un piano inizia con sk-sp-, quella a consumo no. Una chiave funziona solo con l'indirizzo del proprio prodotto.",
        "This model's connection is a subscription. Its replies are counted — tokens, cached tokens, time — and never priced: a figure per token would be made up. What the plan has left is in the provider's console.": 'La connessione di questo modello è un abbonamento. Le sue risposte vengono contate — token, token in cache, tempo — e mai prezzate: una cifra per token sarebbe inventata. Quanto resta al piano è nella console del fornitore.',
        "Replace {WorkspaceId} in the base URL with your workspace's id: the provider's console shows the whole host.": "Sostituite {WorkspaceId} nell'URL di base con l'identificativo del vostro spazio di lavoro: la console del fornitore mostra l'host intero.",
        "%(model)s is on a connection for interactive use only: its provider's terms do not allow scheduled or background work. Choose a model on a pay-as-you-go connection.": '%(model)s è su una connessione solo per uso interattivo: le condizioni del suo fornitore non consentono lavoro pianificato o in background. Scegliete un modello su una connessione a consumo.',
        "This chat's model is on a connection for interactive use only, and compacting is background work its provider's terms do not allow. It needs the same model on a pay-as-you-go connection, or a default model that is not interactive-only.": 'Il modello di questa chat è su una connessione solo per uso interattivo, e la compattazione è lavoro in background che le condizioni del suo fornitore non consentono. Serve lo stesso modello su una connessione a consumo, oppure un modello predefinito che non sia solo interattivo.',
        'Singapore (international)': 'Singapore (internazionale)',
        'China (Beijing)': 'Cina (Pechino)',
        'US (Virginia)': 'Stati Uniti (Virginia)',
        'China (Hong Kong)': 'Cina (Hong Kong)',
        "Germany (Frankfurt), your workspace's host": "Germania (Francoforte), l'host del vostro spazio di lavoro",
        "Japan (Tokyo), your workspace's host": "Giappone (Tokyo), l'host del vostro spazio di lavoro",
        'Token Plan, Singapore': 'Token Plan, Singapore',
        'Token Plan, China (Beijing)': 'Token Plan, Cina (Pechino)',
        'Coding Plan (international)': 'Coding Plan (internazionale)',
        'Alibaba Cloud Model Studio (pay-as-you-go)': 'Alibaba Cloud Model Studio (a consumo)',
        'Alibaba Cloud Model Studio (Token Plan, Coding Plan)': 'Alibaba Cloud Model Studio (Token Plan, Coding Plan)',
        "The plan's quota is used up. The provider does not fall back to pay-as-you-go: wait for the plan's next month, add to the plan, or choose a model on another connection.": "La quota del piano è esaurita. Il fornitore non passa al consumo: attendete il mese successivo del piano, ampliate il piano o scegliete un modello su un'altra connessione.",
        "That model is on a connection for interactive use only: its provider's terms do not allow scheduled work. Choose a model on a pay-as-you-go connection.": 'Quel modello è su una connessione solo per uso interattivo: le condizioni del suo fornitore non consentono lavoro pianificato. Scegliete un modello su una connessione a consumo.',
    }
)

MESSAGES.update(
    {
        'Last used here: %(model)s. A new chat in this directory starts on it unless you choose another.': 'Ultimo usato qui: %(model)s. Una nuova chat in questa cartella parte da questo, a meno che non ne scegliate un altro.',
        "Runs on this server, like a chat: with the server's tools (search, your files here, memory) and on a scheduling model.": 'Viene eseguita su questo server, come una chat: con gli strumenti del server (ricerca, i vostri file qui, memoria) e su un modello di pianificazione.',
        'Agentic': 'Agentico',
        "Runs on one of your computers, in one folder there, as an agent: with the agent's tools on that computer — its files and its shell — under the computer's own limits. It belongs to that computer and folder.": "Viene eseguita su uno dei vostri computer, in una cartella lì, come agente: con gli strumenti dell'agente su quel computer — i suoi file e la sua shell — entro i limiti propri del computer. Appartiene a quel computer e a quella cartella.",
        'None of your computers accepts scheduled work now. Link one and switch on “Accept scheduled work” in its LLeMbas CLI (lembas service scheduled on).': 'Nessuno dei vostri computer accetta ora lavoro pianificato. Collegatene uno e attivate «Accept scheduled work» nel suo LLeMbas CLI (lembas service scheduled on).',
        "The computer must allow it: “Accept scheduled work” in its LLeMbas CLI (lembas service scheduled on). When it is not linked at the time of a run, the run waits for it; if it has not come back before the run's time has passed, the run is recorded as missed and you are told.": "Il computer deve consentirlo: «Accept scheduled work» nel suo LLeMbas CLI (lembas service scheduled on). Se non è collegato al momento di un'esecuzione, l'esecuzione lo attende; se non è tornato prima che il suo orario sia passato, l'esecuzione viene registrata come mancata e ne venite informati.",
        'Browse': 'Sfoglia',
        "The folder's usual model": 'Il modello abituale della cartella',
        "The folder's usual model is the one you last used in that folder on that computer — the computer remembers it, and each run asks it — or your default model where there is none. A model chosen here is the run's, whatever the folder's is. A run never changes the folder's model.": "Il modello abituale della cartella è quello che avete usato per ultimo in quella cartella su quel computer — il computer lo ricorda e ogni esecuzione glielo chiede — oppure il vostro modello predefinito dove non ce n'è. Un modello scelto qui è quello dell'esecuzione, qualunque sia quello della cartella. Un'esecuzione non cambia mai il modello della cartella.",
        "the folder's usual model": 'il modello abituale della cartella',
    }
)

MESSAGES.update(
    {
        "Interactive use only: the provider's terms forbid automated services, batch scripts and scheduled background jobs on a plan, and a key used for them can be suspended. So this server sends no scheduled or background work of its own to this connection — it goes to a pay-as-you-go one, or is not done — and refuses its models to personal API keys. A linked LLeMbas CLI may use them and is trusted to keep its own scheduled and background calls off them. A plan is sold for its subscriber's own use in coding and agent tools; whether this instance's use fits is yours to judge.": "Solo per uso interattivo: le condizioni del fornitore vietano, con un piano, servizi automatizzati, script batch e attività pianificate in background, e una chiave usata per questi può essere sospesa. Perciò questo server non invia a questa connessione alcun lavoro pianificato o in background proprio — va a una a consumo, oppure non viene fatto — e nega i suoi modelli alle chiavi API personali. Un LLeMbas CLI collegato può usarli, e ci si fida che tenga lontane da essi le proprie chiamate pianificate e in background. Un piano è venduto per l'uso personale dell'abbonato in strumenti di programmazione e agenti; se l'uso di questa istanza vi rientri spetta a voi giudicarlo.",
        'The earlier turns of this chat were not summarised: its model is on a connection for interactive use only, and there is no other model to ask for the summary. Switch model or start a new chat before the conversation outgrows this one.': "I turni precedenti di questa chat non sono stati riassunti: il suo modello è su una connessione solo per uso interattivo e non c'è un altro modello a cui chiedere il riassunto. Cambiate modello o iniziate una nuova chat prima che la conversazione superi questo.",
    }
)

# Media from connections: speech and pictures a connection carries itself.
MESSAGES.update(
    {
        "Use this connection's own speech models for its chats": 'Usa i modelli vocali propri di questa connessione per le sue chat',
        "Use this connection's own image model for its chats": 'Usa il modello di immagini proprio di questa connessione per le sue chat',
        'On': 'Attivo',
        'Speech to text': 'Da voce a testo',
        'Text to speech': 'Da testo a voce',
        'model id': 'id del modello',
        'voice': 'voce',
        'per minute': 'al minuto',
        'per 1M characters': 'per 1 milione di caratteri',
        'per picture': 'per immagine',
        "On a plan this is for a person's own turns only — dictation, a reply they asked to hear, a picture inside their own reply — never for scheduled work or a personal API key, and it is counted, not priced.": "Su un piano questo vale solo per i turni propri di una persona — la dettatura, una risposta che ha chiesto di ascoltare, un'immagine dentro la propria risposta — mai per il lavoro pianificato o per una chiave API personale, ed è contato, non prezzato.",
        'QwenCloud, Singapore': 'QwenCloud, Singapore',
        'QwenCloud, US (Virginia)': 'QwenCloud, Stati Uniti (Virginia)',
        'QwenCloud, Germany (Frankfurt)': 'QwenCloud, Germania (Francoforte)',
        'QwenCloud, Japan (Tokyo)': 'QwenCloud, Giappone (Tokyo)',
        'QwenCloud, China (Hong Kong)': 'QwenCloud, Cina (Hong Kong)',
        'QwenCloud, China (Beijing)': 'QwenCloud, Cina (Pechino)',
        'Token Plan, QwenCloud': 'Token Plan, QwenCloud',
        "This connection's base URL is not an address.": "L'URL di base di questa connessione non è un indirizzo.",
        '%(name)s answered %(status)s: %(said)s': '%(name)s ha risposto %(status)s: %(said)s',
        "The provider's answer named no result.": 'La risposta del fornitore non indicava alcun risultato.',
        "The provider's result could not be fetched: %(why)s": 'Non è stato possibile recuperare il risultato del fornitore: %(why)s',
        "The provider's result is larger than this server keeps.": 'Il risultato del fornitore è più grande di quanto questo server conservi.',
        'Nothing is configured to do that on this instance.': 'Su questa istanza non è configurato nulla per farlo.',
        'The image endpoint returned a picture that could not be read.': "L'endpoint delle immagini ha restituito un'immagine che non è stato possibile leggere.",
        'The image endpoint returned no picture.': "L'endpoint delle immagini non ha restituito alcuna immagine.",
        'That recording is longer than this provider transcribes at once.': 'Quella registrazione è più lunga di quanto questo fornitore trascriva in una volta.',
        'The speech endpoint returned audio that could not be read.': "L'endpoint vocale ha restituito un audio che non è stato possibile leggere.",
        'The speech endpoint returned no audio.': "L'endpoint vocale non ha restituito alcun audio.",
        "Transcribed by %(source)s: this chat's own speech model did not answer.": 'Trascritto da %(source)s: il modello vocale proprio di questa chat non ha risposto.',
        "Read by %(source)s: this chat's own speech model did not answer.": 'Letto da %(source)s: il modello vocale proprio di questa chat non ha risposto.',
    }
)
MESSAGES["The endpoint's answer is larger than this server reads."] = "La risposta dell'endpoint è più grande di quanto questo server legga."
MESSAGES['The image endpoint returned something that is not a picture.'] = "L'endpoint delle immagini ha restituito qualcosa che non è un'immagine."
MESSAGES['The picture is larger than this instance stores.'] = "L'immagine è più grande di quanto questa istanza conservi."

# Files: copy, the folder picker, selecting several, the trash for good, limits.
MESSAGES['The limits of the file tree itself, apart from what a chat may be handed above.'] = 'I limiti dell’albero dei file in sé, a parte ciò che si può consegnare a una chat qui sopra.'
MESSAGES['Largest file uploaded to Files'] = 'File più grande caricato in File'
MESSAGES['Megabytes. A larger file is refused, with a message that says so.'] = 'Megabyte. Un file più grande viene rifiutato, con un messaggio che lo dice.'
MESSAGES['Largest download as a zip'] = 'Download più grande come zip'
MESSAGES['Megabytes of files, before they are packed. A larger selection is refused before anything is sent.'] = 'Megabyte di file, prima di comprimerli. Una selezione più grande viene rifiutata prima di inviare qualcosa.'
MESSAGES['Selected'] = 'Selezionati'
MESSAGES['Copy to…'] = 'Copia in…'
MESSAGES['Download as a zip'] = 'Scarica come zip'
MESSAGES['Clear the selection'] = 'Annulla la selezione'
MESSAGES['Select everything here'] = 'Seleziona tutto qui'
MESSAGES['Remove everything in the trash for good? This cannot be undone.'] = 'Rimuovere definitivamente tutto ciò che è nel cestino? Non si può annullare.'
MESSAGES['Empty the trash'] = 'Svuota il cestino'
MESSAGES['Remove “%(name)s” for good? This cannot be undone.'] = 'Rimuovere definitivamente «%(name)s»? Non si può annullare.'
MESSAGES['Remove for good'] = 'Rimuovi definitivamente'
MESSAGES['Remove %(name)s for good'] = 'Rimuovi definitivamente %(name)s'
MESSAGES['%(name)s is larger than %(n)s MB, the most that can be uploaded here.'] = '%(name)s supera %(n)s MB, il massimo che si può caricare qui.'
MESSAGES['Copied as %(name)s.'] = 'Copiato come %(name)s.'
MESSAGES['Choose at least one file or folder.'] = 'Scegli almeno un file o una cartella.'
MESSAGES['Done: %(done)s. Not done: %(failed)s. %(reason)s'] = 'Fatto: %(done)s. Non fatto: %(failed)s. %(reason)s'
MESSAGES['Moved: %(n)s.'] = 'Spostati: %(n)s.'
MESSAGES['Copied: %(n)s.'] = 'Copiati: %(n)s.'
MESSAGES['Moved to the trash: %(n)s.'] = 'Spostati nel cestino: %(n)s.'
MESSAGES['That is more than %(n)s MB, the most a zip may hold. Choose less.'] = 'Sono più di %(n)s MB, il massimo che uno zip può contenere. Scegline meno.'
MESSAGES['Removed for good.'] = 'Rimosso definitivamente.'
MESSAGES['There is no text to save.'] = 'Non c’è testo da salvare.'
MESSAGES['At most %(n)s files or folders at once.'] = 'Al massimo %(n)s file o cartelle alla volta.'
MESSAGES['That is not something to do.'] = 'Non è una cosa che si può fare.'
MESSAGES['Choose a folder.'] = 'Scegli una cartella.'
MESSAGES['No folder chosen yet.'] = 'Nessuna cartella scelta finora.'
MESSAGES['Move to which folder?'] = 'In quale cartella spostare?'
MESSAGES['Move here'] = 'Sposta qui'
MESSAGES['Copy to which folder?'] = 'In quale cartella copiare?'
MESSAGES['Copy here'] = 'Copia qui'
MESSAGES['%(n)s selected'] = 'Selezionati: %(n)s'
MESSAGES['Move the %(n)s selected to the trash? They can be restored from there.'] = 'Spostare i %(n)s selezionati nel cestino? Da lì si possono ripristinare.'
MESSAGES['shared sign-in'] = 'accesso condiviso'
MESSAGES['each person signs in'] = 'ognuno accede da sé'
MESSAGES['%(count)s signed in'] = '%(count)s con accesso'
MESSAGES['How it is signed in to'] = 'Come vi si accede'
MESSAGES['Nothing — the server is open'] = 'In nessun modo — il server è aperto'
MESSAGES['A secret this instance sends'] = 'Un segreto inviato da questa istanza'
MESSAGES["OAuth — people sign in at the server's provider"] = 'OAuth — le persone accedono presso il fornitore del server'
MESSAGES['Where to sign in is read from the server itself. Most servers also register this instance by themselves, and the three fields below stay empty.'] = 'Dove accedere viene letto dal server stesso. La maggior parte dei server registra anche questa istanza da sé, e i tre campi qui sotto restano vuoti.'
MESSAGES['Client ID'] = 'ID client'
MESSAGES['Only for a provider where applications are registered by hand. The redirect address to register there is <code>%(address)s</code>.'] = "Solo per un fornitore presso cui le applicazioni si registrano a mano. L'indirizzo di reindirizzamento da registrare lì è <code>%(address)s</code>."
MESSAGES['Client secret'] = 'Segreto client'
MESSAGES['Separated by spaces. Empty asks for what the server itself names.'] = 'Separati da spazi. Vuoto chiede ciò che il server stesso indica.'
MESSAGES['One shared sign-in for everyone allowed to use this server'] = 'Un accesso condiviso per tutti coloro che possono usare questo server'
MESSAGES["Off, each person signs in with an account of their own, and a person who has not is not offered this server's tools. On, an administrator signs in once and everyone acts as that account: whatever it may read or change there, every one of them may, through a model."] = "Disattivato, ognuno accede con un proprio account, e a chi non l'ha fatto gli strumenti di questo server non vengono offerti. Attivato, un amministratore accede una volta e tutti agiscono come quell'account: ciò che esso può leggere o modificare lì, può farlo ciascuno di loro tramite un modello."
MESSAGES['Signed in now: %(count)s. Changing the address or the client signs everyone out.'] = "Con accesso ora: %(count)s. Cambiare l'indirizzo o il client disconnette tutti."
MESSAGES['Sign in to an MCP server'] = 'Accedi a un server MCP'
MESSAGES["Signed in. The server's tools are offered in your chats from now on. You can close this tab."] = 'Accesso eseguito. Gli strumenti del server sono offerti nelle tue chat da ora in poi. Puoi chiudere questa scheda.'
MESSAGES['Server'] = 'Server'
MESSAGES['Address'] = 'Indirizzo'
MESSAGES['This server has one shared sign-in. Everyone allowed to use it acts as the account you sign in with.'] = "Questo server ha un accesso condiviso. Tutti coloro che possono usarlo agiscono come l'account con cui accedi."
MESSAGES['You reached this instance over plain HTTP. Most providers only send a sign-in back to an https address, and may refuse this one.'] = 'Hai raggiunto questa istanza tramite HTTP non cifrato. La maggior parte dei fornitori rimanda un accesso solo a un indirizzo https e potrebbe rifiutare questo.'
MESSAGES["The provider's page is ready."] = 'La pagina del fornitore è pronta.'
MESSAGES['Continue to the provider'] = 'Continua verso il fornitore'
MESSAGES["You are sent to the server's own sign-in page and come back here. This instance keeps the sign-in encrypted and never shows it."] = "Vieni mandato alla pagina di accesso del server stesso e torni qui. Questa istanza conserva l'accesso cifrato e non lo mostra mai."
MESSAGES['This server has one shared sign-in, which an administrator makes.'] = 'Questo server ha un accesso condiviso, che viene eseguito da un amministratore.'
MESSAGES['Back to settings'] = 'Torna alle impostazioni'
MESSAGES['signed in'] = 'accesso eseguito'
MESSAGES['as %(account)s'] = 'come %(account)s'
MESSAGES['by %(who)s'] = 'da %(who)s'
MESSAGES['renewed by itself'] = 'si rinnova da sé'
MESSAGES['until %(when)s'] = 'fino al %(when)s'
MESSAGES['needs sign-in'] = "serve l'accesso"
MESSAGES['not signed in'] = 'accesso non eseguito'
MESSAGES['%Y-%m-%d %H:%M'] = '%Y-%m-%d %H:%M'
MESSAGES['Sign-ins to MCP servers'] = 'Accessi ai server MCP'
MESSAGES["These servers are used with an account of your own there. A server's tools are offered in your chats while you are signed in to it."] = "Questi server si usano con un tuo account presso di loro. Gli strumenti di un server sono offerti nelle tue chat finché vi hai eseguito l'accesso."
MESSAGES['Added %(name)s. Sign in to it to discover its tools.'] = 'Aggiunto %(name)s. Accedi per scoprire i suoi strumenti.'
MESSAGES['Signed out of %(name)s, and its provider withdrew the sign-in.'] = "Disconnesso da %(name)s, e il suo fornitore ha ritirato l'accesso."
MESSAGES['Signed out of %(name)s.'] = 'Disconnesso da %(name)s.'
MESSAGES['This cell is longer than is shown here.'] = 'Questa cella è più lunga di quanto mostrato qui.'
MESSAGES['A picture the notebook made'] = "Un'immagine prodotta dal notebook"
MESSAGES['An output of the type %(type)s is not shown here.'] = 'Un output di tipo %(type)s non viene mostrato qui.'
MESSAGES['This notebook has no cells.'] = 'Questo notebook non ha celle.'
MESSAGES['%(n)s more cells are not shown.'] = 'Altre %(n)s celle non vengono mostrate.'
MESSAGES['Show as text'] = 'Mostra come testo'
MESSAGES['%(name)s, drawn sealed off from this application'] = '%(name)s, disegnato isolato da questa applicazione'
MESSAGES['What is inside this kind of archive cannot be listed here.'] = 'Il contenuto di questo tipo di archivio non può essere elencato qui.'
MESSAGES['This archive could not be read.'] = 'Non è stato possibile leggere questo archivio.'
MESSAGES['Only the first %(n)s entries are listed.'] = 'Sono elencate solo le prime %(n)s voci.'
MESSAGES['%(n)s entries. Nothing is unpacked here.'] = '%(n)s voci. Qui non viene estratto nulla.'
MESSAGES['There is no viewer for this kind of file.'] = "Non c'è un visualizzatore per questo tipo di file."
MESSAGES['Only the first rows and columns are laid out. The text has all of it.'] = 'Solo le prime righe e colonne sono disposte in tabella. Il testo contiene tutto.'
MESSAGES['Show as a table'] = 'Mostra come tabella'
MESSAGES['This file could not be shown here. It can still be downloaded.'] = 'Non è stato possibile mostrare qui questo file. Si può comunque scaricare.'
MESSAGES['More pages'] = 'Altre pagine'
MESSAGES['This model is stored in a way this viewer cannot read. It can still be downloaded.'] = 'Questo modello è salvato in un modo che questo visualizzatore non sa leggere. Si può comunque scaricare.'
MESSAGES['This model keeps its data in other files, which cannot be read here. It can still be downloaded.'] = 'Questo modello tiene i suoi dati in altri file, che qui non possono essere letti. Si può comunque scaricare.'
MESSAGES['This browser cannot draw 3D here.'] = 'Questo browser non può disegnare il 3D qui.'
MESSAGES['Drag to turn it, scroll to zoom.'] = 'Trascina per ruotarlo, scorri per ingrandire.'
MESSAGES['Only part of this model is drawn.'] = 'È disegnata solo una parte di questo modello.'

# --- The unified Connections, Models and Media pages (2.x): 171 strings ---
MESSAGES['Test'] = 'Prova'
MESSAGES['Media'] = 'Media'
MESSAGES['%(name)s is on. Switch it off — applies at once.'] = '%(name)s è attivo. Disattivalo — si applica subito.'
MESSAGES['%(name)s is off. Switch it on — applies at once.'] = '%(name)s è disattivato. Attivalo — si applica subito.'
MESSAGES['Applies at once'] = 'Si applica subito'
MESSAGES['Off'] = 'Inattivo'
MESSAGES['Sections'] = 'Sezioni'
MESSAGES['Where it is'] = 'Dove si trova'
MESSAGES['Enabled — its models are offered'] = 'Attiva — i suoi modelli sono proposti'
MESSAGES['Options'] = 'Opzioni'
MESSAGES['Longest generation, in seconds'] = 'Generazione più lunga, in secondi'
MESSAGES['A generation is tens of seconds, and a queue in front of it can be minutes. After this long the reply stops waiting.'] = 'Una generazione richiede decine di secondi, e una coda davanti può richiedere minuti. Trascorso questo tempo, la risposta smette di attendere.'
MESSAGES["Preserve VRAM: unload the chat's model while this ComfyUI draws"] = 'Risparmia VRAM: scarica il modello della chat mentre questo ComfyUI disegna'
MESSAGES["For a machine that cannot hold a chat model and a checkpoint at once. The chat's connection is asked to unload (its Unload URL), and the ComfyUI is freed afterwards. It makes every picture slower; leave it off where there is memory for both."] = "Per una macchina che non può tenere insieme un modello di chat e un checkpoint. Alla connessione della chat viene chiesto di scaricare il modello (il suo URL di scaricamento), e dopo il ComfyUI viene liberato. Rende ogni immagine più lenta; lascialo disattivato dove c'è memoria per entrambi."
MESSAGES['What it was found to have'] = 'Cosa vi è stato trovato'
MESSAGES['%(samplers)s samplers and %(schedulers)s schedulers. Its checkpoints are under Models. Test asks again.'] = 'Sampler: %(samplers)s, scheduler: %(schedulers)s. I suoi checkpoint sono in Modelli. Prova lo chiede di nuovo.'
MESSAGES["Everything this connection offers: the chat models it lists, and the speech and picture models added to it. A line opens the model's own page."] = 'Tutto ciò che questa connessione offre: i modelli di chat che elenca e i modelli vocali e di immagini che le sono stati aggiunti. Una riga apre la pagina del modello.'
MESSAGES["A ComfyUI's models are its checkpoints. Refresh asks it which it has; a new one arrives switched off, so a list you narrowed stays narrow."] = 'I modelli di un ComfyUI sono i suoi checkpoint. Aggiorna gli chiede quali ha; uno nuovo arriva disattivato, così un elenco che hai ristretto resta ristretto.'
MESSAGES["A speech server's models are the ids it is asked with: one that transcribes, one that reads aloud. They are typed, not found."] = 'I modelli di un server vocale sono gli id con cui viene interrogato: uno che trascrive, uno che legge ad alta voce. Si scrivono a mano, non vengono rilevati.'
MESSAGES['Refresh from the provider'] = 'Aggiorna dal fornitore'
MESSAGES['No models here yet.'] = 'Ancora nessun modello qui.'
MESSAGES['Add a model'] = 'Aggiungi un modello'
MESSAGES['Capability'] = 'Capacità'
MESSAGES['Model id'] = 'Id del modello'
MESSAGES['As the provider spells it: the name sent with every request.'] = 'Come lo scrive il fornitore: il nome inviato con ogni richiesta.'
MESSAGES['This provider documents: %(models)s.'] = 'Questo fornitore documenta: %(models)s.'
MESSAGES['Add model'] = 'Aggiungi modello'
MESSAGES['Speech and pictures for its own chats'] = 'Voce e immagini per le sue chat'
MESSAGES["A chat whose model is on this connection uses these when the switch is on and a model of that kind is ticked — the first ticked one. Otherwise, and once when this connection's own does not answer, the instance's default under Media is used; the result says which answered. A chat on another connection is never sent here unless you make one of these the default there."] = "Una chat il cui modello è su questa connessione li usa quando l'interruttore è attivo ed è spuntato un modello di quel tipo — il primo spuntato. Altrimenti, e una volta quando quello di questa connessione non risponde, si usa il predefinito dell'istanza, in Media; il risultato dice quale ha risposto. Una chat su un'altra connessione non viene mai inviata qui, a meno che tu non renda uno di questi il predefinito lì."
MESSAGES['Its media models'] = 'I suoi modelli multimediali'
MESSAGES["Ticked is on. A model's voice, options and price are on its own page; new ones are added under Models."] = 'Spuntato vuol dire attivo. La voce, le opzioni e il prezzo di un modello sono nella sua pagina; quelli nuovi si aggiungono in Modelli.'
MESSAGES['None yet. Add a speech or picture model under Models.'] = 'Ancora nessuno. Aggiungi un modello vocale o di immagini in Modelli.'
MESSAGES['A workflow is a ComfyUI graph with holes where the prompt, the checkpoint and the numbers go. A model picks one by the name and description you give it.'] = 'Un workflow è un grafo di ComfyUI con dei vuoti dove vanno il prompt, il checkpoint e i numeri. Un modello ne sceglie uno in base al nome e alla descrizione che gli dai.'
MESSAGES['every ComfyUI'] = 'ogni ComfyUI'
MESSAGES['The first in the list'] = "Il primo dell'elenco"
MESSAGES['Used when neither the model nor the chat names one.'] = 'Usato quando né il modello né la chat ne indicano uno.'
MESSAGES['No workflow yet. Without one this ComfyUI has nothing to draw with.'] = 'Ancora nessun workflow. Senza, questo ComfyUI non ha nulla con cui disegnare.'
MESSAGES['Remove this connection'] = 'Rimuovi questa connessione'
MESSAGES['Its models go with it: %(chat)s listed and %(media)s added. Existing chats keep their history, and a chat on one of its models has to be moved to another model to go on.'] = 'I suoi modelli se ne vanno con lei: %(chat)s elencati e %(media)s aggiunti. Le chat esistenti conservano la cronologia, e una chat su uno dei suoi modelli va spostata su un altro modello per continuare.'
MESSAGES['Its workflows stay, for every ComfyUI.'] = 'I suoi workflow restano, per ogni ComfyUI.'
MESSAGES['One of its models is a default under Media. Removing it leaves that default pointing at nothing until you choose another there: nothing is quietly served in its place.'] = 'Uno dei suoi modelli è un predefinito in Media. Rimuoverla lascia quel predefinito puntato sul nulla finché non ne scegli un altro lì: nulla viene servito in silenzio al suo posto.'
MESSAGES['Add connection'] = 'Aggiungi connessione'
MESSAGES['What kind of connection'] = 'Che tipo di connessione'
MESSAGES['What is at the address? The kind decides which questions the form asks, and what the connection can offer.'] = "Che cosa c'è all'indirizzo? Il tipo decide quali domande fa il modulo e che cosa può offrire la connessione."
MESSAGES['http://workstation:8188'] = 'http://workstation:8188'
MESSAGES['http://workstation:8000/v1'] = 'http://workstation:8000/v1'
MESSAGES['Where the ComfyUI answers, without a path. Its checkpoints, samplers and schedulers are asked for as soon as it is added.'] = 'Dove risponde il ComfyUI, senza percorso. I suoi checkpoint, sampler e scheduler vengono richiesti appena viene aggiunto.'
MESSAGES['The address whose <code>/audio/transcriptions</code> and <code>/audio/speech</code> are asked, usually ending in <code>/v1</code>. One server may do both, or only one.'] = "L'indirizzo di cui vengono interrogati <code>/audio/transcriptions</code> e <code>/audio/speech</code>, che di solito termina con <code>/v1</code>. Un server può fare entrambe le cose, o una sola."
MESSAGES['Speech'] = 'Voce'
MESSAGES["A connection is anything this instance reaches at an address: a provider of chat models, a ComfyUI that draws, a server that transcribes and reads aloud. What each one offers are models, listed under Models; a line here opens the connection's own page."] = 'Una connessione è qualunque cosa questa istanza raggiunga a un indirizzo: un fornitore di modelli di chat, un ComfyUI che disegna, un server che trascrive e legge ad alta voce. Ciò che ciascuna offre sono modelli, elencati in Modelli; una riga qui apre la pagina della connessione.'
MESSAGES['No roads lead anywhere yet. Add a connection and its models appear under Models.'] = 'Nessuna strada porta ancora da qualche parte. Aggiungi una connessione e i suoi modelli compariranno in Modelli.'
MESSAGES['no models'] = 'nessun modello'
MESSAGES['Speech and pictures, for the whole instance: whether each is on, which model is the default, and what is not any one model\'s. Where it comes from is a <a href="/admin/connections">connection</a>, and how a model is asked is on the <a href="/admin/models">model\'s</a> own page.'] = 'Voce e immagini, per tutta l\'istanza: se ciascuna è attiva, quale modello è il predefinito e ciò che non appartiene a un singolo modello. Da dove proviene è una <a href="/admin/connections">connessione</a>, e come viene interrogato un modello è nella pagina del <a href="/admin/models">modello</a>.'
MESSAGES['Dictation is on'] = 'La dettatura è attiva'
MESSAGES['Read-aloud is on'] = 'La lettura ad alta voce è attiva'
MESSAGES['Image generation is on'] = 'La generazione di immagini è attiva'
MESSAGES["Off is off for every source, a connection's own included."] = 'Disattivato vale per ogni sorgente, compresa quella propria di una connessione.'
MESSAGES['An address from an older release (it becomes a connection at the next start)'] = 'Un indirizzo di una versione precedente (diventa una connessione al prossimo avvio)'
MESSAGES['Not chosen yet'] = 'Non ancora scelto'
MESSAGES['(no longer available)'] = '(non più disponibile)'
MESSAGES['Chosen from the models that are added and switched on. It serves every chat whose own connection has none of its own.'] = 'Scelto tra i modelli aggiunti e attivi. Serve ogni chat la cui connessione non ne ha uno proprio.'
MESSAGES["Open the default model's page"] = 'Apri la pagina del modello predefinito'
MESSAGES['The model chosen as the default can no longer serve: it was removed, switched off, or its connection was. Until you choose again nothing is served by default.'] = 'Il modello scelto come predefinito non può più servire: è stato rimosso o disattivato, oppure lo è stata la sua connessione. Finché non scegli di nuovo, nulla viene servito per impostazione predefinita.'
MESSAGES['No model of this kind is added yet. Add one on a <a href="/admin/connections">connection</a>\'s Models tab.'] = 'Non è ancora stato aggiunto alcun modello di questo tipo. Aggiungine uno nella scheda Modelli di una <a href="/admin/connections">connessione</a>.'
MESSAGES['The order sources are tried in'] = "L'ordine in cui vengono provate le sorgenti"
MESSAGES["The chat's own connection, where that connection is set to use its own:"] = 'La connessione della chat, quando è impostata per usare i propri:'
MESSAGES['none is, at present.'] = 'nessuna, al momento.'
MESSAGES['The default above:'] = 'Il predefinito qui sopra:'
MESSAGES['nothing.'] = 'nulla.'
MESSAGES["One step, in this direction only, and the answer says which source gave it. A chat on a local model is never sent to a provider unless that provider's model is the default here."] = "Un solo passo, soltanto in questa direzione, e la risposta dice quale sorgente l'ha fornita. Una chat su un modello locale non viene mai inviata a un fornitore, a meno che il modello di quel fornitore non sia qui il predefinito."
MESSAGES['Read replies aloud by default'] = 'Leggi le risposte ad alta voce per impostazione predefinita'
MESSAGES["Where each person's own setting starts. It forces nothing on anyone."] = "Da dove parte l'impostazione personale di ciascuno. Non impone nulla a nessuno."
MESSAGES['Review of generated pictures'] = 'Revisione delle immagini generate'
MESSAGES["A vision model looks at what a ComfyUI drew and says whether to keep it. A provider's model is never reviewed: every retry would be a picture somebody pays for."] = "Un modello di visione guarda ciò che un ComfyUI ha disegnato e dice se tenerlo. Il modello di un fornitore non viene mai revisionato: ogni nuovo tentativo sarebbe un'immagine che qualcuno paga."
MESSAGES['Review each picture before it is kept'] = 'Revisiona ogni immagine prima di tenerla'
MESSAGES["The chat's own, when it has vision"] = 'Quello della chat, se ha la visione'
MESSAGES['Only models marked as having vision can review.'] = 'Solo i modelli contrassegnati come dotati di visione possono revisionare.'
MESSAGES['Tries'] = 'Tentativi'
MESSAGES['How many pictures may be drawn for one request before the last is kept.'] = "Quante immagini si possono disegnare per una richiesta prima che l'ultima venga tenuta."
MESSAGES['Limits and price'] = 'Limiti e prezzo'
MESSAGES['Pictures per API request'] = 'Immagini per richiesta API'
MESSAGES['The most one <code>/v1/images/generations</code> may ask for.'] = 'Il massimo che una chiamata a <code>/v1/images/generations</code> può chiedere.'
MESSAGES['Price per picture'] = 'Prezzo per immagine'
MESSAGES['For a picture a ComfyUI draws, unless its checkpoint has a price of its own.'] = "Per un'immagine disegnata da un ComfyUI, a meno che il suo checkpoint non abbia un prezzo proprio."
MESSAGES['Instructions to the model'] = 'Istruzioni per il modello'
MESSAGES["Given to every model that can draw, beside the tool's own guidance. Where “always add these words to the negative prompt” lives."] = 'Date a ogni modello che può disegnare, accanto alle indicazioni proprie dello strumento. È qui che va “aggiungi sempre queste parole al prompt negativo”.'
MESSAGES['Drawing defaults for a ComfyUI'] = 'Valori predefiniti di disegno per un ComfyUI'
MESSAGES["What a generation uses when neither the request nor the checkpoint's own page says. Empty is no opinion: the built-in floor applies."] = 'Cosa usa una generazione quando né la richiesta né la pagina del checkpoint lo dicono. Vuoto significa nessuna preferenza: vale il minimo integrato.'
MESSAGES['CFG'] = 'CFG'
MESSAGES['Pictures per run'] = 'Immagini per esecuzione'
MESSAGES['What to keep out of every picture, unless the request says its own.'] = 'Cosa tenere fuori da ogni immagine, a meno che la richiesta non indichi il proprio.'
MESSAGES['Kept and listed. Nothing on this instance asks a model of this capability for anything yet.'] = 'Conservato ed elencato. Nulla in questa istanza chiede ancora qualcosa a un modello con questa capacità.'
MESSAGES["There is no Test for a provider's picture model: the only test would be a picture somebody pays for."] = "Non c'è Prova per il modello di immagini di un fornitore: l'unica prova sarebbe un'immagine che qualcuno paga."
MESSAGES['For whoever administers this instance next: what it is, and why it is here.'] = "Per chi amministrerà questa istanza in futuro: che cos'è e perché è qui."
MESSAGES['On — may be used'] = 'Attivo — può essere usato'
MESSAGES['Off, it cannot be the default and is not offered to a chat.'] = 'Disattivato, non può essere il predefinito e non viene proposto a nessuna chat.'
MESSAGES["Off, it serves neither its connection's own chats nor as the default."] = 'Disattivato, non serve né le chat della sua connessione né come predefinito.'
MESSAGES["This model's connection is a subscription. What it does is counted and never priced: a figure would be made up."] = 'La connessione di questo modello è un abbonamento. Ciò che fa viene contato e mai prezzato: una cifra sarebbe inventata.'
MESSAGES["What one picture from this checkpoint costs. Empty takes the instance's price per picture, under Media."] = "Quanto costa un'immagine da questo checkpoint. Vuoto prende il prezzo per immagine dell'istanza, in Media."
MESSAGES["In the connection's currency, in the unit the provider bills in. Empty is free, which is what a server of your own is."] = "Nella valuta della connessione, nell'unità in cui il fornitore fattura. Vuoto significa gratuito, come lo è un server tuo."
MESSAGES['How this model is asked'] = 'Come viene interrogato questo modello'
MESSAGES["Each of these is this model's own. An empty box is no opinion: the instance's setting, or the provider's own default, applies."] = "Ognuna di queste impostazioni è propria di questo modello. Un campo vuoto significa nessuna preferenza: vale l'impostazione dell'istanza o il valore predefinito del fornitore."
MESSAGES["The server's own"] = 'Quella del server'
MESSAGES['Read in when a person has chosen none of their own.'] = 'Usata per leggere quando una persona non ne ha scelta una propria.'
MESSAGES["0.25 to 4. A person's own speed wins."] = 'Da 0,25 a 4. La velocità scelta da una persona ha la precedenza.'
MESSAGES['Audio format'] = 'Formato audio'
MESSAGES['What the model is asked to answer in.'] = 'In che formato si chiede al modello di rispondere.'
MESSAGES['Language hint'] = 'Suggerimento sulla lingua'
MESSAGES['A code such as en or sk. Empty lets the model detect it, which it usually does best.'] = 'Un codice come en o sk. Vuoto lascia che sia il modello a rilevarla, cosa che di solito fa meglio.'
MESSAGES['More is slower, not always better.'] = 'Di più è più lento, non sempre migliore.'
MESSAGES['How closely to follow the prompt.'] = 'Quanto fedelmente seguire il prompt.'
MESSAGES['Voices'] = 'Voci'
MESSAGES['one voice per line'] = 'una voce per riga'
MESSAGES['The voices this model has, one per line: what a person chooses from where this model is the default. Empty asks the server each time.'] = 'Le voci di questo modello, una per riga: quelle tra cui una persona sceglie dove questo modello è il predefinito. Vuoto le chiede ogni volta al server.'
MESSAGES['Ask the server for its voices'] = 'Chiedi al server le sue voci'
MESSAGES['Sizes'] = 'Dimensioni'
MESSAGES['Width x height, one per line; the first is what a picture is drawn at when nothing asks for a size.'] = "Larghezza x altezza, una per riga; la prima è quella a cui viene disegnata un'immagine quando nulla chiede una dimensione."
MESSAGES['Remove this model'] = 'Rimuovi questo modello'
MESSAGES['It is taken off its connection, with its options and its price. Nothing is deleted at the provider.'] = 'Viene tolto dalla sua connessione, con le sue opzioni e il suo prezzo. Nulla viene eliminato presso il fornitore.'
MESSAGES['A checkpoint the ComfyUI still has comes back, switched off, at the next refresh.'] = 'Un checkpoint che il ComfyUI ha ancora ritorna, disattivato, al prossimo aggiornamento.'
MESSAGES['This is a default under Media. Removing it leaves that default pointing at nothing until you choose another there: nothing is quietly served in its place.'] = 'Questo è un predefinito in Media. Rimuoverlo lascia quel predefinito puntato sul nulla finché non ne scegli un altro lì: nulla viene servito in silenzio al suo posto.'
MESSAGES['Remove the model “%(name)s” from %(connection)s?'] = 'Rimuovere il modello “%(name)s” da %(connection)s?'
MESSAGES['Icon'] = 'Icona'
MESSAGES['Limits'] = 'Limiti'
MESSAGES['Longest reply'] = 'Risposta più lunga'
MESSAGES['The endpoint says this model writes at most %(n)s tokens in one reply. A ceiling only: no request asks for all of it by default.'] = "L'endpoint dice che questo modello scrive al massimo %(n)s token in una risposta. Solo un tetto: nessuna richiesta lo chiede tutto per impostazione predefinita."
MESSAGES['The endpoint does not say how much this model can write in one reply.'] = "L'endpoint non dice quanto questo modello può scrivere in una risposta."
MESSAGES['Pages and plans'] = 'Pagine e piani'
MESSAGES['Interactive use only'] = 'Solo uso interattivo'
MESSAGES['Yes — from its connection, <a href="/admin/connections/%(id)s">%(name)s</a>, a provider\'s plan: a person\'s own turns only, never scheduled or background work.'] = 'Sì — per via della sua connessione, <a href="/admin/connections/%(id)s">%(name)s</a>, il piano di un fornitore: solo i turni propri di una persona, mai lavoro pianificato o in background.'
MESSAGES['No. Its connection allows scheduled and background work.'] = 'No. La sua connessione consente il lavoro pianificato e in background.'
MESSAGES["Every model of every connection, whatever it is for: chat, embedding, speech, pictures. A line opens the model's own page; the switch at its end turns it on or off at once."] = "Ogni modello di ogni connessione, a qualunque cosa serva: chat, embedding, voce, immagini. Una riga apre la pagina del modello; l'interruttore in fondo lo attiva o disattiva subito."
MESSAGES['The order of the chat models here is the order people see in the picker, and the <strong>default</strong> is what a new chat starts with.'] = "L'ordine dei modelli di chat qui è l'ordine che le persone vedono nel selettore, e il <strong>predefinito</strong> è quello con cui inizia una nuova chat."
MESSAGES['Every capability'] = 'Ogni capacità'
MESSAGES['On or off'] = 'Attivo o disattivato'
MESSAGES['On and off'] = 'Attivi e disattivati'
MESSAGES['Select every chat model on this page'] = 'Seleziona tutti i modelli di chat di questa pagina'
MESSAGES["Drag a chat model's handle to put the picker in order."] = 'Trascina la maniglia di un modello di chat per ordinare il selettore.'
MESSAGES['Every ComfyUI'] = 'Ogni ComfyUI'
MESSAGES["The ComfyUI this graph was written for: it needs that one's nodes and models. Offered only where that ComfyUI draws."] = 'Il ComfyUI per cui è stato scritto questo grafo: gli servono i suoi nodi e i suoi modelli. Proposto solo dove disegna quel ComfyUI.'
MESSAGES['%(name)s was a default under Media. Choose another there: until then nothing is served by default.'] = '%(name)s era un predefinito in Media. Scegline un altro lì: fino ad allora nulla viene servito per impostazione predefinita.'
MESSAGES['Overview'] = 'Panoramica'
MESSAGES['That page does not exist.'] = 'Questa pagina non esiste.'
MESSAGES["A server of your own, or any cloud that speaks OpenAI's API. Chat and embedding models; speech and pictures too where it has them."] = "Un tuo server, o qualsiasi cloud che parli l'API di OpenAI. Modelli di chat e di embedding; anche voce e immagini, dove li ha."
MESSAGES['Chat models, and its speech and picture models.'] = 'Modelli di chat, e i suoi modelli vocali e di immagini.'
MESSAGES['Chat models.'] = 'Modelli di chat.'
MESSAGES['Chat models, with a balance to read.'] = 'Modelli di chat, con un saldo da consultare.'
MESSAGES["Many providers' chat models behind one key."] = "I modelli di chat di molti fornitori dietro un'unica chiave."
MESSAGES['Qwen and more, paid as used: chat, speech and picture models.'] = 'Qwen e altri, a consumo: modelli di chat, vocali e di immagini.'
MESSAGES["A subscription, for a person's own turns only."] = 'Un abbonamento, solo per i turni propri di una persona.'
MESSAGES['A server that transcribes and reads aloud, such as whisper.cpp or Kokoro. No chat models.'] = 'Un server che trascrive e legge ad alta voce, come whisper.cpp o Kokoro. Nessun modello di chat.'
MESSAGES['Pictures drawn with your own workflows and checkpoints. No chat models.'] = 'Immagini disegnate con i tuoi workflow e checkpoint. Nessun modello di chat.'
MESSAGES['This connection cannot have a model of that kind.'] = 'Questa connessione non può avere un modello di quel tipo.'
MESSAGES["Type the model's id."] = "Scrivi l'id del modello."
MESSAGES['That model is already here.'] = 'Quel modello è già qui.'
MESSAGES['This connection has as many models as it can keep.'] = 'Questa connessione ha tutti i modelli che può tenere.'
MESSAGES["%(name)s · the chat's checkpoint, or its first"] = '%(name)s · il checkpoint della chat, o il suo primo'
MESSAGES['The server listed no voices. Type them below.'] = 'Il server non ha elencato alcuna voce. Scrivile qui sotto.'
MESSAGES['Found %(count)s voices.'] = 'Voci trovate: %(count)s.'
MESSAGES['Only a model that is switched on, on a connection that is on, can be the default.'] = 'Solo un modello attivo, su una connessione attiva, può essere il predefinito.'
MESSAGES['Removed.'] = 'Rimosso.'
MESSAGES['Limits and reasoning'] = 'Limiti e ragionamento'
MESSAGES['Speech server (OpenAI-compatible transcriptions and speech)'] = 'Server vocale (trascrizione e sintesi vocale compatibili con OpenAI)'
MESSAGES['Picture editing'] = 'Modifica di immagini'
MESSAGES['Video'] = 'Video'
MESSAGES['Music'] = 'Musica'
MESSAGES['3D models'] = 'Modelli 3D'
MESSAGES['The ComfyUI has this checkpoint.'] = 'Il ComfyUI ha questo checkpoint.'
MESSAGES['The ComfyUI answered, and does not list this checkpoint.'] = 'Il ComfyUI ha risposto, e non elenca questo checkpoint.'
MESSAGES['There is nothing to try for this model without generating something.'] = "Per questo modello non c'è nulla da provare senza generare qualcosa."
MESSAGES['%(name)s has no model switched on yet. Add one under Models, then test again.'] = '%(name)s non ha ancora alcun modello attivo. Aggiungine uno in Modelli, poi prova di nuovo.'
MESSAGES['Import a workflow'] = 'Importa un workflow'
MESSAGES['Starters for the other kinds'] = 'Workflow di partenza per gli altri tipi'
MESSAGES["One way to make each kind of thing, built on ComfyUI's own nodes. Each names model files you must have, and none has been run against your ComfyUI: add one, press Test on its page, and switch it on once Test passes."] = 'Un modo per creare ogni tipo di cosa, costruito sui nodi propri di ComfyUI. Ognuno nomina file di modello che devi avere, e nessuno è stato eseguito sul tuo ComfyUI: aggiungine uno, premi Prova nella sua pagina e attivalo quando Prova riesce.'
MESSAGES['For pictures. Which workflow makes an edit, a video, music or a 3D model is chosen under Media.'] = 'Per le immagini. Quale workflow crea una modifica, un video, musica o un modello 3D si sceglie in Media.'
MESSAGES['This is on'] = 'È attivo'
MESSAGES['On a ComfyUI, add a workflow of this kind on its Workflows tab: a starter is offered there.'] = 'Su un ComfyUI, aggiungi un workflow di questo tipo nella sua scheda Workflow: lì viene offerto un workflow di partenza.'
MESSAGES['This takes minutes, so it runs as a job: the chat is answered at once and told when it is ready.'] = 'Richiede minuti, quindi viene eseguito come lavoro: la chat riceve subito risposta e viene avvisata quando è pronto.'
MESSAGES["A ComfyUI makes these with a workflow of this kind; a provider with a model of this kind. A provider's model has its own price on its page."] = 'Un ComfyUI li crea con un workflow di questo tipo; un fornitore con un modello di questo tipo. Il modello di un fornitore ha il proprio prezzo nella sua pagina.'
MESSAGES['Price on a ComfyUI'] = 'Prezzo su un ComfyUI'
MESSAGES['Longest, in seconds'] = 'Durata massima, in secondi'
MESSAGES['Largest file kept, in MB'] = 'File più grande conservato, in MB'
MESSAGES['Jobs one person may have at once'] = 'Lavori che una persona può avere contemporaneamente'
MESSAGES['For video, music and 3D models together.'] = 'Per video, musica e modelli 3D insieme.'
MESSAGES['Give up after, in minutes'] = 'Rinuncia dopo, in minuti'
MESSAGES["A starter: it was written from ComfyUI's stock nodes and has not been run against your ComfyUI. It is added switched off."] = 'Un workflow di partenza: è stato scritto con i nodi standard di ComfyUI e non è stato eseguito sul tuo ComfyUI. Viene aggiunto disattivato.'
MESSAGES['Imported and not saved yet: look the placeholders over, give it a name, and add it. It is added switched off.'] = 'Importato e non ancora salvato: controlla i segnaposto, dagli un nome e aggiungilo. Viene aggiunto disattivato.'
MESSAGES['After adding it, press Test on its page; switch it on once Test passes.'] = 'Dopo averlo aggiunto, premi Prova nella sua pagina; attivalo quando Prova riesce.'
MESSAGES['What it makes'] = 'Che cosa crea'
MESSAGES['A picture, an edited picture, a video, music or a 3D model. It decides which tool uses it and which file is taken from what the run saves.'] = "Un'immagine, un'immagine modificata, un video, musica o un modello 3D. Decide quale strumento lo usa e quale file viene preso da ciò che l'esecuzione salva."
MESSAGES['What this workflow uses'] = 'Che cosa usa questo workflow'
MESSAGES['Placeholders it uses'] = 'Segnaposto che usa'
MESSAGES['Its kind requires'] = 'Il suo tipo richiede'
MESSAGES['(missing)'] = '(mancante)'
MESSAGES['Model files it expects'] = 'File di modello che si aspetta'
MESSAGES['None named outright.'] = 'Nessuno nominato esplicitamente.'
MESSAGES["The files must be in the ComfyUI's model folders under exactly these names. Nothing here checks that: Test does."] = 'I file devono trovarsi nelle cartelle dei modelli del ComfyUI esattamente con questi nomi. Qui niente lo verifica: lo fa Prova.'
MESSAGES['Last test failed: %(why)s'] = 'Ultima prova non riuscita: %(why)s'
MESSAGES['Last test passed.'] = 'Ultima prova riuscita.'
MESSAGES['Not tested against a ComfyUI yet.'] = 'Non ancora provato su un ComfyUI.'
MESSAGES['Runs the saved workflow once against its ComfyUI. It can take minutes.'] = 'Esegue una volta il workflow salvato sul suo ComfyUI. Può richiedere minuti.'
MESSAGES['Test this workflow'] = 'Prova questo workflow'
MESSAGES['Paste or choose a workflow exported from ComfyUI with <strong>Export (API)</strong>. You are shown where placeholders would go before anything is changed, and nothing is saved until you add it.'] = 'Incolla o scegli un workflow esportato da ComfyUI con <strong>Export (API)</strong>. Ti viene mostrato dove andrebbero i segnaposto prima che qualcosa venga modificato, e niente viene salvato finché non lo aggiungi.'
MESSAGES['A file'] = 'Un file'
MESSAGES['Or pasted'] = 'Oppure incollato'
MESSAGES['Read it'] = 'Leggilo'
MESSAGES['%(n)s nodes were read. Below is each place a placeholder is proposed, from what kind of node it is. Untick what you do not want; nothing else in the workflow is touched.'] = "Sono stati letti %(n)s nodi. Qui sotto c'è ogni punto in cui viene proposto un segnaposto, in base al tipo di nodo. Deseleziona ciò che non vuoi; nient'altro nel workflow viene toccato."
MESSAGES['Read from its save nodes. Change it if that is wrong.'] = 'Letto dai suoi nodi di salvataggio. Cambialo se è sbagliato.'
MESSAGES['in node %(node)s (%(cls)s), input %(input)s'] = 'nel nodo %(node)s (%(cls)s), ingresso %(input)s'
MESSAGES['now: %(value)s'] = 'ora: %(value)s'
MESSAGES['Nothing was proposed.'] = 'Non è stato proposto nulla.'
MESSAGES['Use these and continue'] = 'Usa questi e continua'
MESSAGES['Waiting to start'] = 'In attesa di avvio'
MESSAGES['Being made'] = 'In creazione'
MESSAGES['Cancelled'] = 'Annullato'
MESSAGES['Given up on'] = 'Abbandonato'
MESSAGES['A workflow of this kind needs %(placeholder)s, and this one never uses it.'] = 'Un workflow di questo tipo richiede %(placeholder)s, e questo non lo usa mai.'
MESSAGES['There is no ComfyUI connection to test it on.'] = "Non c'è nessuna connessione ComfyUI su cui provarlo."
MESSAGES['It did not pass: %(why)s'] = 'Non è riuscito: %(why)s'
MESSAGES['It ran on %(name)s and made: %(what)s'] = 'È stato eseguito su %(name)s e ha creato: %(what)s'
MESSAGES['That job no longer exists.'] = 'Quel lavoro non esiste più.'
MESSAGES['per second'] = 'al secondo'
MESSAGES['per track'] = 'per brano'
MESSAGES['per model'] = 'per modello'
MESSAGES['What came back is not a picture.'] = "Ciò che è tornato non è un'immagine."
MESSAGES['What came back is not a video.'] = 'Ciò che è tornato non è un video.'
MESSAGES['What came back is not sound.'] = 'Ciò che è tornato non è audio.'
MESSAGES['What came back is not a 3D model this instance knows.'] = 'Ciò che è tornato non è un modello 3D che questa istanza conosce.'
MESSAGES['The file could not be given a name.'] = 'Non è stato possibile dare un nome al file.'
MESSAGES['That is not a picture this instance can send.'] = "Non è un'immagine che questa istanza può inviare."
MESSAGES['That picture is larger than the provider takes for editing.'] = "Quell'immagine è più grande di quanto il fornitore accetta per la modifica."
MESSAGES['The provider accepted the request but named no task.'] = 'Il fornitore ha accettato la richiesta ma non ha indicato alcuna attività.'
MESSAGES['The provider could not make it.'] = 'Il fornitore non è riuscito a crearlo.'
MESSAGES['The provider no longer knows this task.'] = 'Il fornitore non conosce più questa attività.'
MESSAGES['Resolutions'] = 'Risoluzioni'
MESSAGES['Of 480P, 720P and 1080P, the ones this model takes, separated by commas. The first is the one asked for.'] = 'Tra 480P, 720P e 1080P, quelle che questo modello accetta, separate da virgole. La prima è quella richiesta.'
MESSAGES['Sign-in provider'] = 'Provider di accesso'
MESSAGES['This client ID is pinned to <code>%(issuer)s</code>, the provider this server named when the client was first used. A sign-in is refused, and the secret sent nowhere, if the server later names another.'] = "Questo ID client è vincolato a <code>%(issuer)s</code>, il provider indicato da questo server quando il client è stato usato per la prima volta. Se in seguito il server ne indica un altro, l'accesso viene rifiutato e il segreto non viene inviato da nessuna parte."
MESSAGES['Re-pin at the next sign-in'] = 'Vincola di nuovo al prossimo accesso'
MESSAGES['Re-pinning signs everyone out of this server.'] = 'Vincolarlo di nuovo disconnette tutti da questo server.'
MESSAGES['Too many archives are being read at the moment. Open it again shortly.'] = 'In questo momento si stanno leggendo troppi archivi. Riaprilo tra poco.'
MESSAGES['%(name)s takes the provider it names at the next sign-in.'] = '%(name)s prenderà il provider che indica al prossimo accesso.'
MESSAGES['The reply to this was not recorded.'] = 'La risposta a questo non è stata registrata.'

# --- An editor's models: autocomplete and main ---
MESSAGES['Autocomplete'] = 'Completamento automatico'
MESSAGES['autocomplete default'] = 'predefinito per il completamento'
MESSAGES['What an editor asks for while a person types: the text to insert at the cursor. A small, fast model suits it best.'] = 'Ciò che un editor chiede mentre una persona scrive: il testo da inserire al cursore. Un modello piccolo e veloce è il più adatto.'
MESSAGES['Allowed for autocomplete'] = 'Consentito per il completamento automatico'
MESSAGES['While no model is ticked, people may choose any of their chat models for autocomplete. Once one is ticked, only the ticked models can be chosen.'] = 'Finché nessun modello è spuntato, ognuno può scegliere uno qualsiasi dei propri modelli di chat per il completamento automatico. Quando uno è spuntato, si possono scegliere solo quelli spuntati.'
MESSAGES["The instance's autocomplete model"] = "Modello di completamento automatico dell'istanza"
MESSAGES['Stop using this model as the default'] = 'Non usare più questo modello come predefinito'
MESSAGES['Make this the autocomplete default'] = 'Rendi predefinito per il completamento'
MESSAGES['This model is what a person completes with until they choose their own in their settings.'] = 'Con questo modello si completa finché ognuno non sceglie il proprio nelle sue impostazioni.'
MESSAGES['The default is %(model)s: what a person completes with until they choose their own in their settings.'] = 'Il predefinito è %(model)s: con questo si completa finché ognuno non sceglie il proprio nelle sue impostazioni.'
MESSAGES["No default is set: autocomplete waits for each person's own choice in their settings."] = 'Nessun predefinito impostato: il completamento automatico attende la scelta di ognuno nelle proprie impostazioni.'
MESSAGES['Models in an editor'] = 'Modelli in un editor'
MESSAGES['What LLeMbas uses in an editor signed in as you: Neovim, VS Code and the workspace of LLeMbas Desktop. Two separate choices, which may be the same model.'] = "Ciò che LLeMbas usa in un editor con il tuo accesso: Neovim, VS Code e l'area di lavoro di LLeMbas Desktop. Due scelte separate, che possono essere lo stesso modello."
MESSAGES['Autocomplete model'] = 'Modello di completamento automatico'
MESSAGES['Use the instance default (%(model)s)'] = "Usa il predefinito dell'istanza (%(model)s)"
MESSAGES['Use the instance default (none is set)'] = "Usa il predefinito dell'istanza (nessuno impostato)"
MESSAGES['Writes the text an editor offers while you type. A small, fast model suits it best.'] = 'Scrive il testo che un editor propone mentre scrivi. Un modello piccolo e veloce è il più adatto.'
MESSAGES['An administrator chose which models can be used for it.'] = 'Un amministratore ha scelto quali modelli si possono usare per questo.'
MESSAGES['Main model'] = 'Modello principale'
MESSAGES['No choice: start as a new session does'] = 'Nessuna scelta: inizia come una nuova sessione'
MESSAGES['Answers a question about your code, rewrites a selection and starts a chat in an editor.'] = 'Risponde a una domanda sul tuo codice, riscrive una selezione e avvia una chat in un editor.'
MESSAGES['The instance has no autocomplete model now.'] = "L'istanza ora non ha un modello di completamento automatico."
MESSAGES['An embedding model cannot write text.'] = 'Un modello di embedding non può scrivere testo.'
MESSAGES["Now the instance's autocomplete model."] = "Ora è il modello di completamento automatico dell'istanza."
MESSAGES['Editor models updated.'] = "Modelli dell'editor aggiornati."
MESSAGES['That is an embedding model: it cannot write text.'] = 'Quello è un modello di embedding: non può scrivere testo.'
MESSAGES['That model is not allowed for autocomplete here.'] = 'Quel modello qui non è consentito per il completamento automatico.'
MESSAGES['A model is named by its id, or null for none.'] = 'Un modello si indica con il suo id, oppure null per nessuno.'

# --- A linked computer's files ---
MESSAGES['Nothing here.'] = "Qui non c'è niente."
MESSAGES['This computer shares no folder. Its LLeMbas CLI decides which it shares.'] = 'Questo computer non condivide alcuna cartella. È la sua LLeMbas CLI a decidere quali condivide.'
MESSAGES['protected'] = 'protetto'
MESSAGES['outside the shared folders'] = 'fuori dalle cartelle condivise'
MESSAGES['Download %(name)s'] = 'Scarica %(name)s'
MESSAGES['Only the first entries of this folder are listed.'] = 'Sono elencate solo le prime voci di questa cartella.'
MESSAGES['Back to this computer'] = 'Torna a questo computer'
MESSAGES['Linked computers'] = 'Computer collegati'
MESSAGES['linked computer'] = 'computer collegato'
MESSAGES['A linked computer'] = 'Un computer collegato'
MESSAGES['No file was named.'] = 'Non è stato indicato alcun file.'
MESSAGES['That text is over 1 MB: too large to save from an editor here.'] = 'Quel testo supera 1 MB: troppo grande per salvarlo qui da un editor.'
MESSAGES['This save does not say what it is based on.'] = 'Questo salvataggio non dice su cosa si basa.'
MESSAGES['This file changed on the computer since you opened it. Reload it, or save anyway.'] = "Questo file è cambiato sul computer da quando l'hai aperto. Ricaricalo, oppure salva comunque."
MESSAGES['No folder was named.'] = 'Non è stata indicata alcuna cartella.'
MESSAGES['%(n)s file(s) uploaded.'] = '%(n)s file caricati.'
MESSAGES['`%(name)s` is required: a path on the computer.'] = '`%(name)s` è obbligatorio: un percorso sul computer.'
MESSAGES['`base` is a hash, or null for a new file.'] = '`base` è un hash, oppure null per un nuovo file.'
MESSAGES["`text` is required: the file's text."] = '`text` è obbligatorio: il testo del file.'
MESSAGES['An uploaded file has no name.'] = 'Un file caricato non ha nome.'
MESSAGES['%(name)s is larger than this instance takes in one upload (%(mb)s MB).'] = '%(name)s è più grande di quanto questa istanza accetta in un caricamento (%(mb)s MB).'
MESSAGES['That computer is not one of yours, or is not linked to this account.'] = 'Quel computer non è tuo, oppure non è collegato a questo account.'
MESSAGES['This computer is not linked right now.'] = 'Questo computer non è collegato in questo momento.'
MESSAGES["This computer's LLeMbas CLI is too old to show its files here. Update it there."] = 'La LLeMbas CLI di questo computer è troppo vecchia per mostrare qui i suoi file. Aggiornala lì.'
MESSAGES['The computer did not answer.'] = 'Il computer non ha risposto.'
MESSAGES['The computer answered with something this server cannot read.'] = 'Il computer ha risposto con qualcosa che questo server non riesce a leggere.'
MESSAGES['That file is larger than can be sent through this server.'] = 'Quel file è più grande di quanto si possa inviare attraverso questo server.'
MESSAGES['The file changed on the computer while it was read.'] = 'Il file è cambiato sul computer mentre veniva letto.'

# --- A linked computer's files: names, batches, files that run code ---
MESSAGES['A name is one name: no slash in it.'] = 'Un nome è un solo nome: senza barra.'
MESSAGES['`paths` is required: a list of paths.'] = '`paths` è obbligatorio: un elenco di percorsi.'
MESSAGES['Too many paths in one request.'] = 'Troppi percorsi in una sola richiesta.'
MESSAGES['this computer does not let files that run code be changed from here'] = 'questo computer non consente di modificare da qui i file che eseguono codice'
MESSAGES['This computer does not let files that run code be changed from here.'] = 'Questo computer non consente di modificare da qui i file che eseguono codice.'

# --- The editor's context with a message ---
MESSAGES['`editor` is an object: what is open in the editor.'] = "`editor` è un oggetto: ciò che è aperto nell'editor."

# --- Skills and Notes: the central store, its queue and its settings ---
MESSAGES['Skills and notes'] = 'Abilità e note'
MESSAGES['As for all notes'] = 'Come per tutte le note'
MESSAGES['Manual: only a person edits'] = 'Manuale: modifica solo una persona'
MESSAGES["Approve: an agent's change waits"] = 'Approvazione: la modifica di un agente attende'
MESSAGES['Auto: applied at once'] = 'Automatico: applicata subito'
MESSAGES['One collection of skills and notes for every agent connected to this instance, kept as files in a git repository in the data folder. Every change is a commit that says who made it.'] = 'Un’unica raccolta di abilità e note per ogni agente collegato a questa istanza, conservata come file in un repository git nella cartella dei dati. Ogni modifica è un commit che dice chi l’ha fatta.'
MESSAGES['Who may change what'] = 'Chi può modificare che cosa'
MESSAGES["The level alone decides, on every route: the MCP tools, a chat's skill tools and these pages. A skill is an instruction agents follow, so who changes one matters."] = 'Decide soltanto il livello, su ogni via: gli strumenti MCP, gli strumenti delle abilità di una chat e queste pagine. Un’abilità è un’istruzione che gli agenti seguono, quindi conta chi la modifica.'
MESSAGES['Changing skills'] = 'Modificare le abilità'
MESSAGES["Adding, editing and removing a skill, and the main skill's prose."] = 'Aggiungere, modificare e rimuovere un’abilità, e il testo dell’abilità principale.'
MESSAGES['Adding notes'] = 'Aggiungere note'
MESSAGES['A new note, adding to one, and confirming one.'] = 'Una nuova nota, un’aggiunta a una nota e una conferma.'
MESSAGES["Changing somebody else's note"] = 'Modificare la nota di un altro'
MESSAGES['Changing, archiving or removing what another account or another agent wrote.'] = 'Modificare, archiviare o rimuovere ciò che ha scritto un altro account o un altro agente.'
MESSAGES['Who approves skills'] = 'Chi approva le abilità'
MESSAGES['Instance administrators'] = 'Amministratori dell’istanza'
MESSAGES["Administrators, and each organisation's owners and admins"] = 'Gli amministratori, e i proprietari e amministratori di ogni organizzazione'
MESSAGES["They also edit skills by hand; anybody else's edit waits."] = 'Modificano anche le abilità a mano; la modifica di chiunque altro attende.'
MESSAGES['Who approves changes to notes'] = 'Chi approva le modifiche alle note'
MESSAGES["The note's author, the account that asked, or an administrator"] = 'L’autore della nota, l’account che l’ha chiesta o un amministratore'
MESSAGES['Only somebody who can see the note: a data group stays closed to everybody outside it.'] = 'Solo chi può vedere la nota: un gruppo di dati resta chiuso a chiunque ne sia fuori.'
MESSAGES['By kind of note'] = 'Per tipo di nota'
MESSAGES['Seen in every data group'] = 'Visibile in ogni gruppo di dati'
MESSAGES['Remote repository'] = 'Repository remoto'
MESSAGES["Optional. A git repository of yours that keeps a second copy of the store, reached over https or ssh — on a hosting service or on a server of your own. LLeMbas sends every change there, and takes in the changes made there when they continue from its own. When both sides have changed it stops and says so here; it never merges."] = "Facoltativo. Un tuo repository git che conserva una seconda copia dell’archivio, raggiunto via https o ssh — presso un servizio di hosting o su un tuo server. LLeMbas vi invia ogni modifica e prende le modifiche fatte lì quando seguono le proprie. Quando entrambi i lati sono cambiati si ferma e lo dice qui; non unisce mai."
MESSAGES['Whoever can read the remote repository reads every skill and every note in it, whatever data group a note belongs to. Data groups are kept by LLeMbas, not by git.'] = 'Chi può leggere il repository remoto legge ogni abilità e ogni nota che contiene, a qualunque gruppo di dati appartenga una nota. I gruppi di dati li custodisce LLeMbas, non git.'
MESSAGES['In sync'] = 'Sincronizzato'
MESSAGES['Diverged: syncing has stopped'] = 'Divergenza: la sincronizzazione è ferma'
MESSAGES['Refused what the remote sent'] = 'Rifiutato ciò che il remoto ha inviato'
MESSAGES['Could not reach the remote'] = 'Impossibile raggiungere il remoto'
MESSAGES['Not synced yet'] = 'Non ancora sincronizzato'
MESSAGES['%(when)s UTC'] = '%(when)s UTC'
MESSAGES['Sync now'] = 'Sincronizza ora'
MESSAGES["Take the remote's side? What this instance has is first kept as a branch in the remote, then the store follows the remote."] = 'Prendere il lato del remoto? Ciò che ha questa istanza viene prima conservato come ramo nel remoto, poi l’archivio segue il remoto.'
MESSAGES["Take the remote's side"] = 'Prendere il lato del remoto'
MESSAGES['https://… or ssh://… (or user@host:path). Empty: no remote.'] = 'https://… o ssh://… (oppure user@host:path). Vuoto: nessun remoto.'
MESSAGES['Branch'] = 'Ramo'
MESSAGES['User name (https)'] = 'Nome utente (https)'
MESSAGES['Many hosts take any name with a token.'] = 'Molti host accettano qualsiasi nome con un token.'
MESSAGES['Token (https)'] = 'Token (https)'
MESSAGES['Set. Leave empty to keep it.'] = 'Impostato. Lasciare vuoto per mantenerlo.'
MESSAGES['Stored encrypted and never shown again.'] = 'Conservato cifrato e mai più mostrato.'
MESSAGES['Private key (ssh)'] = 'Chiave privata (ssh)'
MESSAGES["A key without a passphrase, made for this purpose only. Stored encrypted and never shown again. The first connection remembers the host's key; if the host later shows another, the connection is refused until you forget the remembered keys below."] = 'Una chiave senza passphrase, creata solo per questo scopo. Conservata cifrata e mai più mostrata. La prima connessione ricorda la chiave dell’host; se in seguito l’host ne mostra un’altra, la connessione viene rifiutata finché non si dimenticano le chiavi ricordate qui sotto.'
MESSAGES['Save and sync'] = 'Salva e sincronizza'
MESSAGES['Upkeep'] = 'Manutenzione'
MESSAGES['%(skills)s skills in the store; %(waiting)s changes waiting. The files are the truth: the index used for lookups can be made again from them at any time.'] = '%(skills)s abilità nell’archivio; %(waiting)s modifiche in attesa. I file sono la verità: l’indice usato per le ricerche può essere rifatto da essi in qualsiasi momento.'
MESSAGES['Forget remembered host keys'] = 'Dimentica le chiavi host ricordate'
MESSAGES['Notes'] = 'Note'
MESSAGES['What agents and people found out and wrote down: plans, findings, incidents. A note belongs to the data group it was written under and is seen there, unless it is shared.'] = 'Ciò che agenti e persone hanno scoperto e annotato: piani, risultati, incidenti. Una nota appartiene al gruppo di dati sotto cui è stata scritta ed è visibile lì, a meno che non sia condivisa.'
MESSAGES['Subject'] = 'Argomento'
MESSAGES['All kinds'] = 'Tutti i tipi'
MESSAGES['Status'] = 'Stato'
MESSAGES['Current'] = 'Attuali'
MESSAGES['No notes match.'] = 'Nessuna nota corrisponde.'
MESSAGES['No notes yet.'] = 'Ancora nessuna nota.'
MESSAGES['Shared'] = 'Condivisa'
MESSAGES['confirmed %(date)s'] = 'confermata il %(date)s'
MESSAGES['New note'] = 'Nuova nota'
MESSAGES['Title'] = 'Titolo'
MESSAGES['Subjects'] = 'Argomenti'
MESSAGES['The words it is looked up by, with commas between.'] = 'Le parole con cui la si cerca, separate da virgole.'
MESSAGES['Summary'] = 'Riepilogo'
MESSAGES['One line: what a lookup shows.'] = 'Una riga: ciò che mostra una ricerca.'
MESSAGES['Text'] = 'Testo'
MESSAGES['Markdown. Never a password, a key or a token.'] = 'Markdown. Mai una password, una chiave o un token.'
MESSAGES['Add the note'] = 'Aggiungi la nota'
MESSAGES['Say you checked this note and it is still true.'] = 'Dichiara di aver controllato questa nota e che è ancora vera.'
MESSAGES['Confirm'] = 'Conferma'
MESSAGES['said by the caller'] = 'secondo il chiamante'
MESSAGES['Created'] = 'Creata'
MESSAGES['Updated'] = 'Aggiornata'
MESSAGES['Last confirmed'] = 'Ultima conferma'
MESSAGES['Add to this note'] = 'Aggiungi a questa nota'
MESSAGES['Goes at the end, dated and signed. Nothing already there changes.'] = 'Va alla fine, con data e firma. Nulla di ciò che c’è già cambia.'
MESSAGES['Keeping'] = 'Conservazione'
MESSAGES['Bring back'] = 'Ripristina'
MESSAGES['Archive'] = 'Archivia'
MESSAGES['A shared note is seen in every data group, by every provider.'] = 'Una nota condivisa è vista in ogni gruppo di dati, da ogni fornitore.'
MESSAGES['Stop sharing'] = 'Smetti di condividere'
MESSAGES['Share with every data group'] = 'Condividi con ogni gruppo di dati'
MESSAGES['Remove this note? It stays in the history.'] = 'Rimuovere questa nota? Resta nella cronologia.'
MESSAGES['Remove the note'] = 'Rimuovi la nota'
MESSAGES['from the remote'] = 'dal remoto'
MESSAGES['brought in'] = 'importato'
MESSAGES['approved by %(name)s'] = 'approvato da %(name)s'
MESSAGES['Change %(sha)s'] = 'Modifica %(sha)s'
MESSAGES['Nothing to show for this change.'] = 'Niente da mostrare per questa modifica.'
MESSAGES['Main skill'] = 'Abilità principale'
MESSAGES["How things are done here, written down once for every agent connected to this instance. Agents read them over the instance's MCP endpoint, and change them as the policy allows."] = 'Come si fanno le cose qui, scritto una volta per ogni agente collegato a questa istanza. Gli agenti le leggono tramite l’endpoint MCP dell’istanza e le modificano per quanto la politica consente.'
MESSAGES['Category'] = 'Categoria'
MESSAGES['All categories'] = 'Tutte le categorie'
MESSAGES['No skills match.'] = 'Nessuna abilità corrisponde.'
MESSAGES['No skills yet. Write the first one below, or let an agent add one.'] = 'Ancora nessuna abilità. Scrivi la prima qui sotto, o lascia che un agente ne aggiunga una.'
MESSAGES['Pinned'] = 'Fissata'
MESSAGES['%(count)s reads in 30 days'] = '%(count)s letture in 30 giorni'
MESSAGES['New skill'] = 'Nuova abilità'
MESSAGES['Lowercase letters, digits and dashes.'] = 'Lettere minuscole, cifre e trattini.'
MESSAGES['Group in the category'] = 'Gruppo nella categoria'
MESSAGES['When to use it'] = 'Quando usarla'
MESSAGES['One line. It is what an agent reads to decide whether to open the skill.'] = 'Una riga. È ciò che un agente legge per decidere se aprire l’abilità.'
MESSAGES['Instructions'] = 'Istruzioni'
MESSAGES['Markdown. Headings make the sections an agent reads one at a time.'] = 'Markdown. I titoli formano le sezioni che un agente legge una alla volta.'
MESSAGES['Add the skill'] = 'Aggiungi l’abilità'
MESSAGES["A skill is shared by everyone here, so what you write waits for an administrator's approval."] = 'Un’abilità è condivisa da tutti qui, quindi ciò che scrivi attende l’approvazione di un amministratore.'
MESSAGES['Waiting for approval'] = 'In attesa di approvazione'
MESSAGES['Changes agents asked for that the policy holds until a person says yes. Nothing here is applied yet.'] = 'Modifiche chieste dagli agenti che la politica trattiene finché una persona non dice sì. Nulla qui è ancora applicato.'
MESSAGES['Nothing is waiting.'] = 'Niente in attesa.'
MESSAGES['skill'] = 'abilità'
MESSAGES['note'] = 'nota'
MESSAGES['Reason'] = 'Motivo'
MESSAGES['Through'] = 'Tramite'
MESSAGES['The text changed since this was proposed, so it can no longer be applied as it is.'] = 'Il testo è cambiato da quando è stata proposta, quindi non può più essere applicata così com’è.'
MESSAGES['This would remove it.'] = 'Questo la rimuoverebbe.'
MESSAGES['A word back (optional)'] = 'Una parola di risposta (facoltativa)'
MESSAGES['The agent that asked can read it.'] = 'L’agente che ha chiesto può leggerla.'
MESSAGES['Reject'] = 'Rifiuta'
MESSAGES['Decided lately'] = 'Decisi di recente'
MESSAGES['Approved'] = 'Approvato'
MESSAGES['Rejected'] = 'Rifiutato'
MESSAGES['Set aside'] = 'Messo da parte'
MESSAGES['decided by %(name)s'] = 'deciso da %(name)s'
MESSAGES['%-d %b %Y, %H:%M'] = '%-d %b %Y, %H:%M'
MESSAGES['A pinned skill is listed first among the main skills.'] = 'Un’abilità fissata è elencata per prima tra le abilità principali.'
MESSAGES['Unpin'] = 'Sblocca'
MESSAGES['Pin'] = 'Fissa'
MESSAGES['Last changed by %(name)s'] = 'Ultima modifica di %(name)s'
MESSAGES['The main skill is what every agent reads first: your conventions for how skills and notes are used here. Only this prose is edited; the list of skills below it is made by LLeMbas.'] = 'L’abilità principale è ciò che ogni agente legge per primo: le tue convenzioni su come qui si usano abilità e note. Si modifica solo questo testo; l’elenco delle abilità sotto è fatto da LLeMbas.'
MESSAGES['Why (optional)'] = 'Perché (facoltativo)'
MESSAGES['Kept with the change in the history.'] = 'Conservato con la modifica nella cronologia.'
MESSAGES['The list agents are given'] = 'L’elenco dato agli agenti'
MESSAGES['No skills yet.'] = 'Ancora nessuna abilità.'
MESSAGES['Remove this skill? It stays in the history.'] = 'Rimuovere questa abilità? Resta nella cronologia.'
MESSAGES['Remove the skill'] = 'Rimuovi l’abilità'
MESSAGES['The store has no remote now.'] = 'L’archivio ora non ha un remoto.'
MESSAGES['The store and its remote agree.'] = 'L’archivio e il suo remoto coincidono.'
MESSAGES['The remote could not be reached.'] = 'Impossibile raggiungere il remoto.'
MESSAGES['The remembered host keys were forgotten.'] = 'Le chiavi host ricordate sono state dimenticate.'
MESSAGES['The index was rebuilt from the files.'] = 'L’indice è stato rifatto dai file.'
MESSAGES['Not applied yet: the change waits in the queue for approval.'] = 'Non ancora applicata: la modifica attende l’approvazione in coda.'
MESSAGES['Nothing changed.'] = 'Nulla è cambiato.'
MESSAGES['That change is no longer waiting.'] = 'Quella modifica non è più in attesa.'
MESSAGES['Approved and applied.'] = 'Approvato e applicato.'
MESSAGES['Rejected.'] = 'Rifiutato.'
MESSAGES['That skill no longer exists.'] = 'Quell’abilità non esiste più.'
MESSAGES['That note no longer exists.'] = 'Quella nota non esiste più.'
MESSAGES["This file's header names a field more than once (%(fields)s). The first is the one that is read."] = 'L’intestazione di questo file nomina un campo più di una volta (%(fields)s). Viene letto il primo.'
MESSAGES['This request is larger than %(size)s, the most this address takes.'] = 'Questa richiesta supera %(size)s, il massimo che questo indirizzo accetta.'
MESSAGES['Changing your password signs out your other browser sessions; you stay signed in here. Apps and linked computers stay signed in unless you tick the box below.'] = 'Cambiare la password disconnette le altre sessioni del browser; qui resti connesso. App e computer collegati restano connessi, a meno che tu non spunti la casella qui sotto.'
MESSAGES['Also sign out every app and linked computer'] = 'Disconnetti anche tutte le app e i computer collegati'
MESSAGES['Every API token is revoked, linked computers have to be linked again, and open terminals close.'] = 'Tutti i token API vengono revocati, i computer collegati vanno ricollegati e i terminali aperti si chiudono.'
MESSAGES['Signs them out everywhere: every browser session, every app and linked computer (their API tokens are revoked), and open terminals close. An administrator resetting a password usually means the account is compromised or the person has gone.'] = 'Disconnette la persona ovunque: ogni sessione del browser, ogni app e computer collegato (i suoi token API vengono revocati), e i terminali aperti si chiudono. Un amministratore che reimposta una password di solito significa che l’account è compromesso o che la persona se n’è andata.'
MESSAGES['Password reset. Every browser session, app and linked computer of this account is signed out, and its open terminals are closed.'] = 'Password reimpostata. Ogni sessione del browser, app e computer collegato di questo account è disconnesso e i suoi terminali aperti sono chiusi.'
MESSAGES['Password changed. Your other browser sessions are signed out; apps and linked computers stay signed in.'] = 'Password cambiata. Le altre sessioni del browser sono disconnesse; app e computer collegati restano connessi.'
MESSAGES['Password changed. Your other browser sessions, every app and every linked computer are signed out, and open terminals are closed.'] = 'Password cambiata. Le altre sessioni del browser, tutte le app e tutti i computer collegati sono disconnessi e i terminali aperti sono chiusi.'
