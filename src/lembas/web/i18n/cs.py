"""Čeština (Czech).

Keyed by the English source text, as `web/i18n/__init__.py` explains: a missing
entry renders the English. Made in 2.1.0 from the Slovak catalogue's set of
strings; `tests/test_translations.py` keeps it honest (no orphans, placeholders
kept, nothing empty).
"""

from __future__ import annotations

# What this language calls itself, as the language menus show it.
NAME = "Čeština"

# Dates: the month in the form a date with a day number wants, and the days, Monday first.
MONTHS = ("ledna", "února", "března", "dubna", "května", "června", "července", "srpna", "září", "října", "listopadu", "prosince")
DAYS = ("pondělí", "úterý", "středa", "čtvrtek", "pátek", "sobota", "neděle")

MESSAGES: dict[str, str] = {
    "Currency": "Měna",
    "Chat models": "Modely v konverzacích",
    "Embedding": "Embeddingy",
    "Image review": "Posuzování obrázků",
    "connections": "připojení",
    "Added to every reply, whatever its length.": "Připočítá se ke každé odpovědi bez ohledu na délku.",
    "Cached input": "Vstup z cache",
    "Input": "Vstup",
    "Output": "Výstup",
    "Per million prompt tokens.": "Za milion tokenů zadání.",
    "Per million the server had cached; the input price when empty.": "Za milion tokenů, které měl server v cache; prázdné = cena vstupu.",
    "Per million tokens of thinking; the output price when empty.": "Za milion tokenů přemýšlení; prázdné = cena výstupu.",
    "Per million tokens written.": "Za milion napsaných tokenů.",
    "Per reply": "Za odpověď",
    "Backed up and requested. The service will restart in a moment.": "Zálohováno a vyžádáno. Služba se za chvíli restartuje.",
    "It will be installed as soon as nothing is running and nobody is active.": "Nainstaluje se, jakmile nic nepoběží a nikdo nebude aktivní.",
    "Approved. The device is signing in now; you can close this page.": "Schváleno. Zařízení se právě přihlašuje; tuto stránku můžete zavřít.",
    "Denied. The device was not signed in.": "Zamítnuto. Zařízení nebylo přihlášeno.",
    "The device did not answer.": "Zařízení neodpovědělo.",
    "This device is not linked right now.": "Toto zařízení teď není připojené.",
    "You may not sign devices in to this instance.": "Na tuto instanci nesmíte přihlašovat zařízení.",
    "%H:%M on %A %-d %B": "%H:%M, %A %-d. %B",
    "Everything models remembered about you has been forgotten.": "Všechno, co si o vás modely pamatovaly, je zapomenuto.",
    "Nothing was deleted.": "Nic se nesmazalo.",
    "There is no such reset.": "Takový reset neexistuje.",
    "There was nothing to delete.": "Nebylo co mazat.",
    "Type %(word)s to confirm a full reset. Nothing was deleted.": "Úplný reset potvrďte napsáním %(word)s. Nic se nesmazalo.",
    "You have started over. Your account and settings are as they were.": "Začali jste znovu. Účet a nastavení zůstaly, jak byly.",
    "Your chats and folders have been deleted.": "Vaše konverzace a složky jsou smazány.",
    "Your password is not correct, so nothing was deleted.": "Heslo není správné, proto se nic nesmazalo.",
    "Choose at least one thing the token may do.": "Vyberte aspoň jednu věc, kterou token smí dělat.",
    "Revoked.": "Zrušeno.",
    "Revoked. Anything using it is signed out now.": "Zrušeno. Cokoli ho používalo, je teď odhlášeno.",
    "You may not make API tokens.": "Nesmíte vytvářet API tokeny.",
    "You may not read the audit log.": "Nesmíte číst záznam auditu.",
    "Accept work from this instance as a linked device": "Přijímat práci z této instance jako propojené zařízení",
    "Read every account and its usage": "Číst všechny účty a jejich spotřebu",
    "Read the audit log": "Číst záznam auditu",
    "Use your models, and spend your usage": "Používat vaše modely a čerpat vaši spotřebu",
    "%(n)s hours after the last message": "%(n)s h po poslední zprávě",
    "%(n)s minutes after the last message": "%(n)s min po poslední zprávě",
    "1 hour after the last message": "hodinu po poslední zprávě",
    "when you leave it": "když ji opustíte",
    "API key": "API klíč",
    "Base URL": "Základní URL",
    "Data group": "Datová skupina",
    "Extra headers": "Další hlavičky",
    "GET": "GET",
    "HTTP-Referer: https://example.org": "HTTP-Referer: https://example.org",
    "Holds one model at a time": "Drží najednou jeden model",
    "How to ask it to unload": "Jak ho požádat o uvolnění",
    "Name": "Název",
    "No key set": "Klíč není nastaven",
    "No unload call": "Bez volání na uvolnění",
    "POST": "POST",
    "Save": "Uložit",
    'Tick this for llama-swap in front of one GPU, or anything else that unloads one model to serve another. A model here may then be its own subagent, but never send a subagent to another model on this connection: loading it would unload the model whose reply is waiting.': 'Zaškrtněte pro llama-swap před jednou GPU nebo cokoli jiného, co jeden model uvolní, aby obsloužilo jiný. Model tady pak může být svým vlastním podagentem, ale nikdy neposílejte podagenta jinému modelu na tomto připojení: jeho načtení by uvolnilo model, jehož odpověď čeká.',
    "Unload URL": "URL pro uvolnění",
    "disabled": "vypnuto",
    "Administration": "Správa",
    "Agents": "Agenti",
    "Audio": "Zvuk",
    "Audit log": "Záznam auditu",
    "Back to chats": "Zpět na konverzace",
    "Connections": "Připojení",
    "Data groups": "Datové skupiny",
    "Extraction": "Extrakce",
    "General": "Obecné",
    "Image generation": "Generování obrázků",
    "MCP servers": "Servery MCP",
    "Models": "Modely",
    "Prompts": "Pokyny",
    "Scheduling": "Plánování",
    "Suggestions": "Návrhy",
    "Switch theme": "Přepnout vzhled",
    "Tools": "Nástroje",
    "Updated to %(version)s.": "Aktualizováno na %(version)s.",
    "Updates": "Aktualizace",
    "Users": "Uživatelé",
    "Web search": "Vyhledávání na webu",
    "What changed": "Co se změnilo",
    "private network": "privátní síť",
    "restricted": "omezené",
    "Use default": "Použít výchozí",
    "edited": "upraveno",
    "with tools": "s nástroji",
    "Chat title request": "Požadavek na název konverzace",
    "Empty, so no model is asked to name a chat. Chats are named from the first thing said in them.": "Prázdné, takže o název konverzace se nežádá žádný model. Konverzace se pojmenovávají podle první věty, která v nich padne.",
    "Sent on its own after the first reply, not as part of any conversation.": "Pošle se samostatně po první odpovědi, ne jako součást konverzace.",
    "This is what the model would read back:": "Tohle by si model přečetl:",
    "A backstop, as it is above. The clock and the token ceiling are what normally end one.": "Záchranná síť, jako výše. Běh obvykle ukončí hodiny a strop tokenů.",
    "Allow agent chats": "Povolit agentní konverzace",
    "Allow the terminal panel": "Povolit panel terminálu",
    "Ask another model": "Zeptat se jiného modelu",
    "Asking you things": "Otázky pro vás",
    "Auto": "Automaticky",
    "Close a shell after": "Zavřít shell po",
    'Delegate to a subagent': 'Delegovat podagentovi',
    "Each is a whole generation against the same endpoint the reply that asked for it is waiting on. Past this a model is told to do the work itself rather than made to wait.": "Každý je celé generování proti témuž endpointu, na který čeká odpověď, jež si ho vyžádala. Nad touto hranicí se modelu řekne, aby práci udělal sám, místo aby čekal.",
    "Fanning out across a handful of independent questions is what this is for. A reply that wants twenty has misread the tool. Questions put to other models count against this same number, so one reply cannot spend the allowance twice.": "Je to na rozvětvení do několika nezávislých otázek. Odpověď, která chce dvacet, nástroj nepochopila. Otázky položené jiným modelům se počítají do téhož čísla, takže jedna odpověď nemůže limit vyčerpat dvakrát.",
    'Subagents': 'Podagenti',
    "How long a question waits": "Jak dlouho otázka čeká",
    'In tokens, across every round. A subagent answers one question, so this should run out well before the reply that asked does. Zero means no ceiling.': 'V tokenech, napříč všemi koly. Podagent odpovídá na jednu otázku, takže tohle by mělo dojít výrazně dřív než odpověď, která se ptala. Nula znamená bez stropu.',
    "Keep a subagent's own chat afterwards": 'Ponechat potom vlastní konverzaci podagenta',
    "Let a model delegate": "Nechat model delegovat",
    "Let people write their own answer": "Nechat lidi napsat vlastní odpověď",
    'Longest a subagent may take': 'Nejdéle, jak smí trvat podagent',
    'Most a subagent may write': 'Nejvíce, co smí napsat podagent',
    'Most subagents one reply may send': 'Nejvíce podagentů, které smí jedna odpověď poslat',
    "Most rounds of tool calls": "Nejvíce kol volání nástrojů",
    "Most shells at once": "Nejvíce shellů najednou",
    "Most shells per person": "Nejvíce shellů na osobu",
    "Off means it is deleted once its answer has been handed over, which is what keeps this cheap to use. Turn it on to work out why one came back with something odd. Kept chats are temporary either way and are swept a day later, and neither appears in anybody's sidebar.": "Vypnuto znamená, že se po předání odpovědi smaže, a právě proto je používání levné. Zapněte, když chcete zjistit, proč se některý vrátil s něčím podivným. Ponechané konverzace jsou tak či tak dočasné a o den později se smetou a ani jedna se nikomu nezobrazí v postranním panelu.",
    "Off, nobody can start one, whatever permissions they hold.": "Vypnuto: nikdo ji nemůže začít, ať má jakákoli oprávnění.",
    "One per chat. Each keeps a shell open on the linked device, fed over its link.": "Jeden na konverzaci. Každý udržuje otevřený shell na připojeném zařízení, napojený přes jeho spojení.",
    "Open a terminal": "Otevřít terminál",
    "Run commands": "Spouštět příkazy",
    "Running at once, instance-wide": "Běží najednou, v celé instanci",
    "Save changes": "Uložit změny",
    "Saved.": "Uloženo.",
    "Seconds. After this the reply carries on without an answer and says so. At least a minute, whatever is typed here.": "Sekundy. Po této době odpověď pokračuje bez odpovědi a řekne to. Nejméně minuta, ať sem napíšete cokoli.",
    "Set per chat and switchable at any time. This is what each one means; the two lists below adjust them.": "Nastavuje se pro každou konverzaci a dá se kdykoli přepnout. Toto je význam každého z nich; dva seznamy níže je upravují.",
    "Switch": "Zapnutí",
    "The modes": "Režimy",
    "The terminal": "Terminál",
    "When a model asks a question it can offer answers to pick from, and by default a box to write something else. Turn this off if you would rather nobody typed free text into a prompt a model composed.": "Když se model na něco ptá, může nabídnout odpovědi k výběru a ve výchozím stavu i pole pro napsání něčeho jiného. Vypněte, pokud nechcete, aby někdo psal volný text do pokynu, který sestavil model.",
    "and": "a",
    "stopped": "zastaveno",
    "Default voice": "Výchozí hlas",
    "Encrypted at rest. Clear the field to remove it.": "Šifrováno při uložení. Vymazáním pole ho odstraníte.",
    "Language": "Jazyk",
    "Model": "Model",
    "Save settings": "Uložit nastavení",
    "Speed": "Rychlost",
    "detect": "zjistit",
    "off": "vypnuto",
    "on": "zapnuto",
    "%(total)s events · page %(page)s of %(pages)s": "%(total)s událostí · strana %(page)s z %(pages)s",
    "A prefix: auth finds every sign-in.": "Začátek názvu: auth najde každé přihlášení.",
    "Action": "Akce",
    "Before": "Před",
    "Download CSV": "Stáhnout CSV",
    "Filter": "Filtrovat",
    "From": "Od",
    "Kept for %(days)s days.": "Uchovává se %(days)s dní.",
    "Kept for ever.": "Uchovává se navždy.",
    "Newer": "Novější",
    "Nothing matches.": "Nic neodpovídá.",
    "Older": "Starší",
    "Pages": "Strany",
    "Part of an email, or an account id.": "Část e-mailu nebo ID účtu.",
    "Per page": "Na stránku",
    "Show": "Zobrazit",
    "What": "Co",
    "When": "Kdy",
    "Who": "Kdo",
    "Who did what, when and from where: sign-ins and failed ones, tokens and devices, every change an administrator makes, people starting over, updates. It names things and never quotes them — no chat, note or password is ever in it.": "Kdo co udělal, kdy a odkud: přihlášení i neúspěšné pokusy, tokeny a zařízení, každá změna správce, začátky od nuly, aktualizace. Věci pojmenovává, nikdy necituje — není v něm žádná konverzace, poznámka ani heslo.",
    "token": "token",
    "Encrypted before it is stored, and never sent back to the browser. Leave empty for endpoints that need no key.": "Zašifruje se před uložením a nikdy se neposílá zpět do prohlížeče. Pro endpointy, které klíč nepotřebují, nechte prázdné.",
    "Local LM Studio": "Lokální LM Studio",
    "http://localhost:1234/v1": "http://localhost:1234/v1",
    "sk-…": "sk-…",
    "Account": "Účet",
    "Delete": "Smazat",
    "None": "Žádný",
    "Plan": "Plán",
    "A connection leaves the default group by being put into another one.": "Připojení opustí výchozí skupinu tak, že ho zařadíte do jiné.",
    "A personal group of %(who)s.": "Osobní skupina uživatele %(who)s.",
    "All data groups": "Všechny datové skupiny",
    "Changing it leaves this group's search keyword-only until the index is rebuilt on the Extraction page.": "Po změně vyhledává tato skupina jen podle klíčových slov, dokud se index nepřestaví na stránce Extrakce.",
    "Connections in this group": "Připojení v této skupině",
    "Delete the data group “%(name)s”?": "Smazat datovou skupinu „%(name)s“?",
    "Embedding model": "Model pro embeddingy",
    "Every provider this group's data is sent to, as the instance has it set. A person holding “Manage their own data groups” may have arranged their own differently. Speech to text and text to speech are not grouped: audio is sent and not kept.": "Každý poskytovatel, kterému se data této skupiny posílají, tak jak to má nastavené instance. Kdo má oprávnění „Spravovat vlastní datové skupiny“, může mít své uspořádané jinak. Převod řeči na text a textu na řeč se do skupin nedělí: zvuk se posílá a neuchovává.",
    "Holds": "Obsahuje",
    "Image reviewer": "Posuzovatel obrázků",
    "Nothing: no connection is in this group, and no service reads it.": "Nikam: v této skupině není žádné připojení a žádná služba ji nečte.",
    "Only models that can see images are listed.": "Zobrazují se jen modely, které vidí obrázky.",
    "Services that read this group": "Služby, které čtou tuto skupinu",
    "Settings saved.": "Nastavení uloženo.",
    "The embedding model is sent the full text of every document, note, skill and report it indexes, and the reviewer is sent every generated picture with its prompt. A group can name its own, so its data does not have to go to the instance's.": "Model pro embeddingy dostane celý text každého dokumentu, poznámky, dovednosti a zprávy, které indexuje, a posuzovatel dostane každý vygenerovaný obrázek i s jeho zadáním. Skupina si může určit vlastní, aby její data nemusela jít k těm, které zvolila instance.",
    "The instance's choice": "Volba instance",
    "Their models read this group's data and nothing else. A connection taken out of a group goes back to the default one. Moving a connection moves no data: it starts reading the other group's.": "Jejich modely čtou data této skupiny a nic jiného. Připojení vyjmuté ze skupiny se vrátí do výchozí. Přesunutí připojení nepřesouvá žádná data: začne číst data druhé skupiny.",
    "There are no connections yet.": "Zatím tu nejsou žádná připojení.",
    "What it is for": "K čemu to je",
    "Where this group's data goes": "Kam jdou data této skupiny",
    "its connection is in %(group)s": "jeho připojení je ve skupině %(group)s",
    "%(n)s chats": "konverzace: %(n)s",
    "%(n)s connections": "připojení: %(n)s",
    "A new group holds nothing and reads nothing until a connection is put into it. Nothing moves on its own.": "Nová skupina nic neobsahuje a nic nečte, dokud do ní nezařadíte připojení. Nic se nepřesouvá samo.",
    "Create data group": "Vytvořit datovou skupinu",
    "Data group deleted.": "Datová skupina smazána.",
    "Instance groups": "Skupiny instance",
    "New data group name": "Název nové datové skupiny",
    "Personal groups": "Osobní skupiny",
    "default": "výchozí",
    "own embedding model": "vlastní model pro embeddingy",
    "own reviewer": "vlastní posuzovatel",
    "Also treat as text": "Považovat za text také",
    "Characters. Roughly four to a token, so 120,000 is about 30,000 tokens — already most of a small context window. The rest is cut and the model is told so.": "Znaky. Přibližně čtyři na token, takže 120 000 je asi 30 000 tokenů — už většina malého kontextového okna. Zbytek se odřízne a modelu se to oznámí.",
    "Every number here is a trade, and a large one usually breaks a request rather than being slow — the text of a whole book does not fit in a context window, and a model handed it fails the request outright rather than reading the first half.": "Každé číslo tady je kompromis a velká hodnota obvykle požadavek shodí, ne zpomalí — text celé knihy se do kontextového okna nevejde a model, kterému ho předáte, požadavek rovnou odmítne, místo aby přečetl první polovinu.",
    "Extraction is slow and happens once, at upload. Beyond this the file is still stored; only its text stops.": "Extrakce je pomalá a proběhne jednou, při nahrání. Nad touto hranicí se soubor stále uloží; přestane jen jeho text.",
    "Hours. A file chosen in the composer and never sent is deleted once it is this old, the next time the server starts.": "Hodiny. Soubor vybraný při psaní a nikdy neodeslaný se po této době smaže při příštím startu serveru.",
    "JPEG quality": "Kvalita JPEG",
    "Keep abandoned uploads for": "Uchovat opuštěné soubory",
    "Largest upload": "Největší soubor",
    "Longest image edge": "Nejdelší hrana obrázku",
    "Lower this if the endpoint refuses large requests; raise it if a rebuild is slow and the far side has room.": "Snižte, pokud endpoint odmítá velké požadavky; zvyšte, pokud je přestavba pomalá a druhá strana má prostor.",
    "Megabytes, before anything is done to it.": "Megabajty, před jakoukoli úpravou.",
    "None — keyword search only": "Žádný — jen hledání podle slov",
    "Off, a scanned PDF is stored with an explanation saying why it contributes nothing — there is no OCR here. That is usually what somebody wants: the file is still attached and still downloadable.": "Vypnuto: naskenované PDF se uloží s vysvětlením, proč nic nepřináší — OCR tu není. Obvykle je to přesně to, co člověk chce: soubor je i tak přiložený a i tak se dá stáhnout.",
    "Pages read from a PDF": "Stran přečtených z PDF",
    "Pieces per request": "Částí na požadavek",
    "Pixels. Images are made smaller before they are sent, because a photo from a phone is several megabytes.": "Pixely. Obrázky se před odesláním zmenší, protože fotka z telefonu má několik megabajtů.",
    "Refuse a PDF whose text cannot be read": "Odmítnout PDF, jehož text nejde přečíst",
    "Save extraction": "Uložit extrakci",
    "Save search": "Uložit hledání",
    "Searching by meaning": "Hledání podle významu",
    "Text kept per file": "Text uchovaný na soubor",
    "What a file may cost": "Co smí stát jeden soubor",
    "What happens to a file between the upload and the model, and how anything is found again afterwards. The two are the same pipeline: what is extracted decides what there is to search.": "Co se se souborem stane mezi nahráním a modelem a jak se potom cokoli znovu najde. Je to jedna a táž cesta: co se vytáhne, rozhoduje o tom, v čem se dá hledat.",
    "embeddings": "embeddingy",
    "A long conversation eventually fills the model's context. When it gets close, the earlier turns are summarised and the summary is sent in their place. The messages themselves are kept and stay readable in the transcript — they simply stop being sent.": "Dlouhá konverzace nakonec zaplní kontext modelu. Když se k tomu přiblíží, starší průběh se shrne a místo něj se posílá shrnutí. Samotné zprávy zůstávají a v záznamu jsou stále čitelné — jen se přestanou posílat.",
    "A model ends its own turn the moment it stops asking for tools — that is it saying it has what it needs, and nothing here overrides it. This is a ceiling for the case where it never says so.": "Model ukončí svůj krok ve chvíli, kdy si přestane žádat nástroje — tím říká, že má, co potřebuje, a nic tady to nepřebíjí. Tohle je strop pro případ, že to neřekne nikdy.",
    "Applied to every chat that does not have a prompt of its own. A model's prompt overrides this, and a chat's prompt overrides both — most specific wins outright rather than the three being stacked together.": "Použije se na každou konverzaci, která nemá vlastní pokyn. Pokyn modelu tento přebije a pokyn konverzace přebije oba — nejkonkrétnější vyhrává úplně, místo aby se všechny tři skládaly.",
    "Compact at": "Shrnout při",
    "Compaction": "Shrnutí",
    "Default system prompt": "Výchozí systémový pokyn",
    "Delete a temporary chat after": "Smazat dočasnou konverzaci po",
    "Each person then chooses for themselves, under Settings → Account: how they want to be helped, and a personality (concise, pragmatic, optimistic, funny, formal, Socratic, or their own words). It applies to every model, after the system prompt. Nothing is sent for anybody who has not chosen.": "Každý si pak sám vybere v Nastavení → Účet, jak chce, aby se mu pomáhalo, a osobnost (stručná, pragmatická, optimistická, vtipná, formální, sókratovská nebo vlastními slovy). Platí pro každý model, za systémovým pokynem. Za toho, kdo si nevybral, se nic neposílá.",
    "Instance name": "Název instance",
    "Instance-wide settings. These are stored in the database and take effect immediately — no restart, and they survive one.": "Nastavení pro celou instanci. Ukládají se do databáze a platí okamžitě — bez restartu, a restart přežijí.",
    "Interface language": "Jazyk rozhraní",
    "Leave empty to send no system prompt at all.": "Prázdné znamená neposílat žádný systémový pokyn.",
    "Let people set custom instructions and a personality": "Dovolit lidem nastavit vlastní pokyny a osobnost",
    "Minutes after its last message, up to 1440 (a day). 0 deletes it a minute after the person leaves it; one left open in a tab that was closed without saying so goes ten minutes after its last message.": "Minuty od poslední zprávy, nejvýše 1440 (den). 0 ji smaže minutu poté, co ji člověk opustí; ta, jejíž karta se zavřela bez ohlášení, zmizí deset minut po poslední zprávě.",
    "Personalisation": "Přizpůsobení",
    "System prompt": "Systémový pokyn",
    "Temporary chats": "Dočasné konverzace",
    "Tool calls in an ordinary chat": "Volání nástrojů v obyčejné konverzaci",
    "What a device asked to sign in here is told it is signing in to, and what the LLeMbas CLI names this connection after. Empty is LLeMbas.": "Co se zařízení při přihlašování řekne, kam se přihlašuje, a podle čeho LLeMbas CLI pojmenuje toto připojení. Prázdné znamená LLeMbas.",
    "What the interface is in for anybody who has not chosen for themselves. Everyone can pick their own under Appearance in their settings, and that choice wins here.": "V jakém jazyce je rozhraní pro každého, kdo si nevybral sám. Každý si může vybrat vlastní v nastavení pod Vzhled a tato volba tady vyhrává.",
    "You are a helpful assistant.": "Jsi užitečný asistent.",
    "A model marked public is available to everyone; one that is not is available to the groups named here. Model access is separate from permissions — one says what somebody may do, the other what with.": "Model označený jako veřejný je dostupný všem; ten, který není, je dostupný skupinám uvedeným tady. Přístup k modelům je oddělený od oprávnění — jedno říká, co kdo smí, druhé s čím.",
    "Members": "Členové",
    "Members keep their accounts and lose whatever this group granted them.": "Členové si své účty ponechají a ztratí to, co jim tato skupina poskytovala.",
    "Models this group unlocks": "Modely, které tato skupina odemyká",
    "Permissions this group adds": "Oprávnění, která tato skupina přidává",
    "Quotas": "Kvóty",
    "Remove": "Odebrat",
    "Save group": "Uložit skupinu",
    "Membership is changed here, and nowhere else.": "Členství se mění tady a nikde jinde.",
    "already in the baseline": "už v základu",
    "no opinion": "bez názoru",
    "Baseline permissions": "Základní oprávnění",
    "New group name": "Název nové skupiny",
    "No groups yet. Everybody gets the baseline above and nothing more.": "Zatím žádné skupiny. Každý dostane základ uvedený výše a nic víc.",
    "Save baseline": "Uložit základ",
    "What every signed-in user can do before any group is considered. Turn something off here and grant it through a group to make it opt-in.": "Co smí každý přihlášený uživatel dřív, než se vezme v úvahu jakákoli skupina. Vypněte tu něco a udělte to přes skupinu, aby to bylo na vyžádání.",
    "quotas": "kvóty",
    "ComfyUI": "ComfyUI",
    "Default workflow": "Výchozí pracovní postup",
    "Denoise": "Odšumění",
    "Height": "Výška",
    "Memory": "Paměť",
    "Model that reviews": "Model, který posuzuje",
    "Negative prompt": "Negativní pokyn",
    "Sampler": "Vzorkovač",
    "Scheduler": "Plánovač",
    "Steps": "Kroky",
    "Timeout (seconds)": "Časový limit (sekundy)",
    "Width": "Šířka",
    "Workflows": "Pracovní postupy",
    "A server's tool names and descriptions are sent to the model as instructions, and what it returns is read back as fact. Add servers you trust, the way you would a dependency.": "Názvy a popisy nástrojů serveru jdou modelu jako pokyny a to, co vrátí, se čte jako fakt. Přidávejte servery, kterým věříte, tak jako byste přidávali závislost.",
    "No servers yet. You will need the URL of an MCP endpoint that speaks streamable HTTP — local ones launched as a subprocess are not supported.": "Zatím žádné servery. Budete potřebovat URL endpointu MCP, který mluví streamable HTTP — lokální, spouštěné jako podproces, nejsou podporované.",
    "- Use the GitHub tools for anything about our repositories.": "- Na cokoli o našich repozitářích použij nástroje GitHubu.",
    "All servers": "Všechny servery",
    "Availability": "Dostupnost",
    "Available to everyone": "Dostupné všem",
    "Credential": "Přihlašovací údaj",
    "Discovered at the last refresh. Untick one to withhold it — a tool this server adds later is offered by default.": "Zjištěno při posledním obnovení. Odškrtnutím ho zadržíte — nástroj, který tento server přidá později, se ve výchozím stavu nabízí.",
    "Enabled — offered in chats": "Zapnuto — nabízí se v konverzacích",
    "Endpoint URL": "URL endpointu",
    "GitHub": "GitHub",
    "Groups with access": "Skupiny s přístupem",
    "Guidance": "Pokyny k použití",
    "Header or parameter name": "Název hlavičky nebo parametru",
    "How it is sent": "Jak se posílá",
    "Identifier": "Identifikátor",
    "Ignored while the server is available to everyone.": "Ignoruje se, dokud je server dostupný všem.",
    "May reach private and loopback addresses": "Smí se připojit k privátním a loopback adresám",
    "Most characters to keep per call": "Nejvíce znaků k uchování na volání",
    "No secret set": "Tajný údaj není nastaven",
    "Position": "Pozice",
    "Secret": "Tajný údaj",
    "The server": "Server",
    "The streamable-HTTP endpoint itself, the one that accepts a POST. A server that answers with a redirect to somewhere else will be refused.": "Samotný streamable-HTTP endpoint, ten, který přijímá POST. Server, který odpoví přesměrováním jinam, bude odmítnut.",
    "Tools it offers": "Nástroje, které nabízí",
    "github": "github",
    "https://mcp.example.com/mcp": "https://mcp.example.com/mcp",
    "All models": "Všechny modely",
    "Capabilities": "Schopnosti",
    "Context length": "Délka kontextu",
    "Default reasoning effort": "Výchozí náročnost uvažování",
    "Description": "Popis",
    "Display name": "Zobrazované jméno",
    "Facts for other models": "Fakta pro ostatní modely",
    "How many tokens this model can hold, filled in from the endpoint where it says. Leave it empty if you do not know: the context percentage and automatic compaction both stay off rather than working from a guess.": "Kolik tokenů tento model zvládne; vyplňuje se z endpointu tam, kde to uvádí. Pokud to nevíte, nechte prázdné: procento kontextu i automatické shrnutí zůstanou vypnuté, místo aby pracovaly s odhadem.",
    "Ignored while the model is available to everyone.": "Ignoruje se, dokud je model dostupný všem.",
    "Model image": "Obrázek modelu",
    "Never shown to a person. It goes into the list of the other models that a model sees when it is allowed to ask one of them a question, so write what would help it choose: size, what this one is good and bad at, a score you trust. Leave it empty and the description above carries that on its own.": "Člověku se nikdy nezobrazí. Jde do seznamu ostatních modelů, který model vidí, když se smí některého na něco zeptat — napište tedy, co mu pomůže vybrat: velikost, v čem je tento dobrý a v čem slabý, skóre, kterému věříte. Pokud to necháte prázdné, ponese to popis výše sám.",
    "PNG, JPEG, WEBP or GIF, under 2 MB. Without one, the model gets a generated badge whose colour is derived from its id.": "PNG, JPEG, WEBP nebo GIF, do 2 MB. Bez něj model dostane vygenerovaný odznak, jehož barva se odvodí z jeho id.",
    "Parameters, quantisation, a benchmark figure, what it is bad at": "Parametry, kvantizace, číslo z benchmarku, v čem je slabý",
    "Pinned — shortcut in the chat sidebar": "Připnuto — zkratka v postranním panelu",
    "Presentation": "Zobrazení",
    "Reasoning": "Uvažování",
    "Reasoning efforts this model accepts": "Náročnosti uvažování, které tento model přijímá",
    "Remove image": "Odstranit obrázek",
    "Shown instead of the raw id. Empty uses the id.": "Zobrazuje se místo surového id. Prázdné použije id.",
    "Uncheck to restrict this model to chosen groups. Administrators always have access.": "Odškrtnutím omezíte tento model na vybrané skupiny. Správci mají přístup vždy.",
    "Used by chats on this model that have no prompt of their own. A chat's own prompt overrides this; this overrides the instance prompt.": "Použijí ho konverzace na tomto modelu, které nemají vlastní pokyn. Vlastní pokyn konverzace tento přebíjí; tento přebíjí pokyn instance.",
    "What is this model good at?": "V čem je tento model dobrý?",
    "needs tools": "potřebuje nástroje",
    "unknown": "neznámé",
    "All connections": "Všechna připojení",
    "Connection": "Připojení",
    "Disable": "Vypnout",
    "Enable": "Zapnout",
    "Make public": "Zveřejnit",
    "Next": "Další",
    "Nothing matches that filter.": "Tomuto filtru nic neodpovídá.",
    "Previous": "Předchozí",
    "Restrict": "Omezit",
    "Search models": "Hledat modely",
    "Search models…": "Hledat modely…",
    "Select all": "Vybrat vše",
    "With selected:": "S vybranými:",
    "pinned": "připnuto",
    "Agent mode": "Režim agenta",
    "Answering model": "Odpovídající model",
    "Attached files": "Přiložené soubory",
    "Built in, and not edited here: each one states what its tool does, so it changes only when the tool does. A custom tool's description is edited on the tool's own page.": "Vestavěné a tady se neupravují: každý říká, co jeho nástroj dělá, takže se mění jen tehdy, když se změní nástroj. Popis vlastního nástroje se upravuje na stránce toho nástroje.",
    "Length": "Délka",
    "No models configured": "Žádné nastavené modely",
    "Preamble character cap": "Limit znaků preambule",
    "Preview": "Náhled",
    "Prompt groups": "Skupiny pokynů",
    "Prompts saved.": "Pokyny uloženy.",
    "Put every prompt back to its built-in wording? Everything you have edited here is lost.": "Vrátit každý pokyn na jeho vestavěné znění? Všechno, co jste tu upravili, se ztratí.",
    "Restore": "Obnovit",
    "Restore all defaults": "Obnovit všechny výchozí",
    "Restore defaults": "Obnovit výchozí",
    "The whole system message, assembled from what is in the boxes below — including changes you have not saved yet. Your own memories and skills are used, because a preview against invented ones cannot tell you whether it reads well against what is actually there.": "Celá systémová zpráva, složená z toho, co je v polích níže — včetně změn, které jste ještě neuložili. Použije se vaše vlastní paměť a dovednosti, protože náhled proti vymyšleným vám neřekne, jestli to dobře sedí na to, co tam opravdu je.",
    "This chat is": "Tato konverzace je",
    "Tool descriptions": "Popisy nástrojů",
    "Tools offered": "Nabízené nástroje",
    "Variables": "Proměnné",
    "empty": "prázdné",
    "only in the title request": "jen v požadavku na název",
    "A schedule that comes round faster than its chat can answer would build a backlog for ever. Past this, a run is skipped and says so on the schedule rather than joining the queue.": "Plán, který se vrací rychleji, než jeho konverzace stihne odpovědět, by donekonečna hromadil nevyřízené. Nad touto hranicí se běh přeskočí a v plánu se to uvede, místo aby se zařadil do fronty.",
    "Check for due work every": "Kontrolovat splatnou práci každých",
    "Fifty schedules due at nine o'clock must not open fifty replies against one endpoint. The rest wait their turn rather than being dropped.": "Padesát plánů splatných v devět nesmí otevřít padesát odpovědí proti jednomu endpointu. Ostatní počkají, až na ně přijde řada, nezahodí se.",
    "How often it looks": "Jak často se dívá",
    "Let scheduled work run": "Nechat běžet naplánovanou práci",
    "Nothing may repeat faster than": "Nic se nesmí opakovat častěji než",
    "Refused at the point of creation, with the reason. Existing schedules over a lowered limit keep running; only new ones are refused.": "Odmítne se při vytvoření, s důvodem. Existující plány nad sníženým limitem běží dál; odmítají se jen nové.",
    "Runs at once": "Běhů najednou",
    "Schedule work": "Plánovat práci",
    "Scheduled": "Naplánováno",
    "Schedules per person": "Plánů na osobu",
    "Seconds. A floor on how often one schedule may come round. Raise it if people are setting things to run more often than the work takes.": "Sekundy. Spodní hranice toho, jak často se jeden plán může vracet. Zvyšte ji, pokud si lidé nastavují věci častěji, než práce trvá.",
    "Seconds. This is how late a run can be, not how often anything happens: the finest a schedule can be set to is one minute, so anything under that buys nothing.": "Sekundy. Jde o to, jak pozdě může běh být, ne jak často se něco děje: nejjemnější jednotka, na kterou se plán dá nastavit, je jedna minuta, takže cokoli pod ní nic nepřinese.",
    "Turns that may pile up in one chat": "Kroky, které se mohou nahromadit v jedné konverzaci",
    "What it may spend": "Co smí spotřebovat",
    "A ceiling — a model asking for more gets this.": "Strop — model, který si žádá víc, dostane toto.",
    "API URL": "URL API",
    "Allow fetching addresses on this machine and this network": "Povolit načítání adres na tomto stroji a v této síti",
    "Change only for a self-hosted Firecrawl.": "Měňte jen u vlastního Firecrawlu.",
    "DuckDuckGo region": "Region DuckDuckGo",
    "Firecrawl": "Firecrawl",
    "Instance URL": "URL instance",
    "Let a model fetch a page itself": "Nechat model načíst stránku sám",
    "Lets a model look things up while it answers. It is offered as a tool the model chooses to call, so nothing changes for a question that does not need it — and it is only offered to models marked as supporting tools, because sending a tool list to one that does not fails the whole request.": "Umožní modelu vyhledávat, zatímco odpovídá. Nabízí se jako nástroj, který si model sám zvolí, takže u otázky, která ho nepotřebuje, se nic nemění — a nabízí se jen modelům označeným, že podporují nástroje, protože poslání seznamu nástrojů modelu, který je nepodporuje, shodí celý požadavek.",
    "Link": "Odkaz",
    "Offer web search to models that support tools": "Nabízet vyhledávání modelům, které podporují nástroje",
    "Only used when SearXNG is the chosen provider. Your own instance, so no third party sees the queries.": "Používá se jen tehdy, když je zvoleným poskytovatelem SearXNG. Vaše vlastní instance, takže dotazy nevidí třetí strana.",
    "Provider": "Poskytovatel",
    "Results per search": "Výsledků na hledání",
    "Safe search": "Bezpečné hledání",
    "Saving links": "Ukládání odkazů",
    "SearXNG": "SearXNG",
    "Search settings saved.": "Nastavení hledání uloženo.",
    "Try it": "Vyzkoušet",
    "http://127.0.0.1:8888": "http://127.0.0.1:8888",
    "https://api.firecrawl.dev": "https://api.firecrawl.dev",
    "mallorn tree": "strom mallorn",
    "no setup": "bez nastavení",
    "wt-wt": "wt-wt",
    "Add": "Přidat",
    "Add a suggestion": "Přidat návrh",
    "Delete suggestion": "Smazat návrh",
    "No suggestions": "Žádné návrhy",
    "One line under the name, saying what it is for.": "Jeden řádek pod názvem, který říká, k čemu to je.",
    "Order on the screen, lowest first.": "Pořadí na obrazovce, nejnižší první.",
    "Prompt": "Pokyn",
    "Sent as the first message when the card is clicked.": "Pošle se jako první zpráva po kliknutí na kartu.",
    "Sent as the first message. Nothing is added to it, so a prompt that needs material should ask for it.": "Pošle se jako první zpráva. Nic se k ní nepřidává, takže pokyn, který potřebuje podklady, si o ně má říct.",
    "Show this one": "Zobrazit tento",
    "Summarise a document": "Shrnout dokument",
    "The heading on the card.": "Nadpis na kartě.",
    "The new-chat screen shows its empty state instead.": "Obrazovka nové konverzace místo toho zobrazí svůj prázdný stav.",
    "What it is for, in one line.": "K čemu to je, na jeden řádek.",
    "below the cut": "pod hranicí",
    "hidden": "skryté",
    "- Check the weather rather than guessing at it.": "- Počasí si ověř, nehádej ho.",
    "Accept: application/json": "Accept: application/json",
    "All tools": "Všechny nástroje",
    "Arguments": "Argumenty",
    "Body": "Tělo",
    "Dotted; a number indexes a list. Leave empty for the whole document. A path that leads nowhere gives the whole document rather than nothing.": "S tečkami; číslo indexuje seznam. Prázdné znamená celý dokument. Cesta, která nikam nevede, vrátí celý dokument, ne nic.",
    "Headers": "Hlavičky",
    "Ignored for GET. Placeholders are escaped for JSON, so a value cannot end the string it sits in and add a field.": "U GET se ignoruje. Zástupné hodnoty se pro JSON escapují, takže hodnota nemůže ukončit řetězec, ve kterém je, a přidat další pole.",
    "Ignored while the tool is available to everyone.": "Ignoruje se, dokud je nástroj dostupný všem.",
    "Leave the second unticked unless this tool points at something on your own network. It is what stops a tool being aimed at this server, a router, or a cloud metadata endpoint.": "Druhé nechte nezaškrtnuté, pokud tento nástroj nemíří na něco ve vaší vlastní síti. Právě to brání tomu, aby nástroj mířil na tento server, na router nebo na metadatový endpoint cloudu.",
    "Look up the current weather for a city.": "Zjisti aktuální počasí pro město.",
    "Method": "Metoda",
    "Most characters to keep": "Nejvíce znaků k uchování",
    "Parameters": "Parametry",
    "Path into the JSON": "Cesta do JSON",
    "Placeholders are filled from the arguments and escaped, so a value cannot add a path segment or a query of its own. The scheme and host must be written out — they cannot come from an argument.": "Zástupné hodnoty se vyplní z argumentů a escapují, takže hodnota nemůže přidat vlastní segment cesty ani vlastní dotaz. Schéma a hostitel musí být napsané — nemohou přijít z argumentu.",
    "Read the response as": "Přečíst odpověď jako",
    "Sent to the model verbatim. This is the whole basis on which it decides whether to call this tool, so say what it does and when it is the right thing to use.": "Posílá se modelu doslova. Je to celý základ, podle kterého se rozhoduje, zda tento nástroj zavolá — napište tedy, co dělá a kdy je to správná volba.",
    "Shown in the transcript when the model uses it.": "Zobrazí se v záznamu, když ho model použije.",
    "Spent out of the context window on every call. The rest is cut off, and the model is told so.": "Spotřebuje se z kontextového okna při každém volání. Zbytek se odřízne a modelu se to oznámí.",
    "The answer": "Odpověď",
    "The call": "Volání",
    "URL": "URL",
    "Uncheck to restrict this tool to chosen groups. Administrators always have access.": "Odškrtnutím omezíte tento nástroj na vybrané skupiny. Správci mají přístup vždy.",
    "Weather": "Počasí",
    "What it is": "Co to je",
    "data.items.0.title": "data.items.0.title",
    "weather": "weather",
    "Custom tools": "Vlastní nástroje",
    "Search tools": "Hledat nástroje",
    "Search tools…": "Hledat nástroje…",
    "last call failed": "poslední volání selhalo",
    "%(want)s in %(label)s": "%(want)s ve verzi %(label)s",
    "An update has been requested and is waiting for the helper to pick it up. The service restarts when it does.": "Aktualizace byla vyžádána a čeká, až si ji pomocník převezme. Služba se pak restartuje.",
    "Applying an update": "Probíhá aktualizace",
    "Automatic updates": "Automatické aktualizace",
    "Check every (hours)": "Kontrolovat každých (hodin)",
    "Check for releases on a schedule and install the ones the policy allows — only when nothing is running and nobody has been active for a while, and always after a backup. Off by default.": "Pravidelně hledat vydání a instalovat ta, která pravidlo dovolí — jen když nic neběží a nikdo chvíli nic nedělal, a vždy po záloze. Ve výchozím stavu vypnuto.",
    "Checkout": "Checkout",
    "Commit": "Commit",
    "Every release": "Každé vydání",
    "Every restart ends every open terminal session — a command still running on the far side is cut off. A reply being written is saved with whatever it has.": "Každý restart ukončí každou otevřenou relaci terminálu — příkaz, který na druhé straně stále běží, se přeruší. Odpověď, která se právě píše, se uloží s tím, co má.",
    "Fixes and features": "Opravy a funkce",
    "Fixes only": "Jen opravy",
    "Agent specification shared with the LLeMbas CLI: %(have)s here": "Specifikace agenta sdílená s LLeMbas CLI: tady %(have)s",
    "Hold new replies after (minutes)": "Pozdržet nové odpovědi po (minutách)",
    "Idle for (minutes)": "Nečinnost (minut)",
    "If it is never idle, new replies wait so the running ones can finish. 0: never hold.": "Pokud nikdy není klid, nové odpovědi počkají, aby běžící mohly skončit. 0: nikdy nedržet.",
    "Install automatically": "Instalovat automaticky",
    "Judged on the newest release, because that is the one installed. A new major version is never installed automatically.": "Posuzuje se nejnovější vydání, protože právě to se nainstaluje. Nová hlavní verze se nikdy neinstaluje automaticky.",
    "Last checked %(when)s UTC.": "Naposledy zkontrolováno %(when)s UTC.",
    "Never": "Nikdy",
    "New replies are held until it is done.": "Nové odpovědi čekají, dokud to neskončí.",
    "Nobody opened a page or sent anything for this long.": "Tak dlouho nikdo neotevřel stránku ani nic neposlal.",
    "Nothing known about the remote yet. Check it above.": "O vzdálené straně se zatím nic neví. Ověřte ji výše.",
    "Nothing released": "Nic není vydáno",
    "Nothing to apply": "Není co nainstalovat",
    "Now": "Teď",
    "Only between": "Jen mezi",
    "Replies being written are saved with what they have; open terminals are cut off. A backup is taken first.": "Rozepsané odpovědi se uloží s tím, co mají; otevřené terminály se přeruší. Nejdřív se udělá záloha.",
    "Running": "Běží",
    "Server time. Empty: any time.": "Čas serveru. Prázdné: kdykoli.",
    "Still: %(what)s.": "Ještě: %(what)s.",
    "Files of this installation were changed by hand, and updating discards those changes. Nothing here is meant to be edited in place, so this usually means somebody was trying something out on the server.": "Soubory této instalace někdo ručně změnil a aktualizace ty změny zahodí. Nic tady není určené k úpravám na místě, takže to obvykle znamená, že někdo na serveru něco zkoušel.",
    "This was not installed from a git checkout — a container image, or a wheel — so there is nothing here to compare or update. Pull a new image instead.": "Toto nebylo nainstalováno z git checkoutu — je to obraz kontejneru nebo wheel — takže tu není co porovnávat ani aktualizovat. Stáhněte místo toho nový obraz.",
    "Update now": "Aktualizovat teď",
    "Update now?": "Aktualizovat teď?",
    "Update to %(label)s when idle": "Aktualizovat na %(label)s, až bude klid",
    "Version": "Verze",
    "Waiting to install %(label)s.": "Čeká se na instalaci %(label)s.",
    "Withdraw the request": "Zrušit požadavek",
    "nothing released yet": "zatím nic vydáno",
    "uncommitted changes": "necommitnuté změny",
    "up to date": "aktuální",
    "Active": "Aktivní",
    "An administrator bypasses every permission and every quota below.": "Správce obchází každé oprávnění a každou kvótu níže.",
    "Counted from the first of the month, UTC. Recorded for every reply including one that was stopped or failed — an endpoint charges for tokens it generated whether or not anybody wanted them.": "Počítá se od prvního dne měsíce v UTC. Zapisuje se u každé odpovědi včetně zastavené nebo neúspěšné — endpoint si účtuje tokeny, které vygeneroval, ať je někdo chtěl, nebo ne.",
    "Changed on the group's own page.": "Mění se na vlastní stránce skupiny.",
    "Groups": "Skupiny",
    "Images": "Obrázky",
    "In no group. They get the baseline and nothing more.": "V žádné skupině. Dostanou základ a nic víc.",
    "Kind": "Druh",
    "Last used": "Naposledy použit",
    "Limits in force": "Platná omezení",
    "Model access is separate from permissions: a permission says what somebody may do, this says what they may do it with.": "Přístup k modelům je oddělený od oprávnění: oprávnění říká, co kdo smí dělat, tohle říká, s čím to smí dělat.",
    "Models they can use": "Modely, které mohou používat",
    "New password": "Nové heslo",
    "None.": "Žádné.",
    "None. They cannot start a chat at all.": "Žádné. Nemohou vůbec začít konverzaci.",
    "Password and removal": "Heslo a odstranění",
    "Replies": "Odpovědi",
    "Reset password": "Obnovit heslo",
    "Revoke": "Zrušit",
    "Revoke this token?": "Zrušit tento token?",
    "Role": "Role",
    "Scopes": "Rozsahy",
    "The API tokens this account made and the LLeMbas CLIs it signed in. Each acts as this account, with only its scopes. Revoking one deletes it and signs out whatever holds it at once.": "API tokeny, které tento účet vytvořil, a LLeMbas CLI, které přihlásil. Každý jedná za tento účet, jen v rozsahu svých oprávnění. Zrušení ho smaže a okamžitě odhlásí všechno, co ho drží.",
    "This month": "Tento měsíc",
    "Tokens": "Tokeny",
    "Tokens and devices": "Tokeny a zařízení",
    "Turning this off signs them out everywhere at once, rather than waiting for a cookie to expire.": "Vypnutím je odhlásíte všude najednou, místo čekání na vypršení cookie.",
    "What this account can do": "Co tento účet smí",
    "Whatever holds %(name)s is signed out at once.": "Cokoli drží %(name)s, bude okamžitě odhlášeno.",
    "device": "zařízení",
    "linked now": "právě připojeno",
    "never": "nikdy",
    "not granted": "neuděleno",
    "personal": "osobní",
    "Add an account": "Přidat účet",
    "Email": "E-mail",
    "Password": "Heslo",
    "Search by name or email…": "Hledat podle jména nebo e-mailu…",
    "Search users": "Hledat uživatele",
    "Tokens this month": "Tokeny tento měsíc",
    "Without going through registration — useful when sign-up is closed.": "Bez procházení registrací — užitečné, když je registrace zavřená.",
    "admin": "správce",
    "pending": "čeká",
    "ComfyUI API format": "Formát ComfyUI API",
    "Lowercase letters, digits, hyphens and underscores. This is what the model writes when it picks this workflow.": "Malá písmena, číslice, spojovníky a podtržítka. Tohle model napíše, když si tento postup vybere.",
    "Name the model uses": "Název, který model používá",
    "Offer this workflow": "Nabízet tento postup",
    "Photographic and slow. Best for people, interiors and product shots at 1024px.": "Fotografický a pomalý. Nejlepší na lidi, interiéry a produktové záběry při 1024 px.",
    "Required.": "Povinné.",
    "SDXL, photographic": "SDXL, fotografický",
    "Shown to you, in the list.": "Zobrazuje se vám v seznamu.",
    "The placeholders": "Zástupné hodnoty",
    "The workflow": "Pracovní postup",
    "sdxl-photo": "sdxl-photo",
    "All places": "Všechna místa",
    "No directories here.": "Nejsou tu žádné složky.",
    "Not trusted on the device": "Na zařízení není důvěryhodné",
    "Places on this device": "Místa na tomto zařízení",
    "The device will not open a session here.": "Zařízení tu relaci neotevře.",
    "This device offers no directories: its remote roots are empty or missing.": "Toto zařízení nenabízí žádné složky: jeho vzdálené kořeny jsou prázdné nebo chybějí.",
    "Up a level": "O úroveň výš",
    "Sign in": "Přihlásit se",
    "At least 8 characters.": "Nejméně 8 znaků.",
    "Nobody has claimed this instance yet. The first account becomes its administrator.": "Tuto instanci si ještě nikdo nepřivlastnil. První účet se stane jejím správcem.",
    "Copy code": "Zkopírovat kód",
    "Dismiss": "Zavřít",
    "Canvas": "Plocha",
    "Opening…": "Otevírá se…",
    "Cancel": "Zrušit",
    "/ for commands": "/ pro příkazy",
    "A temporary chat reads and changes nothing. Keep it to choose another mode.": "Dočasná konverzace jen čte a nic nemění. Ponechte si ji, pokud chcete jiný režim.",
    "Always allowed here": "Tady vždy povoleno",
    "Approval mode": "Režim schvalování",
    "Ask me about these again": "Znovu se mě na to ptát",
    "Attach": "Přiložit",
    "Choose the directory this chat works in": "Vyberte adresář, ve kterém tato konverzace pracuje",
    "Dictate a message": "Nadiktovat zprávu",
    "Drop to attach": "Pusťte sem pro přiložení",
    "Fetch a page and attach its text": "Načíst stránku a přiložit její text",
    "File": "Soubor",
    "Image": "Obrázek",
    "Message": "Zpráva",
    "PDF, text, code": "PDF, text, kód",
    "Project directory": "Adresář projektu",
    "Reasoning effort": "Náročnost uvažování",
    "Send": "Odeslat",
    "Sent only to vision models": "Posílá se jen modelům, které vidí obrázky",
    "Skills": "Dovednosti",
    "Edit message": "Upravit zprávu",
    "Rewind and send": "Vrátit se a odeslat",
    "Rewind the conversation": "Vrátit konverzaci",
    "editing": "upravuje se",
    "Close inspector": "Zavřít inspektor",
    "Request inspector": "Inspektor požadavku",
    "Last reply": "Poslední odpověď",
    "None is being sent.": "Neposílá se žádná.",
    "None. A model has to be marked as supporting tools, the user needs the permission, and the tool itself has to be turned on.": "Žádné. Model musí být označený, že podporuje nástroje, uživatel potřebuje oprávnění a samotný nástroj musí být zapnutý.",
    "Nothing has been answered in this chat yet.": "V této konverzaci ještě nic nebylo zodpovězeno.",
    "Rebuilt now against the current configuration. This is not a recording of the request that produced the last reply — if a prompt or a setting has changed since, this shows what would be sent today.": "Sestaví se teď podle současného nastavení. Není to záznam požadavku, který vytvořil poslední odpověď — pokud se od té doby změnil pokyn nebo nastavení, vidíte, co by se poslalo dnes.",
    "Request body": "Tělo požadavku",
    "System message": "Systémová zpráva",
    "This chat": "Tato konverzace",
    "complete": "hotovo",
    "error": "chyba",
    "estimated": "odhad",
    "writing": "píše",
    "Allow runs what is in the box. It is not checked against this chat's rules again — you typed it.": "Povolením se spustí to, co je v poli. Znovu se to neporovnává s pravidly této konverzace — napsali jste to vy.",
    "Change this before it runs": "Upravit to před spuštěním",
    "Something else": "Něco jiného",
    "The model is asking you": "Model se vás ptá",
    "Why not, and what to do instead": "Proč ne a co udělat místo toho",
    "Why not, and what to do instead…": "Proč ne a co udělat místo toho…",
    "Your own answer…": "Vaše vlastní odpověď…",
    "A page to read": "Stránka k přečtení",
    "Already in this chat": "Už v této konverzaci",
    "Fetch this page": "Načíst tuto stránku",
    "Background job": "Úloha na pozadí",
    "Continue": "Pokračovat",
    "Continue from where it stopped": "Pokračovat tam, kde se zastavil",
    "Copy message": "Zkopírovat zprávu",
    "Discard": "Zahodit",
    "Discard this message?": "Zahodit tuto zprávu?",
    "Edit and retry from here": "Upravit a pokračovat odsud",
    "Files the device changed are not undone": "Soubory, které zařízení změnilo, se nevrací zpět",
    "Read this reply aloud": "Přečíst tuto odpověď nahlas",
    "Regenerate reply": "Vygenerovat odpověď znovu",
    "Send now": "Odeslat teď",
    "Thinking": "Přemýšlí",
    "Typed in the terminal on the device; this chat shows the same session": "Napsáno v terminálu na zařízení; tato konverzace ukazuje tutéž relaci",
    "Written by": "Napsal",
    "in the terminal": "v terminálu",
    "Choose a model": "Vyberte model",
    "Context window": "Kontextové okno",
    "Filter models": "Filtrovat modely",
    "Filter models…": "Filtrovat modely…",
    "In another data group than this chat (%(group)s). Start a new chat to use them:": "V jiné datové skupině než tato konverzace (%(group)s). Pokud je chcete použít, začněte novou konverzaci:",
    "Loaded": "Načtený",
    "Loading": "Načítá se",
    "No model matches that.": "Tomu neodpovídá žádný model.",
    "Sees images": "Vidí obrázky",
    "Carry it out": "Provést to",
    "Switches to Edit — commands still ask.": "Přepne do režimu Edit — příkazy se stále ptají.",
    "What was found": "Co se našlo",
    "Auto: copy": "Automaticky: zkopírovat",
    "Auto: off": "Automaticky: nic",
    "Auto: send": "Automaticky: odeslat",
    "Close terminal": "Zavřít terminál",
    "Connecting…": "Připojuje se…",
    "Copy the last command and its output": "Zkopírovat poslední příkaz a jeho výstup",
    "Put the last command and its output into the message box": "Vložit poslední příkaz a jeho výstup do pole zprávy",
    "Resize the terminal": "Změnit velikost terminálu",
    "Send to chat": "Odeslat do konverzace",
    "Terminal": "Terminál",
    "What to do when a command finishes": "Co dělat, když příkaz doběhne",
    "What to do with each command you run": "Co dělat s každým příkazem, který spustíte",
    "the device": "zařízení",
    "Carried on after the instance restarted": "Pokračováno po restartu instance",
    "These are no longer sent to the model; a summary of them goes instead. They are kept here so nothing is lost.": "Tyto se už modelu neposílají, místo nich jde jejich shrnutí. Zůstávají tady, aby se nic neztratilo.",
    "No output.": "Žádný výstup.",
    "Nothing was found.": "Nic se nenašlo.",
    "Show the whole change": "Zobrazit celou změnu",
    "The generated image": "Vygenerovaný obrázek",
    "edited by you": "upravili jste vy",
    "failed": "selhalo",
    "Compacted": "Shrnuto",
    "Earlier turns are summarised. They are still in the transcript; they just stop being sent.": "Starší průběh je shrnutý. V záznamu zůstává, jen se už neposílá.",
    "In the window now": "Teď v okně",
    "Of which sent": "Z toho odesláno",
    "Of which written": "Z toho napsáno",
    "Spent in total": "Celkem spotřebováno",
    "Window size": "Velikost okna",
    "Chat": "Konverzace",
    "Chat settings": "Nastavení konverzace",
    "Compact": "Shrnout",
    "Inspect this chat": "Prozkoumat tuto konverzaci",
    "Keep this chat": "Ponechat tuto konverzaci",
    "Leave a field empty to let the provider decide. Values outside the allowed range are ignored rather than clamped.": "Prázdné pole znamená, že rozhodne poskytovatel. Hodnoty mimo povolený rozsah se ignorují, neupravují se na nejbližší možnou.",
    "Makes it an ordinary chat that can save. Otherwise it is deleted %(after)s.": "Udělá z ní obyčejnou konverzaci, která může ukládat. Jinak se smaže %(after)s.",
    "Max tokens": "Nejvíce tokenů",
    "No models available": "Žádné dostupné modely",
    "Open a shell on %(device)s": "Otevřít shell na %(device)s",
    "Rename chat": "Přejmenovat konverzaci",
    "Start a temporary chat: not listed, saves nothing, and deleted %(after)s.": "Začít dočasnou konverzaci: není v seznamu, nic neukládá a smaže se %(after)s.",
    "Starting a temporary chat. Click to go back to a normal one.": "Začíná dočasná konverzace. Kliknutím se vrátíte k obyčejné.",
    "Summarise the earlier turns so they stop costing context": "Shrnout starší průběh, aby přestal zabírat kontext",
    "Temperature": "Teplota",
    "Temporary chat": "Dočasná konverzace",
    "Temporary · read-only": "Dočasná · jen pro čtení",
    "Top-p": "Top-p",
    "What would you ask?": "Na co se chcete zeptat?",
    "Windows": "Okna",
    "device missing": "zařízení chybí",
    "A program on another machine is asking to use this instance as you.": "Program na jiném počítači žádá, aby směl používat tuto instanci jako vy.",
    "Approve": "Schválit",
    "Asked from": "Žádost z",
    "Back to your settings": "Zpět do nastavení",
    "Deny": "Zamítnout",
    "Device": "Zařízení",
    "It may": "Smí",
    "Machine": "Počítač",
    "Program": "Program",
    "Sign in a device": "Přihlásit zařízení",
    "That code is not waiting for anybody. It may have expired — codes last ten minutes — or been used already.": "Na tento kód nikdo nečeká. Možná vypršel — kódy platí deset minut — nebo už byl použit.",
    "The code the device shows": "Kód, který ukazuje zařízení",
    "Your account may not sign devices in. Ask an administrator for the “Use the API” permission.": "Váš účet nesmí přihlašovat zařízení. Požádejte správce o oprávnění „Používat API“.",
    "A folder inside another inherits its system prompt where it has none of its own.": "Složka v jiné složce převezme její systémový pokyn, pokud nemá vlastní.",
    "A folder set to one kind shows on only that side of the sidebar's switch, and opens the new-chat screen already on that fork.": "Složka nastavená na jeden druh se zobrazí jen na té straně přepínače v postranním panelu a obrazovku nové konverzace otevře už na této větvi.",
    "Agent chat": "Agentní konverzace",
    "Folder name": "Název složky",
    "For you, not for any model. It is never sent anywhere.": "Pro vás, ne pro model. Nikam se to neposílá.",
    "Inside": "Uvnitř",
    "Leave empty to fall through to the model's prompt, then the instance's.": "Prázdné znamená přechod na pokyn modelu a potom instance.",
    "No opinion": "Bez názoru",
    "Nothing — a folder at the top": "Nic — složka na nejvyšší úrovni",
    "Precedence, not concatenation: chat, then folder, then model, then instance. The most specific one wins outright.": "Přednost, ne skládání: konverzace, potom složka, potom model, potom instance. Nejkonkrétnější vyhrává úplně.",
    "Starting values: copied onto a chat when it is created, and the chat's own from then on. Anything chosen on the new-chat screen wins over these.": "Základ, který se zkopíruje do konverzace při vytvoření a od té doby je její vlastní. Co vyberete na obrazovce nové konverzace, má přednost.",
    "Used by every chat in this folder, and by folders nested inside it, unless the chat has a prompt of its own. Read each time a reply is built rather than copied when a chat is made, so editing this reaches the chats already here.": "Použije ho každá konverzace v této složce i ve složkách v ní, pokud konverzace nemá vlastní pokyn. Čte se při každém sestavení odpovědi, nekopíruje se při vytvoření konverzace — úprava tedy zasáhne i konverzace, které tu už jsou.",
    "What a new chat starts as": "Jak začíná nová konverzace",
    "What this folder is for.": "K čemu je tato složka.",
    "Library": "Knihovna",
    "Try again": "Zkusit znovu",
    "Delete chat": "Smazat konverzaci",
    "New reply": "Nová odpověď",
    "Delete folder": "Smazat složku",
    "Empty": "Prázdná",
    "Folder settings": "Nastavení složky",
    "New chat here": "Nová konverzace tady",
    "New chat in this folder": "Nová konverzace v této složce",
    "Rename folder": "Přejmenovat složku",
    "New folder": "Nová složka",
    "Close sidebar": "Zavřít postranní panel",
    "Toggle sidebar": "Přepnout postranní panel",
    "Which chats to show": "Které konverzace zobrazit",
    "Endpoint default": "Výchozí podle endpointu",
    "Admin settings": "Nastavení správy",
    "Chats": "Konverzace",
    "Install as an app": "Nainstalovat jako aplikaci",
    "Sign out": "Odhlásit se",
    "At": "V",
    "Check whether the build is passing and summarise anything that broke since last week.": "Zkontroluj, jestli build prochází, a shrň všechno, co se od minulého týdne rozbilo.",
    "Days of the month, if you want it narrower. Optional.": "Dny v měsíci, pokud to chcete zúžit. Nepovinné.",
    "Every so often": "Každou chvíli",
    "Leave all of them unticked for every day.": "Nechte všechny nezaškrtnuté pro každý den.",
    "Monday build check": "Pondělní kontrola buildu",
    "Number of runs. Leave it at 0 to keep going until you stop it.": "Počet běhů. Nechte 0, aby to pokračovalo, dokud to nezastavíte.",
    "On particular days": "V určité dny",
    "On these days": "V tyto dny",
    "Once": "Jednou",
    "One or more times, separated by commas. These are wall-clock times: 09:00 stays 09:00 when the clocks change.": "Jeden nebo více časů, oddělených čárkami. Jde o časy na hodinách: 09:00 zůstává 09:00 i po změně času.",
    "Only on these dates": "Jen v tato data",
    "Optional. Nothing runs after this date.": "Nepovinné. Po tomto datu už nic neběží.",
    "Or stop on": "Nebo zastavit dne",
    "Repeat every": "Opakovat každých",
    "Starting": "Začíná",
    "Stop after": "Zastavit po",
    "What should happen": "Co se má stát",
    "What this appears as in the list.": "Jak se to zobrazí v seznamu.",
    "Written for a model that will read it with no conversation around it, so say the whole thing. Nobody will be there to answer a question about it.": "Píše se pro model, který to přečte bez konverzace kolem, takže řekněte celou věc. Nikdo tam nebude, aby na otázku odpověděl.",
    "Run it now without using up the next scheduled run": "Spustit teď, aniž by se spotřeboval další naplánovaný běh",
    "This chat belonged to a schedule that has been removed. It is kept as a record of what was done.": "Tato konverzace patřila plánu, který byl odstraněn. Zůstává jako záznam toho, co se udělalo.",
    "Nothing scheduled": "Nic naplánováno",
    "Set something to run later — a daily summary, a check every Monday morning, a reminder in an hour.": "Nastavte něco na později — denní shrnutí, kontrolu každé pondělní ráno, připomínku za hodinu.",
    "Work that runs on its own, whether or not you are here. Each one has its own chat, and replies into it every time it comes round.": "Práce, která běží sama, ať tu jste, nebo ne. Každá má vlastní konverzaci a při každém opakování do ní odpovídá.",
    "files a report": "podá zprávu",
    "set up for you": "nastaveno pro vás",
    "Every Monday morning, check whether the build is passing and write me a report.": "Každé pondělní ráno zkontroluj, jestli build prochází, a napiš mi zprávu.",
    "Say it in your own words": "Řekněte to vlastními slovy",
    "%(name)s loses access at once, and has to log in again.": "%(name)s okamžitě ztratí přístup a musí se přihlásit znovu.",
    "A group of your own, for keeping one provider away from the rest of your data. Nobody else can see it.": "Vlastní skupina, abyste jednoho poskytovatele udrželi dál od zbytku svých dat. Nikdo jiný ji nevidí.",
    "A register, not a character: how answers sound, never what they say.": "Tón, ne postava: jak odpovědi znějí, nikdy ne co říkají.",
    "A reply, a filed report or a scheduled run arriving while you are looking at something else. In the page always; from the browser as well if you allow it here.": "Odpověď, podaná zpráva nebo naplánovaný běh, které přijdou, zatímco se díváte jinam. Na stránce vždy; z prohlížeče také, pokud to tady povolíte.",
    "API tokens": "API tokeny",
    "Add one": "Přidat",
    "Available to you": "Dostupné pro vás",
    "Change password": "Změnit heslo",
    "Checking what this browser allows…": "Zjišťuje se, co tento prohlížeč dovoluje…",
    "Confirm new password": "Potvrzení nového hesla",
    "Connect a machine": "Připojit počítač",
    "Create": "Vytvořit",
    "Current password": "Současné heslo",
    "Custom instructions": "Vlastní pokyny",
    "Data": "Data",
    "Default": "Výchozí",
    "Default model": "Výchozí model",
    "Delete all chats": "Smazat všechny konverzace",
    "Delete all chats?": "Smazat všechny konverzace?",
    "Delete this": "Smazat toto",
    "Delete your own data and begin again. None of this can be undone, and nothing here touches anybody else's data. Your account, password and settings stay as they are.": "Smažte svá data a začněte znovu. Nic z toho nejde vrátit a nic tady nezasáhne data nikoho jiného. Účet, heslo a nastavení zůstanou, jak jsou.",
    "Dictation": "Diktování",
    "Every chat you own — archived, temporary and scheduled ones too — with its files, and your folders. A schedule that posts into a chat stops, since its chat is gone.": "Každá vaše konverzace — i archivované, dočasné a plánované — s jejími soubory, a vaše složky. Plán, který píše do konverzace, se zastaví, protože jeho konverzace zmizí.",
    "Expires": "Platnost",
    "Follow the instance (%(group)s)": "Podle instance (%(group)s)",
    "For a script or a program of your own: send one as Authorization: Bearer to /v1 on this instance, an OpenAI-compatible API over your models. The value is shown once, when it is made.": "Pro skript nebo vlastní program: posílejte ho jako Authorization: Bearer na /v1 této instance, API kompatibilní s OpenAI nad vašimi modely. Hodnota se ukáže jednou, při vytvoření.",
    "Forget": "Zapomenout",
    "Forget everything models remember": "Zapomenout všechno, co si modely pamatují",
    "Forget everything?": "Zapomenout všechno?",
    "Forget this": "Zapomenout toto",
    "Forget this?": "Zapomenout toto?",
    "Full reset": "Úplný reset",
    "How you want to be helped, and in what voice. It goes to every model after the system prompt, here and in the LLeMbas CLI signed in as you. Leave both empty to send nothing.": "Jak chcete, aby se vám pomáhalo, a jakým hlasem. Dostane to každý model za systémovým pokynem, tady i v LLeMbas CLI přihlášeném za vás. Pokud necháte obojí prázdné, nic se neposílá.",
    "In 30 days": "Za 30 dní",
    "In 90 days": "Za 90 dní",
    "In a year": "Za rok",
    "In my own words": "Vlastními slovy",
    "In the order an administrator arranged them.": "V pořadí, jak je seřadil správce.",
    "Install the LLeMbas CLI on it:": "Nainstalujte na něj LLeMbas CLI:",
    "Installing needs a secure connection — HTTPS with a certificate this device trusts, or localhost — and some browsers never offer it. On iOS, use Share → Add to Home Screen.": "Instalace potřebuje zabezpečené připojení — HTTPS s certifikátem, kterému toto zařízení věří, nebo localhost — a některé prohlížeče ji nenabídnou vůbec. Na iOS použijte Sdílet → Přidat na plochu.",
    "It dials out to this instance; nothing on your machine listens. It decides which directories and modes remote work may use, whatever is asked here.": "Připojuje se sám k této instanci; na vašem počítači nic nenaslouchá. O tom, které adresáře a režimy může práce na dálku použít, rozhoduje on, ať se tu žádá cokoli.",
    "Kept per browser, because the permission is. Nothing is shown while you are looking at the page — the toast is there for that.": "Uchovává se pro každý prohlížeč zvlášť, protože povolení je také takové. Dokud se díváte na stránku, nic se nezobrazí — na to je bublina.",
    "Leave empty to use the instance default.": "Prázdné znamená výchozí nastavení instance.",
    "Make a token": "Vytvořit token",
    "No models are available to you yet.": "Zatím pro vás nejsou dostupné žádné modely.",
    "Nothing to delete.": "Není co mazat.",
    "Nothing yet. A model with the memory tool adds to this when you tell it something worth keeping.": "Zatím nic. Model, který má nástroj paměti, sem přidá záznam, když mu řeknete něco, co stojí za uchování.",
    "Notifications": "Upozornění",
    "Only replies that arrive while you are looking at the chat.": "Jen odpovědi, které přijdou, zatímco se na konverzaci díváte.",
    "Overrides what the administrator chose, for you only.": "Přebije volbu správce, ale jen pro vás.",
    "Personality": "Osobnost",
    "Prefers metric units and a 24-hour clock.": "Preferuje metrické jednotky a 24hodinový formát času.",
    "RESET": "SMAZAT",
    "Read each reply aloud as it finishes": "Přečíst každou odpověď nahlas, když se dopíše",
    "Reading replies aloud": "Předčítání odpovědí",
    "Reads: %(group)s": "Čte: %(group)s",
    "Remember": "Zapamatovat",
    "Runs in its own window, without browser chrome. Everything still comes from your server — there is no offline mode beyond a page saying so.": "Běží ve vlastním okně, bez ovládacích prvků prohlížeče. Všechno i tak přichází z vašeho serveru — offline režim je jen stránka, která to oznámí.",
    "Save audio preferences": "Uložit nastavení zvuku",
    "Saved to this browser and to your account, so it follows you.": "Uloží se do tohoto prohlížeče i k vašemu účtu, takže vás provází.",
    "Session": "Přihlášení",
    "Set by the administrator. Changing it for yourself needs the permission to manage your own data groups.": "Nastavuje správce. Pokud to chcete změnit pro sebe, potřebujete oprávnění spravovat vlastní datové skupiny.",
    "Settings sections": "Části nastavení",
    "Sign a device in": "Přihlásit zařízení",
    "Sign it in to this instance, and approve the code it shows here:": "Přihlaste ho k této instanci a kód, který ukáže, schvalte tady:",
    "Sign this device out?": "Odhlásit toto zařízení?",
    "Something worth remembering": "Něco, co stojí za zapamatování",
    "Start over": "Začít znovu",
    "Start over completely?": "Začít úplně znovu?",
    "That is not a timezone this server knows about.": "Takové časové pásmo tento server nezná.",
    "The code the device shows. You see what it asks for before anything is approved.": "Kód, který ukazuje zařízení. Než cokoli schválíte, uvidíte, o co žádá.",
    "The interface only. Models answer in the language you write to them in, whatever this says.": "Jen rozhraní. Modely odpovídají v jazyce, ve kterém jim píšete, bez ohledu na toto nastavení.",
    "The microphone needs HTTPS or localhost — browsers do not grant it over plain HTTP.": "Mikrofon potřebuje HTTPS nebo localhost — přes obyčejné HTTP ho prohlížeče nepovolí.",
    "Theme": "Vzhled",
    "This deletes %(what)s. It cannot be undone.": "Smaže se: %(what)s. Nejde to vrátit.",
    "Timezone": "Časové pásmo",
    "To run agent chats on it from here, allow it in its config (~/.config/lembas/config.yaml) and start the service:": "Aby na něm odsud běžely agentní konverzace, povolte to v jeho konfiguraci (~/.config/lembas/config.yaml) a spusťte službu:",
    "Turn on notifications": "Zapnout upozornění",
    "Type %(word)s to confirm": "Pro potvrzení napište %(word)s",
    "Use the instance default": "Použít výchozí nastavení instance",
    "Used when the personality is “In my own words”.": "Použije se, když je osobnost „Vlastními slovy“.",
    "Voice": "Hlas",
    "What a new chat starts with. Existing chats keep their model.": "S čím začíná nová konverzace. Existující konverzace si svůj model ponechávají.",
    "What should a model know about you, and how should it answer?": "Co by o vás měl model vědět a jak by měl odpovídat?",
    "What this memory says": "Co říká tento záznam v paměti",
    "What time a model is told it is, and the zone anything you schedule runs in. Leave it unset to follow the server.": "Jaký čas se modelu oznamuje a v jakém pásmu běží všechno, co si naplánujete. Pokud to nenastavíte, řídí se serverem.",
    "What you can do": "Co můžete dělat",
    "What you see the interface in. Saved to your account rather than to this browser, so it follows you — and it overrides whatever the instance is set to.": "V jakém jazyce vidíte rozhraní. Uloží se k vašemu účtu, ne do tohoto prohlížeče, takže vás provází — a přebíjí to, co je nastavené pro celou instanci.",
    "Which group each connection reads": "Kterou skupinu čte které připojení",
    "Your choice applies to you alone. Following the instance keeps up with whatever the administrator sets. Moving a connection moves no data: from then on it reads the other group, and your chats on it that were started in the old group can no longer use it.": "Vaše volba platí jen pro vás. Když se řídíte instancí, sledujete to, co nastaví správce. Přesunutí připojení nepřesouvá žádná data: od té doby čte druhou skupinu a vaše konverzace na něm, které začaly v původní skupině, ho už nemohou použít.",
    "Your data groups": "Vaše datové skupiny",
    "Your memories, and what each model has made of you — the two lists on the Memory tab.": "Vaše paměť a to, co si o vás myslí každý model — dva seznamy na kartě Paměť.",
    "Your own words": "Vaše vlastní slova",
    "Your password": "Vaše heslo",
    "Your settings": "Vaše nastavení",
    "Your timezone": "Vaše časové pásmo",
    "chats": "konverzace",
    "expired": "vypršel",
    "expires %(when)s": "vyprší %(when)s",
    "folders": "složky",
    "last used %(when)s": "naposledy %(when)s",
    "memories": "záznamy v paměti",
    "messages": "zprávy v konverzacích",
    "never used": "nikdy nepoužit",
    "nothing": "nic",
    "remembered": "zapamatováno",
    "revoked": "zrušen",
    "schedules": "plány",
    "yours": "vaše",
    "Copy it now. It is shown this once and cannot be shown again; if it is lost, revoke it and make another.": "Zkopírujte si ho teď. Ukáže se jen tentokrát a znovu se ukázat nedá; pokud se ztratí, zrušte ho a vytvořte jiný.",
    "Done": "Hotovo",
    "Send it as Authorization: Bearer … to /v1 on this instance.": "Posílejte ho jako Authorization: Bearer … na /v1 této instance.",
    "Token": "Token",
    "Your new token": "Váš nový token",
    "No expiry": "Bez omezení",
    "A panel beside an agent chat holding an interactive shell on the linked device, when the device allows it (remote.terminal: true). What somebody types there is theirs: the modes govern the model, not the person at the keyboard. The model cannot see the panel; sending it something is a button they press.": "Panel vedle agentní konverzace s interaktivním shellem na připojeném zařízení, pokud to zařízení dovolí (remote.terminal: true). Co tam někdo napíše, je jeho: režimy řídí model, ne člověka u klávesnice. Model panel nevidí; poslat mu něco je tlačítko, které člověk stiskne.",
    "An agent chat runs on a linked LLeMbas CLI: the CLI on somebody's machine does the work, under its own limits (its remote: roots and modes), and this instance shows it and passes on what is typed here. Nothing runs on this server. What you decide here is whether the feature exists, how long an approval waits, and the terminal panel.": "Agentní konverzace běží na připojeném LLeMbas CLI: práci dělá CLI na něčím počítači, v rámci vlastních omezení (svých kořenů remote: a režimů), a tato instance ji zobrazuje a předává mu, co se tu napíše. Na tomto serveru neběží nic. Zde rozhodujete, zda funkce existuje, jak dlouho čeká schválení, a o panelu terminálu.",
    "People also need the permission “%(permission)s”.": "Lidé potřebují také oprávnění „%(permission)s“.",
    "Shells open right now: %(n)s": "Právě otevřené shelly: %(n)s",
    "This device's LLeMbas CLI is too old to list its directories. Type the path below.": "LLeMbas CLI tohoto zařízení je příliš staré na to, aby vypsalo své adresáře. Napište cestu níže.",
}

# --- 2.2.0: the strings added in 2.2.0 ---------------------------------------------------------
MESSAGES.update(
    {
        "1 model": "1 model",
        "%(n)s models": "modely: %(n)s",
        "Test & refresh": "Ověřit a obnovit",
        "Currently <code>%(masked)s</code>. Leave the dots alone to keep it, or clear the field to remove the key entirely.": "Teď <code>%(masked)s</code>. Pokud ho chcete ponechat, tečky nechte být; vymazáním pole klíč úplně odstraníte.",
        "No key is stored for this endpoint.": "Pro tento endpoint není uložen žádný klíč.",
        "Only used by image generation's Preserve VRAM, to free this endpoint's memory while ComfyUI works. llama-swap answers <code>GET /unload</code>. Leave it empty for anything on another machine — its memory is not the memory being freed, and it would be an unexplained request.": "Používá ho jen volba Šetřit VRAM u generování obrázků, aby se uvolnila paměť tohoto endpointu, zatímco pracuje ComfyUI. llama-swap odpovídá na <code>GET /unload</code>. Pro cokoli na jiném stroji ho nechte prázdné — jeho paměť není ta, která se uvolňuje, a byl by to nevysvětlitelný požadavek.",
        "One <code>Name: value</code> per line, sent with every request to this endpoint. OpenRouter reads <code>HTTP-Referer</code> and <code>X-Title</code> and attributes your usage with them. Leave it empty unless an endpoint has asked for something.": "Jedna <code>Name: value</code> na řádek, posílá se s každým požadavkem na tento endpoint. OpenRouter čte <code>HTTP-Referer</code> a <code>X-Title</code> a podle nich přiřazuje vaši spotřebu. Nechte prázdné, pokud si endpoint něco nevyžádal.",
        "Last checked %(when)s UTC": "Naposledy ověřeno %(when)s UTC",
        "Never checked": "Zatím neověřeno",
        "Delete the connection “%(name)s”? Existing chats keep their history.": "Smazat připojení „%(name)s“? Existující konverzace si historii ponechají.",
        "Groups & permissions": "Skupiny a oprávnění",
        "1 tool": "1 nástroj",
        "%(n)s tools": "nástroje: %(n)s",
        "Edit": "Upravit",
        "Put the built-in wording back in this box? Your edit is lost, but nothing is saved until you press Save settings.": "Vrátit do tohoto pole vestavěné znění? Vaše úprava se ztratí, ale nic se neuloží, dokud nestisknete Uložit nastavení.",
        "— only appears when %(names)s has something in it.": "— objeví se, jen když %(names)s něco obsahuje.",
        "Leave the box empty to leave this out of the prompt entirely.": "Pokud pole necháte prázdné, tato část se do pokynu vůbec nedostane.",
        "The preamble is %(chars)s characters and the cap is %(limit)s. Everything past the cap is cut off before it reaches the model.": "Preambule má %(chars)s znaků a limit je %(limit)s. Všechno za limitem se odřízne dřív, než se to dostane k modelu.",
        "%(chars)s of %(limit)s characters before the authored prompt.": "%(chars)s z %(limit)s znaků před napsaným pokynem.",
        "The instance prompt is shown below the line; a model or chat prompt would replace it, never stack with it.": "Pokyn instance je zobrazen pod čarou; pokyn modelu nebo konverzace by ho nahradil, nikdy by se k němu nepřidal.",
        "No instance prompt is set, so nothing follows the preamble.": "Pokyn instance není nastaven, takže za preambulí nic nenásleduje.",
        "%(name)s answered.": "%(name)s odpověděl.",
        "People also need the permission “%(permission)s” and a linked LLeMbas CLI (Settings → Devices).": "Lidé potřebují také oprávnění „%(permission)s“ a připojené LLeMbas CLI (Nastavení → Zařízení).",
        "Seconds with nobody watching <em>and</em> nothing typed. Closing the panel does not end the session — a build carries on and is still there on the way back — so this is what eventually ends one.": "Sekundy, kdy se nikdo nedívá <em>a</em> nic se nepíše. Zavření panelu relaci neukončí — build pokračuje a po návratu tam pořád je — takže ji nakonec ukončí právě tohle.",
        "<strong>Asking another model a question uses the same switch and the same allowance below</strong>, because it costs the same thing: one reply setting another reply going. Which people may do it is a separate permission — <strong>%(permission)s</strong> — and which models may is a switch on each model's own page.": "<strong>Otázka pro jiný model používá stejný přepínač a stejný limit níže</strong>, protože stojí totéž: jedna odpověď spouští další. Kteří lidé to smějí, určuje samostatné oprávnění — <strong>%(permission)s</strong> — a které modely, přepínač na stránce každého modelu.",
        'People also need the <strong>%(permission)s</strong> permission, and the model needs the <strong>%(capability)s</strong> capability. Off by default: a reply that spawns subagents spends model time multiplicatively, and on one local endpoint four at once is four times the queue rather than four times the speed.': 'Lidé potřebují také oprávnění <strong>%(permission)s</strong> a model schopnost <strong>%(capability)s</strong>. Ve výchozím stavu vypnuto: odpověď, která spouští podagenty, spotřebovává čas modelu násobně a na jednom lokálním endpointu jsou čtyři najednou čtyřnásobná fronta, ne čtyřnásobná rychlost.',
        'Seconds. Past it the subagent is <em>stopped</em>, not abandoned: what it had written is kept and handed back with a note saying it is partial.': 'Sekundy. Potom se podagent <em>zastaví</em>, ne opustí: co stihl napsat, se ponechá a předá s poznámkou, že je to neúplné.',
        "Add and load models": "Přidat a načíst modely",
        "Extraction and search": "Extrakce a vyhledávání",
        "One extension per line, <code>.env</code> or <code>env</code>. Only needed to pick a media type — whether the bytes decode as text is what actually decides, so an unlisted extension already works.": "Jedna přípona na řádek, <code>.env</code> nebo <code>env</code>. Je potřeba jen pro výběr typu média — ve skutečnosti rozhoduje, jestli se bajty dají dekódovat jako text, takže i neuvedená přípona už funguje.",
        "Keyword search finds a document that uses your words. This finds one that means the same thing — <em>\"how do I get in\"</em> reaching a note about passwords. Both run and the two rankings are fused, so nothing that keyword search found is lost.": "Hledání podle klíčových slov najde dokument, který používá vaše slova. Tohle najde takový, který znamená totéž — <em>„jak se dostanu dovnitř“</em> najde poznámku o heslech. Běží obojí a obě pořadí se sloučí, takže nic, co našlo hledání podle klíčových slov, se neztratí.",
        "No model is marked as producing embeddings. Tick <strong>%(capability)s</strong> on one under <a href=\"/admin/models\">Models</a> — usually a small dedicated model such as <code>nomic-embed-text</code> or <code>bge-m3</code>, not a chat model.": "Žádný model není označený, že vytváří embeddingy. Zaškrtněte <strong>%(capability)s</strong> u některého v části <a href=\"/admin/models\">Modely</a> — obvykle u malého vyhrazeného modelu jako <code>nomic-embed-text</code> nebo <code>bge-m3</code>, ne u konverzačního modelu.",
        "<code>%(model)s</code> is selected but is not available — its model or its connection has gone, or it is no longer marked for embeddings. Search has fallen back to keywords.": "<code>%(model)s</code> je vybraný, ale není dostupný — jeho model nebo připojení zmizelo, nebo už není označený pro embeddingy. Vyhledávání se vrátilo ke klíčovým slovům.",
        "<strong>%(none)s</strong> is not a degraded mode: it is the keyword search this has always had, with nothing stored and nothing sent anywhere. Changing the model changes what a vector means, so anything already indexed is ignored until it is rebuilt.": "<strong>%(none)s</strong> není omezený režim: je to hledání podle klíčových slov, jaké tu bylo vždycky, nic se neukládá a nikam neposílá. Změna modelu mění, co vektor znamená, takže všechno už zaindexované se ignoruje, dokud se index nepřestaví.",
        "Instance mode": "Režim instance",
        "What this instance is": "Čím je tato instance",
        "Full": "Plná",
        "API only": "Jen API",
        "This is the interface only. Models answer in whatever language you write to them in, which is a line you can edit under <a href=\"/admin/prompts\">Prompts</a>.": "Týká se to jen rozhraní. Modely odpovídají v jazyce, ve kterém jim píšete — to je řádek, který můžete upravit v části <a href=\"/admin/prompts\">Pokyny</a>.",
        "Percent of the model's context length. <code>0</code> turns automatic compaction off; the button in each chat still works. Nothing happens for a model whose context length is unset under <a href=\"/admin/models\">Models</a> — that is \"unknown\", not \"small\", and this will not act on a number nobody supplied. The wording of the summary is under <a href=\"/admin/prompts\">Prompts</a>.": "Procento délky kontextu modelu. <code>0</code> automatické shrnutí vypne; tlačítko v každé konverzaci funguje dál. U modelu, který nemá v části <a href=\"/admin/models\">Modely</a> nastavenou délku kontextu, se nestane nic — to znamená „neznámá“, ne „malá“, a podle čísla, které nikdo nezadal, se nejedná. Znění shrnutí je v části <a href=\"/admin/prompts\">Pokyny</a>.",
        "All groups": "Všechny skupiny",
        "A group only ever <em>adds</em>. Anything already in the baseline is shown below as such, so a tick here that changes nothing looks like one.": "Skupina vždy jen <em>přidává</em>. Cokoli, co už je v základu, je níže tak i označené, aby zaškrtnutí, které nic nemění, tak i vypadalo.",
        "Resolved across a person's groups by <strong>maximum</strong> — the union rule applied to numbers, so a second group can only grant more.": "Napříč skupinami člověka se určuje podle <strong>maxima</strong> — pravidlo sjednocení použité na čísla, takže další skupina může jen přidat.",
        "<strong>Leave a box empty</strong> for “no opinion”, and use <strong>0</strong> for “no limit”, which beats any number another group sets. Administrators are unlimited whatever is here.": "<strong>Prázdné pole</strong> znamená „bez názoru“ a <strong>0</strong> znamená „bez limitu“, což přebije jakékoli číslo z jiné skupiny. Správci jsou neomezení bez ohledu na to, co je tady.",
        "Delete %(name)s? Its members keep their accounts.": "Smazat %(name)s? Členové si účty ponechají.",
        "Delete this group": "Smazat tuto skupinu",
        "Permissions are a <strong>union</strong>: everyone starts with the baseline below, and each group they belong to can add more. A group never takes something away, so being in a second group can only widen what someone can do — which is what keeps “why can this person not do X?” answerable without simulating every group they are in. Administrators bypass all of it.": "Oprávnění jsou <strong>sjednocení</strong>: každý začíná se základem níže a každá skupina, do které patří, může přidat další. Skupina nikdy nic neodebere, takže členství v další skupině může jen rozšířit, co kdo smí — díky tomu se dá na otázku „proč tento člověk nemůže udělat X?“ odpovědět bez simulování všech jeho skupin. Správců se nic z toho netýká.",
        "1 member": "1 člen",
        "%(n)s members": "členové: %(n)s",
        "+1 permission": "+1 oprávnění",
        "+%(n)s permissions": "oprávnění: +%(n)s",
        "Create group": "Vytvořit skupinu",
        "Currently <code>%(masked)s</code>. Leave the dots alone to keep it, or clear the field to remove it.": "Teď <code>%(masked)s</code>. Pokud ho chcete ponechat, tečky nechte být; vymazáním pole ho odstraníte.",
        "Remote servers speaking the Model Context Protocol over HTTP. Their tools are offered beside the built-in ones to models marked <strong>%(mcp)s</strong>. The list of tools is discovered and cached — press <strong>%(button)s</strong> after adding one, and again whenever the server changes.": "Vzdálené servery, které mluví protokolem Model Context Protocol přes HTTP. Jejich nástroje se nabízejí vedle vestavěných modelům označeným <strong>%(mcp)s</strong>. Seznam nástrojů se zjišťuje a ukládá do cache — po přidání serveru stiskněte <strong>%(button)s</strong> a znovu pokaždé, když se server změní.",
        "Add a server": "Přidat server",
        "New server": "Nový server",
        "New MCP server": "Nový server MCP",
        "Last contacted unsuccessfully: %(error)s": "Poslední pokus o spojení selhal: %(error)s",
        "Prefixed onto every tool name this server offers, so that two servers both exposing <code>search</code> do not collide.": "Přidává se před název každého nástroje, který tento server nabízí, aby se dva servery, které oba nabízejí <code>search</code>, nesrazily.",
        "One <code>Name: value</code> per line.": "Jedna dvojice <code>Name: value</code> na řádek.",
        "Encrypted at rest and never shown again.": "Šifrováno při uložení a už se nikdy nezobrazí.",
        "%(name)s on the server": "%(name)s na serveru",
        "Nothing discovered yet. Save, then press <strong>%(button)s</strong> on the <a href=\"/admin/mcp\">list</a>.": "Zatím nic nezjištěno. Uložte a potom stiskněte <strong>%(button)s</strong> v <a href=\"/admin/mcp\">seznamu</a>.",
        "Added to the system message whenever any tool from this server is offered. One piece of guidance for the server, not one per tool — the tools carry their own descriptions.": "Přidává se do systémové zprávy pokaždé, když se nabízí některý nástroj z tohoto serveru. Jeden pokyn k použití pro celý server, ne pro každý nástroj zvlášť — nástroje mají vlastní popisy.",
        "<strong>Someone has overridden this wording under <a href=\"/admin/prompts\">Prompts</a></strong> — that is what the model sees, not this.": "<strong>Toto znění někdo přepsal v části <a href=\"/admin/prompts\">Pokyny</a></strong> — model vidí to, ne tohle.",
        "Tick the second only for a server on your own network. It is what stops this being aimed at %(brand)s itself, a router, or a metadata endpoint.": "Druhou možnost zaškrtněte jen u serveru ve vlastní síti. Právě ona brání tomu, aby se to dalo namířit na samotný %(brand)s, na router nebo na metadatový endpoint.",
        "No groups yet — <a href=\"/admin/groups\">create one</a> to restrict access.": "Zatím žádné skupiny — pokud chcete omezit přístup, <a href=\"/admin/groups\">vytvořte nějakou</a>.",
        "Add server": "Přidat server",
        "Back to all servers": "Zpět na všechny servery",
        "Delete the server “%(name)s”? Chats that used its tools keep their transcripts.": "Smazat server „%(name)s“? Konverzace, které používaly jeho nástroje, si svůj záznam ponechají.",
        "%(n)s of %(total)s": "%(n)s z %(total)s",
        "via %(connection)s": "přes %(connection)s",
        "default model": "výchozí model",
        "Make default": "Nastavit jako výchozí",
        "Upload image": "Nahrát obrázek",
        "Place in the picker, 1–%(total)s. Typing a number is the workable way to move a model a long distance.": "Místo ve výběru, 1–%(total)s. Napsat číslo je schůdný způsob, jak přesunout model daleko.",
        "Detect from the endpoint": "Zjistit z endpointu",
        "The vocabulary is <strong>not the same for every model</strong>, and sending one a model does not know is not ignored — it is rendered into the model's chat template, which raises and fails the whole reply. gpt-oss takes <span class=\"mono\">low/medium/high</span>; Bonsai takes <span class=\"mono\">low/medium/xhigh</span> and refuses <span class=\"mono\">high</span>; OpenAI has added <span class=\"mono\">minimal</span>, <span class=\"mono\">xhigh</span> and <span class=\"mono\">max</span> at various points.": "Slovník <strong>není pro každý model stejný</strong> a hodnota, kterou model nezná, se neignoruje — dostane se do šablony konverzace modelu, ta vyhodí chybu a selže celá odpověď. gpt-oss bere <span class=\"mono\">low/medium/high</span>; Bonsai bere <span class=\"mono\">low/medium/xhigh</span> a odmítá <span class=\"mono\">high</span>; OpenAI postupně přidalo <span class=\"mono\">minimal</span>, <span class=\"mono\">xhigh</span> a <span class=\"mono\">max</span>.",
        "Tick none and the common three are offered, which is right for almost everything. If an endpoint ever refuses one anyway, that reply is retried without it and this list corrects itself — so this is worth setting by hand only to save that one round trip.": "Když nezaškrtnete nic, nabídnou se běžné tři, což skoro vždy stačí. Pokud endpoint některou hodnotu přesto odmítne, odpověď se zopakuje bez ní a tento seznam se sám opraví — ručně se to tedy vyplatí nastavit jen kvůli ušetření té jedné cesty tam a zpět.",
        "A <em>starting value</em>, not a per-request setting: it is copied onto a chat when the chat is created and when somebody switches to this model, and from then on the chat's own value is what is sent. Changing it here therefore does nothing to chats that already exist. The composer's picker shows whichever level is actually in force, so what somebody sees there is what goes out. Anyone can change it per chat with <span class=\"mono\">/effort</span>, and the control only appears on a model marked <strong>Reasoning</strong> above.": "Jde o <em>počáteční hodnotu</em>, ne o nastavení pro každý požadavek: zkopíruje se do konverzace, když se konverzace vytvoří a když na tento model někdo přepne, a od té doby se posílá vlastní hodnota konverzace. Změna tady proto na existující konverzace nemá vliv. Výběr v poli zprávy ukazuje úroveň, která opravdu platí, takže co tam kdo vidí, to se i odešle. Kdokoli ji může změnit pro konkrétní konverzaci přes <span class=\"mono\">/effort</span> a ovládání se zobrazí jen u modelu, který má výše označené <strong>Uvažování</strong>.",
        "Shown in the chat settings panel and your users' settings — and, if any model here may ask another one a question, read by those models too.": "Zobrazuje se v panelu nastavení konverzace a v nastavení vašich uživatelů — a pokud tu některý model smí položit otázku jinému, čtou ho i tyto modely.",
        "No instance prompt is set.": "Pokyn instance není nastaven.",
        "Leave empty to fall back to the instance prompt shown above.": "Prázdné znamená použít pokyn instance uvedený výše.",
        "Leave empty to send no system prompt.": "Prázdné znamená neposílat žádný systémový pokyn.",
        "Built-in tools": "Vestavěné nástroje",
        "What this model is given, as opposed to what it is capable of. None of it applies unless <strong>tools</strong> is ticked above. Each one is also subject to the instance being configured for it and to the reader's own permissions — this only decides whether it is offered to <em>this</em> model.": "Co tento model dostane, na rozdíl od toho, čeho je schopný. Nic z toho neplatí, dokud výše není zaškrtnuté <strong>tools</strong>. Každý nástroj navíc závisí na tom, jestli je pro něj instance nastavená, a na oprávněních samotného čtenáře — tohle rozhoduje jen o tom, jestli se nabídne <em>tomuto</em> modelu.",
        "Back to all models": "Zpět na všechny modely",
        "No models yet. <a href=\"/admin/connections\">Add a connection</a> and run “%(button)s”.": "Zatím žádné modely. <a href=\"/admin/connections\">Přidejte připojení</a> a spusťte „%(button)s“.",
        "Clear": "Vymazat",
        "Select %(name)s": "Vybrat %(name)s",
        "Showing %(first)s–%(last)s of %(matched)s": "Zobrazeno %(first)s–%(last)s z %(matched)s",
        "(filtered from %(total)s)": "(vyfiltrováno z %(total)s)",
        "Page %(page)s of %(pages)s": "Strana %(page)s z %(pages)s",
        "Everything %(brand)s puts in front of a model on its own: what day it is, how to use each tool, what it has been asked to remember. These sit above whichever system prompt was authored for the instance, the model or the chat — that prompt still wins where the two disagree. Clear a box to leave that piece out altogether; press <strong>%(use_default)s</strong> to put the built-in wording back.": "Všechno, co %(brand)s sám předkládá modelu: jaký je den, jak používat jednotlivé nástroje, co si má pamatovat. Tyto části stojí nad systémovým pokynem napsaným pro instanci, model nebo konverzaci — kde si odporují, vyhrává pořád ten pokyn. Vymazáním pole danou část úplně vynecháte; stisknutím <strong>%(use_default)s</strong> vrátíte vestavěné znění.",
        "Everything above is cut off past this. <code>0</code> means the built-in %(default)s. It is a backstop against a large skill index or memory list quietly eating the context window, not a budget to tune.": "Všechno výše se za touto hranicí odřízne. <code>0</code> znamená vestavěných %(default)s. Je to pojistka proti tomu, aby velký index dovedností nebo seznam záznamů v paměti potichu sežral kontextové okno, ne rozpočet k ladění.",
        "Write these in double braces. Anything in double braces that is not on this list is left exactly as you typed it — variable names are lowercase letters, digits and underscores, so <code>{\"total\": 1}</code> and <code>${PATH}</code> are never mistaken for one. A variable with nothing in it takes its whole line with it, so a section never appears empty.": "Píší se do dvojitých složených závorek. Cokoli ve dvojitých složených závorkách, co není v tomto seznamu, zůstane přesně tak, jak jste to napsali — názvy proměnných jsou malá písmena, číslice a podtržítka, takže <code>{\"total\": 1}</code> ani <code>${PATH}</code> se za proměnnou nikdy nepovažují. Prázdná proměnná s sebou vezme celý svůj řádek, takže se oddíl nikdy nezobrazí prázdný.",
        "Only reaches the prompt with <code>agent</code> ticked below. The machine, directory and plan shown there are samples.": "Do pokynu se dostane, jen když je níže zaškrtnuté <code>agent</code>. Stroj, adresář a plán, které se tam zobrazí, jsou ukázkové.",
        "Refresh": "Obnovit",
        "A <strong>schedule</strong> runs a piece of work because time has passed rather than because somebody asked just now — a daily summary, a check every Monday, a reminder in an hour. Each one has its own chat and replies into it, or files a report. People make their own under <strong>%(scheduled)s</strong>; what you decide here is whether the feature exists and what it may spend.": "<strong>Plán</strong> spustí práci proto, že uplynul čas, ne proto, že o ni někdo právě požádal — denní shrnutí, kontrola každé pondělí, připomínka za hodinu. Každý má vlastní konverzaci a odpovídá do ní, nebo podá zprávu. Lidé si je vytvářejí sami v části <strong>%(scheduled)s</strong>; vy tu rozhodujete, jestli tato funkce existuje a co smí spotřebovat.",
        "This is the one thing here that spends model time with nobody watching. A schedule pointed at a chat that can run commands would run them unattended, so a scheduled task is never an agent chat — but everything else a model can reach, it can reach on a timer. Give <strong>%(permission)s</strong> under %(groups)s to the people who should have it; it is off for everybody by default.": "Tohle je jediná věc tady, která spotřebovává čas modelu, aniž by se někdo díval. Plán namířený na konverzaci, která smí spouštět příkazy, by je spouštěl bez dozoru, proto naplánovaná úloha nikdy není agentní konverzace — ale na všechno ostatní, na co model dosáhne, dosáhne i podle časovače. Oprávnění <strong>%(permission)s</strong> v části %(groups)s dejte lidem, kteří ho mají mít; ve výchozím stavu ho nemá nikdo.",
        "Off by default. Turning this off stops everything firing and deletes nothing — schedules keep their place and resume when it is turned back on.": "Ve výchozím stavu vypnuto. Vypnutím se zastaví všechno spouštění a nic se nesmaže — plány zůstanou, kde jsou, a po opětovném zapnutí pokračují.",
        "There is 1 schedule on this instance, %(active)s of them not paused.": "Na této instanci je 1 plán, nepozastavené: %(active)s.",
        "There are %(total)s schedules on this instance, %(active)s of them not paused.": "Plány na této instanci: %(total)s, z toho nepozastavené: %(active)s.",
        "Who may use it is the permission <strong>%(permission)s</strong>, under %(groups)s.": "Kdo ho smí používat, určuje oprávnění <strong>%(permission)s</strong> v části %(groups)s.",
        "<code>wt-wt</code> is no region at all. <code>uk-en</code>, <code>de-de</code> and so on bias results to a country.": "<code>wt-wt</code> znamená bez regionu. <code>uk-en</code>, <code>de-de</code> a podobně zvýhodní výsledky z dané země.",
        "A stock SearXNG refuses JSON. Add <code>- json</code> under <code>search.formats</code> in its <code>settings.yml</code> and restart it, or every search will fail with that message.": "Neupravený SearXNG odmítá JSON. Přidejte <code>- json</code> pod <code>search.formats</code> v jeho <code>settings.yml</code> a restartujte ho, jinak každé hledání selže s touto zprávou.",
        "Applies to the composer's <strong>%(link)s</strong> option and to anything the model fetches: %(brand)s retrieves the page and keeps its text.": "Platí pro volbu <strong>%(link)s</strong> v poli zprávy a pro všechno, co si načte model: %(brand)s stránku načte a uchová její text.",
        "Offers the <code>web_fetch</code> tool, so a model can read an address it found in a search result or was given. Turning this off leaves the composer's Link option working: that one is somebody's instruction, while this is the model choosing an address — possibly one it read in a page it had just fetched.": "Nabízí nástroj <code>web_fetch</code>, takže model si může přečíst adresu, kterou našel ve výsledku hledání nebo kterou dostal. Po vypnutí volba Odkaz v poli zprávy funguje dál: ta je pokynem člověka, kdežto tohle je model, který si adresu vybírá sám — možná takovou, kterou si přečetl na stránce, kterou právě načetl.",
        "Off by default, and worth leaving off. This server can reach your router, your other services and %(brand)s itself; the address to fetch can come from a model, which can be talked into things by a web page it just read. Turn this on only if you actually want to archive pages from your own network.": "Ve výchozím stavu vypnuto a vyplatí se to tak nechat. Tento server dosáhne na váš router, vaše ostatní služby i na samotný %(brand)s; adresa k načtení může přijít od modelu, kterého může ledacos přemluvit webová stránka, kterou si právě přečetl. Zapněte to, jen pokud opravdu chcete archivovat stránky z vlastní sítě.",
        "Runs a real search against the <em>saved</em> settings, which is what a chat would do. Save first if you have just changed something.": "Spustí skutečné hledání s <em>uloženým</em> nastavením, přesně jako konverzace. Pokud jste právě něco změnili, nejdřív uložte.",
        "Search": "Hledat",
        "Cards on the new-chat screen. Clicking one sends its prompt straight away, so each has to work on its own — write one that asks for whatever it needs, and the first reply becomes the right question rather than a guess. The first %(n)s enabled ones are shown, in this order.": "Karty na obrazovce nové konverzace. Kliknutím se jejich pokyn hned odešle, takže každá musí fungovat sama — napište takový, který si vyžádá všechno, co potřebuje, a první odpověď bude správná otázka místo hádání. Zobrazuje se prvních %(n)s zapnutých, v tomto pořadí.",
        "Only the first %(n)s are shown": "Zobrazuje se jen prvních %(n)s",
        "Delete the suggestion “%(name)s”?": "Smazat návrh „%(name)s“?",
        "%(n)s is the limit. Delete one to add another.": "Limit je %(n)s. Pokud chcete přidat další, jeden smažte.",
        "New tool": "Nový nástroj",
        "The name the model calls, and the key its guidance is stored under. Lowercase letters, digits, hyphens and underscores.": "Název, který model volá, a klíč, pod kterým jsou uložené jeho pokyny k použití. Malá písmena, číslice, spojovníky a podtržítka.",
        "Changing it starts its guidance afresh.": "Jeho změnou začnou pokyny k použití znovu od začátku.",
        "A JSON Schema object. Each property becomes a <code>{{name}}</code> you can use below, and a <code>description</code> on each one is worth writing — the model reads those too.": "Objekt JSON Schema. Z každé vlastnosti se stane <code>{{name}}</code>, které můžete použít níže, a vyplatí se ke každé napsat <code>description</code> — model je čte také.",
        "One <code>Name: value</code> per line. Placeholders work here too.": "Jedna dvojice <code>Name: value</code> na řádek. Zástupné hodnoty fungují i tady.",
        "Encrypted at rest and never shown again. It is dropped if the endpoint redirects to another host.": "Šifrováno při uložení a už se nikdy nezobrazí. Pokud endpoint přesměruje na jiného hostitele, neodešle se.",
        "Added to the system message whenever this tool is offered, and nowhere else. Start a line with <code>- </code> and it joins the list of tool instructions. Optional: the description above is what makes the tool usable, this is for habits.": "Přidává se do systémové zprávy pokaždé, když se tento nástroj nabízí, a nikde jinde. Řádek začínající <code>- </code> se zařadí do seznamu pokynů k nástrojům. Nepovinné: použitelným dělá nástroj popis výše, tohle je pro zvyky.",
        "Create tool": "Vytvořit nástroj",
        "Back to all tools": "Zpět na všechny nástroje",
        "Delete the tool “%(name)s”? Chats that used it keep their transcripts.": "Smazat nástroj „%(name)s“? Konverzace, které ho používaly, si svůj záznam ponechají.",
        "Calls the <em>saved</em> tool once, so what you see here is what a chat would get. Nothing is sent to a model.": "Jednou zavolá <em>uložený</em> nástroj, takže tady vidíte to, co by dostala konverzace. Modelu se nic neposílá.",
        "Run once": "Spustit jednou",
        "HTTP calls a model can make while it answers. Each one is offered to models marked <strong>%(custom)s</strong>, to people who have the permission, and — if it is restricted — only to the groups you choose. The model decides <em>when</em> to call it from the description you write, so write that as if explaining to a colleague what the tool is for.": "Volání HTTP, která může model provést, zatímco odpovídá. Každé se nabízí modelům označeným <strong>%(custom)s</strong>, lidem, kteří mají oprávnění, a — pokud je omezené — jen skupinám, které vyberete. <em>Kdy</em> ho zavolat, model rozhoduje podle popisu, který napíšete, proto ho pište, jako byste kolegovi vysvětlovali, k čemu nástroj slouží.",
        "No tools yet. <a href=\"/admin/tools/new\">Define one</a> — a name, a description, and a URL with <code>{{placeholders}}</code> in it.": "Zatím žádné nástroje. <a href=\"/admin/tools/new\">Definujte nějaký</a> — název, popis a URL s <code>{{placeholders}}</code>.",
        "This host follows the <strong>stable</strong> channel — the newest release tag.": "Tento stroj sleduje kanál <strong>stable</strong> — nejnovější značku vydání.",
        "This host follows the <strong>edge</strong> channel — the tip of <code>%(branch)s</code>, which is whatever was pushed most recently and may be half finished.": "Tento stroj sleduje kanál <strong>edge</strong> — špičku větve <code>%(branch)s</code>, tedy cokoli, co bylo naposledy odesláno, a může to být napůl hotové.",
        "Checking reaches the remote; opening this page does not.": "Kontrola se spojuje se vzdáleným repozitářem; otevření této stránky ne.",
        "reports %(version)s": "hlásí %(version)s",
        "This is tagged <strong>%(tag)s</strong> but reports version <strong>%(version)s</strong>. A tag cut before the version bump names a release nobody can identify afterwards.": "Toto je označené <strong>%(tag)s</strong>, ale hlásí verzi <strong>%(version)s</strong>. Značka vytvořená před zvýšením verze pojmenovává vydání, které potom nikdo nedokáže určit.",
        "Check the remote": "Zkontrolovat vzdálený repozitář",
        "Available": "Dostupné",
        "1 commit behind": "pozadu o 1 commit",
        "%(n)s commits behind": "pozadu o commity: %(n)s",
        "Nothing on <code>%(branch)s</code> has been tagged as a release yet, so the stable channel has nothing to offer. Switch this host to <code>edge</code> in <code>lembas.env</code> to follow the branch instead.": "Nic na <code>%(branch)s</code> zatím nebylo označeno jako vydání, takže stabilní kanál nemá co nabídnout. Pokud má tento stroj místo toho sledovat větev, přepněte ho v <code>lembas.env</code> na <code>edge</code>.",
        "<strong>%(label)s</strong> is what is running.": "Běží <strong>%(label)s</strong>.",
        "1 commit between": "1 commit mezi nimi",
        "%(n)s commits between": "commity mezi nimi: %(n)s",
        "This page follows <strong>%(channel)s</strong> but the update helper on this host was installed for <strong>%(helper)s</strong> — so the button would deploy the second, not the first. They are set in two places (<code>lembas.env</code> and the systemd unit); re-run the installer with <code>INSTALL_UPDATE_HELPER=1</code> and the channel you want, which writes both.": "Tato stránka sleduje <strong>%(channel)s</strong>, ale pomocník aktualizací na tomto stroji byl nainstalován pro <strong>%(helper)s</strong> — tlačítko by tedy nasadilo to druhé, ne to první. Nastavují se na dvou místech (<code>lembas.env</code> a jednotka systemd); spusťte instalátor znovu s <code>INSTALL_UPDATE_HELPER=1</code> a požadovaným kanálem, což zapíše obojí.",
        "This host has the update helper installed, so the button below asks it to update: a system service picks the request up and runs as root. It always installs the <strong>%(channel)s</strong> channel — the button cannot be made to install anything else.": "Tento stroj má nainstalovaného pomocníka aktualizací, takže tlačítko níže ho požádá o aktualizaci: požadavek převezme systémová služba a běží jako root. Vždy nainstaluje kanál <strong>%(channel)s</strong> — tlačítkem nelze nainstalovat nic jiného.",
        "The update helper is <strong>not installed on this host</strong>, so there is no button. That is the honest default: the service runs as an unprivileged account and cannot restart itself, and a web application that <em>can</em> is one whose worst day is much worse. Run this instead: <code>%(command)s</code>": "Pomocník aktualizací <strong>na tomto stroji není nainstalovaný</strong>, proto tu není tlačítko. To je poctivé výchozí nastavení: služba běží pod neprivilegovaným účtem a sama se restartovat nedokáže, a webová aplikace, která to <em>dokáže</em>, má svůj nejhorší den mnohem horší. Spusťte místo toho: <code>%(command)s</code>",
        "To install it, re-run the installer with <code>INSTALL_UPDATE_HELPER=1</code>. Doing so means anybody who can administer this web interface can deploy the <code>%(channel)s</code> channel — which is the point, and worth deciding on purpose rather than arriving at.": "Nainstalujete ho opětovným spuštěním instalátoru s <code>INSTALL_UPDATE_HELPER=1</code>. Znamená to, že každý, kdo smí spravovat toto webové rozhraní, může nasadit kanál <code>%(channel)s</code> — o to právě jde, a vyplatí se o tom rozhodnout záměrně, ne se k tomu jen dopracovat.",
        "All users": "Všichni uživatelé",
        "Nothing is changed on this page. Each permission is set in the <a href=\"/admin/groups\">baseline</a> or in a group; what this page adds is the <em>source</em>: where each one came from.": "Na této stránce se nic nemění. Každé oprávnění se nastavuje v <a href=\"/admin/groups\">základu</a> nebo ve skupině; tato stránka přidává <em>zdroj</em>: odkud každé z nich pochází.",
        "being an administrator": "role správce",
        "the baseline": "základu",
        "from %(sources)s": "z %(sources)s",
        "%(prompt)s prompt, %(written)s written": "vstup: %(prompt)s, napsáno: %(written)s",
        "%(month)s this month, %(today)s today": "tento měsíc: %(month)s, dnes: %(today)s",
        "limit %(n)s a day": "limit %(n)s denně",
        "Resolved across their groups by <strong>maximum</strong> — the union rule applied to numbers, so a second group can only ever grant more. Zero means no limit and wins outright, because a group saying “unlimited” must not count for less than one saying “a million”.": "Napříč jejich skupinami se určuje podle <strong>maxima</strong> — pravidlo sjednocení použité na čísla, takže další skupina může vždy jen přidat. Nula znamená bez limitu a vyhrává rovnou, protože skupina, která říká „neomezeně“, nesmí mít menší váhu než skupina, která říká „milion“.",
        "no limit": "bez limitu",
        "Delete this account": "Smazat tento účet",
        "Every account on this instance. Open one to see what it can actually do and where each of those permissions came from. Group membership is changed on the <a href=\"/admin/groups\">group's</a> own page.": "Všechny účty na této instanci. Otevřete některý a uvidíte, co opravdu smí a odkud každé z těchto oprávnění pochází. Členství ve skupině se mění na vlastní stránce <a href=\"/admin/groups\">skupiny</a>.",
        "Nobody matches that.": "Tomu nikdo neodpovídá.",
        "No accounts yet.": "Zatím žádné účty.",
        "%(n)s accounts": "účty: %(n)s",
        "Create account": "Vytvořit účet",
        "New workflow": "Nový pracovní postup",
        "The only thing the model has to choose with, so say what this is <em>for</em> rather than what it contains. It never sees the graph.": "Je to jediné, podle čeho si model vybírá, proto napište, <em>k čemu</em> postup slouží, ne co obsahuje. Graf model nikdy nevidí.",
        "Export this from ComfyUI with <strong>Export (API)</strong>, not Save — the two formats are different and only the API one can be submitted.": "Exportujte ho z ComfyUI přes <strong>Export (API)</strong>, ne přes Save — formáty se liší a odeslat se dá jen ten pro API.",
        "Then put a placeholder where each value goes. A placeholder that is the <em>whole</em> value keeps its type, so <code>\"steps\": {{steps}}</code> sends the number 20 rather than the text “20”; one inside a longer string is substituted as text, so <code>\"{{prompt}}, masterpiece\"</code> works. Anything you leave out takes its default.": "Potom na místo každé hodnoty dejte zástupnou hodnotu. Zástupná hodnota, která tvoří <em>celou</em> hodnotu, si zachová typ, takže <code>\"steps\": {{steps}}</code> pošle číslo 20, ne text „20“; zástupná hodnota uvnitř delšího řetězce se dosadí jako text, takže <code>\"{{prompt}}, masterpiece\"</code> funguje. Co vynecháte, dostane výchozí hodnotu.",
        "Every hole a template may carry, what it fills, and what it resolves to right now. <code>{{prompt}}</code> is required — without it every image would be the same one, whatever anybody typed.": "Každé místo, které šablona může obsahovat, co vyplňuje a na co se právě teď vyhodnotí. <code>{{prompt}}</code> je povinné — bez něj by byl každý obrázek stejný, ať by kdokoli napsal cokoli.",
        "Two of these are not spelled the way ComfyUI spells them, which is the mistake that costs an afternoon: <code>{{model}}</code> fills <code>ckpt_name</code> and <code>{{sampler}}</code> fills <code>sampler_name</code>.": "Dvě z nich se nepíšou tak jako v ComfyUI, a to je chyba, která stojí celé odpoledne: <code>{{model}}</code> vyplňuje <code>ckpt_name</code> a <code>{{sampler}}</code> vyplňuje <code>sampler_name</code>.",
        "The right-hand column is what an omitted placeholder resolves to today — the instance defaults from the image settings page, falling back to the built-in floor. A model may override any of them except <code>{{batch}}</code>, which is yours alone.": "Pravý sloupec ukazuje, na co se vynechaná zástupná hodnota dnes vyhodnotí — výchozí hodnoty instance ze stránky nastavení obrázků, a pokud chybí, vestavěné minimum. Model může kteroukoli z nich přepsat kromě <code>{{batch}}</code>, které patří jen vám.",
        "Add workflow": "Přidat pracovní postup",
        "Back": "Zpět",
        "Delete the workflow “%(name)s”? Chats that used it fall back to the default.": "Smazat pracovní postup „%(name)s“? Konverzace, které ho používaly, přejdou na výchozí.",
        "Set up %(name)s": "Nastavení %(name)s",
        "Create administrator account": "Vytvořit účet správce",
        "%(name)s — a web UI for your language models.": "%(name)s — webové rozhraní pro vaše jazykové modely.",
        "%(n)s page": "%(n)s strana",
        "%(n)s pages": "strany: %(n)s",
        "truncated": "zkráceno",
        "Remove %(name)s": "Odstranit %(name)s",
        "On the device": "Na zařízení",
        "Send a message…": "Napište zprávu…",
        "Ask anything…": "Zeptejte se na cokoli…",
        "Effort and subagents": "Náročnost a podagenti",
        "Tools and skills": "Nástroje a dovednosti",
        "Waiting for you to confirm it on your phone…": "Čekám, až to potvrdíte v telefonu…",
        "Confirm it on your phone, in the app. It is not done until you do.": "Potvrďte to v telefonu, v aplikaci. Dokud to neuděláte, nic se nestane.",
        "Decline": "Odmítnout",
        "What to draw…": "Co nakreslit…",
        "The reply to the next message is a picture drawn from it.": "Odpovědí na další zprávu bude obrázek nakreslený podle ní.",
        "Enter to send, Shift+Enter for a new line. %(commands)s, @ for files.": "Enter odešle, Shift+Enter přidá nový řádek. %(commands)s, @ pro soubory.",
        "Drag files in, or paste an image.": "Soubory sem přetáhněte, nebo vložte obrázek.",
        "<strong>%(model)s has no vision</strong>, so images will not be sent — documents still will.": "<strong>%(model)s nevidí obrázky</strong>, takže se obrázky neodešlou — dokumenty ano.",
        "Switched on the device; this chat sends no model while it runs on this one": "Přepnuto na zařízení; dokud běží na tomto modelu, tato konverzace neposílá žádný model",
        "on the device: %(ref)s": "na zařízení: %(ref)s",
        "Rewind here? The %(n)s message after this one will be deleted.": "Vrátit se sem? %(n)s zpráva po této se smaže.",
        "Rewind here? The %(n)s messages after this one will be deleted.": "Vrátit se sem? Zprávy po této se smažou (počet: %(n)s).",
        "Send again": "Odeslat znovu",
        "%(n)s later message will be discarded.": "%(n)s pozdější zpráva se zahodí.",
        "%(n)s later messages will be discarded.": "Pozdější zprávy se zahodí (počet: %(n)s).",
        "Inspector": "Inspektor",
        "Context": "Kontext",
        "%(n)s tokens": "tokeny: %(n)s",
        "not set — <a href=\"/admin/models/%(id)s/edit\">set it</a>": "nenastaveno — <a href=\"/admin/models/%(id)s/edit\">nastavit</a>",
        "not set": "nenastaveno",
        "Lifetime": "Životnost",
        "temporary": "dočasná",
        "%(sent)s in, %(received)s out": "%(sent)s dovnitř, %(received)s ven",
        "not reported": "nehlášeno",
        "Elapsed": "Trvání",
        "Tool calls": "Volání nástrojů",
        "Rounds": "Kola",
        "State": "Stav",
        "It says:": "Říká:",
        "recommended": "doporučeno",
        "Answer": "Odpovědět",
        "Send answers": "Odeslat odpovědi",
        "All of them at once. Leave any blank to skip it.": "Všechny najednou. Kteroukoli můžete nechat prázdnou a přeskočit.",
        "Leave any blank to skip it.": "Pokud chcete otázku přeskočit, nechte ji prázdnou.",
        "The plan": "Plán",
        "How to carry it out": "Jak ho provést",
        "Approve, and let it edit": "Schválit a nechat ho upravovat",
        "Edit mode: it asks only before running commands.": "Režim Edit: ptá se jen před spuštěním příkazů.",
        "Approve, and ask me each time": "Schválit a pokaždé se mě ptát",
        "Manual mode: every change waits for you.": "Režim Manual: každá změna čeká na vás.",
        "Revise": "Přepracovat",
        "What to change": "Co změnit",
        "What to change in the plan…": "Co v plánu změnit…",
        "Send it back": "Vrátit k přepracování",
        "It says: %(purpose)s": "Model uvádí: %(purpose)s",
        "Nothing matches “%(q)s”.": "Výrazu „%(q)s“ nic neodpovídá.",
        "Nothing to mention yet.": "Zatím tu není co zmínit.",
        "view extracted text": "zobrazit vytažený text",
        "Attached in the terminal; the file is on the device": "Přiloženo v terminálu; soubor je na zařízení",
        "%(kb)s KB": "%(kb)s kB",
        "on the device": "na zařízení",
        "Waiting to be sent": "Čeká na odeslání",
        "A message that is still waiting cannot be edited. Send it or discard it.": "Zprávu, která ještě čeká, nelze upravit. Odešlete ji, nebo ji zahoďte.",
        "The computer has this message and takes it in with its next turn.": "Počítač tuto zprávu má a převezme ji při svém dalším tahu.",
        "It is not known whether this reached the computer. Send it again, or discard it.": "Není známo, zda se tato zpráva dostala do počítače. Odešlete ji znovu, nebo ji zahoďte.",
        "Estimated.": "Odhad.",
        "What the conversation now occupies: %(n)s of %(limit)s tokens (%(percent)s%%)": "Kolik konverzace teď zabírá: %(n)s z %(limit)s tokenů (%(percent)s %%)",
        "What the conversation now occupies: %(n)s tokens; the window's size is not known": "Kolik konverzace teď zabírá: tokeny: %(n)s; velikost okna není známa",
        "in context": "v kontextu",
        "Estimated: this endpoint reports no token counts.": "Odhad: tento endpoint nehlásí počty tokenů.",
        "What this reply cost: %(sent)s in, %(received)s out, the prompt paid for once in each of %(n)s rounds of tool calls": "Co tato odpověď stála: %(sent)s dovnitř, %(received)s ven; pokyn se zaplatil jednou v každém kole volání nástrojů (počet kol: %(n)s)",
        "What this reply cost: %(sent)s in, %(received)s out": "Co tato odpověď stála: %(sent)s dovnitř, %(received)s ven",
        "%(n)s processed": "zpracováno: %(n)s",
        "The reply took %(total)s s, %(thinking)s s of it thinking": "Odpověď trvala %(total)s s, z toho %(thinking)s s přemýšlení",
        "The reply took %(total)s s": "Odpověď trvala %(total)s s",
        "thought %(time)s": "přemýšlel %(time)s",
        "%(n)s tokens in %(ms)s ms": "tokeny: %(n)s za %(ms)s ms",
        "Switch this chat to Edit mode and carry out this plan? Every command will still be shown to you before it runs.": "Přepnout tuto konverzaci do režimu Edit a provést tento plán? Každý příkaz vám bude i tak ukázán, než se spustí.",
        "Carry out this plan": "Provést tento plán",
        "Close chat settings": "Zavřít nastavení konverzace",
        "Switched off here only. What is on to begin with is your default for this model, in Settings → Models.": "Vypnuto jen tady. Co je na začátku zapnuté, je vaše výchozí nastavení pro tento model v Nastavení → Modely.",
        "Instructions that apply to every message in this chat.": "Pokyny, které platí pro každou zprávu v této konverzaci.",
        "Leave empty to use the folder prompt shown above.": "Prázdné znamená použít pokyn složky uvedený výše.",
        "Leave empty to use the model prompt shown above.": "Prázdné znamená použít pokyn modelu uvedený výše.",
        "Leave empty to use the instance prompt shown above.": "Prázdné znamená použít pokyn instance uvedený výše.",
        "Overrides the model and instance prompts for this chat only.": "Jen pro tuto konverzaci nahradí pokyny modelu i instance.",
        "Your defaults per model": "Vaše výchozí nastavení pro jednotlivé modely",
        "Thought %(label)s": "Přemýšlel %(label)s",
        "Thought": "Přemýšlel",
        "Nothing has been run in this shell yet.": "V tomto shellu se zatím nic nespustilo.",
        "The previous command (Ctrl+Shift+↑)": "Předchozí příkaz (Ctrl+Shift+↑)",
        "The previous command": "Předchozí příkaz",
        "The next command (Ctrl+Shift+↓)": "Další příkaz (Ctrl+Shift+↓)",
        "The next command": "Další příkaz",
        "%(n)s earlier messages, summarised": "Starší zprávy, shrnuté: %(n)s",
        "Web search failed": "Vyhledávání na webu selhalo",
        "Searched the web for “%(query)s”": "Hledal na webu „%(query)s“",
        "Searched the web": "Hledal na webu",
        "%(tool)s failed": "%(tool)s: selhalo",
        "%(n)s result": "%(n)s výsledek",
        "%(n)s results": "výsledky: %(n)s",
        "%(n)s tokens — %(percent)s%% of %(limit)s": "tokeny: %(n)s — %(percent)s %% z %(limit)s",
        "Nothing yet.": "Zatím nic.",
        "Not recorded for %(model)s, so there is no percentage and this chat will never compact itself.": "Pro %(model)s není zaznamenaná, takže tu není procento a tato konverzace se nikdy sama neshrne.",
        "Not recorded for this model, so there is no percentage and this chat will never compact itself.": "Pro tento model není zaznamenaná, takže tu není procento a tato konverzace se nikdy sama neshrne.",
        "Set it under <a href=\"/admin/models\">Models</a>.": "Nastavte ji v části <a href=\"/admin/models\">Modely</a>.",
        "%(n)s tokens across %(replies)s reply": "tokeny: %(n)s v %(replies)s odpovědi",
        "%(n)s tokens across %(replies)s replies": "tokeny: %(n)s, odpovědi: %(replies)s",
        "%(n)s tokens/second": "%(n)s tokenů/s",
        "New chat": "Nová konverzace",
        "What should this chat be called?": "Jak se má tato konverzace jmenovat?",
        "Add an OpenAI-compatible connection and %(name)s will load its models.": "Přidejte připojení kompatibilní s OpenAI a %(name)s načte jeho modely.",
        "No model connections have been set up yet. Ask an administrator.": "Zatím není nastavené žádné připojení k modelům. Obraťte se na správce.",
        "Set up a connection": "Nastavit připojení",
        "Approve only a device you are signing in yourself, right now. It keeps access until you revoke it under Settings → Devices.": "Schvalte jen zařízení, které právě teď přihlašujete sami. Přístup si ponechá, dokud ho nezrušíte v Nastavení → Zařízení.",
        "Back to your chats": "Zpět na vaše konverzace",
        "Nothing found": "Nic se nenašlo",
        "Offline": "Offline",
        "%(name)s answers from your server, so there is nothing to read until it can be reached again.": "%(name)s odpovídá z vašeho serveru, takže dokud nebude znovu dostupný, není tu co číst.",
        "Restore chat": "Obnovit konverzaci",
        "Archive chat": "Archivovat konverzaci",
        "Put this chat back in the list": "Vrátit tuto konverzaci do seznamu",
        "Hide this chat without deleting it": "Skrýt tuto konverzaci bez smazání",
        "Delete “%(title)s”? This cannot be undone.": "Smazat „%(title)s“? Nejde to vrátit.",
        "What should this folder be called?": "Jak se má tato složka jmenovat?",
        "Delete the folder “%(name)s”? Chats inside it are kept.": "Smazat složku „%(name)s“? Konverzace v ní zůstanou.",
        "Pinned models": "Připnuté modely",
        "Agent chats run on a machine with the LLeMbas CLI, signed in to this instance and linked. None is linked now.": "Agentní konverzace běží na počítači s LLeMbas CLI, které je přihlášené k této instanci a připojené. Teď není připojené žádné.",
        "Settings → Devices": "Nastavení → Zařízení",
        "offline": "odpojeno",
        "New agent chat on %(device)s": "Nová agentní konverzace na zařízení %(device)s",
        "No agent chats yet. Nothing is stirring out there.": "Zatím žádné agentní konverzace. Tam venku se nic nehýbe.",
        "No chats yet. The road begins here.": "Zatím žádné konverzace. Cesta začíná tady.",
        "Archived": "Archivované",
        "Instance default — %(voice)s": "Výchozí v instanci — %(voice)s",
        "%(voice)s (not currently offered)": "%(voice)s (momentálně nenabízen)",
        "Devices": "Zařízení",
        "Leave the date empty for a repeating schedule and it begins now. Times are %(timezone)s.": "U opakovaného plánu nechte datum prázdné a začne hned. Časy jsou v pásmu %(timezone)s.",
        "next %(when)s": "další: %(when)s",
        "run %(n)s times": "spuštěno %(n)s×",
        "%a %-d %b, %H:%M": "%A %-d. %B, %H:%M",
        "Paused.": "Pozastaveno.",
        "Next run %(when)s.": "Další spuštění: %(when)s.",
        "Nothing left to run.": "Už není co spustit.",
        "Run %(n)s times so far.": "Dosud spuštěno %(n)s×.",
        "Files a report each time.": "Pokaždé podá zprávu.",
        "Run now": "Spustit teď",
        "Pause": "Pozastavit",
        "Resume": "Pokračovat",
        "Open its chat": "Otevřít jeho konverzaci",
        "Remove schedule": "Odstranit plán",
        "New scheduled task": "Nová naplánovaná úloha",
        "What do you want to schedule?": "Co chcete naplánovat?",
        "Times are read as %(timezone)s. Say how often, and what should happen.": "Časy se čtou v pásmu %(timezone)s. Řekněte, jak často a co se má stát.",
        "Work it out": "Vyhodnotit",
        "This will run <strong>%(summary)s</strong>. Check it below and change anything that is not what you meant.": "Poběží <strong>%(summary)s</strong>. Zkontrolujte to níže a změňte všechno, co není tak, jak jste mysleli.",
        "Schedule it": "Naplánovat",
        "Appearance": "Vzhled",
        "Security": "Zabezpečení",
        "Language saved.": "Jazyk je uložen.",
        "Timezone saved.": "Časové pásmo je uloženo.",
        "That language is not offered here.": "Tento jazyk tu není k dispozici.",
        "Switched off from the LLeMbas CLI: nothing is sent. Saving here switches it on again.": "Vypnuto z LLeMbas CLI: nic se neposílá. Uložením tady se znovu zapne.",
        "Administrator": "Správce",
        "Member": "Člen",
        "You are an administrator, so every permission applies.": "Jste správce, takže platí všechna oprávnění.",
        "From the instance baseline plus whatever your groups add.": "Ze základu instance a k tomu všechno, co přidávají vaše skupiny.",
        "allowed": "povoleno",
        "not allowed": "nepovoleno",
        "Which tools a model may use with you, and how hard a reasoning model thinks when a chat starts. These apply to you only, can only narrow what this instance allows, and a chat's own settings still win.": "Které nástroje smí model s vámi používat a jak usilovně uvažující model přemýšlí na začátku konverzace. Platí to jen pro vás, může to jen zúžit, co tato instance dovoluje, a vlastní nastavení konverzace má stále přednost.",
        "%(n)s tools off": "vypnuté nástroje: %(n)s",
        "effort %(level)s": "náročnost %(level)s",
        "Unticked ones are not offered to this model when you chat with it. Only what this instance already offers you is listed.": "Nezaškrtnuté se tomuto modelu v konverzacích s vámi nenabídnou. Zobrazuje se jen to, co vám tato instance už nabízí.",
        "This model is offered no tools here.": "Tento model tu nemá nabídnuté žádné nástroje.",
        "As the instance sets it (%(level)s)": "Podle instance (%(level)s)",
        "Where a new chat with this model starts. Change it in the chat for that chat only.": "Od této úrovně začne nová konverzace s tímto modelem. V konverzaci ji změníte jen pro ni.",
        "Follow the instance (%(language)s)": "Podle instance (%(language)s)",
        "dark": "tmavý",
        "light": "světlý",
        "Follow the server (%(zone)s)": "Podle serveru (%(zone)s)",
        "Saved. It is %(time)s where you are.": "Uloženo. U vás je %(time)s.",
        "It is currently %(time)s where you are.": "U vás je právě %(time)s.",
        "Install": "Nainstalovat",
        "The voice list could not be read: %(error)s": "Seznam hlasů se nepodařilo načíst: %(error)s",
        "%(n)s available.": "K dispozici: %(n)s.",
        "An ISO code such as <code>en</code> or <code>sk</code>. Empty lets the server work it out, which is usually best.": "Kód ISO, například <code>en</code> nebo <code>sk</code>. Prázdné pole nechá jazyk určit server, což bývá nejlepší.",
        "What models remember about you": "Co si o vás modely pamatují",
        "One fact per record, at most %(n)s characters. Never put a password or a key here — it is sent to the model with every message.": "Jeden fakt na záznam, nejvýše %(n)s znaků. Nikdy sem nedávejte heslo ani klíč — posílá se modelu s každou zprávou.",
        "That connection no longer exists.": "Toto připojení už neexistuje.",
        "The base URL must start with http:// or https://": "Základní URL musí začínat na http:// nebo https://",
        "%(name)s: found 1 model.": "%(name)s: nalezen 1 model.",
        "%(name)s: found %(count)s models.": "%(name)s: nalezené modely: %(count)s.",
        "Spoke the test phrase: %(size)s bytes of audio.": "Testovací věta vyslovena: zvuk o velikosti %(size)s bajtů.",
        "Heard \"%(text)s\".": "Slyšeno: „%(text)s“.",
        "Heard nothing, as expected.": "Nebylo nic slyšet, jak se čekalo.",
        "The endpoint answered. %(heard)s": "Endpoint odpověděl. %(heard)s",
        "No such data group.": "Taková datová skupina neexistuje.",
        "A data group needs a name.": "Datová skupina potřebuje název.",
        "Extraction saved.": "Extrakce uložena.",
        "Search saved.": "Hledání uloženo.",
        "Search saved. Rebuild the index to use the new model.": "Hledání uloženo. Aby se použil nový model, přestavte index.",
        "Found 1 checkpoint, %(samplers)s samplers and %(schedulers)s schedulers.": "Nalezen 1 checkpoint; vzorkovače: %(samplers)s, plánovače: %(schedulers)s.",
        "Found %(checkpoints)s checkpoints, %(samplers)s samplers and %(schedulers)s schedulers.": "Nalezené checkpointy: %(checkpoints)s, vzorkovače: %(samplers)s, plánovače: %(schedulers)s.",
        "That workflow no longer exists.": "Tento pracovní postup už neexistuje.",
        "A workflow needs a name.": "Pracovní postup potřebuje název.",
        "The name the model uses must be lowercase letters, digits, hyphens or underscores, and start with a letter or digit.": "Název, který používá model, smí obsahovat jen malá písmena, číslice, spojovníky a podtržítka a musí začínat písmenem nebo číslicí.",
        "There is already a workflow called “%(slug)s”.": "Pracovní postup s názvem „%(slug)s“ už existuje.",
        "Paste the workflow, in ComfyUI's API format.": "Vložte pracovní postup ve formátu API ComfyUI.",
        "That is not valid JSON: %(error)s": "Toto není platný JSON: %(error)s",
        "A ComfyUI API workflow is a JSON object keyed by node id. Use “Export (API)” in ComfyUI rather than “Save”.": "Pracovní postup API ComfyUI je objekt JSON s klíči podle id uzlů. V ComfyUI použijte „Export (API)“, ne „Save“.",
        "The workflow never uses %(placeholder)s, so every image would be the same. Put it where the text prompt goes.": "Pracovní postup nikde nepoužívá %(placeholder)s, takže každý obrázek by byl stejný. Vložte ho tam, kam patří textové zadání.",
        "Unknown placeholder %(placeholder)s.": "Neznámá zástupná hodnota %(placeholder)s.",
        "Added %(name)s.": "Přidáno: %(name)s.",
        "Deleted %(name)s.": "Smazáno: %(name)s.",
        "Saved %(name)s.": "Uloženo: %(name)s.",
        "Fetch a page": "Načtení stránky",
        "Ask the reader": "Otázky pro čtenáře",
        "That model no longer exists.": "Tento model už neexistuje.",
        "All": "Všechny",
        "Enabled": "Zapnuté",
        "Disabled": "Vypnuté",
        "Restricted": "Omezené",
        "%(n)s model(s) updated.": "Aktualizované modely: %(n)s.",
        "This model's template accepts: %(efforts)s.": "Šablona tohoto modelu přijímá: %(efforts)s.",
        "The endpoint gave up its chat template, but nothing in it names a set of reasoning efforts. Either this model does not take one, or it accepts anything and never checks.": "Endpoint poskytl svou šablonu konverzace, ale nic v ní neuvádí sadu náročností uvažování. Tento model ji tedy buď nepřijímá, nebo přijme cokoli a nic nekontroluje.",
        "This endpoint does not publish its chat template, so there is nothing to read. llama.cpp does; OpenAI and vLLM do not.": "Tento endpoint nezveřejňuje svou šablonu konverzace, takže není co číst. llama.cpp ji zveřejňuje, OpenAI a vLLM ne.",
        "Now the default model.": "Teď je to výchozí model.",
        "Image updated.": "Obrázek aktualizován.",
        "Image removed.": "Obrázek odstraněn.",
        "No such image.": "Takový obrázek neexistuje.",
        "An ordinary chat": "Obyčejná konverzace",
        "A scheduled task, running unattended": "Naplánovaná úloha, která běží bez dozoru",
        'A subagent sent by another model': 'Podagent, kterého poslal jiný model',
        "%(provider)s returned 1 result.": "%(provider)s vrátil 1 výsledek.",
        "%(provider)s returned %(n)s results.": "%(provider)s – výsledky: %(n)s.",
        "That suggestion no longer exists.": "Tento návrh už neexistuje.",
        "A suggestion needs a name.": "Návrh potřebuje název.",
        "That is already %(n)s, which is plenty.": "Návrhů je už %(n)s, a to stačí.",
        "Text — HTML reduced to prose": "Text — HTML zredukované na souvislý text",
        "JSON — parsed, narrowed by the path below": "JSON — zpracovaný a zúžený cestou níže",
        "Raw — exactly as it arrived": "Surové — přesně tak, jak přišlo",
        "None — this endpoint needs no credential": "Žádné — tento endpoint nepotřebuje přihlašovací údaj",
        "Bearer token in a header": "Token Bearer v hlavičce",
        "The header named below, verbatim": "Hlavička uvedená níže, doslova",
        "A query parameter named below": "Parametr dotazu uvedený níže",
        "That tool no longer exists.": "Tento nástroj už neexistuje.",
        "A tool needs a name.": "Nástroj potřebuje název.",
        "The identifier must be lowercase letters, digits, hyphens or underscores, start with a letter or digit, and be at most 48 characters. It is the name the model calls.": "Identifikátor smí obsahovat jen malá písmena, číslice, spojovníky a podtržítka, musí začínat písmenem nebo číslicí a mít nejvýše 48 znaků. Pod tímto názvem ho volá model.",
        "“%(slug)s” is the name of a built-in tool. Choose another.": "„%(slug)s“ je název vestavěného nástroje. Zvolte jiný.",
        "There is already a tool called “%(slug)s”.": "Nástroj s názvem „%(slug)s“ už existuje.",
        "%(method)s is not a method this can send.": "Metodu %(method)s tohle odeslat neumí.",
        "The parameters are not valid JSON: %(error)s": "Parametry nejsou platný JSON: %(error)s",
        "The parameters must be a JSON object whose \"type\" is \"object\".": "Parametry musí být objekt JSON, jehož \"type\" je \"object\".",
        "Arguments must be a JSON object.": "Argumenty musí být objekt JSON.",
        "Those arguments are not a JSON object: %(error)s": "Tyto argumenty nejsou objekt JSON: %(error)s",
        "That server no longer exists.": "Tento server už neexistuje.",
        "A server needs a name.": "Server potřebuje název.",
        "The identifier must be lowercase letters, digits, hyphens or underscores, and at most 24 characters. It prefixes every tool name this server offers.": "Identifikátor smí obsahovat jen malá písmena, číslice, spojovníky a podtržítka a mít nejvýše 24 znaků. Stojí před názvem každého nástroje, který tento server nabízí.",
        "There is already a server called “%(slug)s”.": "Server s názvem „%(slug)s“ už existuje.",
        "Added %(name)s, but it could not be reached: %(error)s": "%(name)s přidán, ale nedá se k němu připojit: %(error)s",
        "Added %(name)s — %(count)s tool(s).": "%(name)s přidán — nástroje: %(count)s.",
        "%(name)s: found 1 tool.": "%(name)s: nalezen 1 nástroj.",
        "%(name)s: found %(count)s tools.": "%(name)s: nalezené nástroje: %(count)s.",
        "The update helper is not installed on this host.": "Pomocník aktualizací není na tomto stroji nainstalovaný.",
        "Request withdrawn.": "Požadavek zrušen.",
        "That user no longer exists.": "Tento uživatel už neexistuje.",
        "That group no longer exists.": "Tato skupina už neexistuje.",
        "That email is already registered.": "Tento e-mail je už zaregistrovaný.",
        "Created %(email)s.": "Vytvořeno: %(email)s.",
        "That is the only administrator. Promote someone else first.": "Toto je jediný správce. Nejdřív povyšte někoho jiného.",
        "Saved %(email)s.": "Uloženo: %(email)s.",
        "You cannot delete your own account.": "Vlastní účet smazat nemůžete.",
        "That is the only administrator.": "Toto je jediný správce.",
        "Deleted %(email)s.": "Smazáno: %(email)s.",
        "A group needs a name.": "Skupina potřebuje název.",
        "A group with that name already exists.": "Skupina s tímto názvem už existuje.",
        "Created %(name)s.": "Vytvořeno: %(name)s.",
        "Default permissions saved.": "Výchozí oprávnění uložena.",
        "Dictation is not enabled on this instance.": "Diktování není na této instanci zapnuté.",
        "That recording is too long.": "Tato nahrávka je příliš dlouhá.",
        "The recording was empty.": "Nahrávka byla prázdná.",
        "Read-aloud is not enabled on this instance.": "Předčítání není na této instanci zapnuté.",
        "There is nothing to read out.": "Není co přečíst.",
        "That chat no longer exists.": "Tato konverzace už neexistuje.",
        "That message no longer exists.": "Tato zpráva už neexistuje.",
        "Too many failed attempts. Try again in %(seconds)s seconds.": "Příliš mnoho neúspěšných pokusů. Zkuste to znovu za %(seconds)s s.",
        "That email and password do not match.": "E-mail a heslo nesouhlasí.",
        "This account has been deactivated. Ask an administrator.": "Tento účet byl deaktivován. Obraťte se na správce.",
        "Registration is closed. Ask an administrator for an account.": "Registrace je uzavřená. O účet požádejte správce.",
        "Please enter a name.": "Zadejte jméno.",
        "Please enter a valid email address.": "Zadejte platnou e-mailovou adresu.",
        "An account with that email already exists.": "Účet s tímto e-mailem už existuje.",
        "This chat runs on a device, which keeps its own history. Send a new message instead.": "Tato konverzace běží na zařízení, které si vede vlastní historii. Pošlete raději novou zprávu.",
        "The inspector is restricted to administrators.": "Inspektor požadavku je vyhrazený správcům.",
        "Wait for the current reply to finish, then compact.": "Počkejte, až se dopíše aktuální odpověď, a potom shrňte.",
        "There is nothing here to summarise yet.": "Zatím tu není co shrnout.",
        "Not compacted: %(error)s": "Neshrnuto: %(error)s",
        "The device returned no summary, so nothing changed.": "Zařízení nevrátilo žádné shrnutí, takže se nic nezměnilo.",
        "Compaction is turned off: its prompt is empty under Admin → Prompts.": "Shrnutí je vypnuté: jeho pokyn je ve Správa → Pokyny prázdný.",
        "This chat has no model that can summarise it -- pick one in the composer first.": "Tato konverzace nemá model, který by ji shrnul -- nejdřív ho vyberte v poli zprávy.",
        "Could not compact: %(error)s": "Shrnutí se nepodařilo: %(error)s",
        "The model returned no summary, so nothing changed.": "Model nevrátil žádné shrnutí, takže se nic nezměnilo.",
        "Say what to turn on or off.": "Uveďte, co zapnout nebo vypnout.",
        "Too many things switched off.": "Vypnutých věcí je příliš mnoho.",
        "You already have 1 reply being written, which is this account's limit. Wait for one to finish.": "Už se vám píše 1 odpověď, což je limit tohoto účtu. Počkejte, až se dopíše.",
        "You already have %(n)s replies being written, which is this account's limit. Wait for one to finish.": "Odpovědi, které se vám právě píšou: %(n)s – to je limit tohoto účtu. Počkejte, až se některá dopíše.",
        "There are already %(n)s messages waiting to be sent.": "Na odeslání už čekají zprávy: %(n)s.",
        "A background job's message cannot be edited.": "Zprávu úlohy na pozadí nelze upravit.",
        "A message cannot be empty.": "Zpráva nemůže být prázdná.",
        "Wait for the current reply to finish, or stop it.": "Počkejte, až se aktuální odpověď dopíše, nebo ji zastavte.",
        "There is no plan on that message.": "U této zprávy není žádný plán.",
        "That message is not waiting to be sent.": "Tato zpráva nečeká na odeslání.",
        "That question is no longer waiting for an answer.": "Tato otázka už nečeká na odpověď.",
        "This chat will not ask about 1 more action. Clear that from the menu beside the composer.": "Tato konverzace se už nebude ptát na 1 další akci. Zrušit to můžete v nabídce vedle pole zprávy.",
        "This chat will not ask about %(n)s more actions. Clear that from the menu beside the composer.": "Další akce, na které se tato konverzace už nebude ptát: %(n)s. Zrušit to můžete v nabídce vedle pole zprávy.",
        "Allowed once. A command line that runs more than one thing cannot be stored as a rule, so this chat will ask again.": "Povoleno jednou. Příkazový řádek, který spouští víc věcí najednou, nelze uložit jako pravidlo, takže se tato konverzace zeptá znovu.",
        "A chat's connection is fixed when it is created. Start a new chat to work somewhere else.": "Připojení konverzace se určí při jejím vytvoření. Pokud chcete pracovat jinde, začněte novou konverzaci.",
        "You may not change the model for a chat.": "Model konverzace nesmíte měnit.",
        "That model is in another data group than this chat (%(group)s), so it cannot be given this chat's history. Start a new chat with it instead.": "Tento model je v jiné datové skupině než tato konverzace (%(group)s), takže mu nelze předat její historii. Začněte s ním raději novou konverzaci.",
        "That model is not available to you.": "Tento model vám není dostupný.",
        "You may not set a system prompt.": "Systémový pokyn nesmíte nastavovat.",
        "You may not change sampling parameters.": "Parametry vzorkování nesmíte měnit.",
        "That reply no longer exists.": "Tato odpověď už neexistuje.",
        "This area is restricted to administrators.": "Tato část je vyhrazená správcům.",
        "You do not have permission to do that.": "Na to nemáte oprávnění.",
        "No such device.": "Takové zařízení neexistuje.",
        "That file no longer exists.": "Tento soubor už neexistuje.",
        "That file is part of a sent message.": "Tento soubor patří k odeslané zprávě.",
        "That file is no longer on disk.": "Tento soubor už není na disku.",
        "That folder no longer exists.": "Tato složka už neexistuje.",
        "Folders cannot be nested more than %(n)s deep.": "Složky nelze vnořovat hlouběji než do úrovně %(n)s.",
        "A folder cannot be moved inside itself.": "Složku nelze přesunout samu do sebe.",
        "Memory added.": "Záznam v paměti přidán.",
        "That memory no longer exists.": "Tento záznam v paměti už neexistuje.",
        "Memory updated.": "Záznam v paměti aktualizován.",
        "Memory removed.": "Záznam v paměti odstraněn.",
        "You cannot manage folders.": "Složky spravovat nemůžete.",
        "Default model updated.": "Výchozí model aktualizován.",
        "Saved for %(model)s.": "Uloženo pro %(model)s.",
        "Audio preferences updated.": "Nastavení zvuku aktualizováno.",
        "Your current password is not correct.": "Vaše současné heslo není správné.",
        "The new passwords do not match.": "Nová hesla se neshodují.",
        "That is already your password.": "Tohle už je vaše heslo.",
        "You may not manage your own data groups.": "Vlastní datové skupiny spravovat nesmíte.",
        "Data groups updated.": "Datové skupiny aktualizovány.",
        "Data group created.": "Datová skupina vytvořena.",
        "Personalisation is off here.": "Přizpůsobení je tu vypnuté.",
        "Personalisation saved.": "Přizpůsobení uloženo.",
        "There is no model configured to work this out, so fill it in yourself.": "Není nastavený žádný model, který by to zjistil, takže to vyplňte sami.",
        "That schedule is not available.": "Tento plán není dostupný.",
        "The shell exited.": "Shell se ukončil.",
        "This terminal was closed after sitting idle.": "Tento terminál byl zavřen po době nečinnosti.",
        "LLeMbas restarted, so this shell was closed.": "LLeMbas se restartoval, takže se tento shell zavřel.",
        "The connection behind this terminal was closed.": "Spojení, na kterém tento terminál běží, bylo zavřeno.",
        "The connection to the machine was lost.": "Spojení se strojem se přerušilo.",
        "You do not have permission to open a terminal.": "Nemáte oprávnění otevřít terminál.",
        "This is an ordinary chat, so it has no machine to open a shell on.": "Toto je obyčejná konverzace, takže nemá stroj, na kterém by se otevřel shell.",
        "The terminal is switched off on this instance.": "Terminál je na této instanci vypnutý.",
        "That device is not yours.": "Toto zařízení není vaše.",
        "%(device)s is not linked right now.": "%(device)s teď není připojené.",
        "This chat is not on a linked device, so it has no shell to open.": "Tato konverzace není na připojeném zařízení, takže nemá shell, který by šlo otevřít.",
        "The shell could not be started.": "Shell se nepodařilo spustit.",
        "Reconnecting: output arrived faster than this window could draw it.": "Znovu se připojuje: výstup přicházel rychleji, než ho toto okno stihlo vykreslit.",
        "This terminal closed.": "Tento terminál se zavřel.",
        "There is no such token.": "Takový token neexistuje.",
        "Something went wrong.": "Něco se pokazilo.",
        "Password must be at least %(n)s characters.": "Heslo musí mít aspoň %(n)s znaků.",
        "Start chats": "Začínat konverzace",
        "Create new conversations.": "Vytvářet nové konverzace.",
        "Delete chats": "Mazat konverzace",
        "Delete their own conversations.": "Mazat vlastní konverzace.",
        "Set system prompts": "Nastavovat systémové pokyny",
        "Give an individual chat its own system prompt.": "Dát jednotlivé konverzaci vlastní systémový pokyn.",
        "Adjust sampling": "Upravovat vzorkování",
        "Change temperature, top-p and similar per chat.": "Měnit teplotu, top-p a podobná nastavení pro jednotlivé konverzace.",
        "Choose the model": "Vybírat model",
        "Switch a chat to a different model. Without this, chats use the default.": "Přepnout konverzaci na jiný model. Bez tohoto oprávnění konverzace používají výchozí.",
        "Manage folders": "Spravovat složky",
        "Create, rename, nest and delete folders.": "Vytvářet, přejmenovávat, vnořovat a mazat složky.",
        "Attach files": "Přikládat soubory",
        "Attach images, PDFs and text files to a message. Images only reach models marked as having vision.": "Přikládat ke zprávě obrázky, PDF a textové soubory. Obrázky dostanou jen modely označené, že vidí obrázky.",
        "Search the web": "Hledat na webu",
        "Let a model look things up while it answers. Only offered to models marked as supporting tools, and only when web search is configured.": "Model si může během odpovědi něco vyhledat. Nabízí se jen modelům označeným, že podporují nástroje, a jen když je vyhledávání na webu nastavené.",
        "Let a model retrieve one web page and read it, given its address. Addresses on this machine and this network are refused unless an administrator has allowed them.": "Model může podle adresy načíst jednu webovou stránku a přečíst ji. Adresy na tomto stroji a v této síti se odmítají, pokud je správce nepovolil.",
        "Generate images": "Generovat obrázky",
        "Let a model draw a picture and show it in the conversation. Only offered when an image generator has been configured, and every generation spends time on whatever machine is running it.": "Model může nakreslit obrázek a ukázat ho v konverzaci. Nabízí se jen tehdy, když je nastavený generátor obrázků, a každé generování zabere čas stroji, na kterém běží.",
        "Use custom tools": "Používat vlastní nástroje",
        "Let a model call the HTTP tools an administrator has defined. Which ones depends on the groups each tool is restricted to.": "Model může volat nástroje HTTP, které definoval správce. Které, záleží na skupinách, na které je každý nástroj omezený.",
        "Use MCP servers": "Používat servery MCP",
        "Let a model call tools from the MCP servers an administrator has added. Which ones depends on the groups each server is restricted to.": "Model může volat nástroje ze serverů MCP, které přidal správce. Které, záleží na skupinách, na které je každý server omezený.",
        "Let them start agent chats on a LLeMbas CLI they have linked: its model reads files, writes files and runs commands on that machine, within the CLI's own limits and the chat's mode. Nothing runs on this server.": "Smí začínat agentní konverzace na připojeném LLeMbas CLI: jeho model na tom stroji čte a zapisuje soubory a spouští příkazy, v mezích samotného CLI a režimu konverzace. Na tomto serveru se nespouští nic.",
        "Open an interactive shell on their linked device, from inside an agent chat, where the device allows it. What they type there is theirs: the chat's mode governs the model, not the person at the keyboard.": "Otevřít interaktivní shell na připojeném zařízení přímo z agentní konverzace, pokud to zařízení dovoluje. Co tam napíše, je jeho věc: režim konverzace řídí model, ne člověka u klávesnice.",
        'Let a model hand a self-contained piece of work to a second one that runs on its own and reports back — reading and searching in parallel rather than one thing at a time. A subagent cannot ask questions, cannot spawn subagents of its own, and can only do what this chat could already do without stopping to ask.': 'Model může předat samostatný kus práce druhému, který pracuje sám a ozve se — čte a hledá souběžně místo jedné věci po druhé. Podagent se nemůže ptát, nemůže spouštět vlastní podagenty a smí jen to, co by tato konverzace směla i bez ptaní.',
        "Be asked questions": "Dostávat otázky",
        "Let a model stop mid-reply and ask you something, with answers to pick from or a box to write your own.": "Model se může uprostřed odpovědi zastavit a na něco se vás zeptat — s odpověďmi k výběru nebo s polem pro vlastní.",
        "Set things to run later, on their own — once, or on a repeating timetable. This spends model time with nobody at the keyboard, so it is a capability chosen on purpose rather than one everybody has.": "Nastavit věci, aby běžely později samy — jednou nebo podle opakovaného rozvrhu. Spotřebovává to čas modelu, aniž by někdo seděl u klávesnice, proto je to schopnost udělená záměrně, ne samozřejmost pro všechny.",
        "Dictate messages": "Diktovat zprávy",
        "Speak a message instead of typing it. Needs a transcription endpoint.": "Zprávu vyslovit místo psaní. Vyžaduje endpoint pro přepis.",
        "Play replies aloud": "Přehrávat odpovědi nahlas",
        "Have a reply read out. Needs a speech endpoint.": "Nechat si odpověď přečíst. Vyžaduje endpoint pro řeč.",
        "Use the library": "Používat knihovnu",
        "Remember things": "Pamatovat si věci",
        "Let a model record short facts about this user, shown to it on every turn.": "Model si může zaznamenávat krátká fakta o tomto uživateli, která vidí v každém kroku.",
        "Use and write skills": "Používat a psát dovednosti",
        "Let a model follow saved instructions, and write new ones. Every change is recorded and can be rolled back.": "Model se může řídit uloženými postupy a psát nové. Každá změna se zaznamená a dá se vrátit.",
        "Record memories": "Zaznamenávat do paměti",
        "Let a model add and forget short facts about this person. Without it, the memories it already has are still shown to it every turn.": "Model může přidávat a zapomínat krátká fakta o tomto člověku. Bez toho mu jsou již existující záznamy v paměti stále ukazovány v každém kroku.",
        "Write skills": "Psát dovednosti",
        "Let a model write new skills and change existing ones. Without it, it follows the skills that are there and cannot add to them — which is the setting for an instance whose skills are curated by hand.": "Model může psát nové dovednosti a měnit existující. Bez toho se řídí těmi, které existují, a nemůže přidávat — to je nastavení pro instanci, jejíž dovednosti se pečlivě vybírají ručně.",
        "Manage their own data groups": "Spravovat vlastní datové skupiny",
        "Make personal data groups, choose which of them each connection reads for this person, and move their own records between groups.": "Vytvářet osobní datové skupiny, volit, kterou z nich každé připojení pro tohoto člověka čte, a přesouvat vlastní záznamy mezi skupinami.",
        "Use the API": "Používat API",
        "Make API tokens and sign devices in (the LLeMbas CLI's /login): their own models through /v1, as themselves, counted in their usage.": "Vytvářet API tokeny a přihlašovat zařízení (/login v LLeMbas CLI): vlastní modely přes /v1, vlastním jménem a započítané do vlastní spotřeby.",
        "See who signed in, who changed what and which devices were signed in, across the instance.": "Vidět, kdo se přihlásil, kdo co změnil a která zařízení byla přihlášena, v celé instanci.",
        "Workspace": "Pracovní prostor",
        "Agent": "Agent",
        "API": "API",
        "Tools a model may use": "Nástroje, které smí model použít",
        "Agents, devices and the API": "Agenti, zařízení a API",
        "Scheduling and reports": "Plánování a zprávy",
        "Other people": "Jiní lidé",
        "Start new chats.": "Začínat nové konverzace.",
        "Delete your own chats.": "Mazat vlastní konverzace.",
        "Give a chat its own system prompt.": "Dát konverzaci vlastní systémový pokyn.",
        "Change temperature, top-p and the like for a chat.": "Měnit teplotu, top-p a podobně pro konverzaci.",
        "Switch a chat to another model.": "Přepnout konverzaci na jiný model.",
        "Attach images, PDFs and text files to a message.": "Přikládat ke zprávě obrázky, PDF a textové soubory.",
        "Look things up on the web while answering.": "Během odpovědi vyhledávat na webu.",
        "Read a web page from its address.": "Přečíst webovou stránku podle její adresy.",
        "Draw pictures in the conversation.": "Kreslit obrázky do konverzace.",
        "Call the HTTP tools an administrator has defined.": "Volat nástroje HTTP, které definoval správce.",
        "Use tools from the MCP servers an administrator has added.": "Používat nástroje ze serverů MCP, které přidal správce.",
        'Hand a self-contained task to a subagent.': 'Předat samostatný úkol podagentovi.',
        "Stop mid-reply and ask you a question.": "Zastavit se uprostřed odpovědi a na něco se vás zeptat.",
        "Start agent chats on a LLeMbas CLI you have linked.": "Začínat agentní konverzace na připojeném LLeMbas CLI.",
        "Open a shell on your linked device from an agent chat.": "Z agentní konverzace otevřít shell na připojeném zařízení.",
        "Make API tokens and sign the LLeMbas CLI in as you.": "Vytvářet API tokeny a přihlásit LLeMbas CLI vaším jménem.",
        "Set work to run later, once or on a timetable.": "Nastavit práci na později, jednou nebo podle rozvrhu.",
        "Speak a message instead of typing it.": "Zprávu vyslovit místo psaní.",
        "Have replies read aloud.": "Nechat si odpovědi číst nahlas.",
        "Let a model see what it remembers about you.": "Model smí vidět, co si o vás pamatuje.",
        "Let a model add and forget facts about you.": "Model smí přidávat a zapomínat fakta o vás.",
        "Let a model follow your saved skills.": "Model se smí řídit vašimi uloženými dovednostmi.",
        "Let a model write and change skills.": "Model smí psát a měnit dovednosti.",
        "Make your own data groups and choose what each connection reads.": "Vytvářet vlastní datové skupiny a volit, co které připojení čte.",
        "Read the instance's audit log.": "Číst záznam auditu instance.",
        "Everything is shown to you before it happens.": "Všechno vám ukáže dřív, než se to stane.",
        "Files are read and written freely; commands are shown to you first.": "Soubory čte a zapisuje volně; příkazy vám nejdřív ukáže.",
        "Nothing is shown to you first. Only for work you would do yourself.": "Nic vám předem neukáže. Jen na práci, kterou byste udělali i sami.",
        "Reads freely, changes nothing, and finishes by proposing a plan.": "Čte volně, nic nemění a skončí návrhem plánu.",
        "A terminal opens only on a linked LLeMbas CLI device.": "Terminál se otevře jen na připojeném zařízení s LLeMbas CLI.",
        "This instance already has as many terminals open as it allows. Close one, or ask an administrator to raise the limit.": "Na této instanci je už otevřeno tolik terminálů, kolik povoluje. Jeden zavřete, nebo požádejte správce o zvýšení limitu.",
        "No audio endpoint has been configured.": "Není nastavený žádný zvukový endpoint.",
        "The transcription endpoint returned no text.": "Endpoint pro přepis nevrátil žádný text.",
        "The endpoint returned a response that was not JSON.": "Endpoint vrátil odpověď, která není JSON.",
        "Waybread for the long road of thought.": "Lembas na dlouhou cestu myšlení.",
        "Speak friend and enter.": "Promluv, příteli, a vejdi.",
        "No road from here": "Odsud nevede cesta",
        "The Road goes ever on and on — but not without a connection.": "Cesta vede dál a dál — ale ne bez připojení.",
        "Speak friend and enter. This door is not yours to open.": "Promluv, příteli, a vejdi. Tyto dveře ale nejsou vaše, abyste je otevírali.",
        "Not all those who wander are lost. This page, however, is.": "Ne každý, kdo bloudí, je ztracen. Tato stránka ovšem ano.",
        "The Road goes ever on, but this stretch of it has washed out.": "Cesta vede stále dál, ale tento její úsek odplavila voda.",
        "This chat has no model selected.": "Tato konverzace nemá vybraný model.",
        "No enabled connection currently offers the model '%(model)s'. Pick another model for this chat.": "Model „%(model)s“ teď nenabízí žádné zapnuté připojení. Vyberte pro tuto konverzaci jiný model.",
        "This chat belongs to the data group %(chat_group)s, and its model is now in %(model_group)s, so it cannot be sent this chat's history. Pick a model in %(chat_group)s, or start a new chat.": "Tato konverzace patří do datové skupiny %(chat_group)s a její model je teď ve skupině %(model_group)s, takže mu nelze poslat její historii. Vyberte model ve skupině %(chat_group)s, nebo začněte novou konverzaci.",
        "The default group cannot be deleted.": "Výchozí skupinu nelze smazat.",
        "%(n)s %(label)s": "%(label)s: %(n)s",
        "The group still holds %(listed)s. Move them out first.": "Skupina ještě obsahuje %(listed)s. Nejdřív je přesuňte jinam.",
        "This account cannot run agent chats.": "Tento účet nemůže spouštět agentní konverzace.",
        "This instance serves the API only; agent chats are switched off.": "Tato instance slouží jen jako API; agentní konverzace jsou vypnuté.",
        "Agent chats are switched off on this instance.": "Agentní konverzace jsou na této instanci vypnuté.",
        "You no longer have permission to run agent chats.": "Už nemáte oprávnění spouštět agentní konverzace.",
        "This chat's device is no longer signed in as you.": "Zařízení této konverzace už není přihlášené za vás.",
        "Taking in what you just added…": "Zpracovává se, co jste právě doplnili…",
        "The device reported an error.": "Zařízení hlásí chybu.",
        "That image's dimensions are implausibly large.": "Rozměry tohoto obrázku jsou nepravděpodobně velké.",
        "That image could not be read. Is it corrupt?": "Tento obrázek nejde přečíst. Není poškozený?",
        "That file is not text, and is not a format LLeMbas can read.": "Tento soubor není text ani formát, který LLeMbas umí přečíst.",
        "That is not an image.": "Toto není obrázek.",
        "That file is empty.": "Tento soubor je prázdný.",
        "Files must be under %(mb)s MB.": "Soubory musí mít méně než %(mb)s MB.",
        "Something went wrong while generating this reply.": "Při psaní této odpovědi se něco pokazilo.",
        "Summarising earlier messages…": "Shrnují se starší zprávy…",
        "Your reply is ready.": "Vaše odpověď je hotová.",
        "Waiting for your answer…": "Čeká se na vaši odpověď…",
        "Waiting for your answers…": "Čeká se na vaše odpovědi…",
        "Waiting for you to allow %(tool)s…": "Čeká se, až povolíte %(tool)s…",
        "Waiting for you to allow %(n)s actions…": "Čeká se na vaše povolení, počet akcí: %(n)s…",
        "A memory cannot be empty.": "Záznam v paměti nemůže být prázdný.",
        "There are already %(n)s memories, which is the limit, so nothing was saved. Do not remove one to make room — you are not shown all of them and would be guessing. Say that the limit has been reached, and put this in a note instead.": "Záznamů v paměti je už %(n)s, což je limit, takže se nic neuložilo. Neodstraňuj žádný, abys udělal místo — nevidíš všechny a jen bys hádal. Řekni, že limit je dosažen, a zapiš to raději do poznámky.",
        "A reply is still being written in one of your chats. Stop it, or wait for it to finish, and try again.": "V jedné z vašich konverzací se ještě píše odpověď. Zastavte ji, nebo počkejte, až se dopíše, a zkuste to znovu.",
        "%(n)s replies are still being written in your chats. Stop them, or wait for them to finish, and try again.": "Odpovědi, které se ve vašich konverzacích ještě píšou: %(n)s. Zastavte je, nebo počkejte, až se dopíšou, a zkuste to znovu.",
        "Your schedule “%(title)s” is running right now. Try again when it has finished.": "Váš plán „%(title)s“ právě běží. Zkuste to znovu, až skončí.",
        "That does not describe a time anything could run at. Say when it should happen — a date and time, or how often.": "Tohle nepopisuje čas, kdy by se cokoli mohlo spustit. Řekněte, kdy se to má stát — datum a čas, nebo jak často.",
        "That schedule has no next run — its time has already passed.": "Tento plán nemá další běh — jeho čas už uplynul.",
        "You already have %(limit)s schedules, which is the most this instance allows. Remove one before adding another.": "Plánů už máte %(limit)s, což je nejvíc, kolik tato instance povoluje. Před přidáním dalšího jeden odstraňte.",
        "Start a session": "Nová relace",
        "Open a fresh conversation with nothing assumed.": "Čistá konverzace bez jakýchkoli předpokladů.",
        "What can you do?": "Co všechno umíš?",
        "Have the model say which tools, instructions and limits it has.": "Nechte model říct, jaké má nástroje, pokyny a omezení.",
        "Show me some code": "Ukaž mi nějaký kód",
        "See how the model writes, in a language of its own choosing.": "Podívejte se, jak model píše, v jazyce podle vlastního výběru.",
        "Tell me something": "Řekni mi něco",
        "A fact worth knowing, from a subject picked at random.": "Fakt, který stojí za to znát, z náhodně vybraného oboru.",
        "Fetching pages": "Načítání stránek",
        "Asking you questions": "Otázky pro vás",
        "Generating images": "Generování obrázků",
        "Scheduling work": "Plánování práce",
        'Sending subagents': 'Posílání podagentů',
        "Running commands": "Spouštění příkazů",
        "Updating in a moment — try again shortly.": "Za chvíli se aktualizuje — zkuste to za chvíli znovu.",
        "The backup before the update failed, so nothing was requested: %(error)s": "Záloha před aktualizací selhala, takže se o nic nežádalo: %(error)s",
        "The file was empty.": "Soubor byl prázdný.",
        "Images must be under %(mb)s MB.": "Obrázky musí mít méně než %(mb)s MB.",
        "That does not look like a PNG, JPEG, WEBP or GIF image.": "Tohle nevypadá jako obrázek PNG, JPEG, WEBP ani GIF.",
        "Switch to the light theme": "Přepnout na světlý vzhled",
        "Switch to the dark theme": "Přepnout na tmavý vzhled",
        "Copied": "Zkopírováno",
        "Upload failed.": "Nahrávání selhalo.",
        "Attach a web page": "Přiložit webovou stránku",
        "The page is fetched now and its text attached, so it will not change between writing this and sending it.": "Stránka se načte hned a přiloží se její text, takže se mezi psaním a odesláním nezmění.",
        "Fetch": "Načíst",
        "Close": "Zavřít",
        "Where this chat works on the device: its trusted places and anything in them. The device has the last word.": "Kde tato konverzace na zařízení pracuje: jeho důvěryhodná místa a cokoli v nich. Poslední slovo má zařízení.",
        "Where this chat starts, and what a relative path is measured from. You can walk anywhere the account can reach.": "Kde tato konverzace začíná a od čeho se počítá relativní cesta. Projít můžete kamkoli, kam účet dosáhne.",
        "Path": "Cesta",
        "Use this directory": "Použít tento adresář",
        "Could not reach that machine.": "Tento stroj se nepodařilo zastihnout.",
        "Already installed — you are using the installed app now.": "Už je nainstalovaná — právě používáte nainstalovanou aplikaci.",
        "This page is not a secure context, so the browser will not install it. That means plain http, or https with a certificate this device does not trust — a private or self-signed certificate has to be installed on the device before any browser will treat the site as secure.": "Tato stránka není zabezpečený kontext, takže ji prohlížeč nenainstaluje. To znamená obyčejné http nebo https s certifikátem, kterému toto zařízení nedůvěřuje — soukromý nebo vlastnoručně podepsaný certifikát je třeba nainstalovat do zařízení, než bude jakýkoli prohlížeč stránku považovat za zabezpečenou.",
        "The service worker could not be registered, so the browser will not offer an install. The usual cause is a certificate this device does not trust. The browser said: %(reason)s": "Service worker se nepodařilo zaregistrovat, takže prohlížeč instalaci nenabídne. Obvyklou příčinou je certifikát, kterému toto zařízení nedůvěřuje. Prohlížeč hlásí: %(reason)s",
        "This browser does not support installing. On iOS, use Share → Add to Home Screen.": "Tento prohlížeč instalaci nepodporuje. Na iOS použijte Sdílet → Přidat na plochu.",
        "Everything this end is ready and your browser has not offered an install. Some never do — Firefox and desktop Safari — and Chrome will not offer one twice for the same app.": "Na této straně je všechno připravené a váš prohlížeč instalaci nenabídl. Některé to nedělají nikdy — Firefox a Safari na počítači — a Chrome ji pro stejnou aplikaci dvakrát nenabídne.",
        "A new version is ready. Reload to use it.": "Nová verze je připravená. Pro její použití stránku znovu načtěte.",
        "Reload": "Načíst znovu",
        "Stop recording": "Zastavit nahrávání",
        "Transcription failed.": "Přepis selhal.",
        "Nothing was heard in that recording.": "V té nahrávce nebylo nic slyšet.",
        "The microphone needs HTTPS or localhost. This page is served over plain HTTP, so the browser will not grant it.": "Mikrofon potřebuje HTTPS nebo localhost. Tato stránka se poskytuje přes obyčejné HTTP, takže ho prohlížeč nepovolí.",
        "That reply could not be read out.": "Tuto odpověď se nepodařilo přečíst nahlas.",
        "Open the command menu": "Otevřít nabídku příkazů",
        "Send, from anywhere on the page": "Odeslat odkudkoli na stránce",
        "Dictate": "Diktovat",
        "Read the last reply aloud": "Přečíst nahlas poslední odpověď",
        "Sidebar": "Postranní panel",
        "↑ in an empty box": "↑ v prázdném poli",
        "Edit your last message": "Upravit poslední zprávu",
        "Close what is open, or stop the reply": "Zavřít, co je otevřené, nebo zastavit odpověď",
        "Copy and paste inside the terminal": "Kopírovat a vkládat v terminálu",
        "Commands and keyboard shortcuts": "Příkazy a klávesové zkratky",
        "Tokens and context used by this chat": "Tokeny a kontext, které tato konverzace spotřebovala",
        "Usage": "Spotřeba",
        "Could not read this chat's usage.": "Spotřebu této konverzace se nepodařilo načíst.",
        "How hard a reasoning model should think": "Jak usilovně má model uvažovat",
        "Approval mode: manual, edit, auto or plan": "Režim schvalování: manual, edit, auto nebo plan",
        "Modes: manual, edit, auto, plan.": "Režimy: manual, edit, auto, plan.",
        "“%(mode)s” is not a mode.": "„%(mode)s“ není režim.",
        "Mode set to %(mode)s.": "Režim nastaven na %(mode)s.",
        "Rename this chat": "Přejmenovat tuto konverzaci",
        "the new title": "nový název",
        "Give it a title: /title Something.": "Zadejte název: /title Něco.",
        "Renamed.": "Přejmenováno.",
        "Show or hide the terminal": "Zobrazit nebo skrýt terminál",
        "Show or hide the request inspector": "Zobrazit nebo skrýt inspektor požadavku",
        "Show or hide the sidebar": "Zobrazit nebo skrýt postranní panel",
        "Draw a picture": "Nakreslit obrázek",
        "what to draw": "co nakreslit",
        "Say what to draw: /image a red bicycle in the rain.": "Řekněte, co nakreslit: /image červené kolo v dešti.",
        "Could not start the image.": "Obrázek se nepodařilo začít.",
        "Start a new chat": "Začít novou konverzaci",
        "Start a temporary chat that saves nothing": "Začít dočasnou konverzaci, která nic neukládá",
        "Carry on from where the reply stopped": "Pokračovat tam, kde odpověď skončila",
        "There is no reply to continue yet.": "Zatím není odpověď, ve které by šlo pokračovat.",
        "Stop the reply being written": "Zastavit psanou odpověď",
        "Nothing is being written.": "Nic se právě nepíše.",
        "Your devices: the LLeMbas CLI signed in as you": "Vaše zařízení: LLeMbas CLI přihlášené za vás",
        "Your scheduled tasks": "Vaše naplánované úlohy",
        "Effort set to %(level)s.": "Náročnost nastavena na %(level)s.",
        "Already summarising.": "Shrnutí už probíhá.",
        "Summarise everything before the last reply? The messages stay in the transcript; they just stop being sent to the model.": "Shrnout všechno před poslední odpovědí? Zprávy v záznamu zůstanou; jen se přestanou posílat modelu.",
        "Compact this chat": "Shrnout tuto konverzaci",
        "Summarising the earlier messages…": "Shrnují se starší zprávy…",
        "Could not compact.": "Shrnutí se nepodařilo.",
        "Could not compact this chat.": "Tuto konverzaci se nepodařilo shrnout.",
        "No command called “%(name)s”. It will be sent as a message.": "Příkaz „%(name)s“ neexistuje. Odešle se jako zpráva.",
        "Commands": "Příkazy",
        "Commands and shortcuts": "Příkazy a zkratky",
        "Keyboard": "Klávesnice",
        "A message that starts with a slash but is not a command is sent as written. Type <span class='mono'>//</span> to start one with a literal slash.": "Zpráva, která začíná lomítkem, ale není příkazem, se odešle tak, jak je napsaná. Napište <span class='mono'>//</span>, pokud má začínat doslovným lomítkem.",
        "↑↓ choose · Tab complete · Enter run · Esc dismiss": "↑↓ výběr · Tab doplnit · Enter spustit · Esc zavřít",
        "↑↓ choose · Enter attach · Esc dismiss": "↑↓ výběr · Enter přiložit · Esc zavřít",
        "Esc dismiss": "Esc zavřít",
        "Could not attach that.": "Toto se nepodařilo přiložit.",
        "Choose a connection above, and this panel will open a shell on it.": "Vyberte výše připojení a tento panel na něm otevře shell.",
        "Could not connect. If this instance is behind a proxy, it may not be passing WebSocket upgrades through.": "Nepodařilo se připojit. Pokud je tato instance za proxy, možná nepropouští přechody na WebSocket.",
        "Connected. This shell is also open in another tab, and they share a size.": "Připojeno. Tento shell je otevřený i na jiné kartě a sdílejí velikost.",
        "Connected.": "Připojeno.",
        "Reconnecting…": "Znovu se připojuje…",
        "The terminal could not be loaded.": "Terminál se nepodařilo načíst.",
        "This shell did not load the LLeMbas command markers, so there is no way to tell where the output of one command ends.": "Tento shell nenačetl značky příkazů LLeMbas, takže se nedá zjistit, kde končí výstup jednoho příkazu.",
        "Commands are no longer attached automatically.": "Příkazy se už nepřikládají automaticky.",
        "Every command you run will be put into the message box.": "Každý příkaz, který spustíte, se vloží do pole zprávy.",
        "Every command you run will be sent as a message on its own.": "Každý příkaz, který spustíte, se odešle jako samostatná zpráva.",
        "Nothing to send: select some output first.": "Není co odeslat: nejdřív označte část výstupu.",
        "Copied the last of the screen, as it appeared. This shell does not mark where commands begin.": "Zkopírován konec obrazovky, tak jak vypadal. Tento shell neoznačuje, kde příkazy začínají.",
        "Copied.": "Zkopírováno.",
        "Value": "Hodnota",
        "OK": "OK",
        "Model switched to %(model)s": "Model přepnut na %(model)s",
        "%(n)s new arrivals": "Nové položky: %(n)s",
        "New message": "Nová zpráva",
        "Reply ready in “%(title)s”": "Odpověď je hotová v „%(title)s“",
        "This browser has no notifications to offer.": "Tento prohlížeč upozornění nenabízí.",
        "Notifications are blocked for this site in your browser's own settings, which is the only place that can be undone.": "Upozornění jsou pro tuto stránku zablokovaná v nastavení samotného prohlížeče a jen tam se to dá zrušit.",
        "Left off — nothing was changed.": "Ponecháno vypnuté — nic se nezměnilo.",
        "Notifications on, including while LLeMbas is closed.": "Upozornění jsou zapnutá, i když je LLeMbas zavřený.",
        "Notifications on while LLeMbas is open.": "Upozornění jsou zapnutá, dokud je LLeMbas otevřený.",
        "Let LLeMbas tell you when a reply, a report or a scheduled run arrives while you are looking at something else?": "Má vám LLeMbas dát vědět, když přijde odpověď, zpráva nebo naplánovaný běh, zatímco se díváte jinam?",
        "Turn on": "Zapnout",
        "Not now": "Teď ne",
        "Turn off notifications": "Vypnout upozornění",
        "Blocked for this site in your browser's settings, which is the only place that can be undone.": "Pro tuto stránku zablokováno v nastavení prohlížeče a jen tam se to dá zrušit.",
        "On in this browser. Nothing is shown while you are looking at the page.": "V tomto prohlížeči zapnuto. Dokud se díváte na stránku, nic se nezobrazí.",
        "Off in this browser.": "V tomto prohlížeči vypnuto.",
        "Stop generating": "Zastavit generování",
        "Send — it waits for its turn": "Odeslat — počká, až přijde na řadu",
        "Sent now, taken in at the reply's next step or after it": "Odešle se hned a odpověď si to převezme v dalším kroku nebo po něm",
        "the connection's own default": "vlastní výchozí nastavení připojení",
        "Choose a connection first — there is nothing to browse without one.": "Nejdřív vyberte připojení — bez něj není co procházet.",
    }
)

# --- 2.2.0: Anthropic connections and provider names -------------------------------------------
MESSAGES.update(
    {
        "Provider name": "Název poskytovatele",
        "Type": "Typ",
        "How clients such as the LLeMbas CLI name this connection's models: <code>provider/model</code>, for example <code>llama/bonsai</code>. Lowercase letters, digits and hyphens, unique among connections.": "Podle něj klienti jako LLeMbas CLI pojmenovávají modely tohoto připojení: <code>provider/model</code>, například <code>llama/bonsai</code>. Malá písmena, číslice a pomlčky, mezi připojeními jedinečný.",
        "llama": "llama",
        "A provider name is 1 to 32 lowercase letters, digits and hyphens, and starts with a letter or a digit.": "Název poskytovatele tvoří 1 až 32 malých písmen, číslic a pomlček a začíná písmenem nebo číslicí.",
        "The connection “%(name)s” already uses the provider name “%(provider)s”.": "Připojení „%(name)s“ už používá název poskytovatele „%(provider)s“.",
    }
)

# --- 2.3.0: sidebar and search -------------------------------------------
MESSAGES.update(
    {
        "Which sessions to show on %(device)s": "Které relace zobrazit na zařízení %(device)s",
        "All sessions": "Všechny relace",
        "Active sessions": "Aktivní relace",
        "Archived sessions": "Archivované relace",
        "No archived sessions.": "Žádné archivované relace.",
        "No active sessions.": "Žádné aktivní relace.",
        "Search…": "Hledat…",
        "What to search": "Co hledat",
        "Chats & agent sessions": "Konverzace a agentní relace",
        "Type a word or a phrase to search everything you have here.": "Napište slovo nebo frázi a prohledá se vše, co tu máte.",
        "Show all": "Zobrazit vše",
        "archived": "archivovaná",
        "Nothing matches “%(q)s”.": "Výrazu „%(q)s“ nic neodpovídá.",
    }
)

# --- 2.3.0: settings window and composer ---------------------------------
MESSAGES.update(
    {
        "Open as a page": "Otevřít jako stránku",
    }
)

# --- 2.4.0: credits worth money, every AI service over the API, the phone folder menu ---
MESSAGES.update(
    {
        "More for the folder %(name)s": "Další pro složku %(name)s",
        "Price": "Cena",
        "Chat models answer through the API's chat completions; embedding models only through its embeddings. A model saved before this existed answers both until it is set.": "Konverzační modely odpovídají přes chat completions v API, modely embeddingů jen přes jeho embeddings. Model uložený před zavedením tohoto nastavení odpovídá na obojí, dokud se nenastaví.",
        "Cost": "Náklady",
    }
)

# --- 1.1: the agent's directory, picked from the ones already used ---------------
MESSAGES.update(
    {
        "Choose a directory": "Vyberte adresář",
        "Recent directories": "Nedávné adresáře",
        "Browse…": "Procházet…",
        "Choose the directory this agent works in before sending.": "Před odesláním vyberte adresář, ve kterém bude agent pracovat.",
    }
)

MESSAGES.update(
    {
        "Local": "Místní",
        "This computer (%(host)s)": "Tento počítač (%(host)s)",
        "This computer allows no folders yet. Add one in LLeMbas Desktop, or run <code>%(command)s</code>.": "Tento počítač zatím nepovoluje žádnou složku. Přidejte ji v LLeMbas Desktop, nebo spusťte <code>%(command)s</code>.",
        "This device allows no folders yet. Add one there in LLeMbas Desktop, or run <code>%(command)s</code> on it.": "Toto zařízení zatím nepovoluje žádnou složku. Přidejte ji tam v LLeMbas Desktop, nebo na něm spusťte <code>%(command)s</code>.",
    }
)

# --- 1.3: the plan in every chat, and Plan mode for a chat --------------------
MESSAGES.update(
    {
        "An older override, saved for <code>%(key)s</code> before it became part of this fragment — review it: it is no longer sent.": "Starší úprava, uložená pro <code>%(key)s</code> dřív, než se stal součástí tohoto fragmentu — zkontrolujte ji: už se neodesílá.",
        "Mode": "Režim",
        "Answers and acts as usual.": "Odpovídá a jedná jako obvykle.",
        "Normal": "Běžný",
        "Approving ends Plan mode: the model carries the plan out in this reply, keeping it current above the message box.": "Schválením končí režim Plan: model plán provede v této odpovědi a průběžně ho aktualizuje nad polem pro zprávu.",
        "Carry out this plan? The model works through it in order, and the plan stays above the message box while it does.": "Provést tento plán? Model ho projde po pořádku a plán zůstane nad polem pro zprávu, dokud na něm pracuje.",
        "Show the whole plan": "Zobrazit celý plán",
        "This chat has no plan.": "Tato konverzace nemá žádný plán.",
        "Waiting for you to look at the plan…": "Čeká se, až se podíváte na plán…",
        "Ask it something back": "Zeptat se na něco zpět",
        "Your question for the model…": "Vaše otázka pro model…",
        "Keeping a plan": "Vedení plánu",
    }
)

# --- 1.6.0: background jobs, the helper panel, the subagent preamble ---
MESSAGES["A reply can hand a self-contained piece of work to a second model that runs on its own and reports back — several at once, which is what makes research fan out instead of queueing, and in the background, so the reply carries on and is told when the subagent is done. There are two kinds: explore, which reads and searches only, and general, which may also change things the chat itself may change. An agent chat's subagents run on its linked device instead, under the device's own limits."] = 'Odpověď může samostatný kus práce předat druhému modelu, který běží sám a ozve se — i více najednou, a právě proto se výzkum rozvětví, místo aby stál ve frontě; a také na pozadí, takže odpověď pokračuje a dozví se, až podagent skončí. Jsou dva druhy: explore, který jen čte a vyhledává, a general, který smí měnit i to, co smí měnit samotná konverzace. Podagenti agentní konverzace běží místo toho na připojeném zařízení, v jeho vlastních limitech.'
MESSAGES['%(job)s asks:'] = '%(job)s se ptá:'
MESSAGES['Subagent'] = 'Podagent'
MESSAGES['Close the subagent panel'] = 'Zavřít panel podagenta'
MESSAGES['Open a subagent from the strip above the composer to follow it here.'] = 'Otevřete podagenta z lišty nad polem zprávy a sledujte ho tady.'
MESSAGES['subagent'] = 'podagent'
MESSAGES['Stop'] = 'Zastavit'
MESSAGES['A message to the subagent'] = 'Zpráva pro podagenta'
MESSAGES['Message the subagent — it reads it at its next step; a finished one is started again with it'] = 'Napište podagentovi — přečte si to v dalším kroku; skončený se s tím spustí znovu'
MESSAGES['From the main agent'] = 'Od hlavního agenta'
MESSAGES['The task'] = 'Úloha'
MESSAGES['Working…'] = 'Pracuje…'
MESSAGES['Background jobs'] = 'Úlohy na pozadí'
MESSAGES['Running for %(time)s'] = 'Běží %(time)s'
MESSAGES['Follow this subagent'] = 'Sledovat tohoto podagenta'
MESSAGES['Follow this subagent and message it'] = 'Sledovat tohoto podagenta a psát mu'
MESSAGES['Stop %(job)s'] = 'Zastavit %(job)s'
MESSAGES['Stop this job'] = 'Zastavit tuto úlohu'
MESSAGES['Scheduled run'] = 'Plánovaný běh'
MESSAGES['The device did not answer in time.'] = 'Zařízení neodpovědělo včas.'
MESSAGES['Not done: %(error)s'] = 'Neprovedeno: %(error)s'
MESSAGES['That job is not here any more.'] = 'Tato úloha tu už není.'
MESSAGES['Write something to send.'] = 'Napište něco k odeslání.'
MESSAGES["That subagent's conversation is gone, so it cannot be messaged."] = 'Konverzace tohoto podagenta je pryč, takže mu nelze psát.'
MESSAGES['running'] = 'běží'
MESSAGES['done'] = 'hotovo'
MESSAGES['lost'] = 'ztracená'

# The app's door (/api/v2) and its notifications.
MESSAGES['Read and write your chats, as the web interface does'] = 'Číst a zapisovat vaše chaty, jako to dělá webové rozhraní'
MESSAGES['A reply is waiting'] = 'Odpověď čeká'
MESSAGES['A reply is waiting for your answer.'] = 'Odpověď čeká na vaši reakci.'
MESSAGES['That push address cannot be used: it must be https and reachable from here.'] = 'Tuto adresu pro oznámení nelze použít: musí být https a dosažitelná odsud.'

# Stopping a reply, and why the microphone did not open.
MESSAGES['Stopping…'] = 'Zastavuje se…'
MESSAGES['The reply could not be stopped. Try again.'] = 'Odpověď se nepodařilo zastavit. Zkuste to znovu.'
MESSAGES["Microphone access was refused. Allow it for this site in the browser's address bar or site settings, then try again."] = 'Přístup k mikrofonu byl odmítnut. Povolte ho pro tento web v adresním řádku prohlížeče nebo v nastavení webu a zkuste to znovu.'
MESSAGES['No microphone was found. Connect one, or check that the system can see it, then try again.'] = 'Nebyl nalezen žádný mikrofon. Připojte ho nebo ověřte, že ho systém vidí, a zkuste to znovu.'
MESSAGES['The microphone is in use by another application, or the system would not let the browser open it.'] = 'Mikrofon používá jiná aplikace, nebo systém prohlížeči nedovolil jej otevřít.'
MESSAGES['The microphone could not be opened (%(error)s).'] = 'Mikrofon se nepodařilo otevřít (%(error)s).'
MESSAGES['Move to folder'] = 'Přesunout do složky'
MESSAGES['Move'] = 'Přesunout'
MESSAGES['No folder'] = 'Bez složky'
MESSAGES['Order saved.'] = 'Pořadí uloženo.'
MESSAGES['Move %(name)s: drag, or use the arrow keys'] = 'Přesunout %(name)s: přetáhněte, nebo použijte šipky'
MESSAGES['Drag to put in order'] = 'Přetažením seřadíte'
MESSAGES['That did not work.'] = 'To se nepovedlo.'
MESSAGES['That file is not here any more.'] = 'Ten soubor už tu není.'
MESSAGES['That is not a path.'] = 'To není cesta.'
MESSAGES['That did not work: %(reason)s'] = 'To se nepovedlo: %(reason)s'
MESSAGES['Uploaded.'] = 'Nahráno.'
MESSAGES['Nothing was uploaded.'] = 'Nic se nenahrálo.'
MESSAGES['A folder needs a name without a slash.'] = 'Složka potřebuje název bez lomítka.'
MESSAGES['Folder made.'] = 'Složka vytvořena.'
MESSAGES['A name cannot be empty or hold a slash.'] = 'Název nesmí být prázdný ani obsahovat lomítko.'
MESSAGES['Moved.'] = 'Přesunuto.'
MESSAGES['Moved to the trash.'] = 'Přesunuto do koše.'
MESSAGES['Restored.'] = 'Obnoveno.'
MESSAGES['That version is the current one again.'] = 'Tato verze je znovu aktuální.'
MESSAGES['This file changed since you opened it. Reload it, or save anyway.'] = 'Soubor se od otevření změnil. Načtěte ho znovu, nebo přesto uložte.'
MESSAGES['The files are back as they were.'] = 'Soubory jsou zpět, jak byly.'
MESSAGES['Nothing to put back.'] = 'Není co vracet.'
MESSAGES['No access'] = 'Bez přístupu'
MESSAGES['Read only'] = 'Jen čtení'
MESSAGES['Read and write'] = 'Čtení a zápis'
MESSAGES['Read, write and commit'] = 'Čtení, zápis a commit'
MESSAGES['That data group no longer exists.'] = 'Tato datová skupina už neexistuje.'
MESSAGES['What this chat may reach'] = 'K čemu tato konverzace smí'
MESSAGES['Tick what the chat may use, and how. Everything below a ticked folder comes with it unless you tick it differently. The chat never gets more than you have yourself, or more than its data group allows.'] = 'Zaškrtněte, co konverzace smí používat a jak. Vše pod zaškrtnutou složkou platí s ní, pokud to nezaškrtnete jinak. Konverzace nikdy nedostane víc, než máte sami, ani víc, než dovolí její datová skupina.'
MESSAGES["Back to the data group's preset."] = 'Zpět na předvolbu datové skupiny.'
MESSAGES['What a new chat in %(name)s starts with'] = 'S čím začíná nová konverzace v %(name)s'
MESSAGES['A new chat in this data group may reach what is ticked here, until somebody changes it for their chat. Nothing ticked means everything its person has.'] = 'Nová konverzace v této datové skupině smí k tomu, co je zde zaškrtnuto, dokud to někdo pro svou konverzaci nezmění. Nic nezaškrtnuto znamená vše, co má její člověk.'
MESSAGES['The most any chat in %(name)s may reach'] = 'Nejvíc, k čemu smí kterákoli konverzace v %(name)s'
MESSAGES['A ceiling: no chat in this data group goes above what is ticked here, whatever it is granted. Nothing ticked means no ceiling.'] = 'Strop: žádná konverzace v této datové skupině nepřekročí, co je zde zaškrtnuto, ať dostane cokoli. Nic nezaškrtnuto znamená žádný strop.'
MESSAGES['Where you are'] = 'Kde jste'
MESSAGES['All files'] = 'Všechny soubory'
MESSAGES['Files'] = 'Soubory'
MESSAGES['%(n)s B'] = '%(n)s B'
MESSAGES['%(n)s KB'] = '%(n)s KB'
MESSAGES['%(n)s MB'] = '%(n)s MB'
MESSAGES['This chat has not changed any file that is still as it left it.'] = 'Tato konverzace nezměnila žádný soubor, který by byl stále tak, jak ho zanechala.'
MESSAGES['Undoing puts these files back as they were before this chat changed them. Each is a new version, so this can be undone too.'] = 'Vrácení obnoví tyto soubory do stavu před změnou touto konverzací. Každý je nová verze, takže i to lze vrátit.'
MESSAGES['restored'] = 'obnoví se'
MESSAGES['moved to the trash'] = 'do koše'
MESSAGES['changed since by someone else'] = 'mezitím změnil někdo jiný'
MESSAGES['Undo these changes'] = 'Vrátit tyto změny'
MESSAGES['an older version'] = 'starší verze'
MESSAGES['Open in Files'] = 'Otevřít v Souborech'
MESSAGES['Download'] = 'Stáhnout'
MESSAGES['The page in %(name)s, sealed off from this application'] = 'Stránka v %(name)s, oddělená od této aplikace'
MESSAGES['This file is too large to show here.'] = 'Soubor je příliš velký, aby se zde zobrazil.'
MESSAGES['This is not a text file, so it is not shown here.'] = 'Toto není textový soubor, proto se zde nezobrazuje.'
MESSAGES['Contents of %(name)s'] = 'Obsah %(name)s'
MESSAGES['Not here'] = 'Tady není'
MESSAGES['Back to all files'] = 'Zpět na všechny soubory'
MESSAGES['What should the folder be called?'] = 'Jak se má složka jmenovat?'
MESSAGES['Upload'] = 'Nahrát'
MESSAGES['Trash'] = 'Koš'
MESSAGES['Folders'] = 'Složky'
MESSAGES['Contents'] = 'Obsah'
MESSAGES['Nothing here yet. Not even a hobbit hole.'] = 'Zatím tu nic není. Ani hobití nora.'
MESSAGES['Size'] = 'Velikost'
MESSAGES['Changed'] = 'Změněno'
MESSAGES['Actions'] = 'Akce'
MESSAGES['read-only'] = 'jen ke čtení'
MESSAGES['mount'] = 'připojení'
MESSAGES['More for %(name)s'] = 'Další pro %(name)s'
MESSAGES['Open'] = 'Otevřít'
MESSAGES['New name'] = 'Nový název'
MESSAGES['Rename'] = 'Přejmenovat'
MESSAGES['Move “%(name)s” to the trash? It can be restored from there.'] = 'Přesunout „%(name)s“ do koše? Odtamtud ho lze obnovit.'
MESSAGES['Move to the trash'] = 'Přesunout do koše'
MESSAGES['The trash is empty.'] = 'Koš je prázdný.'
MESSAGES["Undo this chat's changes"] = 'Vrátit změny této konverzace'
MESSAGES['Versions'] = 'Verze'
MESSAGES['by a chat'] = 'od konverzace'
MESSAGES['Make this version the current one? The current one stays in the list.'] = 'Udělat z této verze aktuální? Ta současná zůstane v seznamu.'
MESSAGES['Restore this version'] = 'Obnovit tuto verzi'
MESSAGES['current'] = 'aktuální'
MESSAGES['Give %(path)s a level of its own'] = 'Dát %(path)s vlastní úroveň'
MESSAGES['Show what is in %(path)s'] = 'Zobrazit obsah %(path)s'
MESSAGES['Passage: not listed or readable; what is ticked inside is reached by its full path.'] = 'Průchod: nevypisuje se ani nečte; k zaškrtnutému uvnitř se dostanete jen celou cestou.'
MESSAGES['As above: %(level)s'] = 'Jako výše: %(level)s'
MESSAGES['Level for %(path)s'] = 'Úroveň pro %(path)s'
MESSAGES['Access'] = 'Přístup'
MESSAGES['Which rules'] = 'Která pravidla'
MESSAGES['Preset'] = 'Předvolba'
MESSAGES['Ceiling'] = 'Strop'
MESSAGES["These are this chat's own grants."] = 'Toto jsou vlastní oprávnění této konverzace.'
MESSAGES["This chat uses its data group's preset. Saving here gives it grants of its own."] = 'Tato konverzace používá předvolbu své datové skupiny. Uložením zde dostane vlastní oprávnění.'
MESSAGES['Another path'] = 'Jiná cesta'
MESSAGES['For a path not in the tree above.'] = 'Pro cestu, která ve stromu výše není.'
MESSAGES['Level'] = 'Úroveň'
MESSAGES["Use the data group's preset"] = 'Použít předvolbu datové skupiny'
MESSAGES['Saving…'] = 'Ukládá se…'
MESSAGES['Not saved: the server could not be reached.'] = 'Neuloženo: server je nedostupný.'
MESSAGES['Changed meanwhile'] = 'Mezitím změněno'
MESSAGES['Save anyway'] = 'Přesto uložit'
MESSAGES['Not saved yet'] = 'Zatím neuloženo'
MESSAGES['What it may reach'] = 'K čemu smí'
MESSAGES['Undo its file changes'] = 'Vrátit jeho změny souborů'
MESSAGES['Files a chat may reach'] = 'Soubory, ke kterým konverzace smí'
MESSAGES['The preset is what a new chat in this group may reach until its person changes it; the ceiling is the most any chat in it ever may.'] = 'Předvolba je to, k čemu smí nová konverzace v této skupině, dokud to její člověk nezmění; strop je nejvíc, k čemu kdy smí kterákoli konverzace v ní.'
MESSAGES['%(failed)s did not answer (%(reason)s), so %(answered)s answered instead.'] = '%(failed)s neodpověděl (%(reason)s), a tak místo něj odpověděl %(answered)s.'
MESSAGES['%(ms)s ms'] = '%(ms)s ms'
MESSAGES['%(name)s: balance read.'] = '%(name)s: zůstatek načten.'
MESSAGES['Add a fallback model'] = 'Přidat záložní model'
MESSAGES['Add a fallback model…'] = 'Přidat záložní model…'
MESSAGES['An admin key from the provider, used only to read what the account has spent. Never used for a reply; a reply never fails on it.'] = 'Administrátorský klíč od poskytovatele, použitý jen ke čtení toho, kolik účet utratil. Nikdy se nepoužije pro odpověď a odpověď kvůli němu nikdy neselže.'
MESSAGES['Answering'] = 'Odpovídá'
MESSAGES['Answering with an error'] = 'Odpovídá chybou'
MESSAGES['As detected'] = 'Podle zjištění'
MESSAGES['As the provider reported it at %(when)s UTC.'] = 'Jak to poskytovatel uvedl v %(when)s UTC.'
MESSAGES['Balance at the provider'] = 'Zůstatek u poskytovatele'
MESSAGES['Billing key (optional)'] = 'Klíč pro vyúčtování (nepovinný)'
MESSAGES['Check balance'] = 'Zjistit zůstatek'
MESSAGES['Default currency'] = 'Výchozí měna'
MESSAGES['Detect'] = 'Zjistit'
MESSAGES['Detected: no'] = 'Zjištěno: ne'
MESSAGES['Detected: yes'] = 'Zjištěno: ano'
MESSAGES['Fallback models'] = 'Záložní modely'
MESSAGES['Found:'] = 'Nalezeno:'
MESSAGES['Loading a model'] = 'Načítá model'
MESSAGES['No'] = 'Ne'
MESSAGES['Not checked yet'] = 'Zatím nezkontrolováno'
MESSAGES['Not detected'] = 'Nezjištěno'
MESSAGES['Not read yet.'] = 'Zatím nenačteno.'
MESSAGES['Nothing at that address answered like a model server.'] = 'Na té adrese neodpovídá nic jako server modelů.'
MESSAGES['Nothing reported.'] = 'Nic neuvedeno.'
MESSAGES['OpenAI-compatible (llama.cpp, llama-swap, vLLM, Ollama, LM Studio)'] = 'Kompatibilní s OpenAI (llama.cpp, llama-swap, vLLM, Ollama, LM Studio)'
MESSAGES["OpenRouter's answer had no credits in it."] = 'Odpověď OpenRouteru neobsahovala žádný kredit.'
MESSAGES['Spent at the provider, last 30 days'] = 'Utraceno u poskytovatele za posledních 30 dní'
MESSAGES['The address could not be asked.'] = 'Na adresu se nepodařilo zeptat.'
MESSAGES['The endpoint says %(n)s tokens (%(source)s). A number typed here wins over it; empty follows the endpoint.'] = 'Endpoint uvádí %(n)s tokenů (%(source)s). Číslo zadané zde má přednost; prázdné se řídí endpointem.'
MESSAGES['The key was refused for this.'] = 'Klíč byl pro tohle odmítnut.'
MESSAGES['The provider did not answer with a balance.'] = 'Poskytovatel neodpověděl zůstatkem.'
MESSAGES["The provider's own figure. A reply's cost here is this instance's estimate from the model's prices, or the provider's when it reports one."] = 'Vlastní číslo poskytovatele. Cena odpovědi je zde odhad této instance podle cen modelu, nebo cena poskytovatele, pokud ji uvádí.'
MESSAGES['This needs an admin key from the provider (the billing key).'] = 'Na tohle je potřeba administrátorský klíč od poskytovatele (klíč pro vyúčtování).'
MESSAGES['This provider has no balance to read.'] = 'Tento poskytovatel nemá zůstatek, který by šlo načíst.'
MESSAGES['Time to answer the last check'] = 'Doba odpovědi při poslední kontrole'
MESSAGES["Tried in order when this model's connection cannot be reached, times out or answers with a server error, before anything of the reply was written — never on Stop or on a refused request. A reply from a fallback says which model answered, and keeps its cost. Only models in the same data group are tried. None listed: a failed reply fails, as it always has."] = 'Zkoušejí se popořadě, když připojení tohoto modelu není dostupné, vyprší mu čas nebo odpoví chybou serveru, dřív než se z odpovědi cokoli napsalo — nikdy po Zastavit ani u odmítnutého požadavku. Odpověď ze záložního modelu řekne, který model odpověděl, a nese jeho cenu. Zkoušejí se jen modely ze stejné datové skupiny. Žádný v seznamu: neúspěšná odpověď selže jako dosud.'
MESSAGES['Unreachable'] = 'Nedostupné'
MESSAGES["What a new connection starts in, and what speech and picture prices are typed in. Each connection has its own currency for its models' prices (Connections). A reply keeps the currency it was priced in."] = 'Měna, ve které začíná nové připojení a ve které se zadávají ceny řeči a obrázků. Každé připojení má pro ceny svých modelů vlastní měnu (Připojení). Odpověď si ponechá měnu, ve které byla oceněna.'
MESSAGES["What this connection's model prices are typed in, and what a reply on one of them costs in."] = 'V čem se zadávají ceny modelů tohoto připojení a v čem stojí odpověď na jednom z nich.'
MESSAGES['What this model can do. <strong>reasoning</strong> shows the thinking block, <strong>vision</strong> lets images be sent, and <strong>tools</strong> is whether a tool list may be sent at all — turn it on for a model that does not support tool calling and every one of its replies fails. <strong>embeddings</strong> is the odd one out: it says this is not a chat model at all, but one that turns text into vectors, and it is what <a href="/admin/extraction">Extraction</a> picks from.'] = 'Co tento model umí. <strong>reasoning</strong> zobrazí blok uvažování, <strong>vision</strong> dovolí posílat obrázky a <strong>tools</strong> určuje, zda se vůbec smí poslat seznam nástrojů — zapněte to u modelu, který volání nástrojů nepodporuje, a každá jeho odpověď selže. <strong>embeddings</strong> je výjimka: říká, že nejde o model pro chat, ale o model, který převádí text na vektory, a právě z nich vybírá <a href="/admin/extraction">Extrakce</a>.'
MESSAGES['Where the endpoint says (llama.cpp, Ollama, LM Studio, OpenRouter and others do), it is filled in on every refresh; what you choose here always wins.'] = 'Kde to endpoint uvádí (llama.cpp, Ollama, LM Studio, OpenRouter a další), doplní se to při každém obnovení; co zvolíte zde, má vždy přednost.'
MESSAGES["With or without the trailing <code>/v1</code> — both are accepted. Empty takes the type's own address."] = 'S koncovým <code>/v1</code> i bez něj — obojí se přijme. Prázdné pole vezme vlastní adresu typu.'
MESSAGES['Yes'] = 'Ano'
MESSAGES['loading %(model)s'] = 'načítá %(model)s'
MESSAGES['Invites'] = 'Pozvánky'
MESSAGES['The search index'] = 'Vyhledávací index'
MESSAGES['Files and chats are indexed as they change. A rebuild reads everything again — after changing the embedding model, or when a search misses something it should find.'] = 'Soubory a konverzace se indexují, jak se mění. Přestavba vše přečte znovu — po změně embedding modelu, nebo když hledání nenajde, co by mělo.'
MESSAGES['Waiting'] = 'Čeká'
MESSAGES['Failed'] = 'Selhalo'
MESSAGES['Pieces'] = 'Části'
MESSAGES['With a vector'] = 'S vektorem'
MESSAGES['The indexer is running.'] = 'Indexer běží.'
MESSAGES['The indexer is not running.'] = 'Indexer neběží.'
MESSAGES['Search by meaning is not available on this server (sqlite-vec is not installed); keywords still work.'] = 'Hledání podle významu není na tomto serveru dostupné (sqlite-vec není nainstalován); klíčová slova fungují dál.'
MESSAGES['Last error: %(error)s'] = 'Poslední chyba: %(error)s'
MESSAGES['The index could not be read.'] = 'Index se nepodařilo přečíst.'
MESSAGES['Rebuild the index'] = 'Přestavět index'
MESSAGES['Logo'] = 'Logo'
MESSAGES["Shown where the instance's name is: the sidebar, the sign-in page, the empty pages. A PNG, JPEG or WebP of at most 512 KB, square looks best. The themes stay as they are."] = 'Zobrazuje se tam, kde je název instance: v postranním panelu, na přihlašovací stránce, na prázdných stránkách. PNG, JPEG nebo WebP do 512 KB, nejlépe čtvercové. Motivy zůstávají, jak jsou.'
MESSAGES['The current logo'] = 'Současné logo'
MESSAGES['Logo image'] = 'Obrázek loga'
MESSAGES['Use the LLeMbas mark'] = 'Použít znak LLeMbas'
MESSAGES['Python in the browser'] = 'Python v prohlížeči'
MESSAGES['Offer the python tool in chats'] = 'Nabízet v konverzacích nástroj python'
MESSAGES["Code runs in the person's own browser (Pyodide), never on this server, with only the files the chat hands it, and only while a page of that chat is open."] = 'Kód běží v prohlížeči daného člověka (Pyodide), nikdy na tomto serveru, jen se soubory, které mu konverzace předá, a jen dokud je stránka té konverzace otevřená.'
MESSAGES['Notifications when LLeMbas is closed'] = 'Oznámení, když je LLeMbas zavřený'
MESSAGES['Allow Web Push'] = 'Povolit Web Push'
MESSAGES["A browser's push goes through its maker's relay — Google's, Mozilla's or Apple's — so they learn that this server sent something, and when. What is sent says only that something is waiting, never what. Off, people still get notified while a LLeMbas page is open, and the apps are not affected."] = 'Push z prohlížeče jde přes službu jeho výrobce — Google, Mozilla nebo Apple — takže se dozví, že tento server něco poslal, a kdy. Odeslaná zpráva říká jen, že něco čeká, nikdy co. Vypnuto: lidé dostávají oznámení, dokud je otevřená stránka LLeMbas, a aplikací se to netýká.'
MESSAGES['Nobody can sign up here on their own. Send a person an invite link: it works once, and stops working when it expires or is revoked.'] = 'Nikdo se tu nemůže zaregistrovat sám. Pošlete člověku pozvánku: funguje jednou a přestane fungovat, když vyprší nebo ji zrušíte.'
MESSAGES['The invite link'] = 'Odkaz s pozvánkou'
MESSAGES['Copy it now: it is not shown again. Send it to the person it is for.'] = 'Zkopírujte ho teď: znovu se nezobrazí. Pošlete ho tomu, komu patří.'
MESSAGES['Copy'] = 'Kopírovat'
MESSAGES['New invite'] = 'Nová pozvánka'
MESSAGES['For one address (optional)'] = 'Pro jednu adresu (nepovinné)'
MESSAGES['Then only that address can use it.'] = 'Pak ji může použít jen tato adresa.'
MESSAGES['Joins as'] = 'Připojí se jako'
MESSAGES['Organisation administrator'] = 'Správce organizace'
MESSAGES['An organisation administrator manages its folders and people, not the instance.'] = 'Správce organizace spravuje její složky a lidi, ne instanci.'
MESSAGES['Expires after'] = 'Vyprší za'
MESSAGES['1 day'] = '1 den'
MESSAGES['%(n)s days'] = '%(n)s dní'
MESSAGES['Make the link'] = 'Vytvořit odkaz'
MESSAGES['Waiting to be used'] = 'Čekají na použití'
MESSAGES['Anyone with the link'] = 'Kdokoli s odkazem'
MESSAGES['Revoke this invite? Its link stops working at once.'] = 'Zrušit tuto pozvánku? Její odkaz okamžitě přestane fungovat.'
MESSAGES['Join %(name)s'] = 'Připojit se k %(name)s'
MESSAGES['You are invited to %(org)s.'] = 'Jste pozváni do %(org)s.'
MESSAGES['Create my account'] = 'Vytvořit můj účet'
MESSAGES['Step 2 of 3: what this place is called. Next, a connection to your models.'] = 'Krok 2 ze 3: jak se toto místo jmenuje. Pak spojení s vašimi modely.'
MESSAGES['Organisation'] = 'Organizace'
MESSAGES['Your team, your company, or your own name. People you invite join it.'] = 'Váš tým, vaše firma nebo vaše vlastní jméno. Lidé, které pozvete, se k ní připojí.'
MESSAGES['What a device asked to sign in here is told it is signing in to. Empty is LLeMbas.'] = 'Co zařízení uvidí, když se sem bude přihlašovat. Prázdné je LLeMbas.'
MESSAGES['Next: a connection'] = 'Dál: spojení'
MESSAGES['Skip for now'] = 'Teď přeskočit'
MESSAGES['Memory import'] = 'Import paměti'
MESSAGES['Back to Memory'] = 'Zpět na Paměť'
MESSAGES['Imported'] = 'Importováno'
MESSAGES['Nothing.'] = 'Nic.'
MESSAGES['Left out'] = 'Vynecháno'
MESSAGES['Export, import, forget'] = 'Export, import, zapomenutí'
MESSAGES['Export'] = 'Exportovat'
MESSAGES['Every data group'] = 'Všechny datové skupiny'
MESSAGES['A file you can import here or on another LLeMbas.'] = 'Soubor, který můžete importovat zde nebo na jiném LLeMbas.'
MESSAGES['Import'] = 'Importovat'
MESSAGES['Into which data group'] = 'Do které datové skupiny'
MESSAGES['The group of the same name'] = 'Skupina stejného názvu'
MESSAGES['A memory export from LLeMbas 1.7 or later. What cannot be taken is listed, with the reason.'] = 'Export paměti z LLeMbas 1.7 nebo novějšího. Co nelze převzít, se vypíše i s důvodem.'
MESSAGES['Forget every memory in this data group? This cannot be undone; export first if you may want them.'] = 'Zapomenout všechny vzpomínky v této datové skupině? Nelze to vrátit; pokud je můžete chtít, nejdřív je exportujte.'
MESSAGES['Forget all'] = 'Zapomenout vše'
MESSAGES['Every memory in that data group, at once.'] = 'Všechny vzpomínky v té datové skupině najednou.'
MESSAGES['The logo can be at most 512 KB.'] = 'Logo může mít nejvýš 512 KB.'
MESSAGES['The logo must be a PNG, JPEG or WebP image.'] = 'Logo musí být obrázek PNG, JPEG nebo WebP.'
MESSAGES['Logo saved.'] = 'Logo uloženo.'
MESSAGES['The LLeMbas mark is back.'] = 'Znak LLeMbas je zpět.'
MESSAGES['The index is being rebuilt.'] = 'Index se přestavuje.'
MESSAGES['This invite link is not valid.'] = 'Tento odkaz s pozvánkou není platný.'
MESSAGES['This invite has already been used.'] = 'Tato pozvánka už byla použita.'
MESSAGES['This invite has expired.'] = 'Tato pozvánka vypršela.'
MESSAGES['This invite is for another email address.'] = 'Tato pozvánka je pro jinou e-mailovou adresu.'
MESSAGES['Only an administrator can invite.'] = 'Zvát může jen správce.'
MESSAGES['That invite is not there any more.'] = 'Ta pozvánka už neexistuje.'
MESSAGES['Invite revoked.'] = 'Pozvánka zrušena.'
MESSAGES['That data group is not one of yours.'] = 'Tato datová skupina není vaše.'
MESSAGES['Forgotten.'] = 'Zapomenuto.'
MESSAGES['There was nothing to forget.'] = 'Nebylo co zapomenout.'
MESSAGES['Settings'] = 'Nastavení'
MESSAGES['Python is not switched on here.'] = 'Python tu není zapnutý.'
MESSAGES['That file is too large to be a memory export.'] = 'Ten soubor je na export paměti příliš velký.'
MESSAGES['That file is not an export: it is not JSON.'] = 'Ten soubor není export: není to JSON.'
MESSAGES['That file is not a LLeMbas export.'] = 'Ten soubor není export LLeMbas.'
MESSAGES['That export is format version %(theirs)s; this server reads version %(ours)s.'] = 'Ten export má verzi formátu %(theirs)s; tento server čte verzi %(ours)s.'
MESSAGES["That is not a memory export; an administrator's export is imported elsewhere."] = 'Toto není export paměti; export správce se importuje jinde.'
MESSAGES['That export has no items.'] = 'Ten export nemá žádné položky.'
MESSAGES['not an item'] = 'není položka'
MESSAGES['not a memory (%(type)s)'] = 'není vzpomínka (%(type)s)'
MESSAGES['already remembered'] = 'už zapamatováno'
MESSAGES['Go to'] = 'Přejít na'
MESSAGES['Go to a chat, a file, a model or a setting…'] = 'Přejít na konverzaci, soubor, model nebo nastavení…'
MESSAGES['Commands…'] = 'Příkazy…'
MESSAGES['Something new is waiting for you.'] = 'Čeká na vás něco nového.'

# --- Import from 1.x and backups (2.0) ---
MESSAGES['%(count)s memories were left in the 1.x database; they come across only when asked for, into the account with the same email address.'] = '%(count)s vzpomínek zůstalo v databázi 1.x; přenesou se jen na požádání, do účtu se stejnou e-mailovou adresou.'
MESSAGES['%(count)s values'] = '%(count)s hodnot'
MESSAGES['%(field)s did not open with the passphrase'] = '%(field)s se heslem nepodařilo otevřít'
MESSAGES['%(field)s was left out of the file (%(why)s)'] = '%(field)s v souboru chybí (%(why)s)'
MESSAGES['%(n)s notes, reports, skills and documents'] = '%(n)s poznámek, zpráv, dovedností a dokumentů'
MESSAGES['%(name)s in the backup does not match its manifest.'] = '%(name)s v záloze neodpovídá jejímu manifestu.'
MESSAGES['%(name)s in the backup failed its integrity check.'] = '%(name)s v záloze neprošel kontrolou integrity.'
MESSAGES['%(path)s belongs to someone else; the import cannot write there.'] = '%(path)s patří někomu jinému; import tam nemůže zapisovat.'
MESSAGES['%d %B %Y, %H:%M UTC'] = '%d. %B %Y, %H:%M UTC'
MESSAGES['2.0 has no credits'] = '2.0 nemá kredity'
MESSAGES['A backup from the list'] = 'Záloha ze seznamu'
MESSAGES["A backup is one file: both databases, the uploaded files, and a manifest with every file's size and checksum. Taken while the instance runs, without stopping anything."] = 'Záloha je jeden soubor: obě databáze, nahrané soubory a manifest s velikostí a kontrolním součtem každého souboru. Pořizuje se za chodu, bez zastavení čehokoli.'
MESSAGES['A restore is waiting: the backup of %(when)s (LLeMbas %(version)s). It is put in place when the service restarts; the data it replaces is kept in a pre-restore folder.'] = 'Čeká obnova: záloha z %(when)s (LLeMbas %(version)s). Použije se při restartu služby; data, která nahradí, zůstanou ve složce pre-restore.'
MESSAGES['Also bring memories across'] = 'Přenést i vzpomínky'
MESSAGES["An administrator's export; a memory export is imported under Settings → Memory."] = 'Export správce; export paměti se importuje v Nastavení → Paměť.'
MESSAGES['And the newest of each of the last this many weeks. Both 0 keeps every backup.'] = 'A nejnovější z každého z posledních tolika týdnů. Obě 0 ponechají všechny zálohy.'
MESSAGES['Back to Import'] = 'Zpět na Import'
MESSAGES['Back up every day'] = 'Zálohovat každý den'
MESSAGES['Back up now'] = 'Zálohovat nyní'
MESSAGES['Backed up: %(name)s'] = 'Zálohováno: %(name)s'
MESSAGES['Backups'] = 'Zálohy'
MESSAGES['Backups go to <code>%(dir)s</code> (set by <code>LEMBAS_BACKUP_DIR</code>).'] = 'Zálohy se ukládají do <code>%(dir)s</code> (nastavuje <code>LEMBAS_BACKUP_DIR</code>).'
MESSAGES['Cancel the restore'] = 'Zrušit obnovu'
MESSAGES["Chats, attachments, connections and models are not imported from the 1.x database. Connections and models come from an administrator's export file."] = 'Konverzace, přílohy, připojení a modely se z databáze 1.x neimportují. Připojení a modely přijdou ze souboru exportu správce.'
MESSAGES['Check and stage'] = 'Zkontrolovat a připravit'
MESSAGES['Choose a backup, or upload one.'] = 'Vyberte zálohu, nebo ji nahrajte.'
MESSAGES['Custom tool'] = 'Vlastní nástroj'
MESSAGES['Days to keep'] = 'Kolik dní ponechat'
MESSAGES['Delete this backup? It cannot be brought back.'] = 'Smazat tuto zálohu? Nelze ji vrátit.'
MESSAGES['Deleted.'] = 'Smazáno.'
MESSAGES['Document'] = 'Dokument'
MESSAGES['Every 1.x account, a folder each'] = 'Každý účet 1.x, každý ve vlastní složce'
MESSAGES['Export file'] = 'Soubor exportu'
MESSAGES['From an export file'] = 'Ze souboru exportu'
MESSAGES['From the 1.x database'] = 'Z databáze 1.x'
MESSAGES['Image workflow'] = 'Postup generování obrázků'
MESSAGES['Import the file'] = 'Importovat soubor'
MESSAGES['Import the library'] = 'Importovat knihovnu'
MESSAGES['Imported skills are files, not live skills yet: move one into <code>/skills/</code> or your own <code>skills/</code> folder to use it.'] = 'Importované dovednosti jsou zatím soubory, ne živé dovednosti: chcete-li některou použít, přesuňte ji do <code>/skills/</code> nebo do vlastní složky <code>skills/</code>.'
MESSAGES["In the server's time."] = 'V čase serveru.'
MESSAGES['Into the 2.0 account with the same email address only, as memories rather than files.'] = 'Jen do účtu 2.0 se stejnou e-mailovou adresou, jako vzpomínky, ne jako soubory.'
MESSAGES['It failed: %(error)s'] = 'Selhalo: %(error)s'
MESSAGES['Its passphrase (optional)'] = 'Její heslo (nepovinné)'
MESSAGES['Key'] = 'Klíč'
MESSAGES['Keys to enter again'] = 'Klíče k opětovnému zadání'
MESSAGES['LLeMbas 2.0 started on a new database. What you want to keep from 1.x comes across here, by hand: the library from the old database, and the connections, models and services from an export file made on 1.7.'] = 'LLeMbas 2.0 začal s novou databází. Co chcete z 1.x zachovat, přenesete sem ručně: knihovnu ze staré databáze a připojení, modely a služby ze souboru exportu z 1.7.'
MESSAGES['Last run: %(day)s.'] = 'Naposledy: %(day)s.'
MESSAGES['MCP server'] = 'Server MCP'
MESSAGES['None yet.'] = 'Zatím žádné.'
MESSAGES['None: upload one instead'] = 'Žádná: raději nahrát'
MESSAGES['Note'] = 'Poznámka'
MESSAGES['Notes, reports, skills and knowledge from <code>lembas.db.old</code> become files in the home folder of the person you choose, under <code>Imported/</code>, private to them. The old file is only read. Running it again skips what is already there.'] = 'Poznámky, zprávy, dovednosti a znalosti z <code>lembas.db.old</code> se stanou soubory v domovské složce osoby, kterou vyberete, v <code>Imported/</code>, soukromými jen pro ni. Starý soubor se jen čte. Opakované spuštění přeskočí, co už existuje.'
MESSAGES['Only the library of (optional)'] = 'Jen knihovnu účtu (nepovinné)'
MESSAGES['Or a backup file'] = 'Nebo soubor zálohy'
MESSAGES['Passphrase'] = 'Heslo'
MESSAGES['Passphrase for the secret key'] = 'Heslo pro tajný klíč'
MESSAGES['Passphrase for the secret key (optional)'] = 'Heslo pro tajný klíč (nepovinné)'
MESSAGES['Report'] = 'Zpráva'
MESSAGES['Schedule'] = 'Plán'
MESSAGES['Scheduled backups carry the secret key under this passphrase. Empty leaves it out. Keep the passphrase somewhere other than this server.'] = 'Plánované zálohy obsahují tajný klíč pod tímto heslem. Prázdné ho vynechá. Heslo si uložte jinde než na tomto serveru.'
MESSAGES['Skill'] = 'Dovednost'
MESSAGES['Stage this backup? At the next restart it replaces everything here.'] = 'Připravit tuto zálohu? Při příštím restartu nahradí vše tady.'
MESSAGES['That account is not here.'] = 'Ten účet tu není.'
MESSAGES['That backup is format version %(theirs)s; this server reads version %(ours)s.'] = 'Ta záloha má verzi formátu %(theirs)s; tento server čte verzi %(ours)s.'
MESSAGES['That backup is from LLeMbas %(theirs)s; only a backup from %(major)s.x can be restored here.'] = 'Ta záloha je z LLeMbas %(theirs)s; obnovit se tu dá jen záloha z %(major)s.x.'
MESSAGES['That backup is not there any more.'] = 'Ta záloha tu už není.'
MESSAGES['That file carries no encrypted keys.'] = 'Ten soubor nemá žádné zašifrované klíče.'
MESSAGES['That file is not a LLeMbas 1.x database.'] = 'Ten soubor není databáze LLeMbas 1.x.'
MESSAGES['That file is not a LLeMbas backup.'] = 'Ten soubor není záloha LLeMbas.'
MESSAGES["That file is too large to be an administrator's export."] = 'Ten soubor je na export správce příliš velký.'
MESSAGES["That is not an administrator's export; memories are imported under Settings."] = 'Toto není export správce; vzpomínky se importují v Nastavení.'
MESSAGES['The 1.x database could not be read: %(error)s'] = 'Databázi 1.x se nepodařilo přečíst: %(error)s'
MESSAGES['The 1.x database has no account %(email)s.'] = 'Databáze 1.x nemá účet %(email)s.'
MESSAGES["The backup carries its secret key, but no passphrase was given: stored keys will open only if this instance's secret key is the one the backup was taken under."] = 'Záloha obsahuje svůj tajný klíč, ale nebylo zadáno heslo: uložené klíče se otevřou, jen pokud má tato instance tentýž tajný klíč, pod kterým se záloha pořizovala.'
MESSAGES["The backup does not carry its secret key: stored keys will open only if this instance's secret key is the one the backup was taken under."] = 'Záloha neobsahuje svůj tajný klíč: uložené klíče se otevřou, jen pokud má tato instance tentýž tajný klíč, pod kterým se záloha pořizovala.'
MESSAGES['The backup failed: %(error)s'] = 'Zálohování selhalo: %(error)s'
MESSAGES['The backup has no database in it.'] = 'V záloze není databáze.'
MESSAGES['The backup holds a file its manifest does not name: %(name)s'] = 'Záloha obsahuje soubor, který její manifest neuvádí: %(name)s'
MESSAGES['The backup is checked and staged. It is put in place when the service restarts.'] = 'Záloha je zkontrolovaná a připravená. Použije se při restartu služby.'
MESSAGES["The backup is checked first: its manifest, every file's checksum, both databases' integrity, and that it is from this major version. Then it waits until the service restarts, and the data it replaces is moved aside, not deleted."] = 'Záloha se nejdřív zkontroluje: manifest, kontrolní součet každého souboru, integrita obou databází a zda je z této hlavní verze. Pak počká na restart služby a data, která nahradí, se přesunou stranou, nesmažou se.'
MESSAGES['The backup is missing files its manifest names: %(names)s'] = 'V záloze chybí soubory, které její manifest uvádí: %(names)s'
MESSAGES["The backup's manifest is damaged."] = 'Manifest zálohy je poškozený.'
MESSAGES['The database in the backup is not a 2.x database.'] = 'Databáze v záloze není databáze 2.x.'
MESSAGES['The file 1.7 writes under Admin → Updates → Export the configuration: connections and their models, data groups, speech, web search, image generation, custom tools and MCP servers. Anything 2.0 has no place for is listed, with the reason.'] = 'Soubor, který 1.7 zapíše v Správa → Aktualizace → Exportovat konfiguraci: připojení a jejich modely, datové skupiny, řeč, webové vyhledávání, generování obrázků, vlastní nástroje a servery MCP. Co nemá ve 2.0 místo, se vypíše i s důvodem.'
MESSAGES['The newest backup of each of the last this many days.'] = 'Nejnovější zálohu z každého z posledních tolika dní.'
MESSAGES["The one chosen at export, if the file's keys were encrypted. Without one, the keys were left out and are listed to be entered again."] = 'To, které jste zvolili při exportu, pokud byly klíče v souboru zašifrované. Bez něj klíče v souboru chybí a vypíšou se k opětovnému zadání.'
MESSAGES['The staged restore is cancelled.'] = 'Připravená obnova je zrušena.'
MESSAGES['The time must be HH:MM, for example 03:00.'] = 'Čas musí být HH:MM, například 03:00.'
MESSAGES['There is no 1.x database here (lembas.db.old) to import from.'] = 'Není tu databáze 1.x (lembas.db.old), ze které by šlo importovat.'
MESSAGES['There is no <code>lembas.db.old</code> in the data directory. The update to 2.0 leaves the 1.x database there under that name; a new installation has none.'] = 'Ve složce dat není <code>lembas.db.old</code>. Aktualizace na 2.0 tam databázi 1.x pod tímto jménem nechá; nová instalace ji nemá.'
MESSAGES["They go into this person's organisation, and only this person can see them until they share them."] = 'Půjdou do organizace této osoby a uvidí je jen ona, dokud je nesdílí.'
MESSAGES['This backup is zstd-compressed and the zstandard module is not installed here.'] = 'Tato záloha je komprimovaná pomocí zstd a modul zstandard tu není nainstalovaný.'
MESSAGES["This file's keys are encrypted: enter the passphrase it was exported with."] = 'Klíče v tomto souboru jsou zašifrované: zadejte heslo, se kterým byl exportován.'
MESSAGES['This instance runs on a temporary secret key, so no backup carries one.'] = 'Tato instance běží na dočasném tajném klíči, takže žádná záloha žádný neobsahuje.'
MESSAGES['Weeks to keep'] = 'Kolik týdnů ponechat'
MESSAGES["When the backup carries its secret key, the stored keys are re-encrypted for this instance. Without it, they open only if this instance's secret key is the one the backup was taken under."] = 'Když záloha obsahuje svůj tajný klíč, uložené klíče se přešifrují pro tuto instanci. Bez něj se otevřou, jen pokud má tato instance tentýž tajný klíč, pod kterým se záloha pořizovala.'
MESSAGES['Whose files they become'] = 'Čí soubory to budou'
MESSAGES["With more than one account, each one's files go into a folder named after it."] = 'Při více účtech půjdou soubory každého do složky pojmenované po něm.'
MESSAGES["With one, the secret key goes into the backup, encrypted, and a restore on another machine can read the stored keys. Empty uses the schedule's passphrase, if one is set."] = 'S ním se do zálohy vloží zašifrovaný tajný klíč a obnova na jiném stroji přečte uložené klíče. Prázdné použije heslo plánu, pokud je nastavené.'
MESSAGES['Worth knowing'] = 'Dobré vědět'
MESSAGES['Wrong passphrase for the secret key in this backup.'] = 'Nesprávné heslo pro tajný klíč v této záloze.'
MESSAGES["Wrong passphrase, or the file's encryption is damaged."] = 'Nesprávné heslo, nebo je šifrování souboru poškozené.'
MESSAGES['a connection with the provider name %(provider)s is already here'] = 'připojení se jménem poskytovatele %(provider)s tu už je'
MESSAGES['a data group of that name is already here'] = 'datová skupina s tímto jménem tu už je'
MESSAGES['already here'] = 'už tu je'
MESSAGES['already imported'] = 'už importováno'
MESSAGES['as %(type)s'] = 'jako %(type)s'
MESSAGES['capabilities as set by hand'] = 'schopnosti nastavené ručně'
MESSAGES['it could not be saved: %(error)s'] = 'nepodařilo se uložit: %(error)s'
MESSAGES['it failed in 1.x'] = 'v 1.x selhala'
MESSAGES['it has no model id'] = 'nemá ID modelu'
MESSAGES['it has no name'] = 'nemá jméno'
MESSAGES['it has no name or no http(s) address'] = 'nemá jméno nebo adresu http(s)'
MESSAGES['its connection was not imported'] = 'jeho připojení se neimportovalo'
MESSAGES["its name cannot be a skill's name"] = 'její jméno nemůže být jménem dovednosti'
MESSAGES['its prices were credits, which 2.0 does not have'] = 'jeho ceny byly v kreditech, které 2.0 nemá'
MESSAGES['neither the original file nor any extracted text is left'] = 'nezůstal původní soubor ani žádný extrahovaný text'
MESSAGES['no account with that email address here (%(count)s memories)'] = 'tu není účet s touto e-mailovou adresou (%(count)s vzpomínek)'
MESSAGES['no place here for: %(keys)s'] = 'tu není místo pro: %(keys)s'
MESSAGES['not a server this release can use'] = 'není server, který tato verze dokáže použít'
MESSAGES['not a tool this release can use'] = 'není nástroj, který tato verze dokáže použít'
MESSAGES['not a workflow this release can use'] = 'není postup, který tato verze dokáže použít'
MESSAGES["the default group is this instance's own"] = 'výchozí skupina je vlastní skupina této instance'
MESSAGES['this release does not know what that is'] = 'tato verze neví, co to je'
MESSAGES['this release has no such settings'] = 'tato verze taková nastavení nemá'
MESSAGES['unknown kind %(kind)s'] = 'neznámý druh %(kind)s'
MESSAGES['user groups not here: %(names)s'] = 'uživatelské skupiny, které tu nejsou: %(names)s'
MESSAGES['with %(count)s earlier versions'] = 's %(count)s staršími verzemi'
# --- 2.0: files, memory and money in place of the library and credits ---------
MESSAGES["Its models read only this group's memories, and a chat started on one of them stays in it. Moving a connection does not move any data: it starts reading the other group."] = 'Jeho modely čtou jen paměť této skupiny a konverzace začatá na některém z nich v ní zůstává. Přesunutí připojení nepřesouvá žádná data: začne číst druhou skupinu.'
MESSAGES["A subagent cannot ask anybody anything, so nothing in its chat can stop for approval. It therefore gets only what this chat could already do <em>without</em> asking: it reads and searches files and the web, and the general kind writes what the chat may write. It cannot send subagents of its own; it can message the main agent, and be messaged, while it works. <strong>%(mode)s</strong> is not inherited: a subagent's task text can have come from a page it read."] = 'Podagent se nemůže nikoho na nic zeptat, takže nic v jeho konverzaci se nemůže zastavit kvůli schválení. Dostane proto jen to, co tato konverzace už smí <em>bez</em> ptaní: čte a vyhledává v souborech a na webu a druh general píše to, co smí psát konverzace. Vlastní podagenty posílat nemůže; během práce může psát hlavnímu agentovi a ten jemu. Režim <strong>%(mode)s</strong> se nedědí: text úlohy podagenta mohl přijít ze stránky, kterou si přečetl.'
MESSAGES["A data group keeps one provider's models away from the data another provider's models have been given. Every connection is in one group. Its models read only that group's memories and personalities, and a chat stays in the group it was started in."] = 'Datová skupina drží modely jednoho poskytovatele dál od dat, která dostaly modely jiného poskytovatele. Každé připojení patří do jedné skupiny. Jeho modely čtou jen paměť a osobnosti této skupiny a konverzace zůstává ve skupině, ve které začala.'
MESSAGES['Prices'] = 'Ceny'
MESSAGES['API only switches off chats, agent chats, scheduled tasks and the MCP server; the API, device sign-in, Settings and Admin keep working.'] = 'Režim Jen API vypne konverzace, agentní konverzace, naplánované úlohy a server MCP; API, přihlašování zařízení, Nastavení a Správa fungují dál.'
MESSAGES['Several tools can be called in one round, so this is not a count of tools. Leave room for at least two: <code>search</code> finds a passage and <code>read</code> reads the file around it, so a ceiling of one leaves files searchable and not readable. <code>0</code> means no ceiling, which is how an agent chat already works — those are bounded under <a href="/admin/agents">Agents</a> by time and tokens instead.'] = 'V jednom kole se dá zavolat několik nástrojů, takže to není počet nástrojů. Nechte prostor aspoň pro dvě: <code>search</code> najde pasáž a <code>read</code> přečte soubor kolem ní, takže strop jedna nechá soubory prohledávatelné, ale nečitelné. <code>0</code> znamená bez stropu, takhle už funguje agentní konverzace — ty jsou místo toho omezené časem a tokeny v části <a href="/admin/agents">Agenti</a>.'
MESSAGES['A temporary chat is not listed in the sidebar, may read files and memories but cannot change anything — no files, memories, skills or schedules — and is deleted when its time is up. Keep this chat turns one into an ordinary chat.'] = 'Dočasná konverzace není v postranním panelu, smí číst soubory a paměť, ale nic nezmění — žádné soubory, paměť, dovednosti ani plány — a když její čas vyprší, smaže se. „Ponechat konverzaci“ z ní udělá obyčejnou.'
MESSAGES['%d %B %Y'] = '%d. %B %Y'
MESSAGES["What a reply on this model costs, in %(currency)s. Per million tokens, except per reply. Each reply's cost is worked out when it is written and kept with it, so a new price does not change old replies. Leave everything empty to make it free — a local model, say."] = 'Kolik stojí odpověď tohoto modelu v měně %(currency)s. Za milion tokenů, kromě ceny za odpověď. Cena každé odpovědi se spočítá, když se zapíše, a zůstane u ní, takže nová cena staré odpovědi nezmění. Když necháte vše prázdné, model je zdarma — třeba lokální model.'
MESSAGES['Delete %(email)s? Their chats and folders go with them.'] = 'Smazat %(email)s? Spolu s účtem zmizí i jeho konverzace a složky.'
MESSAGES['Their chats and folders go too.'] = 'Jeho konverzace a složky zmizí také.'
MESSAGES['Tools, skills, prompt, sampling'] = 'Nástroje, dovednosti, pokyn, vzorkování'
MESSAGES['Not listed in the sidebar. It may read your files but saves nothing, and is deleted %(after)s.'] = 'Není v postranním panelu. Smí číst vaše soubory, ale nic neukládá, a smaže se %(after)s.'
MESSAGES['This instance serves the API only; chats and scheduled tasks are switched off.'] = 'Tato instance slouží jen jako API; konverzace a naplánované úlohy jsou vypnuté.'
MESSAGES['Short facts, shown to every model you talk to on every turn — so they are few and short on purpose. Anything longer belongs in a file. Nothing here is shared with anyone else, ever.'] = 'Krátká fakta, která vidí každý model, se kterým mluvíte, v každém kroku — proto jich je záměrně málo a jsou krátká. Cokoli delšího patří do souboru. Nic z toho se nikdy s nikým nesdílí.'
MESSAGES['The LLeMbas CLI on your machines, signed in as you. Each uses your models, your memory and your usage, and an agent chat here runs on one of them — under its own limits — while it is linked.'] = 'LLeMbas CLI na vašich počítačích, přihlášené za vás. Každé používá vaše modely, vaši paměť a vaši spotřebu a agentní konverzace tady běží na jednom z nich — v jeho vlastních mezích — dokud je připojené.'
MESSAGES["A model reads only the memories of the data group its connection is in, and a chat stays in the group it was started in. Two providers in different groups never see each other's."] = 'Model čte jen paměť datové skupiny, ve které je jeho připojení, a konverzace zůstává ve skupině, ve které začala. Dva poskytovatelé v různých skupinách nikdy nevidí data toho druhého.'
MESSAGES['Both of the above, and your schedules. Kept: your account, password, settings, groups, usage, and your files, which you delete from the file tree.'] = 'Obojí výše a k tomu vaše plány. Zůstane: váš účet, heslo, nastavení, skupiny, spotřeba a vaše soubory, které smažete ve stromu souborů.'
MESSAGES['Read and write your memory'] = 'Číst a psát vaši paměť'
MESSAGES['Keep memories and skills of their own.'] = 'Mít vlastní záznamy v paměti a dovednosti.'
MESSAGES['Keep memories and skills of your own.'] = 'Mít vlastní záznamy v paměti a dovednosti.'
MESSAGES['Working with files'] = 'Práce se soubory'
MESSAGES['Running Python'] = 'Spouštění Pythonu'
MESSAGES['Recalling earlier results'] = 'Vyvolání dřívějších výsledků'
# --- Pyodide by download, apps beside devices (2.0) ---
MESSAGES['Pyodide %(version)s'] = 'Pyodide %(version)s'
MESSAGES['Downloading Pyodide'] = 'Stahování Pyodide'
MESSAGES['Downloading: %(done)s of %(total)s'] = 'Stahuje se: %(done)s z %(total)s'
MESSAGES['On this server: %(count)s files, %(size)s, each checked against its pinned SHA-256.'] = 'Na tomto serveru: %(count)s souborů, %(size)s, každý ověřený podle připnutého SHA-256.'
MESSAGES["Not on this server. Downloading fetches %(count)s files (%(size)s) once, from the Pyodide release's own address, and refuses them unless each matches the SHA-256 pinned in this version of LLeMbas. Nothing is loaded from anywhere else afterwards."] = 'Není na tomto serveru. Stažení jednou převezme %(count)s souborů (%(size)s) z vlastní adresy vydání Pyodide a odmítne je, pokud se některý neshoduje s SHA-256 připnutým v této verzi LLeMbas. Potom se už nic odjinud nenačítá.'
MESSAGES['The last download was refused: %(why)s'] = 'Poslední stahování bylo odmítnuto: %(why)s'
MESSAGES['Remove Pyodide?'] = 'Odstranit Pyodide?'
MESSAGES['The python tool is switched off, and its files are deleted from this server. It can be downloaded again.'] = 'Nástroj python se vypne a jeho soubory se z tohoto serveru smažou. Lze jej znovu stáhnout.'
MESSAGES['Download Pyodide'] = 'Stáhnout Pyodide'
MESSAGES['Pyodide is not on this server yet, so there is nothing to switch on.'] = 'Pyodide na tomto serveru ještě není, takže není co zapnout.'
MESSAGES['app'] = 'aplikace'
MESSAGES['Its agent may'] = 'Jeho agent smí'
MESSAGES['Apps'] = 'Aplikace'
MESSAGES['Sign this app out?'] = 'Odhlásit tuto aplikaci?'
MESSAGES['Pyodide is already on this server.'] = 'Pyodide už na tomto serveru je.'
MESSAGES['Downloading Pyodide.'] = 'Pyodide se stahuje.'
MESSAGES['There is no Pyodide on this server to remove.'] = 'Na tomto serveru není žádné Pyodide k odstranění.'
MESSAGES['Pyodide removed, and the python tool switched off.'] = 'Pyodide je odstraněno a nástroj python vypnut.'
MESSAGES['The download was answered with %(status)s.'] = 'Stahování dostalo odpověď %(status)s.'
MESSAGES['%(name)s is larger than its pinned size.'] = 'Soubor %(name)s je větší než jeho připnutá velikost.'
MESSAGES['%(name)s is not its pinned size.'] = 'Soubor %(name)s nemá svou připnutou velikost.'
MESSAGES['%(name)s does not match its pinned SHA-256.'] = 'Soubor %(name)s se neshoduje se svým připnutým SHA-256.'
MESSAGES['The download failed: %(why)s'] = 'Stahování selhalo: %(why)s'
MESSAGES['LLeMbas %(label)s, a new major version, is out. It is not offered here: moving to a new major version is done by hand.'] = 'Vyšlo LLeMbas %(label)s, nová hlavní verze. Zde se nenabízí: přechod na novou hlavní verzi se dělá ručně.'
MESSAGES['The update helper on this host was installed by an older release and does not keep to one major version: it would install a new major version as soon as one is out. Re-run the installer with <code>INSTALL_UPDATE_HELPER=1</code> to replace it.'] = 'Pomocník aktualizací na tomto hostiteli byl nainstalován starším vydáním a nedrží se jedné hlavní verze: nainstaloval by novou hlavní verzi, jakmile vyjde. Nahraďte ho opětovným spuštěním instalátoru s <code>INSTALL_UPDATE_HELPER=1</code>.'
MESSAGES['The update helper on this host would install %(label)s, a new major version. Re-run the installer with INSTALL_UPDATE_HELPER=1 to replace it; nothing was requested.'] = 'Pomocník aktualizací na tomto hostiteli by nainstaloval %(label)s, novou hlavní verzi. Nahraďte ho opětovným spuštěním instalátoru s INSTALL_UPDATE_HELPER=1; o nic se nežádalo.'

# The explorer in the whole window, new files, and Run (2.0.0-beta.2).
MESSAGES['A file needs a name without a slash.'] = 'Soubor potřebuje název bez lomítka.'
MESSAGES['Back to the current one'] = 'Zpět na aktuální'
MESSAGES['Back to your files'] = 'Zpět na vaše soubory'
MESSAGES['Failed after %(s)s s'] = 'Selhalo po %(s)s s'
MESSAGES['Finished in %(s)s s'] = 'Hotovo za %(s)s s'
MESSAGES['Home'] = 'Domů'
MESSAGES['Make a file or a folder above, or drop files here to upload them.'] = 'Vytvořte soubor nebo složku výše, nebo sem přetáhněte soubory k nahrání.'
MESSAGES['New file'] = 'Nový soubor'
MESSAGES['Run'] = 'Spustit'
MESSAGES['Run %(name)s with Python in this browser'] = 'Spustit %(name)s v Pythonu v tomto prohlížeči'
MESSAGES['Run with Python (Pyodide), in this browser'] = 'Spustit v Pythonu (Pyodide), v tomto prohlížeči'
MESSAGES['Running…'] = 'Běží…'
MESSAGES['Starting Python… (the first run downloads it)'] = 'Spouští se Python… (první spuštění ho stáhne)'
MESSAGES['Stopped'] = 'Zastaveno'
MESSAGES['There is already something called %(name)s here.'] = 'Něco s názvem %(name)s tu už je.'
MESSAGES['What should the file be called? With its extension, such as notes.md.'] = 'Jak se má soubor jmenovat? I s příponou, například notes.md.'
MESSAGES['folder'] = 'složka'

# One way to say what an action did, and confirmations (2.0.0-beta.3).
MESSAGES['Not saved'] = 'Neuloženo'
MESSAGES['Remove the uploaded logo and show the LLeMbas mark again?'] = 'Odstranit nahrané logo a znovu zobrazit značku LLeMbas?'
MESSAGES['Remove this model’s image? It gets its generated badge again.'] = 'Odstranit obrázek tohoto modelu? Znovu dostane vygenerovaný odznak.'

# Teams: subagents that work together (2.0.0-beta.5, harness spec 3.2.0).
MESSAGES['Stop %(name)s'] = 'Zastavit %(name)s'
MESSAGES['Stop %(name)s and the members under it? They leave the team.'] = 'Zastavit %(name)s a členy pod ním? Opustí tým.'
MESSAGES['Room'] = 'Místnost'
MESSAGES['report'] = 'hlášení'
MESSAGES['Nothing has been said in the room yet.'] = 'V místnosti zatím nikdo nic neřekl.'
MESSAGES['That member is not on the team.'] = 'Tento člen není v týmu.'
MESSAGES["You may not change the team's size."] = 'Velikost týmu nesmíte měnit.'
MESSAGES['Team size for new chats saved.'] = 'Velikost týmu pro nové chaty je uložena.'
MESSAGES['working'] = 'pracuje'
# The activity panel: context, outputs, background tasks and the team's room.
MESSAGES['Outputs'] = 'Výstupy'
MESSAGES['No files written in this chat yet.'] = 'V tomto chatu se zatím nezapsal žádný soubor.'
MESSAGES['Background tasks'] = 'Úlohy na pozadí'
MESSAGES['Not measured.'] = 'Neměřeno.'
MESSAGES['%(percent)s%% used'] = 'Využito: %(percent)s %%'
MESSAGES['%(tokens)s tokens'] = '%(tokens)s tokenů'
MESSAGES['window unknown'] = 'okno neznámé'
MESSAGES['%(percent)s%% of the context window used'] = 'Využito: %(percent)s %% kontextového okna'
MESSAGES['Counted by the model at the last reply; the categories are estimated.'] = 'Spočítal model při poslední odpovědi; kategorie jsou odhadnuté.'
MESSAGES['Estimated: no reply has been counted yet.'] = 'Odhad: žádná odpověď ještě nebyla spočítána.'
MESSAGES['%(n)s tools offered.'] = 'Nabízené nástroje: %(n)s.'
MESSAGES['Activity'] = 'Aktivita'
MESSAGES['Close the activity panel'] = 'Zavřít panel aktivity'
MESSAGES['Loading…'] = 'Načítá se…'
MESSAGES['%(steps)s steps, %(tools)s tools'] = 'Kroky: %(steps)s, nástroje: %(tools)s'
MESSAGES['Open its conversation'] = 'Otevřít jeho konverzaci'
MESSAGES["Nothing runs in the background. Subagents, commands and a team's members show here while they work."] = 'Na pozadí nic neběží. Podagenti, příkazy a členové týmu se tu zobrazí, dokud pracují.'
MESSAGES['Nothing running.'] = 'Nic neběží.'
MESSAGES['Team: %(size)s of %(max)s agents'] = 'Tým: %(size)s z %(max)s agentů'
MESSAGES['Show %(n)s more'] = 'Zobrazit další (%(n)s)'
MESSAGES['%(n)s finished'] = 'Dokončeno: %(n)s'
MESSAGES['team member'] = 'člen týmu'
MESSAGES['Open the activity panel'] = 'Otevřít panel aktivity'
MESSAGES['Context, outputs, background tasks and the plan'] = 'Kontext, výstupy, úlohy na pozadí a plán'
MESSAGES['That agent is not here.'] = 'Tento agent tu není.'
MESSAGES['That agent is not running.'] = 'Tento agent neběží.'
MESSAGES['queued'] = 've frontě'
MESSAGES['waiting'] = 'čeká'
MESSAGES['%(n)s queued'] = 'Ve frontě: %(n)s'
MESSAGES['%(n)s waiting'] = 'Čeká: %(n)s'
MESSAGES['Messages'] = 'Zprávy'
MESSAGES['Memory and personal'] = 'Paměť a osobní'
MESSAGES['Instruction files'] = 'Soubory s pokyny'
MESSAGES['MCP tools'] = 'Nástroje MCP'
MESSAGES['Since the last reply'] = 'Od poslední odpovědi'
MESSAGES['Compaction buffer'] = 'Rezerva na zhuštění'
MESSAGES['Free space'] = 'Volné místo'

# Effort levels and the thinking switch, requests at once (2.0.0-beta.5, harness spec 3.2.0).
MESSAGES['Can switch thinking off'] = 'Umí vypnout přemýšlení'
MESSAGES['Tick this when the model\'s server turns thinking off for a request that sends <span class="mono">chat_template_kwargs.enable_thinking: false</span> — Qwen3 and Nemotron 3 models on llama.cpp, vLLM or SGLang. A chat then offers <em>off</em>, which sends exactly that and no effort. Without it there is no off: sending no effort leaves such a model thinking at its server\'s default.'] = 'Zaškrtněte, když server modelu vypne přemýšlení u požadavku, který pošle <span class="mono">chat_template_kwargs.enable_thinking: false</span> — modely Qwen3 a Nemotron 3 na llama.cpp, vLLM nebo SGLang. Konverzace pak nabídne <em>vypnuto</em>, které pošle přesně tohle a žádnou náročnost. Bez toho vypnutí neexistuje: když se nepošle žádná náročnost, takový model přemýšlí podle výchozího nastavení svého serveru.'
MESSAGES['Not set — medium where offered, else the first effort'] = 'Nenastaveno — medium, kde ho model nabízí, jinak první náročnost'
MESSAGES['off — thinking switched off'] = 'vypnuto — přemýšlení vypnuté'
MESSAGES["default — the model's own"] = 'výchozí — vlastní nastavení modelu'
MESSAGES['Sent two ways at once, because there is no one field that works: OpenAI and vLLM read <span class="mono">reasoning_effort</span>, while llama.cpp drops it silently and reads only <span class="mono">chat_template_kwargs</span> — which is the route by which it reaches gpt-oss. Both go out on every chat with a model marked <strong>Reasoning</strong>: not set here, a chat starts at medium where the model takes it, else at its first effort. <em>Off</em> sends only <span class="mono">enable_thinking: false</span>, and a model not marked <strong>Reasoning</strong> is sent no effort at all.'] = 'Posílá se dvěma způsoby najednou, protože neexistuje jedno pole, které by fungovalo všude: OpenAI a vLLM čtou <span class="mono">reasoning_effort</span>, kdežto llama.cpp ho potichu zahodí a čte jen <span class="mono">chat_template_kwargs</span> — právě touto cestou se hodnota dostane ke gpt-oss. Obě odcházejí u každé konverzace s modelem označeným <strong>Reasoning</strong>: když tu nic není nastaveno, konverzace začne na medium, kde ho model přijímá, jinak na jeho první náročnosti. <em>Vypnuto</em> pošle jen <span class="mono">enable_thinking: false</span> a model bez označení <strong>Reasoning</strong> nedostane žádnou náročnost.'
MESSAGES['Requests at once'] = 'Požadavky najednou'
MESSAGES["How many requests the model's server answers at the same time — llama.cpp's slots, a vLLM batch. Empty is no limit, right for a hosted API. At 1 the model cannot be its own subagent, because the subagent would take the only slot and push out the conversation the server has cached, so the waiting reply would have to read it all again. Other models can still be its subagents."] = 'Kolik požadavků server modelu vyřizuje současně — sloty llama.cpp, dávka vLLM. Prázdné znamená bez limitu, což je správně pro hostované API. Při 1 nemůže být model svým vlastním podagentem, protože podagent by obsadil jediný slot a vytlačil z něj konverzaci, kterou má server v cache, takže čekající odpověď by ji musela načíst celou znovu. Jiné modely mohou být jeho podagenty i tak.'
MESSAGES['Think before answering'] = 'Přemýšlet před odpovědí'
MESSAGES['thinking off'] = 'přemýšlení vypnuto'
MESSAGES["This model offers no choice of effort. An administrator sets what it takes on the model's page."] = 'Tento model nenabízí výběr náročnosti. Co přijímá, nastavuje správce na stránce modelu.'
MESSAGES['Effort is %(level)s. /effort %(levels)s.'] = 'Náročnost je %(level)s. /effort %(levels)s.'
MESSAGES['“%(level)s” is not a level this model offers. Try %(levels)s.'] = '„%(level)s“ není úroveň, kterou tento model nabízí. Zkuste %(levels)s.'
MESSAGES['Thinking switched off.'] = 'Přemýšlení je vypnuto.'
MESSAGES['Models for scheduled work'] = 'Modely pro naplánovanou práci'
MESSAGES["A run takes its schedule's own model when it is free, else the first free one of these, in this order. A model is free when it is hosted, when it has a slot nobody is using, or — on a server that holds one model at a time — when nothing is being answered there. When none is free, the run waits and tries again. People can untick any of these for their own runs."] = 'Běh použije vlastní model svého plánu, když je volný, jinak první volný z těchto, v tomto pořadí. Model je volný, když je hostovaný, když má slot, který nikdo nepoužívá, nebo — na serveru, který drží jeden model najednou — když se na něm právě nic neodpovídá. Když není volný žádný, běh počká a zkusí to znovu. Každý si může pro své běhy kterýkoli z nich odškrtnout.'
MESSAGES['one model at a time'] = 'jeden model najednou'
MESSAGES['%(n)s at once'] = '%(n)s najednou'
MESSAGES['no stated limit'] = 'bez uvedeného limitu'
MESSAGES['Order'] = 'Pořadí'
MESSAGES['Tick the models scheduled work may use and number them in the order they are tried. With none ticked, a run uses its own model only.'] = 'Zaškrtněte modely, které smí naplánovaná práce použít, a očíslujte je v pořadí, v jakém se zkoušejí. Když není zaškrtnutý žádný, běh použije jen vlastní model.'
MESSAGES['There are no chat models yet.'] = 'Zatím tu nejsou žádné modely pro konverzace.'
MESSAGES['History'] = 'Historie'
MESSAGES["Keep each run's record for"] = 'Záznam o každém běhu uchovávat'
MESSAGES["Days. Older runs are forgotten, and the chats of fresh runs with them; a schedule's current chat is kept."] = 'Dny. Starší běhy se zapomenou a s nimi i konverzace samostatných běhů; aktuální konverzace plánu zůstane.'
MESSAGES['Or by its place in the month'] = 'Nebo podle pořadí v měsíci'
MESSAGES['Not used'] = 'Nepoužito'
MESSAGES['First'] = 'První'
MESSAGES['Second'] = 'Druhý'
MESSAGES['Third'] = 'Třetí'
MESSAGES['Fourth'] = 'Čtvrtý'
MESSAGES['Fifth'] = 'Pátý'
MESSAGES['Last'] = 'Poslední'
MESSAGES['Day'] = 'Den'
MESSAGES['day of the month'] = 'den v měsíci'
MESSAGES['The second Monday, the last Friday, the last day of the month. When set, it replaces the days and dates above.'] = 'Druhé pondělí, poslední pátek, poslední den v měsíci. Když je nastaveno, nahrazuje dny a data výše.'
MESSAGES['Show the next runs'] = 'Ukázat další běhy'
MESSAGES['How it runs'] = 'Jak běží'
MESSAGES['The first free one of your scheduling models'] = 'První volný z vašich modelů pro plánování'
MESSAGES['Tried first. When it is busy answering someone, the next free model runs it instead.'] = 'Zkouší se jako první. Když právě někomu odpovídá, běh místo něj provede další volný model.'
MESSAGES['Each run'] = 'Každý běh'
MESSAGES['A fresh chat is told what the previous run found.'] = 'Nová konverzace se dozví, co zjistil předchozí běh.'
MESSAGES["The model's own"] = 'Podle modelu'
MESSAGES['Used when the model that runs it offers it.'] = 'Použije se, když ho model, který běh provede, nabízí.'
MESSAGES['When a run was missed'] = 'Když se běh zmeškal'
MESSAGES['A run up to half its period late still runs; past that, this decides.'] = 'Běh zpožděný nejvýš o polovinu své periody se ještě provede; potom rozhodne tohle.'
MESSAGES['Still run when late by up to'] = 'Ještě spustit při zpoždění nejvýš'
MESSAGES['automatic'] = 'automaticky'
MESSAGES['Minutes. Empty: half the time between runs, from 2 minutes to 2 hours.'] = 'Minuty. Prázdné: polovina času mezi běhy, od 2 minut do 2 hodin.'
MESSAGES['Tools a run may use'] = 'Nástroje, které smí běh použít'
MESSAGES['Nobody is there to answer a question during a run, and a run never sets up schedules of its own.'] = 'Během běhu není nikdo, kdo by odpověděl na otázku, a běh si nikdy nevytváří vlastní plány.'
MESSAGES['Last run'] = 'Poslední běh'
MESSAGES['Paused'] = 'Pozastaveno'
MESSAGES['This does not describe a time anything could run at yet.'] = 'Tohle zatím nepopisuje čas, kdy by se cokoli mohlo spustit.'
MESSAGES['%a %-d %b %Y, %H:%M'] = '%A %-d. %B %Y, %H:%M'
MESSAGES['Times are %(timezone)s.'] = 'Časy jsou v pásmu %(timezone)s.'
MESSAGES['It has not run yet.'] = 'Ještě neběžel.'
MESSAGES['missed ×%(n)s'] = 'zmeškáno ×%(n)s'
MESSAGES['%(name)s was busy'] = '%(name)s byl obsazený'
MESSAGES['tries again at %(when)s'] = 'zkusí znovu v %(when)s'
MESSAGES['Open the report'] = 'Otevřít zprávu'
MESSAGES['Older runs'] = 'Starší běhy'
MESSAGES['%H:%M'] = '%H:%M'
MESSAGES['A run takes its own model when it is free, else the first free one of these, in this order. Untick the ones your runs should not use.'] = 'Běh použije vlastní model, když je volný, jinak první volný z těchto, v tomto pořadí. Odškrtněte ty, které vaše běhy používat nemají.'
MESSAGES['Every run'] = 'Při každém běhu'
MESSAGES['A fresh chat each time'] = 'Pokaždé nová konverzace'
MESSAGES['One chat that keeps growing'] = 'Jedna konverzace, která roste'
MESSAGES['Run once when it can'] = 'Spustit jednou, až to půjde'
MESSAGES['Skip it'] = 'Vynechat'
MESSAGES['Earlier results'] = 'Dřívější výsledky'
MESSAGES['Reading web pages'] = 'Čtení webových stránek'
MESSAGES['Pictures'] = 'Obrázky'
MESSAGES['Monday'] = 'pondělí'
MESSAGES['Tuesday'] = 'úterý'
MESSAGES['Wednesday'] = 'středa'
MESSAGES['Thursday'] = 'čtvrtek'
MESSAGES['Friday'] = 'pátek'
MESSAGES['Saturday'] = 'sobota'
MESSAGES['Sunday'] = 'neděle'
MESSAGES['Nothing new'] = 'Nic nového'
MESSAGES['Skipped'] = 'Vynecháno'
MESSAGES['Missed'] = 'Zmeškáno'
MESSAGES['on time'] = 'včas'
MESSAGES['late'] = 'se zpožděním'
MESSAGES['caught up'] = 'dohnáno'
MESSAGES['run by hand'] = 'spuštěno ručně'
MESSAGES['Say what you want to happen.'] = 'Napište, co se má stát.'
MESSAGES['That run is not available.'] = 'Tento běh není dostupný.'
MESSAGES['A scheduled task failed 3 times in a row. Pause it?'] = 'Naplánovaná úloha selhala 3krát za sebou. Pozastavit ji?'
MESSAGES['A scheduled task failed.'] = 'Naplánovaná úloha selhala.'
MESSAGES['A scheduled task has finished.'] = 'Naplánovaná úloha skončila.'
MESSAGES['That model is not one you can use.'] = 'Tento model nemůžete používat.'
MESSAGES['Planning'] = 'Plánování'

# --- 2.0.0-beta.7: Subagents (harness spec 3.3.0), the activity panel's compaction and tasks ---
MESSAGES.update(
    {
        'This model serves one request at a time: subagents need another model, on another server, named in the chat.': 'Tento model vyřizuje najednou jeden požadavek: podagenti potřebují jiný model na jiném serveru, pojmenovaný v konverzaci.',
        '%(tokens)s until auto-compact': '%(tokens)s do automatického shrnutí',
        'Automatic compaction is off.': 'Automatické shrnutí je vypnuté.',
        'Tasks: %(n)s': 'Úlohy: %(n)s',
        'Finished': 'Dokončené',
        '%(n)s running': 'Běží: %(n)s',
    }
)

# --- 2.0.0 Unreleased: the Subagents setting as one Min/Max range; 1 is the agent alone ---
MESSAGES.update(
    {
        'Min': 'Min',
        'Max': 'Max',
        "Counted with this chat's own agent: 1 is the agent alone, no subagents; Max 4 is the agent and up to 3 subagents, which do the work while it leads them.": 'Počítá se i vlastní agent konverzace: 1 je agent sám, bez podagentů; Max 4 je agent a nejvýše 3 podagenti, kteří dělají práci, zatímco je vede.',
        "How many agents a new chat may have, counted with its own: 1 is the agent alone, no subagents; Max 4 is the agent and up to 3 subagents, working beside it while it leads them. With Min 2 or more it leads from the start. A subagent runs on the chat's own model, or on another only when you name it in the chat. Existing chats keep their own.": 'Kolik agentů smí mít nová konverzace, včetně jejího vlastního: 1 je agent sám, bez podagentů; Max 4 je agent a nejvýše 3 podagenti, kteří pracují vedle něj, zatímco je vede. Při Min 2 a více vede od začátku. Podagent běží na vlastním modelu konverzace, na jiném jen tehdy, když ho v konverzaci pojmenujete. Stávající konverzace si ponechají své.',
        "Max agents on a run, counted with its own: 1 is the agent alone, no subagents; 4 is the agent and up to 3 subagents. Only where its model can serve more than one request at once: a run's subagents run on its model, since nobody names another.": 'Max agentů na běhu, včetně vlastního: 1 je agent sám, bez podagentů; 4 je agent a nejvýše 3 podagenti. Jen pokud jeho model vyřizuje více než jeden požadavek najednou: podagenti běhu běží na jeho modelu, protože jiný nikdo nepojmenuje.',
        'Max agents in a chat': 'Max agentů v konverzaci',
        "Each subagent is a whole generation of its own. People choose Min and Max for a chat, counted with its own agent (1 is the agent alone, no subagents), up to this. Offered where some model can serve as a subagent: the chat's own, serving two requests at once, or another off its one-model server, named by the person in the chat. Nobody sets a subagent's model.": 'Každý podagent je celé samostatné generování. Lidé si pro konverzaci volí Min a Max, včetně jejího vlastního agenta (1 je agent sám, bez podagentů), nejvýše do této hodnoty. Nabízí se tam, kde může jako podagent sloužit nějaký model: vlastní model konverzace, pokud vyřizuje dva požadavky najednou, nebo jiný mimo jeho jednomodelový server, který člověk pojmenuje v konverzaci. Model podagenta nikdo nenastavuje.',
        "Min and Max are 1 to %(cap)s, counted with the chat's own agent, and Min cannot be more than Max.": 'Min a Max jsou od 1 do %(cap)s, včetně vlastního agenta konverzace, a Min nemůže být více než Max.',
    }
)

# Progress (harness spec 3.4.0, progress.md): the shared texts every client
# draws a reply's phase with, keyed by the spec's English with its {{fields}}.
MESSAGES.update(
    {
        'Queued': 'Ve frontě',
        'Queued: {{ahead}} ahead': 'Ve frontě: před ním {{ahead}}',
        'Waiting for {{model}}: {{reason}}': 'Čeká se na {{model}}: {{reason}}',
        'Loading {{model}}': 'Načítá se {{model}}',
        'Reading the prompt: {{done}} / {{total}} tokens ({{percent}}%)': 'Čte se výzva: {{done}} / {{total}} tokenů ({{percent}} %)',
        'Reading the prompt': 'Čte se výzva',
        'Writing: {{rate}} tok/s': 'Píše: {{rate}} tok/s',
        'Writing': 'Píše',
        'Running {{tool}}: {{what}}': 'Spouští {{tool}}: {{what}}',
        'Running {{tool}}': 'Spouští {{tool}}',
        'Waiting for you: {{what}}': 'Čeká na vás: {{what}}',
        'Waiting for subagents: {{running}} running': 'Čeká na podagenty: pracuje {{running}}',
        'Compacting the conversation': 'Shrnuje se konverzace',
        'Retrying in {{in}} s: {{reason}}': 'Nový pokus za {{in}} s: {{reason}}',
        'Stopped: {{reason}}': 'Zastaveno: {{reason}}',
        'Failed: {{reason}}': 'Selhalo: {{reason}}',
        'it serves one request at a time and is answering another': 'vyřizuje jeden požadavek najednou a právě vyřizuje jiný',
        'all its slots are in use': 'všechny jeho sloty jsou obsazené',
        'its server holds another model now': 'jeho server má teď načtený jiný model',
        'allow {{tool}}?': 'povolit {{tool}}?',
        'an approval': 'povolení',
        'a question': 'otázka',
        'the plan': 'plán',
        'by you': 'vámi',
        'step limit': 'limit kroků',
        'budget': 'rozpočet',
    }
)

# Subagents in agent chats (harness spec 3.4.0).
MESSAGES.update(
    {
        'Subagent %(name)s (%(id)s), %(position)s, asks:': 'Podagent %(name)s (%(id)s), %(position)s, se ptá:',
        'The computer this chat runs on does not run subagents: update its LLeMbas CLI.': 'Počítač, na kterém tato konverzace běží, nespouští podagenty: aktualizujte na něm LLeMbas CLI.',
    }
)

# The subagent tree in the activity panel (harness spec 3.4.0).
MESSAGES.update(
    {
        'the main agent': 'hlavní agent',
        'Context used': 'Využitý kontext',
        'Stop %(name)s and the subagents under it?': 'Zastavit %(name)s a podagenty pod ním?',
        'messages: %(n)s': 'zprávy: %(n)s',
        'findings: %(n)s': 'zjištění: %(n)s',
        'Findings': 'Zjištění',
        '%(size)s of %(max)s': '%(size)s z %(max)s',
        'Open slots: %(n)s': 'Volná místa: %(n)s',
        'They run on the computer this chat runs on.': 'Běží na počítači, na kterém běží tato konverzace.',
        'Ended': 'Skončené',
        'No findings yet.': 'Zatím žádná zjištění.',
        'No subagent with that id in this chat.': 'V této konverzaci není podagent s tímto id.',
        'That is kept on the computer this chat runs on, which is not linked right now.': 'To je uložené na počítači, na kterém tato konverzace běží, a ten teď není připojený.',
        'Choose a directory, and the terminal opens there.': 'Vyberte složku a terminál se otevře v ní.',
        'waiting for a slot': 'čeká na volný slot',
        'finished': 'dokončený',
        'idle': 'nečinný',
        'paused: context full': 'pozastavený: plný kontext',
        'out of context': 'bez kontextu',
    }
)

# Scheduled-run notifications: the full and the lock screen's version.
MESSAGES.update(
    {
        'Scheduled task': 'Naplánovaná úloha',
        'Failed 3 times in a row. Pause it?': 'Selhala 3krát po sobě. Pozastavit ji?',
        'Run again': 'Spustit znovu',
    }
)

# Monitor mode: a schedule that watches a web address.
MESSAGES.update(
    {
        'Only when this page changes': 'Jen když se tato stránka změní',
        'Optional. Each run first looks at this address; when nothing changed since the last look, the run stops there and you are not told.': 'Volitelné. Každé spuštění se nejprve podívá na tuto adresu; pokud se od posledního pohledu nic nezměnilo, spuštění tam skončí a nedostanete upozornění.',
        'Unchanged': 'Beze změny',
        'Say which address to watch.': 'Uveďte, kterou adresu sledovat.',
        'That address is too long.': 'Tato adresa je příliš dlouhá.',
        'Only http and https addresses can be watched.': 'Sledovat lze jen adresy http a https.',
    }
)

# Pinned chats.
MESSAGES.update(
    {
        'Pinned chats': 'Připnuté konverzace',
        'Pin chat': 'Připnout konverzaci',
        'Unpin chat': 'Odepnout konverzaci',
    }
)

# /api/v2 parity: folders, language and theme.
MESSAGES.update(
    {
        'A folder needs a name.': 'Složka potřebuje název.',
        'That language is not offered.': 'Tento jazyk není k dispozici.',
        'That theme is not offered.': 'Tento motiv není k dispozici.',
    }
)

# Scheduled work on a linked computer (harness spec 3.5.0).
MESSAGES.update(
    {
        'Only a web address or a command can be watched.': 'Sledovat lze jen webovou adresu nebo příkaz.',
        'Say which command to watch.': 'Uveďte, který příkaz sledovat.',
        'That command is too long.': 'Tento příkaz je příliš dlouhý.',
        'A command is watched on a linked computer: choose the computer it runs on.': 'Příkaz se sleduje na propojeném počítači: vyberte počítač, na kterém se spouští.',
        'Say which computer to run it on.': 'Uveďte, na kterém počítači se má spouštět.',
        'Only a linked computer can say "this" computer.': '„Tento“ počítač může říct jen propojený počítač.',
        'That computer is not one of your linked computers.': 'Tento počítač není jedním z vašich propojených počítačů.',
        'Say which folder on the computer, as a full path.': 'Uveďte složku na počítači jako úplnou cestu.',
        'A scheduled run cannot use plan mode: nobody is there to approve a plan.': 'Plánované spuštění nemůže použít režim plánu: nikdo tam není, aby plán schválil.',
        'Choose Manual, Edit or Auto.': 'Vyberte Manual, Edit nebo Auto.',
        "That computer's LLeMbas CLI is too old to run scheduled work. Update it.": 'LLeMbas CLI na tomto počítači je pro plánovanou práci příliš staré. Aktualizujte ho.',
        'Where it runs': 'Kde se spouští',
        'Computer': 'Počítač',
        'not linked now': 'teď není propojený',
        'does not accept scheduled work': 'nepřijímá plánovanou práci',
        'Folder on the computer': 'Složka na počítači',
        'A full path, inside a folder the computer allows remote work in.': 'Úplná cesta ve složce, ve které počítač povoluje vzdálenou práci.',
        'Edit unless you choose otherwise; Auto runs commands without asking. The computer may lower it.': 'Edit, pokud nezvolíte jinak; Auto spouští příkazy bez ptaní. Počítač ho může snížit.',
        'An approval waits (minutes)': 'Schválení čeká (minuty)',
        'A command the run needs approved comes to your phone as a card. Unanswered by then, it counts as denied.': 'Příkaz, který spuštění potřebuje schválit, přijde do telefonu jako karta. Pokud do té doby nebude zodpovězen, počítá se jako zamítnutý.',
        "Only when this command's output changes": 'Jen když se změní výstup tohoto příkazu',
        'Optional, on the computer. Run in the folder before each run; when its output is the same as last time, the run stops there. A command the mode would ask about is refused.': 'Volitelné, na počítači. Spustí se ve složce před každým spuštěním; když je jeho výstup stejný jako minule, spuštění tam skončí. Příkaz, na který by se režim ptal, se odmítne.',
        'The command may take (seconds)': 'Příkaz může trvat (sekundy)',
        'Stopped after this; the run then fails.': 'Pak se zastaví a spuštění selže.',
        'a computer no longer signed in': 'počítač, který už není přihlášen',
        'Earlier messages': 'Starší zprávy',
        'Name one thing to attach: an attachment, a path or a URL.': 'Uveďte jednu věc k připojení: přílohu, cestu nebo adresu URL.',
        'That is not available to attach here.': 'To zde nelze připojit.',
        'That file is too large to attach.': 'Tento soubor je příliš velký na připojení.',
        'End this shell': 'Ukončit tento shell',
        'Your open shells': 'Vaše otevřené shelly',
        'Reconnect': 'Připojit znovu',
        'This shell was ended.': 'Tento shell byl ukončen.',
        "%(device)s does not open terminals. Switch it on there: in LLeMbas Desktop's settings, or with the LLeMbas CLI's remote.terminal setting.": '%(device)s neotevírá terminály. Zapněte to tam: v nastavení LLeMbas Desktop nebo nastavením remote.terminal v LLeMbas CLI.',
        'That shell is no longer open.': 'Tento shell už není otevřený.',
        'You already have as many terminals open as you may (%(n)s). End one first.': 'Už máte otevřeno tolik terminálů, kolik smíte (%(n)s). Nejprve jeden ukončete.',
        'Disconnected.': 'Odpojeno.',
        'Reconnected. This is a new shell: the one before ended with the connection.': 'Znovu připojeno. Toto je nový shell: předchozí skončil se spojením.',
        '%(why)s Press Reconnect to try again.': '%(why)s Stiskněte Připojit znovu a zkuste to ještě jednou.',
        '%(why)s Trying again in %(n)s s…': '%(why)s Další pokus za %(n)s s…',
        'just now': 'právě teď',
        '%(n)s min': '%(n)s min',
        '%(n)s h': '%(n)s h',
        'End': 'Ukončit',
        'End the shell on %(device)s in %(dir)s': 'Ukončit shell na %(device)s v %(dir)s',
        'End this shell?': 'Ukončit tento shell?',
        'Whatever is running in it stops, and what it showed is gone.': 'Co v něm běží, se zastaví, a co zobrazil, zmizí.',
        'End shell': 'Ukončit shell',
        'The browser did not allow reading the clipboard. Use its own paste (the menu, or Shift+Insert).': 'Prohlížeč nedovolil číst schránku. Použijte jeho vlastní vložení (nabídka nebo Shift+Insert).',
        'running': 'běží',
        'not run': 'nespuštěno',
        'Still running.': 'Stále běží.',
        'Where this chat runs': 'Kde tento chat běží',
        'Folder': 'Složka',
        'Allow once': 'Povolit jednou',
        'Always allow': 'Povolit vždy',
        'Deny, and say why': 'Zamítnout a říct proč',
        'Details': 'Podrobnosti',
        'Back to the report': 'Zpět na zprávu',
        'Reports': 'Zprávy',
        'All schedules': 'Všechny plány',
        'Unread only': 'Jen nepřečtené',
        'No reports match.': 'Žádná zpráva neodpovídá.',
        'No reports yet. A scheduled task files one when it has something to tell you.': 'Zatím žádné zprávy. Naplánovaná úloha ji založí, když vám má co říct.',
        'Unread': 'Nepřečteno',
        'Important': 'Důležité',
        'Continue this report as a conversation. It stays under Reports.': 'Pokračujte v této zprávě jako v konverzaci. Zůstane mezi Zprávami.',
        'Reply': 'Odpovědět',
        'Delete this report? The conversation that continued it goes with it.': 'Smazat tuto zprávu? Konverzace, která na ni navázala, se smaže s ní.',
        'Open the conversation': 'Otevřít konverzaci',
        'Also save each report as a file': 'Každou zprávu uložit také jako soubor',
        'In your reports folder, as Markdown, beside the report under Reports.': 'Do vaší složky se zprávami, jako Markdown, vedle zprávy ve Zprávách.',
        'Notify when': 'Kdy upozornit',
        'A report every time, also when nothing was found.': 'Zpráva pokaždé, i když se nic nenašlo.',
        'When…': 'Když…',
        'A report only when this holds; otherwise the run leaves one line in the history.': 'Zpráva jen tehdy, když toto platí; jinak běh zanechá jeden řádek v historii.',
        'When to write a report': 'Kdy napsat zprávu',
        'No report and no notification: each run is only a line in the history.': 'Žádná zpráva ani upozornění: každý běh je jen řádek v historii.',
        'Also saved as a file in your reports folder': 'Ukládají se také jako soubor do vaší složky se zprávami',
        'Open the run': 'Otevřít běh',
        'Open the file': 'Otevřít soubor',
        'That report no longer exists.': 'Tato zpráva už neexistuje.',
        'New report': 'Nová zpráva',
        'Stops it running and removes the chats its runs worked in. Its reports stay under Reports.': 'Zastaví jej a odstraní konverzace, ve kterých jeho běhy pracovaly. Jeho zprávy zůstanou ve Zprávách.',
        'Remove this schedule? It will stop running, and the chats of its runs are removed. Its reports stay.': 'Odstranit tento plán? Přestane běžet a konverzace jeho běhů se odstraní. Jeho zprávy zůstanou.',
        'HTML pages in answers (experimental)': 'HTML stránky v odpovědích (experimentální)',
        'Let models add pages to their answers': 'Povolit modelům přidávat do odpovědí stránky',
        'Can write HTML pages': 'Umí psát HTML stránky',
        'Pages in answers': 'Stránky v odpovědích',
        'Experimental. The model may add a small page — a chart, a diagram — to an answer, shown here in a sealed frame without scripts or network access.': 'Experimentální. Model může k odpovědi přidat malou stránku — graf, diagram — zobrazenou zde v uzavřeném rámci bez skriptů a přístupu k síti.',
        'Pages in answers are switched off here.': 'Stránky v odpovědích jsou zde vypnuté.',
        'Writing the page…': 'Píše se stránka…',
        'The page “%(title)s”, sealed off from this application': 'Stránka „%(title)s“, oddělená od této aplikace',
        'This answer has a page: %(title)s': 'Tato odpověď má stránku: %(title)s',
        'Open larger': 'Otevřít větší',
        'View source': 'Zobrazit zdroj',
        'Pages in answers are not offered in this chat.': 'Stránky v odpovědích se v této konverzaci nenabízejí.',
        'New report: %(title)s': 'Nová zpráva: %(title)s',
        "A report's conversation stays with its report: it cannot be archived, pinned or moved.": 'Konverzace ke zprávě zůstává u své zprávy: nelze ji archivovat, připnout ani přesunout.',
        "A model may then put a small page — a chart, a diagram, a table laid out with colour — into its answer, shown in a sealed frame at that place. This switch is all it takes: pages are then on in every chat, and a person can switch them off in a chat's settings. The page is shown without scripts and without any network access: HTML, CSS and drawings only. On a phone and in a terminal there is a one-line note in its place. Experimental: off by default, and it may change.": 'Model pak může do odpovědi vložit malou stránku — graf, diagram, barevně uspořádanou tabulku — zobrazenou na tom místě v uzavřeném rámci. Tento přepínač stačí: stránky jsou pak zapnuté v každé konverzaci a uživatel je může vypnout v nastavení konverzace. Stránka se zobrazuje bez skriptů a bez přístupu k síti: jen HTML, CSS a kresby. Na telefonu a v terminálu je na jejím místě jednořádková poznámka. Experimentální: ve výchozím stavu vypnuto a může se změnit.',
        'Tick this for a model that writes a working, self-contained page when asked — the larger models do, the small ones mostly do not. It matters where pages in answers are offered on chosen models only (<a href="/admin/general">General</a>): there an unticked model is simply not asked to. Where they are offered on all models, every model has them.': 'Zaškrtněte u modelu, který na požádání napíše funkční, samostatnou stránku — větší modely to umí, malé většinou ne. Záleží na tom tam, kde se stránky v odpovědích nabízejí jen vybraným modelům (<a href="/admin/general">Obecné</a>): tam nezaškrtnutý model o ně prostě není požádán. Kde se nabízejí všem modelům, má je každý model.',
        'Which models may write pages': 'Které modely smějí psát stránky',
        'Only the models marked “Can write HTML pages”': 'Jen modely označené „Umí psát HTML stránky“',
        'Pages are off: no model is offered them.': 'Stránky jsou vypnuté: nenabízejí se žádnému modelu.',
        '%(able)s of %(all)s chat models are offered pages now.': 'Stránky se teď nabízejí %(able)s z %(all)s konverzačních modelů.',
        'A model is marked on its own page, under <a href="/admin/models">Models</a>.': 'Model se označuje na jeho vlastní stránce, v části <a href="/admin/models">Modely</a>.',
        "Not available with this model: pages are offered only on models an administrator chose (Admin → General).": "S tímto modelem nedostupné: stránky se nabízejí jen modelům, které vybral správce (Správa → Obecné).",
        'Not available in an agent chat.': 'V konverzaci s agentem nedostupné.',
        'Not available in this chat.': 'V této konverzaci nedostupné.',
        'Open in viewer': 'Otevřít v prohlížeči souborů',
        'Run page': 'Spustit stránku',
        'This page has scripts or other parts that only work when it runs, so it is not shown until you run it. It runs sealed off from LLeMbas.': 'Tato stránka má skripty nebo jiné části, které fungují jen při spuštění, proto se nezobrazí, dokud ji nespustíte. Běží odděleně od LLeMbas.',
    }
)

MESSAGES.update(
    {
        "The provider has no balance to read with a model key and does not say what a reply cost: a cost here is this instance's estimate from the model's prices.": 'Poskytovatel nemá zůstatek, který by šel přečíst klíčem k modelům, a neříká, kolik odpověď stála: cena zde je odhad této instance z cen modelu.',
        'Region': 'Region',
        'As typed above': 'Jak je napsáno výše',
        "Fills the base URL, which stays editable. A key works only with the address of its own product and region; for a workspace's own host, change the host and keep the path.": 'Vyplní základní URL, kterou lze dál upravovat. Klíč funguje jen s adresou vlastního produktu a regionu; pro vlastní hostitel pracovního prostoru změňte hostitele a cestu ponechte.',
        "This key does not look like one for this type: a plan's key starts with sk-sp-, a pay-as-you-go key does not. A key works only with its own product's address.": 'Tento klíč nevypadá jako klíč pro tento typ: klíč plánu začíná na sk-sp-, klíč placený podle spotřeby ne. Klíč funguje jen s adresou vlastního produktu.',
        "This model's connection is a subscription. Its replies are counted — tokens, cached tokens, time — and never priced: a figure per token would be made up. What the plan has left is in the provider's console.": 'Připojení tohoto modelu je předplatné. Jeho odpovědi se počítají — tokeny, tokeny z mezipaměti, čas — a nikdy se neoceňují: částka za token by byla vymyšlená. Kolik v plánu zbývá, je v konzoli poskytovatele.',
        "Replace {WorkspaceId} in the base URL with your workspace's id: the provider's console shows the whole host.": 'Nahraďte {WorkspaceId} v základní URL identifikátorem svého pracovního prostoru: konzole poskytovatele ukazuje celého hostitele.',
        "%(model)s is on a connection for interactive use only: its provider's terms do not allow scheduled or background work. Choose a model on a pay-as-you-go connection.": '%(model)s je na připojení určeném jen pro interaktivní použití: podmínky jeho poskytovatele nedovolují naplánovanou práci ani práci na pozadí. Vyberte model na připojení placeném podle spotřeby.',
        "This chat's model is on a connection for interactive use only, and compacting is background work its provider's terms do not allow. It needs the same model on a pay-as-you-go connection, or a default model that is not interactive-only.": 'Model tohoto chatu je na připojení určeném jen pro interaktivní použití a shrnutí je práce na pozadí, kterou podmínky jeho poskytovatele nedovolují. Potřebuje stejný model na připojení placeném podle spotřeby, nebo výchozí model, který není jen pro interaktivní použití.',
        'Singapore (international)': 'Singapur (mezinárodní)',
        'China (Beijing)': 'Čína (Peking)',
        'US (Virginia)': 'USA (Virginie)',
        'China (Hong Kong)': 'Čína (Hongkong)',
        "Germany (Frankfurt), your workspace's host": 'Německo (Frankfurt), hostitel vašeho pracovního prostoru',
        "Japan (Tokyo), your workspace's host": 'Japonsko (Tokio), hostitel vašeho pracovního prostoru',
        'Token Plan, Singapore': 'Token Plan, Singapur',
        'Token Plan, China (Beijing)': 'Token Plan, Čína (Peking)',
        'Coding Plan (international)': 'Coding Plan (mezinárodní)',
        'Alibaba Cloud Model Studio (pay-as-you-go)': 'Alibaba Cloud Model Studio (platba podle spotřeby)',
        'Alibaba Cloud Model Studio (Token Plan, Coding Plan)': 'Alibaba Cloud Model Studio (Token Plan, Coding Plan)',
        "The plan's quota is used up. The provider does not fall back to pay-as-you-go: wait for the plan's next month, add to the plan, or choose a model on another connection.": 'Kvóta plánu je vyčerpaná. Poskytovatel nepřechází na platbu podle spotřeby: počkejte na další měsíc plánu, plán rozšiřte, nebo vyberte model na jiném připojení.',
        "That model is on a connection for interactive use only: its provider's terms do not allow scheduled work. Choose a model on a pay-as-you-go connection.": 'Tento model je na připojení určeném jen pro interaktivní použití: podmínky jeho poskytovatele nedovolují naplánovanou práci. Vyberte model na připojení placeném podle spotřeby.',
    }
)

MESSAGES.update(
    {
        'Last used here: %(model)s. A new chat in this directory starts on it unless you choose another.': 'Naposledy zde použitý: %(model)s. Nový chat v této složce začne na něm, pokud nevyberete jiný.',
        "Runs on this server, like a chat: with the server's tools (search, your files here, memory) and on a scheduling model.": 'Běží na tomto serveru jako chat: s nástroji serveru (vyhledávání, vaše soubory zde, paměť) a na modelu určeném pro plánování.',
        'Agentic': 'Agentní',
        "Runs on one of your computers, in one folder there, as an agent: with the agent's tools on that computer — its files and its shell — under the computer's own limits. It belongs to that computer and folder.": 'Běží na jednom z vašich počítačů, v jedné složce na něm, jako agent: s nástroji agenta na tom počítači — jeho soubory a jeho shellem — v rámci vlastních omezení počítače. Patří k tomu počítači a složce.',
        'None of your computers accepts scheduled work now. Link one and switch on “Accept scheduled work” in its LLeMbas CLI (lembas service scheduled on).': 'Žádný z vašich počítačů teď nepřijímá naplánovanou práci. Propojte některý a zapněte „Accept scheduled work“ v jeho LLeMbas CLI (lembas service scheduled on).',
        "The computer must allow it: “Accept scheduled work” in its LLeMbas CLI (lembas service scheduled on). When it is not linked at the time of a run, the run waits for it; if it has not come back before the run's time has passed, the run is recorded as missed and you are told.": 'Počítač to musí povolit: „Accept scheduled work“ v jeho LLeMbas CLI (lembas service scheduled on). Když v čase spuštění není propojen, spuštění na něj počká; pokud se nevrátí, než čas spuštění uplyne, spuštění se zaznamená jako zmeškané a dozvíte se o tom.',
        'Browse': 'Procházet',
        "The folder's usual model": 'Obvyklý model složky',
        "The folder's usual model is the one you last used in that folder on that computer — the computer remembers it, and each run asks it — or your default model where there is none. A model chosen here is the run's, whatever the folder's is. A run never changes the folder's model.": 'Obvyklý model složky je ten, který jste v té složce na tom počítači použili naposledy — počítač si ho pamatuje a každé spuštění se ho na něj zeptá — nebo váš výchozí model, pokud žádný není. Model vybraný zde je modelem spuštění, ať je model složky jakýkoli. Spuštění nikdy nemění model složky.',
        "the folder's usual model": 'obvyklý model složky',
    }
)

MESSAGES.update(
    {
        "Interactive use only: the provider's terms forbid automated services, batch scripts and scheduled background jobs on a plan, and a key used for them can be suspended. So this server sends no scheduled or background work of its own to this connection — it goes to a pay-as-you-go one, or is not done — and refuses its models to personal API keys. A linked LLeMbas CLI may use them and is trusted to keep its own scheduled and background calls off them. A plan is sold for its subscriber's own use in coding and agent tools; whether this instance's use fits is yours to judge.": 'Jen pro interaktivní použití: podmínky poskytovatele zakazují na předplaceném plánu automatizované služby, dávkové skripty a naplánované úlohy na pozadí a klíč použitý k nim může být pozastaven. Tento server proto na toto připojení neposílá žádnou vlastní naplánovanou práci ani práci na pozadí — jde na připojení placené podle spotřeby, nebo se neprovede — a jeho modely odmítá osobním API klíčům. Propojené LLeMbas CLI je používat může a důvěřuje se mu, že na ně neposílá vlastní naplánovaná volání ani volání na pozadí. Plán se prodává pro vlastní použití předplatitele v nástrojích pro programování a v agentech; zda mu použití v této instanci odpovídá, musíte posoudit vy.',
        'The earlier turns of this chat were not summarised: its model is on a connection for interactive use only, and there is no other model to ask for the summary. Switch model or start a new chat before the conversation outgrows this one.': 'Dřívější části tohoto chatu nebyly shrnuty: jeho model je na připojení určeném jen pro interaktivní použití a není jiný model, který by šlo o shrnutí požádat. Změňte model nebo začněte nový chat dřív, než konverzace tento model přeroste.',
    }
)

# Media from connections: speech and pictures a connection carries itself.
MESSAGES.update(
    {
        "Use this connection's own speech models for its chats": 'Pro chaty na tomto připojení používat jeho vlastní modely řeči',
        "Use this connection's own image model for its chats": 'Pro chaty na tomto připojení používat jeho vlastní obrázkový model',
        'On': 'Zap.',
        'Speech to text': 'Přepis řeči',
        'Text to speech': 'Čtení nahlas',
        'model id': 'id modelu',
        'voice': 'hlas',
        'per minute': 'za minutu',
        'per 1M characters': 'za 1 mil. znaků',
        'per picture': 'za obrázek',
        "On a plan this is for a person's own turns only — dictation, a reply they asked to hear, a picture inside their own reply — never for scheduled work or a personal API key, and it is counted, not priced.": 'Na předplaceném plánu je to jen pro vlastní tahy člověka — diktování, odpověď, kterou si nechal přečíst, obrázek ve vlastní odpovědi — nikdy pro naplánovanou práci ani osobní API klíč, a počítá se, neoceňuje.',
        'QwenCloud, Singapore': 'QwenCloud, Singapur',
        'QwenCloud, US (Virginia)': 'QwenCloud, USA (Virginie)',
        'QwenCloud, Germany (Frankfurt)': 'QwenCloud, Německo (Frankfurt)',
        'QwenCloud, Japan (Tokyo)': 'QwenCloud, Japonsko (Tokio)',
        'QwenCloud, China (Hong Kong)': 'QwenCloud, Čína (Hongkong)',
        'QwenCloud, China (Beijing)': 'QwenCloud, Čína (Peking)',
        'Token Plan, QwenCloud': 'Token Plan, QwenCloud',
        "This connection's base URL is not an address.": 'Základní URL tohoto připojení není adresa.',
        '%(name)s answered %(status)s: %(said)s': '%(name)s odpověděl %(status)s: %(said)s',
        "The provider's answer named no result.": 'Odpověď poskytovatele neuvedla žádný výsledek.',
        "The provider's result could not be fetched: %(why)s": 'Výsledek od poskytovatele se nepodařilo stáhnout: %(why)s',
        "The provider's result is larger than this server keeps.": 'Výsledek od poskytovatele je větší, než tento server uchovává.',
        'Nothing is configured to do that on this instance.': 'Na této instanci k tomu není nic nastaveno.',
        'The image endpoint returned a picture that could not be read.': 'Koncový bod pro obrázky vrátil obrázek, který se nepodařilo přečíst.',
        'The image endpoint returned no picture.': 'Koncový bod pro obrázky nevrátil žádný obrázek.',
        'That recording is longer than this provider transcribes at once.': 'Tato nahrávka je delší, než tento poskytovatel přepíše najednou.',
        'The speech endpoint returned audio that could not be read.': 'Koncový bod pro řeč vrátil zvuk, který se nepodařilo přečíst.',
        'The speech endpoint returned no audio.': 'Koncový bod pro řeč nevrátil žádný zvuk.',
        "Transcribed by %(source)s: this chat's own speech model did not answer.": 'Přepsal %(source)s: vlastní model řeči tohoto chatu neodpověděl.',
        "Read by %(source)s: this chat's own speech model did not answer.": 'Přečetl %(source)s: vlastní model řeči tohoto chatu neodpověděl.',
    }
)
MESSAGES["The endpoint's answer is larger than this server reads."] = 'Odpověď koncového bodu je větší, než tento server čte.'
MESSAGES['The image endpoint returned something that is not a picture.'] = 'Koncový bod pro obrázky vrátil něco, co není obrázek.'
MESSAGES['The picture is larger than this instance stores.'] = 'Obrázek je větší, než tato instance ukládá.'

# Files: copy, the folder picker, selecting several, the trash for good, limits.
MESSAGES['The limits of the file tree itself, apart from what a chat may be handed above.'] = 'Limity samotného stromu souborů, vedle toho, co lze předat chatu výše.'
MESSAGES['Largest file uploaded to Files'] = 'Největší soubor nahraný do Souborů'
MESSAGES['Megabytes. A larger file is refused, with a message that says so.'] = 'Megabajty. Větší soubor je odmítnut se zprávou, která to řekne.'
MESSAGES['Largest download as a zip'] = 'Největší stažení jako zip'
MESSAGES['Megabytes of files, before they are packed. A larger selection is refused before anything is sent.'] = 'Megabajty souborů před zabalením. Větší výběr je odmítnut dřív, než se cokoli odešle.'
MESSAGES['Selected'] = 'Vybráno'
MESSAGES['Copy to…'] = 'Kopírovat do…'
MESSAGES['Download as a zip'] = 'Stáhnout jako zip'
MESSAGES['Clear the selection'] = 'Zrušit výběr'
MESSAGES['Select everything here'] = 'Vybrat vše zde'
MESSAGES['Remove everything in the trash for good? This cannot be undone.'] = 'Trvale odstranit vše v koši? Nelze to vrátit zpět.'
MESSAGES['Empty the trash'] = 'Vysypat koš'
MESSAGES['Remove “%(name)s” for good? This cannot be undone.'] = 'Trvale odstranit „%(name)s“? Nelze to vrátit zpět.'
MESSAGES['Remove for good'] = 'Odstranit trvale'
MESSAGES['Remove %(name)s for good'] = 'Trvale odstranit %(name)s'
MESSAGES['%(name)s is larger than %(n)s MB, the most that can be uploaded here.'] = '%(name)s je větší než %(n)s MB, což je nejvíc, co sem lze nahrát.'
MESSAGES['Copied as %(name)s.'] = 'Zkopírováno jako %(name)s.'
MESSAGES['Choose at least one file or folder.'] = 'Vyberte alespoň jeden soubor nebo složku.'
MESSAGES['Done: %(done)s. Not done: %(failed)s. %(reason)s'] = 'Hotovo: %(done)s. Nepodařilo se: %(failed)s. %(reason)s'
MESSAGES['Moved: %(n)s.'] = 'Přesunuto: %(n)s.'
MESSAGES['Copied: %(n)s.'] = 'Zkopírováno: %(n)s.'
MESSAGES['Moved to the trash: %(n)s.'] = 'Přesunuto do koše: %(n)s.'
MESSAGES['That is more than %(n)s MB, the most a zip may hold. Choose less.'] = 'To je víc než %(n)s MB, což je nejvíc, co zip smí obsahovat. Vyberte méně.'
MESSAGES['Removed for good.'] = 'Trvale odstraněno.'
MESSAGES['There is no text to save.'] = 'Není tu žádný text k uložení.'
MESSAGES['At most %(n)s files or folders at once.'] = 'Nejvýše %(n)s souborů nebo složek najednou.'
MESSAGES['That is not something to do.'] = 'Tohle udělat nelze.'
MESSAGES['Choose a folder.'] = 'Vyberte složku.'
MESSAGES['No folder chosen yet.'] = 'Zatím není vybrána žádná složka.'
MESSAGES['Move to which folder?'] = 'Do které složky přesunout?'
MESSAGES['Move here'] = 'Přesunout sem'
MESSAGES['Copy to which folder?'] = 'Do které složky kopírovat?'
MESSAGES['Copy here'] = 'Kopírovat sem'
MESSAGES['%(n)s selected'] = 'Vybráno: %(n)s'
MESSAGES['Move the %(n)s selected to the trash? They can be restored from there.'] = 'Přesunout vybrané (%(n)s) do koše? Odtud je lze obnovit.'
MESSAGES['shared sign-in'] = 'společné přihlášení'
MESSAGES['each person signs in'] = 'každý se přihlašuje sám'
MESSAGES['%(count)s signed in'] = 'přihlášených: %(count)s'
MESSAGES['How it is signed in to'] = 'Jak se k němu přihlašuje'
MESSAGES['Nothing — the server is open'] = 'Nijak — server je otevřený'
MESSAGES['A secret this instance sends'] = 'Tajný klíč, který posílá tato instance'
MESSAGES["OAuth — people sign in at the server's provider"] = 'OAuth — lidé se přihlašují u poskytovatele serveru'
MESSAGES['Where to sign in is read from the server itself. Most servers also register this instance by themselves, and the three fields below stay empty.'] = 'Kde se přihlašuje, se přečte ze samotného serveru. Většina serverů si tuto instanci také sama zaregistruje a tři pole níže zůstanou prázdná.'
MESSAGES['Client ID'] = 'ID klienta'
MESSAGES['Only for a provider where applications are registered by hand. The redirect address to register there is <code>%(address)s</code>.'] = 'Jen pro poskytovatele, kde se aplikace registrují ručně. Adresa přesměrování, kterou je tam třeba zaregistrovat, je <code>%(address)s</code>.'
MESSAGES['Client secret'] = 'Tajný klíč klienta'
MESSAGES['Separated by spaces. Empty asks for what the server itself names.'] = 'Oddělené mezerami. Prázdné pole žádá to, co uvádí sám server.'
MESSAGES['One shared sign-in for everyone allowed to use this server'] = 'Jedno společné přihlášení pro všechny, kdo smějí tento server používat'
MESSAGES["Off, each person signs in with an account of their own, and a person who has not is not offered this server's tools. On, an administrator signs in once and everyone acts as that account: whatever it may read or change there, every one of them may, through a model."] = 'Když je vypnuto, každý se přihlašuje vlastním účtem a kdo se nepřihlásil, tomu se nástroje tohoto serveru nenabízejí. Když je zapnuto, správce se přihlásí jednou a všichni jednají jako tento účet: co tam smí číst nebo měnit on, smí přes model každý z nich.'
MESSAGES['Signed in now: %(count)s. Changing the address or the client signs everyone out.'] = 'Nyní přihlášených: %(count)s. Změna adresy nebo klienta všechny odhlásí.'
MESSAGES['Sign in to an MCP server'] = 'Přihlášení k serveru MCP'
MESSAGES["Signed in. The server's tools are offered in your chats from now on. You can close this tab."] = 'Přihlášeno. Nástroje serveru se odteď nabízejí ve vašich konverzacích. Tuto kartu můžete zavřít.'
MESSAGES['Server'] = 'Server'
MESSAGES['Address'] = 'Adresa'
MESSAGES['This server has one shared sign-in. Everyone allowed to use it acts as the account you sign in with.'] = 'Tento server má jedno společné přihlášení. Každý, kdo ho smí používat, jedná jako účet, kterým se přihlásíte.'
MESSAGES['You reached this instance over plain HTTP. Most providers only send a sign-in back to an https address, and may refuse this one.'] = 'Na tuto instanci jste přišli přes nešifrované HTTP. Většina poskytovatelů vrátí přihlášení jen na adresu https a tuto může odmítnout.'
MESSAGES["The provider's page is ready."] = 'Stránka poskytovatele je připravena.'
MESSAGES['Continue to the provider'] = 'Pokračovat k poskytovateli'
MESSAGES["You are sent to the server's own sign-in page and come back here. This instance keeps the sign-in encrypted and never shows it."] = 'Budete přesměrováni na vlastní přihlašovací stránku serveru a vrátíte se sem. Tato instance uchovává přihlášení zašifrované a nikdy ho nezobrazí.'
MESSAGES['This server has one shared sign-in, which an administrator makes.'] = 'Tento server má jedno společné přihlášení, které provádí správce.'
MESSAGES['Back to settings'] = 'Zpět do nastavení'
MESSAGES['signed in'] = 'přihlášeno'
MESSAGES['as %(account)s'] = 'jako %(account)s'
MESSAGES['by %(who)s'] = 'přihlásil %(who)s'
MESSAGES['renewed by itself'] = 'obnovuje se samo'
MESSAGES['until %(when)s'] = 'do %(when)s'
MESSAGES['needs sign-in'] = 'je třeba se přihlásit'
MESSAGES['not signed in'] = 'nepřihlášeno'
MESSAGES['%Y-%m-%d %H:%M'] = '%Y-%m-%d %H:%M'
MESSAGES['Sign-ins to MCP servers'] = 'Přihlášení k serverům MCP'
MESSAGES["These servers are used with an account of your own there. A server's tools are offered in your chats while you are signed in to it."] = 'Tyto servery se používají s vaším vlastním účtem u nich. Nástroje serveru se ve vašich konverzacích nabízejí, dokud jste k němu přihlášeni.'
MESSAGES['Added %(name)s. Sign in to it to discover its tools.'] = 'Přidán %(name)s. Přihlaste se k němu, aby se zjistily jeho nástroje.'
MESSAGES['Signed out of %(name)s, and its provider withdrew the sign-in.'] = 'Odhlášeno z %(name)s a poskytovatel přihlášení zrušil.'
MESSAGES['Signed out of %(name)s.'] = 'Odhlášeno z %(name)s.'
MESSAGES['This cell is longer than is shown here.'] = 'Tato buňka je delší, než se zde zobrazuje.'
MESSAGES['A picture the notebook made'] = 'Obrázek, který vytvořil zápisník'
MESSAGES['An output of the type %(type)s is not shown here.'] = 'Výstup typu %(type)s se zde nezobrazuje.'
MESSAGES['This notebook has no cells.'] = 'Tento zápisník nemá žádné buňky.'
MESSAGES['%(n)s more cells are not shown.'] = 'Dalších %(n)s buněk se nezobrazuje.'
MESSAGES['Show as text'] = 'Zobrazit jako text'
MESSAGES['%(name)s, drawn sealed off from this application'] = '%(name)s, vykresleno odděleně od této aplikace'
MESSAGES['What is inside this kind of archive cannot be listed here.'] = 'Obsah tohoto druhu archivu zde nelze vypsat.'
MESSAGES['This archive could not be read.'] = 'Tento archiv se nepodařilo přečíst.'
MESSAGES['Only the first %(n)s entries are listed.'] = 'Vypsáno je jen prvních %(n)s položek.'
MESSAGES['%(n)s entries. Nothing is unpacked here.'] = 'Položek: %(n)s. Nic se zde nerozbaluje.'
MESSAGES['There is no viewer for this kind of file.'] = 'Pro tento druh souboru není prohlížeč.'
MESSAGES['Only the first rows and columns are laid out. The text has all of it.'] = 'Do tabulky jsou rozloženy jen první řádky a sloupce. Text obsahuje vše.'
MESSAGES['Show as a table'] = 'Zobrazit jako tabulku'
MESSAGES['This file could not be shown here. It can still be downloaded.'] = 'Tento soubor se zde nepodařilo zobrazit. Stále jej lze stáhnout.'
MESSAGES['More pages'] = 'Další strany'
MESSAGES['This model is stored in a way this viewer cannot read. It can still be downloaded.'] = 'Tento model je uložen způsobem, který tento prohlížeč neumí číst. Stále jej lze stáhnout.'
MESSAGES['This model keeps its data in other files, which cannot be read here. It can still be downloaded.'] = 'Tento model má data v jiných souborech, které zde nelze číst. Stále jej lze stáhnout.'
MESSAGES['This browser cannot draw 3D here.'] = 'Tento prohlížeč zde neumí kreslit 3D.'
MESSAGES['Drag to turn it, scroll to zoom.'] = 'Tažením jej otočíte, kolečkem přiblížíte.'
MESSAGES['Only part of this model is drawn.'] = 'Vykreslena je jen část tohoto modelu.'

# --- The unified Connections, Models and Media pages (2.x): 171 strings ---
MESSAGES['Test'] = 'Ověřit'
MESSAGES['Media'] = 'Média'
MESSAGES['%(name)s is on. Switch it off — applies at once.'] = 'Model %(name)s je zapnutý. Vypnout — projeví se ihned.'
MESSAGES['%(name)s is off. Switch it on — applies at once.'] = 'Model %(name)s je vypnutý. Zapnout — projeví se ihned.'
MESSAGES['Applies at once'] = 'Projeví se ihned'
MESSAGES['Off'] = 'Vyp.'
MESSAGES['Sections'] = 'Části'
MESSAGES['Where it is'] = 'Kde je'
MESSAGES['Enabled — its models are offered'] = 'Zapnuto — jeho modely se nabízejí'
MESSAGES['Options'] = 'Možnosti'
MESSAGES['Longest generation, in seconds'] = 'Nejdelší generování, v sekundách'
MESSAGES['A generation is tens of seconds, and a queue in front of it can be minutes. After this long the reply stops waiting.'] = 'Generování trvá desítky sekund a fronta před ním může trvat minuty. Po této době odpověď přestane čekat.'
MESSAGES["Preserve VRAM: unload the chat's model while this ComfyUI draws"] = 'Šetřit VRAM: uvolnit model konverzace, zatímco toto ComfyUI kreslí'
MESSAGES["For a machine that cannot hold a chat model and a checkpoint at once. The chat's connection is asked to unload (its Unload URL), and the ComfyUI is freed afterwards. It makes every picture slower; leave it off where there is memory for both."] = 'Pro stroj, který neudrží model konverzace a checkpoint najednou. Připojení konverzace se požádá o uvolnění (jeho URL pro uvolnění) a ComfyUI se potom uvolní. Každý obrázek to zpomalí; nechte vypnuté tam, kde je paměť na obojí.'
MESSAGES['What it was found to have'] = 'Co se u něj zjistilo'
MESSAGES['%(samplers)s samplers and %(schedulers)s schedulers. Its checkpoints are under Models. Test asks again.'] = 'Vzorkovače: %(samplers)s, plánovače: %(schedulers)s. Jeho checkpointy jsou v části Modely. Ověřit se zeptá znovu.'
MESSAGES["Everything this connection offers: the chat models it lists, and the speech and picture models added to it. A line opens the model's own page."] = 'Všechno, co toto připojení nabízí: modely pro konverzace, které vypisuje, a modely pro řeč a obrázky, které k němu byly přidány. Řádek otevře vlastní stránku modelu.'
MESSAGES["A ComfyUI's models are its checkpoints. Refresh asks it which it has; a new one arrives switched off, so a list you narrowed stays narrow."] = 'Modely ComfyUI jsou jeho checkpointy. Obnovit se ho zeptá, které má; nový přibude vypnutý, takže seznam, který jste zúžili, zůstane úzký.'
MESSAGES["A speech server's models are the ids it is asked with: one that transcribes, one that reads aloud. They are typed, not found."] = 'Modely řečového serveru jsou id, pod kterými se volá: jedno přepisuje, jedno čte nahlas. Zadávají se ručně, nehledají se.'
MESSAGES['Refresh from the provider'] = 'Obnovit od poskytovatele'
MESSAGES['No models here yet.'] = 'Zatím tu nejsou žádné modely.'
MESSAGES['Add a model'] = 'Přidat model'
MESSAGES['Capability'] = 'Schopnost'
MESSAGES['Model id'] = 'Id modelu'
MESSAGES['As the provider spells it: the name sent with every request.'] = 'Jak ho píše poskytovatel: název posílaný s každým požadavkem.'
MESSAGES['This provider documents: %(models)s.'] = 'Tento poskytovatel uvádí: %(models)s.'
MESSAGES['Add model'] = 'Přidat model'
MESSAGES['Speech and pictures for its own chats'] = 'Řeč a obrázky pro jeho vlastní konverzace'
MESSAGES["A chat whose model is on this connection uses these when the switch is on and a model of that kind is ticked — the first ticked one. Otherwise, and once when this connection's own does not answer, the instance's default under Media is used; the result says which answered. A chat on another connection is never sent here unless you make one of these the default there."] = 'Konverzace, jejíž model je na tomto připojení, je používá, když je přepínač zapnutý a je zaškrtnutý model toho druhu — první zaškrtnutý. Jinak, a jednou i tehdy, když vlastní model tohoto připojení neodpoví, se použije výchozí model instance z části Média; výsledek říká, který odpověděl. Konverzace na jiném připojení se sem nikdy nepošle, pokud tam některý z těchto modelů nenastavíte jako výchozí.'
MESSAGES['Its media models'] = 'Jeho modely pro média'
MESSAGES["Ticked is on. A model's voice, options and price are on its own page; new ones are added under Models."] = 'Zaškrtnutý je zapnutý. Hlas, možnosti a cena modelu jsou na jeho vlastní stránce; nové se přidávají v části Modely.'
MESSAGES['None yet. Add a speech or picture model under Models.'] = 'Zatím žádné. Přidejte model pro řeč nebo obrázky v části Modely.'
MESSAGES['A workflow is a ComfyUI graph with holes where the prompt, the checkpoint and the numbers go. A model picks one by the name and description you give it.'] = 'Pracovní postup je graf ComfyUI s mezerami tam, kam patří pokyn, checkpoint a čísla. Model si jeden vybere podle názvu a popisu, které mu dáte.'
MESSAGES['every ComfyUI'] = 'každé ComfyUI'
MESSAGES['The first in the list'] = 'První v seznamu'
MESSAGES['Used when neither the model nor the chat names one.'] = 'Použije se, když žádný neurčí model ani konverzace.'
MESSAGES['No workflow yet. Without one this ComfyUI has nothing to draw with.'] = 'Zatím žádný pracovní postup. Bez něj toto ComfyUI nemá čím kreslit.'
MESSAGES['Remove this connection'] = 'Odebrat toto připojení'
MESSAGES['Its models go with it: %(chat)s listed and %(media)s added. Existing chats keep their history, and a chat on one of its models has to be moved to another model to go on.'] = 'Jeho modely zmizí s ním: vypsané: %(chat)s, přidané: %(media)s. Stávající konverzace si ponechají historii; konverzaci na některém z jeho modelů je třeba přesunout na jiný model, aby mohla pokračovat.'
MESSAGES['Its workflows stay, for every ComfyUI.'] = 'Jeho pracovní postupy zůstanou, pro každé ComfyUI.'
MESSAGES['One of its models is a default under Media. Removing it leaves that default pointing at nothing until you choose another there: nothing is quietly served in its place.'] = 'Jeden z jeho modelů je výchozí v části Média. Po odebrání nebude tato výchozí volba ukazovat na nic, dokud tam nevyberete jinou: nic se místo ní potichu nepoužije.'
MESSAGES['Add connection'] = 'Přidat připojení'
MESSAGES['What kind of connection'] = 'Jaký druh připojení'
MESSAGES['What is at the address? The kind decides which questions the form asks, and what the connection can offer.'] = 'Co je na té adrese? Druh určuje, na co se formulář ptá a co připojení může nabídnout.'
MESSAGES['http://workstation:8188'] = 'http://workstation:8188'
MESSAGES['http://workstation:8000/v1'] = 'http://workstation:8000/v1'
MESSAGES['Where the ComfyUI answers, without a path. Its checkpoints, samplers and schedulers are asked for as soon as it is added.'] = 'Kde ComfyUI odpovídá, bez cesty. Na jeho checkpointy, vzorkovače a plánovače se zeptáme hned po přidání.'
MESSAGES['The address whose <code>/audio/transcriptions</code> and <code>/audio/speech</code> are asked, usually ending in <code>/v1</code>. One server may do both, or only one.'] = 'Adresa, jejíž <code>/audio/transcriptions</code> a <code>/audio/speech</code> se volají, obvykle končící na <code>/v1</code>. Jeden server může umět obojí, nebo jen jedno.'
MESSAGES['Speech'] = 'Řeč'
MESSAGES["A connection is anything this instance reaches at an address: a provider of chat models, a ComfyUI that draws, a server that transcribes and reads aloud. What each one offers are models, listed under Models; a line here opens the connection's own page."] = 'Připojení je cokoli, co tato instance oslovuje na nějaké adrese: poskytovatel modelů pro konverzace, ComfyUI, které kreslí, server, který přepisuje a čte nahlas. To, co každé nabízí, jsou modely, vypsané v části Modely; řádek zde otevře vlastní stránku připojení.'
MESSAGES['No roads lead anywhere yet. Add a connection and its models appear under Models.'] = 'Zatím odtud nevedou žádné cesty. Přidejte připojení a jeho modely se objeví v části Modely.'
MESSAGES['no models'] = 'žádné modely'
MESSAGES['Speech and pictures, for the whole instance: whether each is on, which model is the default, and what is not any one model\'s. Where it comes from is a <a href="/admin/connections">connection</a>, and how a model is asked is on the <a href="/admin/models">model\'s</a> own page.'] = 'Řeč a obrázky pro celou instanci: zda je každé zapnuté, který model je výchozí a co nepatří žádnému jednotlivému modelu. Odkud to pochází, určuje <a href="/admin/connections">připojení</a>, a jak se model volá, je na vlastní stránce <a href="/admin/models">modelu</a>.'
MESSAGES['Dictation is on'] = 'Diktování je zapnuté'
MESSAGES['Read-aloud is on'] = 'Čtení nahlas je zapnuté'
MESSAGES['Image generation is on'] = 'Generování obrázků je zapnuté'
MESSAGES["Off is off for every source, a connection's own included."] = 'Vypnuto znamená vypnuto pro každý zdroj, včetně vlastního zdroje připojení.'
MESSAGES['An address from an older release (it becomes a connection at the next start)'] = 'Adresa ze starší verze (při příštím startu se z ní stane připojení)'
MESSAGES['Not chosen yet'] = 'Zatím nevybráno'
MESSAGES['(no longer available)'] = '(už není k dispozici)'
MESSAGES['Chosen from the models that are added and switched on. It serves every chat whose own connection has none of its own.'] = 'Vybírá se z modelů, které jsou přidané a zapnuté. Slouží každé konverzaci, jejíž vlastní připojení žádný vlastní nemá.'
MESSAGES["Open the default model's page"] = 'Otevřít stránku výchozího modelu'
MESSAGES['The model chosen as the default can no longer serve: it was removed, switched off, or its connection was. Until you choose again nothing is served by default.'] = 'Model vybraný jako výchozí už sloužit nemůže: byl odebrán nebo vypnut, nebo se to stalo jeho připojení. Dokud nevyberete znovu, ve výchozím stavu se nepoužije nic.'
MESSAGES['No model of this kind is added yet. Add one on a <a href="/admin/connections">connection</a>\'s Models tab.'] = 'Zatím není přidán žádný model tohoto druhu. Přidejte ho na kartě Modely některého <a href="/admin/connections">připojení</a>.'
MESSAGES['The order sources are tried in'] = 'Pořadí, ve kterém se zdroje zkoušejí'
MESSAGES["The chat's own connection, where that connection is set to use its own:"] = 'Vlastní připojení konverzace, pokud je nastaveno, aby používalo své vlastní:'
MESSAGES['none is, at present.'] = 'momentálně žádné.'
MESSAGES['The default above:'] = 'Výchozí model výše:'
MESSAGES['nothing.'] = 'nic.'
MESSAGES["One step, in this direction only, and the answer says which source gave it. A chat on a local model is never sent to a provider unless that provider's model is the default here."] = 'Jeden krok, jen tímto směrem, a odpověď říká, který zdroj ji dal. Konverzace na místním modelu se nikdy nepošle poskytovateli, pokud model toho poskytovatele není zde výchozí.'
MESSAGES['Read replies aloud by default'] = 'Ve výchozím stavu číst odpovědi nahlas'
MESSAGES["Where each person's own setting starts. It forces nothing on anyone."] = 'Odkud vychází vlastní nastavení každého člověka. Nikomu nic nevnucuje.'
MESSAGES['Review of generated pictures'] = 'Posuzování vygenerovaných obrázků'
MESSAGES["A vision model looks at what a ComfyUI drew and says whether to keep it. A provider's model is never reviewed: every retry would be a picture somebody pays for."] = 'Model, který vidí obrázky, se podívá na to, co ComfyUI nakreslilo, a řekne, zda si to ponechat. Model poskytovatele se neposuzuje nikdy: každý další pokus by byl obrázek, za který někdo platí.'
MESSAGES['Review each picture before it is kept'] = 'Posoudit každý obrázek, než se ponechá'
MESSAGES["The chat's own, when it has vision"] = 'Vlastní model konverzace, pokud vidí obrázky'
MESSAGES['Only models marked as having vision can review.'] = 'Posuzovat mohou jen modely označené, že vidí obrázky.'
MESSAGES['Tries'] = 'Pokusy'
MESSAGES['How many pictures may be drawn for one request before the last is kept.'] = 'Kolik obrázků se smí pro jeden požadavek nakreslit, než se ponechá poslední.'
MESSAGES['Limits and price'] = 'Omezení a cena'
MESSAGES['Pictures per API request'] = 'Obrázků na jeden požadavek API'
MESSAGES['The most one <code>/v1/images/generations</code> may ask for.'] = 'Nejvíc, o kolik smí požádat jedno volání <code>/v1/images/generations</code>.'
MESSAGES['Price per picture'] = 'Cena za obrázek'
MESSAGES['For a picture a ComfyUI draws, unless its checkpoint has a price of its own.'] = 'Za obrázek, který nakreslí ComfyUI, pokud jeho checkpoint nemá vlastní cenu.'
MESSAGES['Instructions to the model'] = 'Pokyny pro model'
MESSAGES["Given to every model that can draw, beside the tool's own guidance. Where “always add these words to the negative prompt” lives."] = 'Dostane je každý model, který umí kreslit, vedle vlastních pokynů nástroje. Sem patří „do negativního pokynu vždy přidej tato slova“.'
MESSAGES['Drawing defaults for a ComfyUI'] = 'Výchozí hodnoty kreslení pro ComfyUI'
MESSAGES["What a generation uses when neither the request nor the checkpoint's own page says. Empty is no opinion: the built-in floor applies."] = 'Co generování použije, když nic neurčí požadavek ani vlastní stránka checkpointu. Prázdné znamená bez názoru: platí vestavěné minimum.'
MESSAGES['CFG'] = 'CFG'
MESSAGES['Pictures per run'] = 'Obrázků na běh'
MESSAGES['What to keep out of every picture, unless the request says its own.'] = 'Co nemá být na žádném obrázku, pokud požadavek neuvede vlastní.'
MESSAGES['Kept and listed. Nothing on this instance asks a model of this capability for anything yet.'] = 'Uložen a vypsán. Nic v této instanci zatím model s touto schopností o nic nežádá.'
MESSAGES["There is no Test for a provider's picture model: the only test would be a picture somebody pays for."] = 'Pro obrázkový model poskytovatele žádné Ověřit není: jediným testem by byl obrázek, za který někdo platí.'
MESSAGES['For whoever administers this instance next: what it is, and why it is here.'] = 'Pro toho, kdo bude tuto instanci spravovat příště: co to je a proč to tu je.'
MESSAGES['On — may be used'] = 'Zapnuto — smí se používat'
MESSAGES['Off, it cannot be the default and is not offered to a chat.'] = 'Vypnutý nemůže být výchozí a konverzaci se nenabízí.'
MESSAGES["Off, it serves neither its connection's own chats nor as the default."] = 'Vypnutý neslouží vlastním konverzacím svého připojení ani jako výchozí.'
MESSAGES["This model's connection is a subscription. What it does is counted and never priced: a figure would be made up."] = 'Připojení tohoto modelu je předplatné. Co dělá, se počítá a nikdy neoceňuje: částka by byla vymyšlená.'
MESSAGES["What one picture from this checkpoint costs. Empty takes the instance's price per picture, under Media."] = 'Kolik stojí jeden obrázek z tohoto checkpointu. Prázdné převezme cenu instance za obrázek z části Média.'
MESSAGES["In the connection's currency, in the unit the provider bills in. Empty is free, which is what a server of your own is."] = 'V měně připojení, v jednotce, ve které poskytovatel účtuje. Prázdné znamená zdarma, což vlastní server je.'
MESSAGES['How this model is asked'] = 'Jak se tento model volá'
MESSAGES["Each of these is this model's own. An empty box is no opinion: the instance's setting, or the provider's own default, applies."] = 'Každé z těchto nastavení patří jen tomuto modelu. Prázdné pole znamená bez názoru: platí nastavení instance nebo vlastní výchozí hodnota poskytovatele.'
MESSAGES["The server's own"] = 'Vlastní hlas serveru'
MESSAGES['Read in when a person has chosen none of their own.'] = 'Čte se jím, když si člověk nevybral vlastní.'
MESSAGES["0.25 to 4. A person's own speed wins."] = '0,25 až 4. Vlastní rychlost člověka má přednost.'
MESSAGES['Audio format'] = 'Formát zvuku'
MESSAGES['What the model is asked to answer in.'] = 'V čem má model odpovídat.'
MESSAGES['Language hint'] = 'Nápověda jazyka'
MESSAGES['A code such as en or sk. Empty lets the model detect it, which it usually does best.'] = 'Kód jako en nebo sk. Při prázdném ho model rozpozná sám, což mu obvykle jde nejlépe.'
MESSAGES['More is slower, not always better.'] = 'Víc je pomalejší, ne vždy lepší.'
MESSAGES['How closely to follow the prompt.'] = 'Jak přesně se držet pokynu.'
MESSAGES['Voices'] = 'Hlasy'
MESSAGES['one voice per line'] = 'jeden hlas na řádek'
MESSAGES['The voices this model has, one per line: what a person chooses from where this model is the default. Empty asks the server each time.'] = 'Hlasy, které tento model má, jeden na řádek: z nich si člověk vybírá tam, kde je tento model výchozí. Při prázdném se pokaždé zeptáme serveru.'
MESSAGES['Ask the server for its voices'] = 'Zeptat se serveru na jeho hlasy'
MESSAGES['Sizes'] = 'Velikosti'
MESSAGES['Width x height, one per line; the first is what a picture is drawn at when nothing asks for a size.'] = 'Šířka x výška, jedna na řádek; v první se obrázek kreslí, když o velikost nic nežádá.'
MESSAGES['Remove this model'] = 'Odebrat tento model'
MESSAGES['It is taken off its connection, with its options and its price. Nothing is deleted at the provider.'] = 'Odebere se ze svého připojení i s možnostmi a cenou. U poskytovatele se nic nesmaže.'
MESSAGES['A checkpoint the ComfyUI still has comes back, switched off, at the next refresh.'] = 'Checkpoint, který ComfyUI stále má, se při příštím obnovení vrátí, vypnutý.'
MESSAGES['This is a default under Media. Removing it leaves that default pointing at nothing until you choose another there: nothing is quietly served in its place.'] = 'Tento model je výchozí v části Média. Po odebrání nebude tato výchozí volba ukazovat na nic, dokud tam nevyberete jinou: nic se místo ní potichu nepoužije.'
MESSAGES['Remove the model “%(name)s” from %(connection)s?'] = 'Odebrat model „%(name)s“ z připojení %(connection)s?'
MESSAGES['Icon'] = 'Ikona'
MESSAGES['Limits'] = 'Omezení'
MESSAGES['Longest reply'] = 'Nejdelší odpověď'
MESSAGES['The endpoint says this model writes at most %(n)s tokens in one reply. A ceiling only: no request asks for all of it by default.'] = 'Endpoint uvádí, že tento model napíše v jedné odpovědi nejvýše %(n)s tokenů. Jen strop: žádný požadavek si ho ve výchozím stavu nežádá celý.'
MESSAGES['The endpoint does not say how much this model can write in one reply.'] = 'Endpoint neuvádí, kolik tento model dokáže napsat v jedné odpovědi.'
MESSAGES['Pages and plans'] = 'Stránky a plány'
MESSAGES['Interactive use only'] = 'Jen interaktivní použití'
MESSAGES['Yes — from its connection, <a href="/admin/connections/%(id)s">%(name)s</a>, a provider\'s plan: a person\'s own turns only, never scheduled or background work.'] = 'Ano — podle jeho připojení, <a href="/admin/connections/%(id)s">%(name)s</a>, které je plánem poskytovatele: jen vlastní tahy člověka, nikdy naplánovaná práce ani práce na pozadí.'
MESSAGES['No. Its connection allows scheduled and background work.'] = 'Ne. Jeho připojení dovoluje naplánovanou práci i práci na pozadí.'
MESSAGES["Every model of every connection, whatever it is for: chat, embedding, speech, pictures. A line opens the model's own page; the switch at its end turns it on or off at once."] = 'Každý model každého připojení, ať je k čemukoli: konverzace, embeddingy, řeč, obrázky. Řádek otevře vlastní stránku modelu; přepínač na jeho konci ho ihned zapne nebo vypne.'
MESSAGES['The order of the chat models here is the order people see in the picker, and the <strong>default</strong> is what a new chat starts with.'] = 'Pořadí modelů pro konverzace je zde pořadím, které lidé vidí ve výběru, a <strong>výchozí</strong> je ten, se kterým začíná nová konverzace.'
MESSAGES['Every capability'] = 'Každá schopnost'
MESSAGES['On or off'] = 'Zapnuté nebo vypnuté'
MESSAGES['On and off'] = 'Zapnuté i vypnuté'
MESSAGES['Select every chat model on this page'] = 'Vybrat každý model pro konverzace na této stránce'
MESSAGES["Drag a chat model's handle to put the picker in order."] = 'Tažením za úchyt modelu pro konverzace seřadíte výběr.'
MESSAGES['Every ComfyUI'] = 'Každé ComfyUI'
MESSAGES["The ComfyUI this graph was written for: it needs that one's nodes and models. Offered only where that ComfyUI draws."] = 'ComfyUI, pro které byl tento graf napsán: potřebuje jeho uzly a modely. Nabízí se jen tam, kde kreslí toto ComfyUI.'
MESSAGES['%(name)s was a default under Media. Choose another there: until then nothing is served by default.'] = '%(name)s: šlo o výchozí volbu v části Média. Vyberte tam jinou: do té doby se ve výchozím stavu nepoužije nic.'
MESSAGES['Overview'] = 'Přehled'
MESSAGES['That page does not exist.'] = 'Tato stránka neexistuje.'
MESSAGES["A server of your own, or any cloud that speaks OpenAI's API. Chat and embedding models; speech and pictures too where it has them."] = 'Vlastní server nebo jakýkoli cloud, který mluví API OpenAI. Modely pro konverzace a embeddingy; také řeč a obrázky, pokud je má.'
MESSAGES['Chat models, and its speech and picture models.'] = 'Modely pro konverzace a jeho modely pro řeč a obrázky.'
MESSAGES['Chat models.'] = 'Modely pro konverzace.'
MESSAGES['Chat models, with a balance to read.'] = 'Modely pro konverzace, se zůstatkem, který lze zjistit.'
MESSAGES["Many providers' chat models behind one key."] = 'Modely pro konverzace od mnoha poskytovatelů za jedním klíčem.'
MESSAGES['Qwen and more, paid as used: chat, speech and picture models.'] = 'Qwen a další, placené podle využití: modely pro konverzace, řeč a obrázky.'
MESSAGES["A subscription, for a person's own turns only."] = 'Předplatné, jen pro vlastní tahy člověka.'
MESSAGES['A server that transcribes and reads aloud, such as whisper.cpp or Kokoro. No chat models.'] = 'Server, který přepisuje a čte nahlas, například whisper.cpp nebo Kokoro. Žádné modely pro konverzace.'
MESSAGES['Pictures drawn with your own workflows and checkpoints. No chat models.'] = 'Obrázky kreslené vašimi vlastními pracovními postupy a checkpointy. Žádné modely pro konverzace.'
MESSAGES['This connection cannot have a model of that kind.'] = 'Toto připojení nemůže mít model tohoto druhu.'
MESSAGES["Type the model's id."] = 'Napište id modelu.'
MESSAGES['That model is already here.'] = 'Tento model tu už je.'
MESSAGES['This connection has as many models as it can keep.'] = 'Toto připojení má tolik modelů, kolik jich může mít.'
MESSAGES["%(name)s · the chat's checkpoint, or its first"] = '%(name)s · checkpoint konverzace, jinak jeho první'
MESSAGES['The server listed no voices. Type them below.'] = 'Server nevypsal žádné hlasy. Napište je níže.'
MESSAGES['Found %(count)s voices.'] = 'Nalezené hlasy: %(count)s.'
MESSAGES['Only a model that is switched on, on a connection that is on, can be the default.'] = 'Výchozí může být jen zapnutý model na zapnutém připojení.'
MESSAGES['Removed.'] = 'Odebráno.'
MESSAGES['Limits and reasoning'] = 'Omezení a uvažování'
MESSAGES['Speech server (OpenAI-compatible transcriptions and speech)'] = 'Řečový server (přepis a řeč kompatibilní s OpenAI)'
MESSAGES['Picture editing'] = 'Úprava obrázků'
MESSAGES['Video'] = 'Video'
MESSAGES['Music'] = 'Hudba'
MESSAGES['3D models'] = '3D modely'
MESSAGES['The ComfyUI has this checkpoint.'] = 'ComfyUI tento checkpoint má.'
MESSAGES['The ComfyUI answered, and does not list this checkpoint.'] = 'ComfyUI odpovědělo a tento checkpoint neuvádí.'
MESSAGES['There is nothing to try for this model without generating something.'] = 'U tohoto modelu není co vyzkoušet, aniž by se něco generovalo.'
MESSAGES['%(name)s has no model switched on yet. Add one under Models, then test again.'] = '%(name)s zatím nemá zapnutý žádný model. Přidejte ho v části Modely a ověřte znovu.'
MESSAGES['Import a workflow'] = 'Importovat pracovní postup'
MESSAGES['Starters for the other kinds'] = 'Startovací šablony pro ostatní druhy'
MESSAGES["One way to make each kind of thing, built on ComfyUI's own nodes. Each names model files you must have, and none has been run against your ComfyUI: add one, press Test on its page, and switch it on once Test passes."] = 'Jeden způsob, jak vytvořit každý druh věci, postavený na vlastních uzlech ComfyUI. Každá jmenuje soubory modelů, které musíte mít, a žádná nebyla spuštěna proti vašemu ComfyUI: přidejte ji, na její stránce stiskněte Ověřit a zapněte ji, jakmile Ověřit projde.'
MESSAGES['For pictures. Which workflow makes an edit, a video, music or a 3D model is chosen under Media.'] = 'Pro obrázky. Který pracovní postup vytváří úpravu, video, hudbu nebo 3D model, se volí v části Média.'
MESSAGES['This is on'] = 'Je zapnuto'
MESSAGES['On a ComfyUI, add a workflow of this kind on its Workflows tab: a starter is offered there.'] = 'U ComfyUI přidejte pracovní postup tohoto druhu na jeho kartě Pracovní postupy: nabízí se tam startovací šablona.'
MESSAGES['This takes minutes, so it runs as a job: the chat is answered at once and told when it is ready.'] = 'Trvá to minuty, proto to běží jako úloha: konverzace dostane odpověď hned a dozví se, až bude hotovo.'
MESSAGES["A ComfyUI makes these with a workflow of this kind; a provider with a model of this kind. A provider's model has its own price on its page."] = 'ComfyUI je vytváří pracovním postupem tohoto druhu; poskytovatel modelem tohoto druhu. Model poskytovatele má vlastní cenu na své stránce.'
MESSAGES['Price on a ComfyUI'] = 'Cena u ComfyUI'
MESSAGES['Longest, in seconds'] = 'Nejdelší, v sekundách'
MESSAGES['Largest file kept, in MB'] = 'Největší uchovávaný soubor, v MB'
MESSAGES['Jobs one person may have at once'] = 'Úlohy, které může mít jeden člověk najednou'
MESSAGES['For video, music and 3D models together.'] = 'Pro video, hudbu a 3D modely dohromady.'
MESSAGES['Give up after, in minutes'] = 'Vzdát to po, v minutách'
MESSAGES["A starter: it was written from ComfyUI's stock nodes and has not been run against your ComfyUI. It is added switched off."] = 'Startovací šablona: byla napsána ze standardních uzlů ComfyUI a nebyla spuštěna proti vašemu ComfyUI. Přidá se vypnutá.'
MESSAGES['Imported and not saved yet: look the placeholders over, give it a name, and add it. It is added switched off.'] = 'Importováno a zatím neuloženo: projděte si zástupné hodnoty, pojmenujte postup a přidejte ho. Přidá se vypnutý.'
MESSAGES['After adding it, press Test on its page; switch it on once Test passes.'] = 'Po přidání stiskněte na jeho stránce Ověřit; zapněte ho, jakmile Ověřit projde.'
MESSAGES['What it makes'] = 'Co vytváří'
MESSAGES['A picture, an edited picture, a video, music or a 3D model. It decides which tool uses it and which file is taken from what the run saves.'] = 'Obrázek, upravený obrázek, video, hudbu nebo 3D model. Rozhoduje to o tom, který nástroj ho používá a který soubor se vezme z toho, co běh uloží.'
MESSAGES['What this workflow uses'] = 'Co tento pracovní postup používá'
MESSAGES['Placeholders it uses'] = 'Zástupné hodnoty, které používá'
MESSAGES['Its kind requires'] = 'Jeho druh vyžaduje'
MESSAGES['(missing)'] = '(chybí)'
MESSAGES['Model files it expects'] = 'Soubory modelů, které očekává'
MESSAGES['None named outright.'] = 'Žádný není jmenován přímo.'
MESSAGES["The files must be in the ComfyUI's model folders under exactly these names. Nothing here checks that: Test does."] = 'Soubory musí být ve složkách modelů ComfyUI přesně pod těmito názvy. Tady to nic nekontroluje: to dělá Ověřit.'
MESSAGES['Last test failed: %(why)s'] = 'Poslední ověření selhalo: %(why)s'
MESSAGES['Last test passed.'] = 'Poslední ověření prošlo.'
MESSAGES['Not tested against a ComfyUI yet.'] = 'Zatím neověřeno proti ComfyUI.'
MESSAGES['Runs the saved workflow once against its ComfyUI. It can take minutes.'] = 'Spustí uložený pracovní postup jednou proti jeho ComfyUI. Může to trvat minuty.'
MESSAGES['Test this workflow'] = 'Ověřit tento pracovní postup'
MESSAGES['Paste or choose a workflow exported from ComfyUI with <strong>Export (API)</strong>. You are shown where placeholders would go before anything is changed, and nothing is saved until you add it.'] = 'Vložte nebo vyberte pracovní postup exportovaný z ComfyUI pomocí <strong>Export (API)</strong>. Než se cokoli změní, uvidíte, kam by přišly zástupné hodnoty, a nic se neuloží, dokud postup nepřidáte.'
MESSAGES['A file'] = 'Soubor'
MESSAGES['Or pasted'] = 'Nebo vložený text'
MESSAGES['Read it'] = 'Načíst'
MESSAGES['%(n)s nodes were read. Below is each place a placeholder is proposed, from what kind of node it is. Untick what you do not want; nothing else in the workflow is touched.'] = 'Načteno uzlů: %(n)s. Níže je každé místo, kde se navrhuje zástupná hodnota, podle toho, o jaký druh uzlu jde. Zrušte zaškrtnutí u toho, co nechcete; ničeho jiného v pracovním postupu se to nedotkne.'
MESSAGES['Read from its save nodes. Change it if that is wrong.'] = 'Načteno z jeho ukládacích uzlů. Změňte to, pokud je to špatně.'
MESSAGES['in node %(node)s (%(cls)s), input %(input)s'] = 'v uzlu %(node)s (%(cls)s), vstup %(input)s'
MESSAGES['now: %(value)s'] = 'nyní: %(value)s'
MESSAGES['Nothing was proposed.'] = 'Nic nebylo navrženo.'
MESSAGES['Use these and continue'] = 'Použít tyto a pokračovat'
MESSAGES['Waiting to start'] = 'Čeká na spuštění'
MESSAGES['Being made'] = 'Vytváří se'
MESSAGES['Cancelled'] = 'Zrušeno'
MESSAGES['Given up on'] = 'Vzdáno'
MESSAGES['A workflow of this kind needs %(placeholder)s, and this one never uses it.'] = 'Pracovní postup tohoto druhu potřebuje %(placeholder)s a tento ji nikde nepoužívá.'
MESSAGES['There is no ComfyUI connection to test it on.'] = 'Není žádné připojení ComfyUI, na kterém by se dal ověřit.'
MESSAGES['It did not pass: %(why)s'] = 'Neprošlo to: %(why)s'
MESSAGES['It ran on %(name)s and made: %(what)s'] = 'Proběhlo na %(name)s a vytvořilo: %(what)s'
MESSAGES['That job no longer exists.'] = 'Tato úloha už neexistuje.'
MESSAGES['per second'] = 'za sekundu'
MESSAGES['per track'] = 'za skladbu'
MESSAGES['per model'] = 'za model'
MESSAGES['What came back is not a picture.'] = 'To, co se vrátilo, není obrázek.'
MESSAGES['What came back is not a video.'] = 'To, co se vrátilo, není video.'
MESSAGES['What came back is not sound.'] = 'To, co se vrátilo, není zvuk.'
MESSAGES['What came back is not a 3D model this instance knows.'] = 'To, co se vrátilo, není 3D model, který tato instance zná.'
MESSAGES['The file could not be given a name.'] = 'Soubor se nepodařilo pojmenovat.'
MESSAGES['That is not a picture this instance can send.'] = 'To není obrázek, který tato instance umí odeslat.'
MESSAGES['That picture is larger than the provider takes for editing.'] = 'Tento obrázek je větší, než poskytovatel přijímá k úpravě.'
MESSAGES['The provider accepted the request but named no task.'] = 'Poskytovatel požadavek přijal, ale neuvedl žádnou úlohu.'
MESSAGES['The provider could not make it.'] = 'Poskytovatel to nedokázal vytvořit.'
MESSAGES['The provider no longer knows this task.'] = 'Poskytovatel už tuto úlohu nezná.'
MESSAGES['Resolutions'] = 'Rozlišení'
MESSAGES['Of 480P, 720P and 1080P, the ones this model takes, separated by commas. The first is the one asked for.'] = 'Z 480P, 720P a 1080P ta, která tento model přijímá, oddělená čárkami. O první se žádá.'
MESSAGES['Sign-in provider'] = 'Poskytovatel přihlášení'
MESSAGES['This client ID is pinned to <code>%(issuer)s</code>, the provider this server named when the client was first used. A sign-in is refused, and the secret sent nowhere, if the server later names another.'] = 'Toto ID klienta je svázáno s <code>%(issuer)s</code>, poskytovatelem, kterého tento server uvedl při prvním použití klienta. Pokud server později uvede jiného, přihlášení se odmítne a tajný klíč se nikam nepošle.'
MESSAGES['Re-pin at the next sign-in'] = 'Svázat znovu při dalším přihlášení'
MESSAGES['Re-pinning signs everyone out of this server.'] = 'Nové svázání odhlásí z tohoto serveru všechny.'
MESSAGES['Too many archives are being read at the moment. Open it again shortly.'] = 'Právě se čte příliš mnoho archivů. Otevřete jej za chvíli znovu.'
MESSAGES['%(name)s takes the provider it names at the next sign-in.'] = '%(name)s převezme při dalším přihlášení poskytovatele, kterého uvede.'
MESSAGES['The reply to this was not recorded.'] = 'Odpověď na toto nebyla zaznamenána.'

# --- An editor's models: autocomplete and main ---
MESSAGES['Autocomplete'] = 'Automatické doplňování'
MESSAGES['autocomplete default'] = 'výchozí pro doplňování'
MESSAGES['What an editor asks for while a person types: the text to insert at the cursor. A small, fast model suits it best.'] = 'O co editor žádá, zatímco člověk píše: text, který se vloží na místo kurzoru. Nejlépe se hodí malý, rychlý model.'
MESSAGES['Allowed for autocomplete'] = 'Povolen pro automatické doplňování'
MESSAGES['While no model is ticked, people may choose any of their chat models for autocomplete. Once one is ticked, only the ticked models can be chosen.'] = 'Dokud není zaškrtnut žádný model, mohou si lidé pro doplňování vybrat kterýkoli ze svých chatovacích modelů. Jakmile je některý zaškrtnut, lze vybrat jen zaškrtnuté modely.'
MESSAGES["The instance's autocomplete model"] = 'Model instance pro automatické doplňování'
MESSAGES['Stop using this model as the default'] = 'Přestat tento model používat jako výchozí'
MESSAGES['Make this the autocomplete default'] = 'Nastavit jako výchozí pro doplňování'
MESSAGES['This model is what a person completes with until they choose their own in their settings.'] = 'Tímto modelem se člověku doplňuje, dokud si ve svém nastavení nevybere vlastní.'
MESSAGES['The default is %(model)s: what a person completes with until they choose their own in their settings.'] = 'Výchozí je %(model)s: tím se člověku doplňuje, dokud si ve svém nastavení nevybere vlastní.'
MESSAGES["No default is set: autocomplete waits for each person's own choice in their settings."] = 'Žádný výchozí není nastaven: doplňování čeká, až si každý ve svém nastavení vybere sám.'
MESSAGES['Models in an editor'] = 'Modely v editoru'
MESSAGES['What LLeMbas uses in an editor signed in as you: Neovim, VS Code and the workspace of LLeMbas Desktop. Two separate choices, which may be the same model.'] = 'Co LLeMbas používá v editoru přihlášeném jako vy: Neovim, VS Code a pracovní prostor LLeMbas Desktop. Dvě samostatné volby, které mohou být tentýž model.'
MESSAGES['Autocomplete model'] = 'Model pro automatické doplňování'
MESSAGES['Use the instance default (%(model)s)'] = 'Použít výchozí nastavení instance (%(model)s)'
MESSAGES['Use the instance default (none is set)'] = 'Použít výchozí nastavení instance (žádné není nastaveno)'
MESSAGES['Writes the text an editor offers while you type. A small, fast model suits it best.'] = 'Píše text, který editor nabízí, zatímco píšete. Nejlépe se hodí malý, rychlý model.'
MESSAGES['An administrator chose which models can be used for it.'] = 'Správce určil, které modely k tomu lze použít.'
MESSAGES['Main model'] = 'Hlavní model'
MESSAGES['No choice: start as a new session does'] = 'Bez volby: začít jako nová relace'
MESSAGES['Answers a question about your code, rewrites a selection and starts a chat in an editor.'] = 'Odpovídá na otázku ke kódu, přepisuje výběr a začíná konverzaci v editoru.'
MESSAGES['The instance has no autocomplete model now.'] = 'Instance teď nemá žádný model pro automatické doplňování.'
MESSAGES['An embedding model cannot write text.'] = 'Embeddingový model neumí psát text.'
MESSAGES["Now the instance's autocomplete model."] = 'Teď je to model instance pro automatické doplňování.'
MESSAGES['Editor models updated.'] = 'Modely v editoru aktualizovány.'
MESSAGES['That is an embedding model: it cannot write text.'] = 'To je embeddingový model: neumí psát text.'
MESSAGES['That model is not allowed for autocomplete here.'] = 'Tento model zde není povolen pro automatické doplňování.'
MESSAGES['A model is named by its id, or null for none.'] = 'Model se uvádí svým id, nebo null pro žádný.'

# --- A linked computer's files ---
MESSAGES['Nothing here.'] = 'Nic tu není.'
MESSAGES['This computer shares no folder. Its LLeMbas CLI decides which it shares.'] = 'Tento počítač nesdílí žádnou složku. O tom, které sdílí, rozhoduje jeho LLeMbas CLI.'
MESSAGES['protected'] = 'chráněno'
MESSAGES['outside the shared folders'] = 'mimo sdílené složky'
MESSAGES['Download %(name)s'] = 'Stáhnout %(name)s'
MESSAGES['Only the first entries of this folder are listed.'] = 'Jsou vypsány jen první položky této složky.'
MESSAGES['Back to this computer'] = 'Zpět na tento počítač'
MESSAGES['Linked computers'] = 'Propojené počítače'
MESSAGES['linked computer'] = 'propojený počítač'
MESSAGES['A linked computer'] = 'Propojený počítač'
MESSAGES['No file was named.'] = 'Nebyl uveden žádný soubor.'
MESSAGES['That text is over 1 MB: too large to save from an editor here.'] = 'Tento text má přes 1 MB: je příliš velký na uložení z editoru zde.'
MESSAGES['This save does not say what it is based on.'] = 'Toto uložení neříká, z čeho vychází.'
MESSAGES['This file changed on the computer since you opened it. Reload it, or save anyway.'] = 'Tento soubor se na počítači od otevření změnil. Načtěte ho znovu, nebo ho uložte i tak.'
MESSAGES['No folder was named.'] = 'Nebyla uvedena žádná složka.'
MESSAGES['%(n)s file(s) uploaded.'] = 'Nahráno souborů: %(n)s.'
MESSAGES['`%(name)s` is required: a path on the computer.'] = '`%(name)s` je povinné: cesta na počítači.'
MESSAGES['`base` is a hash, or null for a new file.'] = '`base` je hash, nebo null pro nový soubor.'
MESSAGES["`text` is required: the file's text."] = '`text` je povinné: text souboru.'
MESSAGES['An uploaded file has no name.'] = 'Nahraný soubor nemá název.'
MESSAGES['%(name)s is larger than this instance takes in one upload (%(mb)s MB).'] = '%(name)s je větší, než tato instance přijme v jednom nahrání (%(mb)s MB).'
MESSAGES['That computer is not one of yours, or is not linked to this account.'] = 'Tento počítač není váš, nebo není propojen s tímto účtem.'
MESSAGES['This computer is not linked right now.'] = 'Tento počítač teď není propojen.'
MESSAGES["This computer's LLeMbas CLI is too old to show its files here. Update it there."] = 'LLeMbas CLI tohoto počítače je příliš staré na to, aby zde ukázalo jeho soubory. Aktualizujte ho tam.'
MESSAGES['The computer did not answer.'] = 'Počítač neodpověděl.'
MESSAGES['The computer answered with something this server cannot read.'] = 'Počítač odpověděl něčím, co tento server neumí přečíst.'
MESSAGES['That file is larger than can be sent through this server.'] = 'Tento soubor je větší, než lze přes tento server poslat.'
MESSAGES['The file changed on the computer while it was read.'] = 'Soubor se na počítači změnil, zatímco se četl.'

# --- A linked computer's files: names, batches, files that run code ---
MESSAGES['A name is one name: no slash in it.'] = 'Název je jeden název: bez lomítka.'
MESSAGES['`paths` is required: a list of paths.'] = '`paths` je povinné: seznam cest.'
MESSAGES['Too many paths in one request.'] = 'Příliš mnoho cest v jednom požadavku.'
MESSAGES['this computer does not let files that run code be changed from here'] = 'tento počítač odtud nedovoluje měnit soubory, které spouštějí kód'
MESSAGES['This computer does not let files that run code be changed from here.'] = 'Tento počítač odtud nedovoluje měnit soubory, které spouštějí kód.'

# --- The editor's context with a message ---
MESSAGES['`editor` is an object: what is open in the editor.'] = '`editor` je objekt: co je otevřeno v editoru.'

# --- Skills and Notes: the central store, its queue and its settings ---
MESSAGES['Skills and notes'] = 'Dovednosti a poznámky'
MESSAGES['As for all notes'] = 'Jako u všech poznámek'
MESSAGES['Manual: only a person edits'] = 'Ručně: upravuje jen člověk'
MESSAGES["Approve: an agent's change waits"] = 'Schvalování: změna od agenta čeká'
MESSAGES['Auto: applied at once'] = 'Automaticky: použije se hned'
MESSAGES['One collection of skills and notes for every agent connected to this instance, kept as files in a git repository in the data folder. Every change is a commit that says who made it.'] = 'Jedna sbírka dovedností a poznámek pro každého agenta připojeného k této instanci, uložená jako soubory v git repozitáři ve složce s daty. Každá změna je commit, který říká, kdo ji udělal.'
MESSAGES['Who may change what'] = 'Kdo smí co měnit'
MESSAGES["The level alone decides, on every route: the MCP tools, a chat's skill tools and these pages. A skill is an instruction agents follow, so who changes one matters."] = 'Rozhoduje pouze úroveň, a to na každé cestě: nástroje MCP, nástroje dovedností v chatu i tyto stránky. Dovednost je pokyn, kterým se agenti řídí, proto záleží na tom, kdo ji mění.'
MESSAGES['Changing skills'] = 'Změny dovedností'
MESSAGES["Adding, editing and removing a skill, and the main skill's prose."] = 'Přidání, úprava a odstranění dovednosti a text hlavní dovednosti.'
MESSAGES['Adding notes'] = 'Přidávání poznámek'
MESSAGES['A new note, adding to one, and confirming one.'] = 'Nová poznámka, doplnění poznámky a její potvrzení.'
MESSAGES["Changing somebody else's note"] = 'Změna cizí poznámky'
MESSAGES['Changing, archiving or removing what another account or another agent wrote.'] = 'Změna, archivace nebo odstranění toho, co napsal jiný účet nebo jiný agent.'
MESSAGES['Who approves skills'] = 'Kdo schvaluje dovednosti'
MESSAGES['Instance administrators'] = 'Správci instance'
MESSAGES["Administrators, and each organisation's owners and admins"] = 'Správci a vlastníci a správci každé organizace'
MESSAGES["They also edit skills by hand; anybody else's edit waits."] = 'Ti také upravují dovednosti ručně; úprava od kohokoli jiného čeká.'
MESSAGES['Who approves changes to notes'] = 'Kdo schvaluje změny poznámek'
MESSAGES["The note's author, the account that asked, or an administrator"] = 'Autor poznámky, účet, který o změnu požádal, nebo správce'
MESSAGES['Only somebody who can see the note: a data group stays closed to everybody outside it.'] = 'Jen ten, kdo poznámku vidí: datová skupina zůstává zavřená pro každého mimo ni.'
MESSAGES['By kind of note'] = 'Podle druhu poznámky'
MESSAGES['Seen in every data group'] = 'Viditelné v každé datové skupině'
MESSAGES['Remote repository'] = 'Vzdálený repozitář'
MESSAGES["Optional. A git repository of yours that keeps a second copy of the store, reached over https or ssh — on a hosting service or on a server of your own. LLeMbas sends every change there, and takes in the changes made there when they continue from its own. When both sides have changed it stops and says so here; it never merges."] = "Volitelné. Váš git repozitář, který uchovává druhou kopii úložiště, dostupný přes https nebo ssh — u hostingové služby nebo na vlastním serveru. LLeMbas tam odešle každou změnu a převezme změny provedené tam, pokud navazují na jeho vlastní. Když se změnily obě strany, zastaví se a oznámí to zde; nikdy neslučuje."
MESSAGES['Whoever can read the remote repository reads every skill and every note in it, whatever data group a note belongs to. Data groups are kept by LLeMbas, not by git.'] = 'Kdo může číst vzdálený repozitář, čte každou dovednost a každou poznámku v něm, ať poznámka patří do kterékoli datové skupiny. Datové skupiny hlídá LLeMbas, ne git.'
MESSAGES['In sync'] = 'Synchronizováno'
MESSAGES['Diverged: syncing has stopped'] = 'Rozešly se: synchronizace je zastavena'
MESSAGES['Refused what the remote sent'] = 'Odmítnuto, co poslal vzdálený repozitář'
MESSAGES['Could not reach the remote'] = 'Vzdálený repozitář se nepodařilo dosáhnout'
MESSAGES['Not synced yet'] = 'Zatím nesynchronizováno'
MESSAGES['%(when)s UTC'] = '%(when)s UTC'
MESSAGES['Sync now'] = 'Synchronizovat teď'
MESSAGES["Take the remote's side? What this instance has is first kept as a branch in the remote, then the store follows the remote."] = 'Převzít stranu vzdáleného repozitáře? To, co má tato instance, se nejprve uloží jako větev ve vzdáleném repozitáři, potom úložiště následuje vzdálený repozitář.'
MESSAGES["Take the remote's side"] = 'Převzít stranu vzdáleného repozitáře'
MESSAGES['https://… or ssh://… (or user@host:path). Empty: no remote.'] = 'https://… nebo ssh://… (nebo user@host:path). Prázdné: žádný vzdálený repozitář.'
MESSAGES['Branch'] = 'Větev'
MESSAGES['User name (https)'] = 'Uživatelské jméno (https)'
MESSAGES['Many hosts take any name with a token.'] = 'Mnoho serverů přijme s tokenem jakékoli jméno.'
MESSAGES['Token (https)'] = 'Token (https)'
MESSAGES['Set. Leave empty to keep it.'] = 'Nastaveno. Chcete-li ho ponechat, nechte pole prázdné.'
MESSAGES['Stored encrypted and never shown again.'] = 'Uloženo šifrovaně a už se nikdy nezobrazí.'
MESSAGES['Private key (ssh)'] = 'Soukromý klíč (ssh)'
MESSAGES["A key without a passphrase, made for this purpose only. Stored encrypted and never shown again. The first connection remembers the host's key; if the host later shows another, the connection is refused until you forget the remembered keys below."] = 'Klíč bez hesla, vytvořený jen k tomuto účelu. Uložen šifrovaně a už se nikdy nezobrazí. První spojení si zapamatuje klíč serveru; pokud server později ukáže jiný, spojení se odmítne, dokud zapamatované klíče níže nezapomenete.'
MESSAGES['Save and sync'] = 'Uložit a synchronizovat'
MESSAGES['Upkeep'] = 'Údržba'
MESSAGES['%(skills)s skills in the store; %(waiting)s changes waiting. The files are the truth: the index used for lookups can be made again from them at any time.'] = 'Dovednosti v úložišti: %(skills)s; čekající změny: %(waiting)s. Pravdou jsou soubory: index pro vyhledávání z nich lze kdykoli vytvořit znovu.'
MESSAGES['Forget remembered host keys'] = 'Zapomenout zapamatované klíče serverů'
MESSAGES['Notes'] = 'Poznámky'
MESSAGES['What agents and people found out and wrote down: plans, findings, incidents. A note belongs to the data group it was written under and is seen there, unless it is shared.'] = 'Co agenti a lidé zjistili a zapsali: plány, zjištění, incidenty. Poznámka patří do datové skupiny, ve které byla napsána, a tam je vidět, pokud není sdílená.'
MESSAGES['Subject'] = 'Téma'
MESSAGES['All kinds'] = 'Všechny druhy'
MESSAGES['Status'] = 'Stav'
MESSAGES['Current'] = 'Aktuální'
MESSAGES['No notes match.'] = 'Žádné poznámky neodpovídají.'
MESSAGES['No notes yet.'] = 'Zatím žádné poznámky.'
MESSAGES['Shared'] = 'Sdílené'
MESSAGES['confirmed %(date)s'] = 'potvrzeno %(date)s'
MESSAGES['New note'] = 'Nová poznámka'
MESSAGES['Title'] = 'Název'
MESSAGES['Subjects'] = 'Témata'
MESSAGES['The words it is looked up by, with commas between.'] = 'Slova, podle kterých se hledá, oddělená čárkami.'
MESSAGES['Summary'] = 'Shrnutí'
MESSAGES['One line: what a lookup shows.'] = 'Jeden řádek: to, co ukáže vyhledání.'
MESSAGES['Text'] = 'Text'
MESSAGES['Markdown. Never a password, a key or a token.'] = 'Markdown. Nikdy heslo, klíč ani token.'
MESSAGES['Add the note'] = 'Přidat poznámku'
MESSAGES['Say you checked this note and it is still true.'] = 'Řekněte, že jste tuto poznámku zkontrolovali a stále platí.'
MESSAGES['Confirm'] = 'Potvrdit'
MESSAGES['said by the caller'] = 'podle volajícího'
MESSAGES['Created'] = 'Vytvořeno'
MESSAGES['Updated'] = 'Upraveno'
MESSAGES['Last confirmed'] = 'Naposledy potvrzeno'
MESSAGES['Add to this note'] = 'Doplnit tuto poznámku'
MESSAGES['Goes at the end, dated and signed. Nothing already there changes.'] = 'Přidá se na konec s datem a podpisem. Nic z toho, co tam už je, se nezmění.'
MESSAGES['Keeping'] = 'Uchování'
MESSAGES['Bring back'] = 'Vrátit zpět'
MESSAGES['Archive'] = 'Archivovat'
MESSAGES['A shared note is seen in every data group, by every provider.'] = 'Sdílenou poznámku vidí každá datová skupina a každý poskytovatel.'
MESSAGES['Stop sharing'] = 'Přestat sdílet'
MESSAGES['Share with every data group'] = 'Sdílet s každou datovou skupinou'
MESSAGES['Remove this note? It stays in the history.'] = 'Odstranit tuto poznámku? V historii zůstane.'
MESSAGES['Remove the note'] = 'Odstranit poznámku'
MESSAGES['from the remote'] = 'ze vzdáleného repozitáře'
MESSAGES['brought in'] = 'převzato'
MESSAGES['approved by %(name)s'] = 'schválil(a) %(name)s'
MESSAGES['Change %(sha)s'] = 'Změna %(sha)s'
MESSAGES['Nothing to show for this change.'] = 'K této změně není co ukázat.'
MESSAGES['Main skill'] = 'Hlavní dovednost'
MESSAGES["How things are done here, written down once for every agent connected to this instance. Agents read them over the instance's MCP endpoint, and change them as the policy allows."] = 'Jak se tu věci dělají, zapsáno jednou pro každého agenta připojeného k této instanci. Agenti je čtou přes koncový bod MCP této instance a mění je tak, jak dovolují pravidla.'
MESSAGES['Category'] = 'Kategorie'
MESSAGES['All categories'] = 'Všechny kategorie'
MESSAGES['No skills match.'] = 'Žádné dovednosti neodpovídají.'
MESSAGES['No skills yet. Write the first one below, or let an agent add one.'] = 'Zatím žádné dovednosti. Napište první níže, nebo nechte agenta, ať ji přidá.'
MESSAGES['Pinned'] = 'Připnuto'
MESSAGES['%(count)s reads in 30 days'] = 'Přečteno %(count)s× za 30 dní'
MESSAGES['New skill'] = 'Nová dovednost'
MESSAGES['Lowercase letters, digits and dashes.'] = 'Malá písmena, číslice a pomlčky.'
MESSAGES['Group in the category'] = 'Skupina v kategorii'
MESSAGES['When to use it'] = 'Kdy ji použít'
MESSAGES['One line. It is what an agent reads to decide whether to open the skill.'] = 'Jeden řádek. Podle něj se agent rozhoduje, zda dovednost otevře.'
MESSAGES['Instructions'] = 'Pokyny'
MESSAGES['Markdown. Headings make the sections an agent reads one at a time.'] = 'Markdown. Nadpisy tvoří části, které agent čte po jedné.'
MESSAGES['Add the skill'] = 'Přidat dovednost'
MESSAGES["A skill is shared by everyone here, so what you write waits for an administrator's approval."] = 'Dovednost sdílejí všichni, proto to, co napíšete, čeká na schválení správcem.'
MESSAGES['Waiting for approval'] = 'Čeká na schválení'
MESSAGES['Changes agents asked for that the policy holds until a person says yes. Nothing here is applied yet.'] = 'Změny, o které požádali agenti a které pravidla drží, dokud člověk neřekne ano. Nic z toho ještě není použito.'
MESSAGES['Nothing is waiting.'] = 'Nic nečeká.'
MESSAGES['skill'] = 'dovednost'
MESSAGES['note'] = 'poznámka'
MESSAGES['Reason'] = 'Důvod'
MESSAGES['Through'] = 'Přes'
MESSAGES['The text changed since this was proposed, so it can no longer be applied as it is.'] = 'Text se od návrhu změnil, proto návrh už nelze použít tak, jak je.'
MESSAGES['This would remove it.'] = 'Tohle by znamenalo odstranění.'
MESSAGES['A word back (optional)'] = 'Vzkaz zpět (nepovinné)'
MESSAGES['The agent that asked can read it.'] = 'Agent, který žádal, si ho může přečíst.'
MESSAGES['Reject'] = 'Zamítnout'
MESSAGES['Decided lately'] = 'Nedávno rozhodnuto'
MESSAGES['Approved'] = 'Schváleno'
MESSAGES['Rejected'] = 'Zamítnuto'
MESSAGES['Set aside'] = 'Odloženo'
MESSAGES['decided by %(name)s'] = 'rozhodl(a) %(name)s'
MESSAGES['%-d %b %Y, %H:%M'] = '%-d. %b %Y, %H:%M'
MESSAGES['A pinned skill is listed first among the main skills.'] = 'Připnutá dovednost je mezi hlavními dovednostmi uvedena jako první.'
MESSAGES['Unpin'] = 'Odepnout'
MESSAGES['Pin'] = 'Připnout'
MESSAGES['Last changed by %(name)s'] = 'Naposledy změnil(a) %(name)s'
MESSAGES['The main skill is what every agent reads first: your conventions for how skills and notes are used here. Only this prose is edited; the list of skills below it is made by LLeMbas.'] = 'Hlavní dovednost čte každý agent jako první: vaše zvyklosti, jak se tu používají dovednosti a poznámky. Upravuje se jen tento text; seznam dovedností pod ním vytváří LLeMbas.'
MESSAGES['Why (optional)'] = 'Proč (nepovinné)'
MESSAGES['Kept with the change in the history.'] = 'Uchová se u změny v historii.'
MESSAGES['The list agents are given'] = 'Seznam, který dostávají agenti'
MESSAGES['No skills yet.'] = 'Zatím žádné dovednosti.'
MESSAGES['Remove this skill? It stays in the history.'] = 'Odstranit tuto dovednost? V historii zůstane.'
MESSAGES['Remove the skill'] = 'Odstranit dovednost'
MESSAGES['The store has no remote now.'] = 'Úložiště teď nemá vzdálený repozitář.'
MESSAGES['The store and its remote agree.'] = 'Úložiště a jeho vzdálený repozitář se shodují.'
MESSAGES['The remote could not be reached.'] = 'Vzdálený repozitář se nepodařilo dosáhnout.'
MESSAGES['The remembered host keys were forgotten.'] = 'Zapamatované klíče serverů byly zapomenuty.'
MESSAGES['The index was rebuilt from the files.'] = 'Index byl znovu vytvořen ze souborů.'
MESSAGES['Not applied yet: the change waits in the queue for approval.'] = 'Zatím nepoužito: změna čeká ve frontě na schválení.'
MESSAGES['Nothing changed.'] = 'Nic se nezměnilo.'
MESSAGES['That change is no longer waiting.'] = 'Tato změna už nečeká.'
MESSAGES['Approved and applied.'] = 'Schváleno a použito.'
MESSAGES['Rejected.'] = 'Zamítnuto.'
MESSAGES['That skill no longer exists.'] = 'Tato dovednost už neexistuje.'
MESSAGES['That note no longer exists.'] = 'Tato poznámka už neexistuje.'
MESSAGES["This file's header names a field more than once (%(fields)s). The first is the one that is read."] = 'Hlavička tohoto souboru jmenuje některé pole vícekrát (%(fields)s). Čte se to první.'
MESSAGES['This request is larger than %(size)s, the most this address takes.'] = 'Tento požadavek je větší než %(size)s, což je nejvíc, co tato adresa přijme.'
MESSAGES['Changing your password signs out your other browser sessions; you stay signed in here. Apps and linked computers stay signed in unless you tick the box below.'] = 'Změna hesla odhlásí vaše ostatní přihlášení v prohlížečích; tady zůstanete přihlášeni. Aplikace a propojené počítače zůstanou přihlášené, pokud nezaškrtnete políčko níže.'
MESSAGES['Also sign out every app and linked computer'] = 'Odhlásit také všechny aplikace a propojené počítače'
MESSAGES['Every API token is revoked, linked computers have to be linked again, and open terminals close.'] = 'Všechny API tokeny se zruší, propojené počítače bude nutné propojit znovu a otevřené terminály se zavřou.'
MESSAGES['Signs them out everywhere: every browser session, every app and linked computer (their API tokens are revoked), and open terminals close. An administrator resetting a password usually means the account is compromised or the person has gone.'] = 'Odhlásí ho všude: ze všech prohlížečů, aplikací a propojených počítačů (jeho API tokeny se zruší) a otevřené terminály se zavřou. Když správce obnovuje heslo, obvykle to znamená, že je účet napadený nebo že dotyčný odešel.'
MESSAGES['Password reset. Every browser session, app and linked computer of this account is signed out, and its open terminals are closed.'] = 'Heslo obnoveno. Tento účet je odhlášen ze všech prohlížečů, aplikací a propojených počítačů a jeho otevřené terminály jsou zavřené.'
MESSAGES['Password changed. Your other browser sessions are signed out; apps and linked computers stay signed in.'] = 'Heslo změněno. Vaše ostatní přihlášení v prohlížečích jsou odhlášena; aplikace a propojené počítače zůstávají přihlášené.'
MESSAGES['Password changed. Your other browser sessions, every app and every linked computer are signed out, and open terminals are closed.'] = 'Heslo změněno. Vaše ostatní přihlášení v prohlížečích, všechny aplikace a všechny propojené počítače jsou odhlášeny a otevřené terminály zavřené.'
