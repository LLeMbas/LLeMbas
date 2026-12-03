"""Magyar (Hungarian).

Keyed by the English source text, as `web/i18n/__init__.py` explains: a missing
entry renders the English. Made in 2.1.0 from the Slovak catalogue's set of
strings; `tests/test_translations.py` keeps it honest (no orphans, placeholders
kept, nothing empty).
"""

from __future__ import annotations

# What this language calls itself, as the language menus show it.
NAME = "Magyar"

# Dates: the month in the form a date with a day number wants, and the days, Monday first.
MONTHS = ("január", "február", "március", "április", "május", "június", "július", "augusztus", "szeptember", "október", "november", "december")
DAYS = ("hétfő", "kedd", "szerda", "csütörtök", "péntek", "szombat", "vasárnap")

MESSAGES: dict[str, str] = {
    "Currency": "Pénznem",
    "Chat models": "Csevegőmodellek",
    "Embedding": "Beágyazás",
    "Image review": "Képelemzés",
    "connections": "kapcsolatok",
    "Added to every reply, whatever its length.": "Minden válaszhoz hozzáadódik, hosszától függetlenül.",
    "Cached input": "Gyorsítótárazott bemenet",
    "Input": "Bemenet",
    "Output": "Kimenet",
    "Per million prompt tokens.": "Millió prompttokenenként.",
    "Per million the server had cached; the input price when empty.": "Millió, a szerver által gyorsítótárazott tokenenként; üresen a bemeneti ár.",
    "Per million tokens of thinking; the output price when empty.": "Millió gondolkodási tokenenként; üresen a kimeneti ár.",
    "Per million tokens written.": "Millió megírt tokenenként.",
    "Per reply": "Válaszonként",
    "Backed up and requested. The service will restart in a moment.": "Biztonsági mentés kész, kérés elküldve. A szolgáltatás hamarosan újraindul.",
    "It will be installed as soon as nothing is running and nobody is active.": "Akkor lesz telepítve, amint semmi sem fut, és senki sem aktív.",
    "Approved. The device is signing in now; you can close this page.": "Jóváhagyva. Az eszköz most jelentkezik be; ezt az oldalt bezárhatja.",
    "Denied. The device was not signed in.": "Elutasítva. Az eszköz nem lett bejelentkeztetve.",
    "The device did not answer.": "Az eszköz nem válaszolt.",
    "This device is not linked right now.": "Ez az eszköz jelenleg nincs összekapcsolva.",
    "You may not sign devices in to this instance.": "Ön nem jelentkeztethet be eszközöket ebbe a példányba.",
    "%H:%M on %A %-d %B": "%B %-d., %A, %H:%M",
    "Everything models remembered about you has been forgotten.": "Mindent elfelejtettünk, amit a modellek Önről megjegyeztek.",
    "Nothing was deleted.": "Semmi sem lett törölve.",
    "There is no such reset.": "Nincs ilyen visszaállítás.",
    "There was nothing to delete.": "Nem volt mit törölni.",
    "Type %(word)s to confirm a full reset. Nothing was deleted.": "A teljes visszaállítás megerősítéséhez írja be: %(word)s. Semmi sem lett törölve.",
    "You have started over. Your account and settings are as they were.": "Újrakezdte. Fiókja és beállításai változatlanok maradtak.",
    "Your chats and folders have been deleted.": "Csevegései és mappái törölve lettek.",
    "Your password is not correct, so nothing was deleted.": "A jelszava nem helyes, ezért semmi sem lett törölve.",
    "Choose at least one thing the token may do.": "Válasszon legalább egy dolgot, amit a token megtehet.",
    "Revoked.": "Visszavonva.",
    "Revoked. Anything using it is signed out now.": "Visszavonva. Minden, ami használta, most ki lett jelentkeztetve.",
    "You may not make API tokens.": "Ön nem hozhat létre API-tokeneket.",
    "You may not read the audit log.": "Ön nem olvashatja az auditnaplót.",
    "Accept work from this instance as a linked device": "Munka fogadása ettől a példánytól összekapcsolt eszközként",
    "Read every account and its usage": "Minden fiók és használatuk olvasása",
    "Read the audit log": "Az auditnapló olvasása",
    "Use your models, and spend your usage": "Modelljei használata és a keret felhasználása",
    "%(n)s hours after the last message": "%(n)s órával az utolsó üzenet után",
    "%(n)s minutes after the last message": "%(n)s perccel az utolsó üzenet után",
    "1 hour after the last message": "1 órával az utolsó üzenet után",
    "when you leave it": "amikor elhagyja",
    "API key": "API-kulcs",
    "Base URL": "Alap-URL",
    "Data group": "Adatcsoport",
    "Extra headers": "További fejlécek",
    "GET": "GET",
    "HTTP-Referer: https://example.org": "HTTP-Referer: https://example.org",
    "Holds one model at a time": "Egyszerre egy modellt tart betöltve",
    "How to ask it to unload": "Hogyan kérjük a kiürítést",
    "Name": "Név",
    "No key set": "Nincs kulcs megadva",
    "No unload call": "Nincs kiürítési hívás",
    "POST": "POST",
    "Save": "Mentés",
    'Tick this for llama-swap in front of one GPU, or anything else that unloads one model to serve another. A model here may then be its own subagent, but never send a subagent to another model on this connection: loading it would unload the model whose reply is waiting.': 'Jelölje be egyetlen GPU előtt álló llama-swap esetén, vagy bármi más esetén, ami egy modellt kiürít, hogy egy másikat szolgáljon ki. Egy itteni modell ekkor lehet a saját alügynöke, de soha ne küldjön alügynököt egy másik modellhez ezen a kapcsolaton: a betöltése kiürítené azt a modellt, amelynek a válaszára várnak.',
    "Unload URL": "Kiürítési URL",
    "disabled": "letiltva",
    "Administration": "Adminisztráció",
    "Agents": "Ügynökök",
    "Audio": "Hang",
    "Audit log": "Auditnapló",
    "Back to chats": "Vissza a csevegésekhez",
    "Connections": "Kapcsolatok",
    "Data groups": "Adatcsoportok",
    "Extraction": "Kinyerés",
    "General": "Általános",
    "Image generation": "Képgenerálás",
    "MCP servers": "MCP-szerverek",
    "Models": "Modellek",
    "Prompts": "Promptok",
    "Scheduling": "Ütemezés",
    "Suggestions": "Javaslatok",
    "Switch theme": "Téma váltása",
    "Tools": "Eszközök",
    "Updated to %(version)s.": "Frissítve erre a verzióra: %(version)s.",
    "Updates": "Frissítések",
    "Users": "Felhasználók",
    "Web search": "Webes keresés",
    "What changed": "Változások",
    "private network": "magánhálózat",
    "restricted": "korlátozott",
    "Use default": "Alapértelmezett használata",
    "edited": "szerkesztve",
    "with tools": "eszközökkel",
    "Chat title request": "Csevegéscím-kérés",
    "Empty, so no model is asked to name a chat. Chats are named from the first thing said in them.": "Üres, így egyetlen modellt sem kérünk meg a csevegés elnevezésére. A csevegések a bennük elsőként elhangzottakról kapják a nevüket.",
    "Sent on its own after the first reply, not as part of any conversation.": "Az első válasz után, önállóan küldjük el, nem egy beszélgetés részeként.",
    "This is what the model would read back:": "Ezt olvasná vissza a modell:",
    "A backstop, as it is above. The clock and the token ceiling are what normally end one.": "Végső biztosíték, ahogy fent is. Rendesen az idő és a tokenkorlát vet véget neki.",
    "Allow agent chats": "Ügynök-csevegések engedélyezése",
    "Allow the terminal panel": "A terminálpanel engedélyezése",
    "Ask another model": "Kérdés egy másik modellnek",
    "Asking you things": "Kérdések Önhöz",
    "Auto": "Automatikus",
    "Close a shell after": "Shell bezárása ennyi idő után",
    'Delegate to a subagent': 'Átadás egy alügynöknek',
    "Each is a whole generation against the same endpoint the reply that asked for it is waiting on. Past this a model is told to do the work itself rather than made to wait.": "Mindegyik egy teljes generálás ugyanazon a végponton, amelyen az azt kérő válasz is vár. Ezen túl a modell azt az utasítást kapja, hogy maga végezze el a munkát, ahelyett hogy várakoztatnák.",
    "Fanning out across a handful of independent questions is what this is for. A reply that wants twenty has misread the tool. Questions put to other models count against this same number, so one reply cannot spend the allowance twice.": "Erre való: néhány független kérdésre való szétágazás. Az a válasz, amely húszat akar, félreértette az eszközt. A más modelleknek feltett kérdések ugyanebbe a számba számítanak bele, így egy válasz nem költheti el kétszer a keretet.",
    'Subagents': 'Alügynökök',
    "How long a question waits": "Meddig vár egy kérdés",
    'In tokens, across every round. A subagent answers one question, so this should run out well before the reply that asked does. Zero means no ceiling.': 'Tokenben, az összes körre együtt. Egy alügynök egyetlen kérdésre válaszol, így ennek jóval előbb el kell fogynia, mint az azt kérő válaszé. A nulla korlátlant jelent.',
    "Keep a subagent's own chat afterwards": 'Az alügynök saját csevegésének megtartása utána',
    "Let a model delegate": "Átadás engedélyezése a modellnek",
    "Let people write their own answer": "A felhasználók saját választ is írhatnak",
    'Longest a subagent may take': 'Egy alügynök leghosszabb futásideje',
    'Most a subagent may write': 'Egy alügynök legfeljebb ennyit írhat',
    'Most subagents one reply may send': 'Egy válasz legfeljebb ennyi alügynököt küldhet',
    "Most rounds of tool calls": "Eszközhívási körök legnagyobb száma",
    "Most shells at once": "Egyszerre legfeljebb ennyi shell",
    "Most shells per person": "Személyenként legfeljebb ennyi shell",
    "Off means it is deleted once its answer has been handed over, which is what keeps this cheap to use. Turn it on to work out why one came back with something odd. Kept chats are temporary either way and are swept a day later, and neither appears in anybody's sidebar.": "Kikapcsolva a csevegés törlődik, amint a válaszát átadta – ettől olcsó a használata. Kapcsolja be, ha ki akarja deríteni, miért hozott vissza valamelyik furcsa eredményt. A megtartott csevegések így is, úgy is ideiglenesek, egy nap múlva törlődnek, és egyik sem jelenik meg senki oldalsávjában.",
    "Off, nobody can start one, whatever permissions they hold.": "Kikapcsolva senki sem indíthat ilyet, bármilyen jogosultsága legyen is.",
    "One per chat. Each keeps a shell open on the linked device, fed over its link.": "Csevegésenként egy. Mindegyik nyitva tart egy shellt a kapcsolt eszközön, annak kapcsolatán keresztül.",
    "Open a terminal": "Terminál megnyitása",
    "Run commands": "Parancsok futtatása",
    "Running at once, instance-wide": "Egyszerre futó, a teljes példányban",
    "Save changes": "Változtatások mentése",
    "Saved.": "Mentve.",
    "Seconds. After this the reply carries on without an answer and says so. At least a minute, whatever is typed here.": "Másodperc. Ezután a válasz válasz nélkül folytatódik, és ezt jelzi is. Legalább egy perc, bármit is ír ide.",
    "Set per chat and switchable at any time. This is what each one means; the two lists below adjust them.": "Csevegésenként állítható, és bármikor váltható. Itt látható, mit jelent mindegyik; az alábbi két lista finomítja őket.",
    "Switch": "Bekapcsolás",
    "The modes": "Az üzemmódok",
    "The terminal": "A terminál",
    "When a model asks a question it can offer answers to pick from, and by default a box to write something else. Turn this off if you would rather nobody typed free text into a prompt a model composed.": "Amikor egy modell kérdez, választható válaszokat kínálhat, és alapértelmezésként egy mezőt is, ahová mást lehet írni. Kapcsolja ki, ha nem szeretné, hogy bárki szabad szöveget írjon egy modell által megfogalmazott promptba.",
    "and": "és",
    "stopped": "leállítva",
    "Default voice": "Alapértelmezett hang",
    "Encrypted at rest. Clear the field to remove it.": "Tároláskor titkosítva. A törléshez ürítse ki a mezőt.",
    "Language": "Nyelv",
    "Model": "Modell",
    "Save settings": "Beállítások mentése",
    "Speed": "Sebesség",
    "detect": "felismerés",
    "off": "ki",
    "on": "be",
    "%(total)s events · page %(page)s of %(pages)s": "%(total)s esemény · %(page)s. / %(pages)s oldal",
    "A prefix: auth finds every sign-in.": "Előtag: az auth minden bejelentkezést megtalál.",
    "Action": "Művelet",
    "Before": "Eddig",
    "Download CSV": "CSV letöltése",
    "Filter": "Szűrés",
    "From": "Ettől",
    "Kept for %(days)s days.": "Megőrzés: %(days)s napig.",
    "Kept for ever.": "Megőrzés: örökre.",
    "Newer": "Újabbak",
    "Nothing matches.": "Nincs találat.",
    "Older": "Régebbiek",
    "Pages": "Oldalak",
    "Part of an email, or an account id.": "E-mail-cím része vagy fiókazonosító.",
    "Per page": "Oldalanként",
    "Show": "Megjelenítés",
    "What": "Mi",
    "When": "Mikor",
    "Who": "Ki",
    "Who did what, when and from where: sign-ins and failed ones, tokens and devices, every change an administrator makes, people starting over, updates. It names things and never quotes them — no chat, note or password is ever in it.": "Ki mit, mikor és honnan tett: bejelentkezések és sikertelen kísérletek, tokenek és eszközök, a rendszergazdák minden módosítása, újrakezdések, frissítések. Megnevezi a dolgokat, de sosem idézi őket – csevegés, jegyzet vagy jelszó soha nem kerül bele.",
    "token": "token",
    "Encrypted before it is stored, and never sent back to the browser. Leave empty for endpoints that need no key.": "Tárolás előtt titkosítva, és soha nem kerül vissza a böngészőbe. Hagyja üresen a kulcsot nem igénylő végpontoknál.",
    "Local LM Studio": "Helyi LM Studio",
    "http://localhost:1234/v1": "http://localhost:1234/v1",
    "sk-…": "sk-…",
    "Account": "Fiók",
    "Delete": "Törlés",
    "None": "Nincs",
    "Plan": "Csomag",
    "A connection leaves the default group by being put into another one.": "Egy kapcsolat úgy kerül ki az alapértelmezett csoportból, hogy egy másikba helyezik.",
    "A personal group of %(who)s.": "%(who)s személyes csoportja.",
    "All data groups": "Minden adatcsoport",
    "Changing it leaves this group's search keyword-only until the index is rebuilt on the Extraction page.": "Módosítása után ennek a csoportnak a keresése csak kulcsszavas lesz, amíg az indexet újra nem építik a Kinyerés oldalon.",
    "Connections in this group": "Kapcsolatok ebben a csoportban",
    "Delete the data group “%(name)s”?": "Törli a(z) „%(name)s” adatcsoportot?",
    "Embedding model": "Beágyazómodell",
    "Every provider this group's data is sent to, as the instance has it set. A person holding “Manage their own data groups” may have arranged their own differently. Speech to text and text to speech are not grouped: audio is sent and not kept.": "Minden szolgáltató, akihez ennek a csoportnak az adatai eljutnak, a példány beállítása szerint. Akinek „Saját adatcsoportok kezelése” jogosultsága van, a sajátjait másképp is beállíthatta. A beszédfelismerés és a felolvasás nincs csoportokba sorolva: a hang elküldésre kerül, de nem tároljuk.",
    "Holds": "Tartalom",
    "Image reviewer": "Képelemző",
    "Nothing: no connection is in this group, and no service reads it.": "Semmi: egyetlen kapcsolat sincs ebben a csoportban, és egyetlen szolgáltatás sem olvassa.",
    "Only models that can see images are listed.": "Csak a képeket látni képes modellek szerepelnek a listában.",
    "Services that read this group": "A csoportot olvasó szolgáltatások",
    "Settings saved.": "Beállítások mentve.",
    "The embedding model is sent the full text of every document, note, skill and report it indexes, and the reviewer is sent every generated picture with its prompt. A group can name its own, so its data does not have to go to the instance's.": "A beágyazómodell megkapja minden általa indexelt dokumentum, jegyzet, készség és jelentés teljes szövegét, az elemző pedig minden generált képet a promptjával együtt. Egy csoport megnevezheti a sajátjait, így az adatainak nem kell a példány szolgáltatásaihoz kerülniük.",
    "The instance's choice": "A példány választása",
    "Their models read this group's data and nothing else. A connection taken out of a group goes back to the default one. Moving a connection moves no data: it starts reading the other group's.": "Modelljeik ennek a csoportnak az adatait olvassák, és semmi mást. A csoportból kivett kapcsolat visszakerül az alapértelmezettbe. A kapcsolat áthelyezése nem helyez át adatot: egyszerűen a másik csoportét kezdi olvasni.",
    "There are no connections yet.": "Még nincsenek kapcsolatok.",
    "What it is for": "Mire való",
    "Where this group's data goes": "Hová kerülnek a csoport adatai",
    "its connection is in %(group)s": "kapcsolata ebben a csoportban van: %(group)s",
    "%(n)s chats": "%(n)s csevegés",
    "%(n)s connections": "%(n)s kapcsolat",
    "A new group holds nothing and reads nothing until a connection is put into it. Nothing moves on its own.": "Az új csoport semmit sem tartalmaz és semmit sem olvas, amíg egy kapcsolatot nem helyeznek bele. Magától semmi sem mozdul.",
    "Create data group": "Adatcsoport létrehozása",
    "Data group deleted.": "Adatcsoport törölve.",
    "Instance groups": "Példánycsoportok",
    "New data group name": "Új adatcsoport neve",
    "Personal groups": "Személyes csoportok",
    "default": "alapértelmezett",
    "own embedding model": "saját beágyazómodell",
    "own reviewer": "saját elemző",
    "Also treat as text": "Szövegként kezelendő még",
    "Characters. Roughly four to a token, so 120,000 is about 30,000 tokens — already most of a small context window. The rest is cut and the model is told so.": "Karakter. Nagyjából négy esik egy tokenre, így 120 000 körülbelül 30 000 token – ez már egy kis kontextusablak nagy része. A többit levágjuk, és ezt a modellel közöljük.",
    "Every number here is a trade, and a large one usually breaks a request rather than being slow — the text of a whole book does not fit in a context window, and a model handed it fails the request outright rather than reading the first half.": "Minden itteni szám kompromisszum, és egy túl nagy érték általában nem lassít, hanem elrontja a kérést – egy egész könyv szövege nem fér bele egy kontextusablakba, és a modell, amely megkapja, egyszerűen elutasítja a kérést ahelyett, hogy elolvasná az első felét.",
    "Extraction is slow and happens once, at upload. Beyond this the file is still stored; only its text stops.": "A kinyerés lassú, és egyszer történik meg, feltöltéskor. Ezen túl a fájl tárolva marad; csak a szövege marad ki.",
    "Hours. A file chosen in the composer and never sent is deleted once it is this old, the next time the server starts.": "Óra. A szerkesztőben kiválasztott, de el nem küldött fájl ennyi idő után, a szerver következő indításakor törlődik.",
    "JPEG quality": "JPEG-minőség",
    "Keep abandoned uploads for": "Elhagyott feltöltések megőrzése",
    "Largest upload": "Legnagyobb feltöltés",
    "Longest image edge": "Leghosszabb képoldal",
    "Lower this if the endpoint refuses large requests; raise it if a rebuild is slow and the far side has room.": "Csökkentse, ha a végpont elutasítja a nagy kéréseket; növelje, ha az újraépítés lassú, és a túloldalon van tartalék.",
    "Megabytes, before anything is done to it.": "Megabájt, mielőtt bármit kezdenénk vele.",
    "None — keyword search only": "Nincs – csak kulcsszavas keresés",
    "Off, a scanned PDF is stored with an explanation saying why it contributes nothing — there is no OCR here. That is usually what somebody wants: the file is still attached and still downloadable.": "Kikapcsolva a szkennelt PDF egy magyarázattal együtt tárolódik arról, miért nem ad hozzá semmit – itt nincs OCR. Általában ez a kívánt viselkedés: a fájl így is csatolva marad, és letölthető.",
    "Pages read from a PDF": "PDF-ből olvasott oldalak",
    "Pieces per request": "Darab kérésenként",
    "Pixels. Images are made smaller before they are sent, because a photo from a phone is several megabytes.": "Pixel. A képeket küldés előtt kisebbre vesszük, mert egy telefonos fotó több megabájt.",
    "Refuse a PDF whose text cannot be read": "Olvashatatlan szövegű PDF elutasítása",
    "Save extraction": "Kinyerés mentése",
    "Save search": "Keresés mentése",
    "Searching by meaning": "Jelentés szerinti keresés",
    "Text kept per file": "Fájlonként megőrzött szöveg",
    "What a file may cost": "Mennyibe kerülhet egy fájl",
    "What happens to a file between the upload and the model, and how anything is found again afterwards. The two are the same pipeline: what is extracted decides what there is to search.": "Mi történik egy fájllal a feltöltés és a modell között, és utána hogyan lehet bármit újra megtalálni. A kettő ugyanaz a folyamat: ami kinyerésre kerül, az dönti el, miben lehet keresni.",
    "embeddings": "beágyazások",
    "A long conversation eventually fills the model's context. When it gets close, the earlier turns are summarised and the summary is sent in their place. The messages themselves are kept and stay readable in the transcript — they simply stop being sent.": "Egy hosszú beszélgetés idővel megtölti a modell kontextusát. Amikor ez közel van, a korábbi fordulókat összefoglaljuk, és helyettük az összefoglalót küldjük el. Maguk az üzenetek megmaradnak, és az átiratban olvashatók – csak már nem küldjük el őket.",
    "A model ends its own turn the moment it stops asking for tools — that is it saying it has what it needs, and nothing here overrides it. This is a ceiling for the case where it never says so.": "A modell abban a pillanatban befejezi a saját fordulóját, amikor már nem kér eszközöket – ezzel jelzi, hogy megvan, amire szüksége van, és itt semmi sem bírálja ezt felül. Ez egy felső korlát arra az esetre, ha ezt soha nem jelzi.",
    "Applied to every chat that does not have a prompt of its own. A model's prompt overrides this, and a chat's prompt overrides both — most specific wins outright rather than the three being stacked together.": "Minden olyan csevegésre érvényes, amelynek nincs saját promptja. A modell promptja felülírja ezt, a csevegés promptja pedig mindkettőt – a legspecifikusabb egyértelműen nyer, a három nem adódik össze.",
    "Compact at": "Tömörítés ennél",
    "Compaction": "Tömörítés",
    "Default system prompt": "Alapértelmezett rendszerprompt",
    "Delete a temporary chat after": "Ideiglenes csevegés törlése ennyi idő után",
    "Each person then chooses for themselves, under Settings → Account: how they want to be helped, and a personality (concise, pragmatic, optimistic, funny, formal, Socratic, or their own words). It applies to every model, after the system prompt. Nothing is sent for anybody who has not chosen.": "Ezután mindenki maga választ a Beállítások → Fiók alatt: hogyan szeretné, hogy segítsenek neki, és egy személyiséget (tömör, gyakorlatias, optimista, vicces, hivatalos, szókratészi vagy saját szavaival leírt). Minden modellre érvényes, a rendszerprompt után. Aki nem választott, annak semmit sem küldünk.",
    "Instance name": "Példány neve",
    "Instance-wide settings. These are stored in the database and take effect immediately — no restart, and they survive one.": "A teljes példányra érvényes beállítások. Az adatbázisban tárolódnak, és azonnal érvénybe lépnek – nem kell újraindítani, és túlélik az újraindítást.",
    "Interface language": "Felület nyelve",
    "Leave empty to send no system prompt at all.": "Hagyja üresen, ha egyáltalán nem akar rendszerpromptot küldeni.",
    "Let people set custom instructions and a personality": "Egyéni utasítások és személyiség beállításának engedélyezése",
    "Minutes after its last message, up to 1440 (a day). 0 deletes it a minute after the person leaves it; one left open in a tab that was closed without saying so goes ten minutes after its last message.": "Perc az utolsó üzenete után, legfeljebb 1440 (egy nap). 0 esetén egy perccel azután törlődik, hogy a felhasználó elhagyta; ha szó nélkül bezárt lapon maradt nyitva, tíz perccel az utolsó üzenete után.",
    "Personalisation": "Személyre szabás",
    "System prompt": "Rendszerprompt",
    "Temporary chats": "Ideiglenes csevegések",
    "Tool calls in an ordinary chat": "Eszközhívások hagyományos csevegésben",
    "What a device asked to sign in here is told it is signing in to, and what the LLeMbas CLI names this connection after. Empty is LLeMbas.": "Ezt közöljük azzal az eszközzel, amely bejelentkezést kért, mint a hely nevét, ahová bejelentkezik, és erről nevezi el a LLeMbas CLI ezt a kapcsolatot. Üresen: LLeMbas.",
    "What the interface is in for anybody who has not chosen for themselves. Everyone can pick their own under Appearance in their settings, and that choice wins here.": "A felület nyelve mindazok számára, akik nem választottak maguknak. Mindenki kiválaszthatja a sajátját a beállításaiban, a Megjelenés alatt, és az a választás felülírja ezt.",
    "You are a helpful assistant.": "Segítőkész asszisztens vagy.",
    "A model marked public is available to everyone; one that is not is available to the groups named here. Model access is separate from permissions — one says what somebody may do, the other what with.": "A nyilvánosnak jelölt modell mindenki számára elérhető; amelyik nem az, az az itt megnevezett csoportok számára érhető el. A modellhozzáférés független a jogosultságoktól – az egyik azt mondja meg, mit tehet valaki, a másik azt, hogy mivel.",
    "Members": "Tagok",
    "Members keep their accounts and lose whatever this group granted them.": "A tagok megtartják a fiókjukat, és elveszítik mindazt, amit ez a csoport adott nekik.",
    "Models this group unlocks": "A csoport által feloldott modellek",
    "Permissions this group adds": "A csoport által hozzáadott jogosultságok",
    "Quotas": "Kvóták",
    "Remove": "Eltávolítás",
    "Save group": "Csoport mentése",
    "Membership is changed here, and nowhere else.": "A tagság itt módosítható, és sehol máshol.",
    "already in the baseline": "már az alapban szerepel",
    "no opinion": "nincs megkötés",
    "Baseline permissions": "Alapjogosultságok",
    "New group name": "Új csoport neve",
    "No groups yet. Everybody gets the baseline above and nothing more.": "Még nincsenek csoportok. Mindenki a fenti alapjogosultságokat kapja, semmi többet.",
    "Save baseline": "Alap mentése",
    "What every signed-in user can do before any group is considered. Turn something off here and grant it through a group to make it opt-in.": "Amit minden bejelentkezett felhasználó megtehet, mielőtt bármely csoportot figyelembe vennénk. Kapcsoljon ki itt valamit, és adja meg egy csoporton keresztül, hogy választhatóvá tegye.",
    "quotas": "kvóták",
    "ComfyUI": "ComfyUI",
    "Default workflow": "Alapértelmezett munkafolyamat",
    "Denoise": "Zajmentesítés (denoise)",
    "Height": "Magasság",
    "Memory": "Memória",
    "Model that reviews": "Ellenőrző modell",
    "Negative prompt": "Negatív prompt",
    "Sampler": "Mintavételező",
    "Scheduler": "Ütemező",
    "Steps": "Lépések",
    "Timeout (seconds)": "Időkorlát (másodperc)",
    "Width": "Szélesség",
    "Workflows": "Munkafolyamatok",
    "A server's tool names and descriptions are sent to the model as instructions, and what it returns is read back as fact. Add servers you trust, the way you would a dependency.": "A szerver eszközneveit és -leírásait utasításként kapja meg a modell, és amit visszaad, azt tényként olvassa vissza. Olyan szervereket adjon hozzá, amelyekben megbízik, ahogyan egy függőséget is.",
    "No servers yet. You will need the URL of an MCP endpoint that speaks streamable HTTP — local ones launched as a subprocess are not supported.": "Még nincsenek szerverek. Szüksége lesz egy streamable HTTP-t beszélő MCP-végpont URL-jére – az alfolyamatként indított helyi szerverek nem támogatottak.",
    "- Use the GitHub tools for anything about our repositories.": "- Bármihez, ami a repozitóriumainkat érinti, használd a GitHub-eszközöket.",
    "All servers": "Minden szerver",
    "Availability": "Elérhetőség",
    "Available to everyone": "Mindenki számára elérhető",
    "Credential": "Hitelesítő adat",
    "Discovered at the last refresh. Untick one to withhold it — a tool this server adds later is offered by default.": "A legutóbbi frissítéskor felfedezve. Vegye ki egy jelölését, hogy visszatartsa – a szerver által később hozzáadott eszközt alapértelmezésként felkínáljuk.",
    "Enabled — offered in chats": "Engedélyezve – felkínálva a csevegésekben",
    "Endpoint URL": "Végpont URL-je",
    "GitHub": "GitHub",
    "Groups with access": "Hozzáféréssel rendelkező csoportok",
    "Guidance": "Útmutatás",
    "Header or parameter name": "Fejléc vagy paraméter neve",
    "How it is sent": "Hogyan kerül elküldésre",
    "Identifier": "Azonosító",
    "Ignored while the server is available to everyone.": "Figyelmen kívül hagyva, amíg a szerver mindenki számára elérhető.",
    "May reach private and loopback addresses": "Elérhet privát és loopback címeket",
    "Most characters to keep per call": "Hívásonként megőrzött karakterek legnagyobb száma",
    "No secret set": "Nincs titok megadva",
    "Position": "Pozíció",
    "Secret": "Titok",
    "The server": "A szerver",
    "The streamable-HTTP endpoint itself, the one that accepts a POST. A server that answers with a redirect to somewhere else will be refused.": "Maga a streamable HTTP-végpont, amely a POST-ot fogadja. Az a szerver, amely máshová mutató átirányítással válaszol, el lesz utasítva.",
    "Tools it offers": "Felkínált eszközök",
    "github": "github",
    "https://mcp.example.com/mcp": "https://mcp.example.com/mcp",
    "All models": "Minden modell",
    "Capabilities": "Képességek",
    "Context length": "Kontextushossz",
    "Default reasoning effort": "Alapértelmezett gondolkodási erőfeszítés",
    "Description": "Leírás",
    "Display name": "Megjelenített név",
    "Facts for other models": "Tények más modellek számára",
    "How many tokens this model can hold, filled in from the endpoint where it says. Leave it empty if you do not know: the context percentage and automatic compaction both stay off rather than working from a guess.": "Hány tokent tud ez a modell befogadni; a végpontról töltjük ki, ahol az megadja. Hagyja üresen, ha nem tudja: a kontextus-százalék és az automatikus tömörítés is kikapcsolva marad, ahelyett hogy találgatásra épülne.",
    "Ignored while the model is available to everyone.": "Figyelmen kívül hagyva, amíg a modell mindenki számára elérhető.",
    "Model image": "Modellkép",
    "Never shown to a person. It goes into the list of the other models that a model sees when it is allowed to ask one of them a question, so write what would help it choose: size, what this one is good and bad at, a score you trust. Leave it empty and the description above carries that on its own.": "Embernek soha nem jelenik meg. Bekerül a többi modell listájába, amelyet egy modell akkor lát, ha kérdést tehet fel valamelyiküknek, ezért azt írja ide, ami segít választani: méret, miben jó és miben gyenge ez a modell, egy pontszám, amelyben megbízik. Ha üresen hagyja, a fenti leírás egymagában közli ezt.",
    "PNG, JPEG, WEBP or GIF, under 2 MB. Without one, the model gets a generated badge whose colour is derived from its id.": "PNG, JPEG, WEBP vagy GIF, 2 MB alatt. Ha nincs, a modell generált jelvényt kap, amelynek színe az azonosítójából származik.",
    "Parameters, quantisation, a benchmark figure, what it is bad at": "Paraméterek, kvantálás, egy benchmark-eredmény, miben gyenge",
    "Pinned — shortcut in the chat sidebar": "Kitűzve – parancsikon a csevegés oldalsávjában",
    "Presentation": "Megjelenés",
    "Reasoning": "Gondolkodás",
    "Reasoning efforts this model accepts": "A modell által elfogadott gondolkodási erőfeszítések",
    "Remove image": "Kép eltávolítása",
    "Shown instead of the raw id. Empty uses the id.": "A nyers azonosító helyett jelenik meg. Üresen az azonosító látszik.",
    "Uncheck to restrict this model to chosen groups. Administrators always have access.": "Vegye ki a jelölést, ha ezt a modellt a kiválasztott csoportokra szeretné korlátozni. A rendszergazdák mindig hozzáférnek.",
    "Used by chats on this model that have no prompt of their own. A chat's own prompt overrides this; this overrides the instance prompt.": "Az ezen a modellen futó, saját prompt nélküli csevegések használják. A csevegés saját promptja felülírja ezt; ez pedig a példány promptját.",
    "What is this model good at?": "Miben jó ez a modell?",
    "needs tools": "eszközöket igényel",
    "unknown": "ismeretlen",
    "All connections": "Minden kapcsolat",
    "Connection": "Kapcsolat",
    "Disable": "Letiltás",
    "Enable": "Engedélyezés",
    "Make public": "Nyilvánossá tétel",
    "Next": "Következő",
    "Nothing matches that filter.": "Semmi sem felel meg ennek a szűrőnek.",
    "Previous": "Előző",
    "Restrict": "Korlátozás",
    "Search models": "Modellek keresése",
    "Search models…": "Modellek keresése…",
    "Select all": "Összes kijelölése",
    "With selected:": "A kijelöltekkel:",
    "pinned": "kitűzve",
    "Agent mode": "Ügynök mód",
    "Answering model": "Válaszoló modell",
    "Attached files": "Csatolt fájlok",
    "Built in, and not edited here: each one states what its tool does, so it changes only when the tool does. A custom tool's description is edited on the tool's own page.": "Beépítettek, itt nem szerkeszthetők: mindegyik azt mondja meg, mit csinál az eszköze, ezért csak az eszközzel együtt változik. Az egyéni eszköz leírása az eszköz saját oldalán szerkeszthető.",
    "Length": "Hossz",
    "No models configured": "Nincsenek beállított modellek",
    "Preamble character cap": "Bevezető karakterkorlátja",
    "Preview": "Előnézet",
    "Prompt groups": "Promptcsoportok",
    "Prompts saved.": "Promptok mentve.",
    "Put every prompt back to its built-in wording? Everything you have edited here is lost.": "Visszaállít minden promptot a beépített szövegére? Minden itt végzett szerkesztés elvész.",
    "Restore": "Visszaállítás",
    "Restore all defaults": "Minden alapértelmezés visszaállítása",
    "Restore defaults": "Alapértelmezések visszaállítása",
    "The whole system message, assembled from what is in the boxes below — including changes you have not saved yet. Your own memories and skills are used, because a preview against invented ones cannot tell you whether it reads well against what is actually there.": "A teljes rendszerüzenet, az alábbi mezők tartalmából összeállítva – a még nem mentett módosításokkal együtt. A saját memóriáit és készségeit használjuk, mert egy kitalált adatokon alapuló előnézetből nem derül ki, hogyan hat a ténylegesen meglévőkkel.",
    "This chat is": "Ez a csevegés",
    "Tool descriptions": "Eszközleírások",
    "Tools offered": "Felkínált eszközök",
    "Variables": "Változók",
    "empty": "üres",
    "only in the title request": "csak a címkérésben",
    "A schedule that comes round faster than its chat can answer would build a backlog for ever. Past this, a run is skipped and says so on the schedule rather than joining the queue.": "Az az ütemezés, amely gyorsabban jár körbe, mint ahogy a csevegése válaszolni tud, örökké növekvő hátralékot halmozna fel. Ezen túl egy futtatás kimarad, és ezt az ütemezésen jelzi is, ahelyett hogy sorba állna.",
    "Check for due work every": "Esedékes munka keresése ennyi időnként",
    "Fifty schedules due at nine o'clock must not open fifty replies against one endpoint. The rest wait their turn rather than being dropped.": "Ötven, kilenc órakor esedékes ütemezés nem nyithat ötven választ egyetlen végpontra. A többi kivárja a sorát, ahelyett hogy elvetnénk.",
    "How often it looks": "Milyen gyakran néz rá",
    "Let scheduled work run": "Ütemezett munka futtatásának engedélyezése",
    "Nothing may repeat faster than": "Semmi sem ismétlődhet gyakrabban, mint",
    "Refused at the point of creation, with the reason. Existing schedules over a lowered limit keep running; only new ones are refused.": "Már a létrehozáskor elutasítjuk, indoklással. A csökkentett korlát feletti meglévő ütemezések tovább futnak; csak az újakat utasítjuk el.",
    "Runs at once": "Egyszerre futó",
    "Schedule work": "Munka ütemezése",
    "Scheduled": "Ütemezett",
    "Schedules per person": "Ütemezések személyenként",
    "Seconds. A floor on how often one schedule may come round. Raise it if people are setting things to run more often than the work takes.": "Másodperc. Alsó határ arra, milyen gyakran futhat egy ütemezés. Emelje meg, ha a felhasználók gyakrabbra állítanak be dolgokat, mint amennyi ideig a munka tart.",
    "Seconds. This is how late a run can be, not how often anything happens: the finest a schedule can be set to is one minute, so anything under that buys nothing.": "Másodperc. Ennyit késhet egy futtatás, nem azt jelenti, milyen gyakran történik bármi: egy ütemezés legfinomabb beállítása egy perc, így ez alatt semmit sem nyerünk.",
    "Turns that may pile up in one chat": "Egy csevegésben felhalmozódó fordulók",
    "What it may spend": "Mennyit költhet",
    "A ceiling — a model asking for more gets this.": "Felső korlát – az ennél többet kérő modell ennyit kap.",
    "API URL": "API URL-je",
    "Allow fetching addresses on this machine and this network": "Címek letöltésének engedélyezése ezen a gépen és ezen a hálózaton",
    "Change only for a self-hosted Firecrawl.": "Csak saját üzemeltetésű Firecrawl esetén módosítsa.",
    "DuckDuckGo region": "DuckDuckGo-régió",
    "Firecrawl": "Firecrawl",
    "Instance URL": "Példány URL-je",
    "Let a model fetch a page itself": "A modell maga is letölthet oldalt",
    "Lets a model look things up while it answers. It is offered as a tool the model chooses to call, so nothing changes for a question that does not need it — and it is only offered to models marked as supporting tools, because sending a tool list to one that does not fails the whole request.": "Lehetővé teszi, hogy a modell válaszadás közben utánanézzen dolgoknak. Eszközként kínáljuk fel, amelyet a modell maga dönt el, hogy meghív-e, így semmi sem változik az olyan kérdésnél, amelyhez nincs rá szükség – és csak az eszközöket támogatóként jelölt modelleknek kínáljuk fel, mert ha olyannak küldünk eszközlistát, amelyik nem támogatja, az egész kérés meghiúsul.",
    "Link": "Hivatkozás",
    "Offer web search to models that support tools": "Webes keresés felkínálása az eszközöket támogató modelleknek",
    "Only used when SearXNG is the chosen provider. Your own instance, so no third party sees the queries.": "Csak akkor használjuk, ha a SearXNG a választott szolgáltató. Az Ön saját példánya, így harmadik fél nem látja a kereséseket.",
    "Provider": "Szolgáltató",
    "Results per search": "Találatok keresésenként",
    "Safe search": "Biztonságos keresés",
    "Saving links": "Hivatkozások mentése",
    "SearXNG": "SearXNG",
    "Search settings saved.": "Keresési beállítások mentve.",
    "Try it": "Kipróbálás",
    "http://127.0.0.1:8888": "http://127.0.0.1:8888",
    "https://api.firecrawl.dev": "https://api.firecrawl.dev",
    "mallorn tree": "mallornfa",
    "no setup": "nincs beállítás",
    "wt-wt": "wt-wt",
    "Add": "Hozzáadás",
    "Add a suggestion": "Javaslat hozzáadása",
    "Delete suggestion": "Javaslat törlése",
    "No suggestions": "Nincsenek javaslatok",
    "One line under the name, saying what it is for.": "Egy sor a név alatt, amely elmondja, mire való.",
    "Order on the screen, lowest first.": "Sorrend a képernyőn, a legkisebb elöl.",
    "Prompt": "Prompt",
    "Sent as the first message when the card is clicked.": "Első üzenetként kerül elküldésre, amikor a kártyára kattintanak.",
    "Sent as the first message. Nothing is added to it, so a prompt that needs material should ask for it.": "Első üzenetként kerül elküldésre. Semmi sem adódik hozzá, ezért az anyagot igénylő prompt kérje is azt.",
    "Show this one": "Ennek megjelenítése",
    "Summarise a document": "Dokumentum összefoglalása",
    "The heading on the card.": "A kártya címsora.",
    "The new-chat screen shows its empty state instead.": "Az új csevegés képernyője ehelyett az üres állapotot mutatja.",
    "What it is for, in one line.": "Mire való, egy sorban.",
    "below the cut": "a határon túl",
    "hidden": "rejtett",
    "- Check the weather rather than guessing at it.": "- Az időjárásnak nézz utána, ne találgasd.",
    "Accept: application/json": "Accept: application/json",
    "All tools": "Minden eszköz",
    "Arguments": "Argumentumok",
    "Body": "Törzs",
    "Dotted; a number indexes a list. Leave empty for the whole document. A path that leads nowhere gives the whole document rather than nothing.": "Pontokkal tagolt; a szám listát indexel. Hagyja üresen a teljes dokumentumhoz. A sehová sem vezető útvonal a teljes dokumentumot adja, nem pedig semmit.",
    "Headers": "Fejlécek",
    "Ignored for GET. Placeholders are escaped for JSON, so a value cannot end the string it sits in and add a field.": "GET esetén figyelmen kívül hagyva. A helyőrzők JSON-hoz escape-elve kerülnek be, így egy érték nem zárhatja le azt a karakterláncot, amelyben áll, és nem adhat hozzá mezőt.",
    "Ignored while the tool is available to everyone.": "Figyelmen kívül hagyva, amíg az eszköz mindenki számára elérhető.",
    "Leave the second unticked unless this tool points at something on your own network. It is what stops a tool being aimed at this server, a router, or a cloud metadata endpoint.": "Hagyja a másodikat jelöletlenül, hacsak ez az eszköz nem a saját hálózatán lévő valamire mutat. Ez akadályozza meg, hogy egy eszközt erre a szerverre, egy routerre vagy egy felhőalapú metaadat-végpontra irányítsanak.",
    "Look up the current weather for a city.": "Egy város aktuális időjárásának lekérdezése.",
    "Method": "Metódus",
    "Most characters to keep": "Megőrzött karakterek legnagyobb száma",
    "Parameters": "Paraméterek",
    "Path into the JSON": "Útvonal a JSON-ban",
    "Placeholders are filled from the arguments and escaped, so a value cannot add a path segment or a query of its own. The scheme and host must be written out — they cannot come from an argument.": "A helyőrzőket az argumentumokból töltjük ki és escape-eljük, így egy érték nem adhat hozzá saját útvonalszakaszt vagy lekérdezést. A sémát és a gépnevet ki kell írni – ezek nem jöhetnek argumentumból.",
    "Read the response as": "A válasz olvasása mint",
    "Sent to the model verbatim. This is the whole basis on which it decides whether to call this tool, so say what it does and when it is the right thing to use.": "Szó szerint kerül a modellhez. Kizárólag ez alapján dönti el, hogy meghívja-e ezt az eszközt, ezért írja le, mit csinál, és mikor helyes a használata.",
    "Shown in the transcript when the model uses it.": "Az átiratban jelenik meg, amikor a modell használja.",
    "Spent out of the context window on every call. The rest is cut off, and the model is told so.": "Minden hívásnál a kontextusablakból fogy. A többit levágjuk, és ezt a modellel közöljük.",
    "The answer": "A válasz",
    "The call": "A hívás",
    "URL": "URL",
    "Uncheck to restrict this tool to chosen groups. Administrators always have access.": "Vegye ki a jelölést, ha ezt az eszközt a kiválasztott csoportokra szeretné korlátozni. A rendszergazdák mindig hozzáférnek.",
    "Weather": "Időjárás",
    "What it is": "Mi ez",
    "data.items.0.title": "data.items.0.title",
    "weather": "weather",
    "Custom tools": "Egyéni eszközök",
    "Search tools": "Eszközök keresése",
    "Search tools…": "Eszközök keresése…",
    "last call failed": "a legutóbbi hívás sikertelen volt",
    "%(want)s in %(label)s": "%(label)s verzióban: %(want)s",
    "An update has been requested and is waiting for the helper to pick it up. The service restarts when it does.": "Frissítést kértek, amely arra vár, hogy a segédprogram átvegye. Ekkor a szolgáltatás újraindul.",
    "Applying an update": "Frissítés alkalmazása",
    "Automatic updates": "Automatikus frissítések",
    "Check every (hours)": "Ellenőrzés gyakorisága (óra)",
    "Check for releases on a schedule and install the ones the policy allows — only when nothing is running and nobody has been active for a while, and always after a backup. Off by default.": "Kiadások ütemezett keresése, és a szabályzat által engedélyezettek telepítése – csak akkor, ha semmi sem fut, és egy ideje senki sem aktív, és mindig biztonsági mentés után. Alapértelmezésként kikapcsolva.",
    "Checkout": "Checkout",
    "Commit": "Commit",
    "Every release": "Minden kiadás",
    "Every restart ends every open terminal session — a command still running on the far side is cut off. A reply being written is saved with whatever it has.": "Minden újraindítás véget vet minden nyitott terminál-munkamenetnek – a túloldalon még futó parancs megszakad. Az éppen íródó válasz azzal együtt mentődik, amennyi elkészült belőle.",
    "Fixes and features": "Javítások és újdonságok",
    "Fixes only": "Csak javítások",
    "Agent specification shared with the LLeMbas CLI: %(have)s here": "A LLeMbas CLI-vel közös ügynökspecifikáció: itt %(have)s",
    "Hold new replies after (minutes)": "Új válaszok visszatartása ennyi idő után (perc)",
    "Idle for (minutes)": "Tétlenség (perc)",
    "If it is never idle, new replies wait so the running ones can finish. 0: never hold.": "Ha soha nem tétlen, az új válaszok várnak, hogy a futók befejeződhessenek. 0: soha nincs visszatartás.",
    "Install automatically": "Automatikus telepítés",
    "Judged on the newest release, because that is the one installed. A new major version is never installed automatically.": "A legújabb kiadás alapján ítélve, mert az kerül telepítésre. Új főverzió soha nem települ automatikusan.",
    "Last checked %(when)s UTC.": "Utolsó ellenőrzés: %(when)s UTC.",
    "Never": "Soha",
    "New replies are held until it is done.": "Az új válaszokat visszatartjuk, amíg el nem készül.",
    "Nobody opened a page or sent anything for this long.": "Ennyi ideig senki sem nyitott meg oldalt, és nem küldött semmit.",
    "Nothing known about the remote yet. Check it above.": "A távoli tárolóról még semmit sem tudunk. Ellenőrizze fent.",
    "Nothing released": "Nincs kiadás",
    "Nothing to apply": "Nincs mit alkalmazni",
    "Now": "Most",
    "Only between": "Csak ebben az időszakban",
    "Replies being written are saved with what they have; open terminals are cut off. A backup is taken first.": "Az éppen íródó válaszok azzal mentődnek, amennyi elkészült; a nyitott terminálok megszakadnak. Előtte biztonsági mentés készül.",
    "Running": "Fut",
    "Server time. Empty: any time.": "Szerveridő. Üresen: bármikor.",
    "Still: %(what)s.": "Még: %(what)s.",
    "Files of this installation were changed by hand, and updating discards those changes. Nothing here is meant to be edited in place, so this usually means somebody was trying something out on the server.": "A telepítés fájljait valaki kézzel módosította, és a frissítés elveti ezeket a módosításokat. Itt semmit sem helyben kellene szerkeszteni, így ez általában azt jelenti, hogy valaki kipróbált valamit a szerveren.",
    "This was not installed from a git checkout — a container image, or a wheel — so there is nothing here to compare or update. Pull a new image instead.": "Ezt nem git-checkoutból telepítették – hanem konténerképből vagy wheelből –, így itt nincs mit összehasonlítani vagy frissíteni. Húzzon le helyette új képet.",
    "Update now": "Frissítés most",
    "Update now?": "Frissíti most?",
    "Update to %(label)s when idle": "Frissítés erre tétlenségkor: %(label)s",
    "Version": "Verzió",
    "Waiting to install %(label)s.": "Telepítésre vár: %(label)s.",
    "Withdraw the request": "A kérés visszavonása",
    "nothing released yet": "még nincs kiadás",
    "uncommitted changes": "nem commitolt módosítások",
    "up to date": "naprakész",
    "Active": "Aktív",
    "An administrator bypasses every permission and every quota below.": "A rendszergazdára egyik alábbi jogosultság és kvóta sem vonatkozik.",
    "Counted from the first of the month, UTC. Recorded for every reply including one that was stopped or failed — an endpoint charges for tokens it generated whether or not anybody wanted them.": "A hónap elsejétől számítva, UTC szerint. Minden válasznál rögzítjük, a leállított vagy sikertelen válaszokat is beleértve – a végpont a generált tokenekért akkor is számláz, ha senkinek sem volt rájuk szüksége.",
    "Changed on the group's own page.": "A csoport saját oldalán módosítható.",
    "Groups": "Csoportok",
    "Images": "Képek",
    "In no group. They get the baseline and nothing more.": "Egyik csoportnak sem tagja. Az alapjogosultságokat kapja, semmi többet.",
    "Kind": "Típus",
    "Last used": "Utoljára használva",
    "Limits in force": "Érvényes korlátok",
    "Model access is separate from permissions: a permission says what somebody may do, this says what they may do it with.": "A modellhozzáférés független a jogosultságoktól: a jogosultság azt mondja meg, mit tehet valaki, ez pedig azt, hogy mivel.",
    "Models they can use": "Használható modellek",
    "New password": "Új jelszó",
    "None.": "Nincs.",
    "None. They cannot start a chat at all.": "Nincs. Egyáltalán nem indíthat csevegést.",
    "Password and removal": "Jelszó és eltávolítás",
    "Replies": "Válaszok",
    "Reset password": "Jelszó visszaállítása",
    "Revoke": "Visszavonás",
    "Revoke this token?": "Visszavonja ezt a tokent?",
    "Role": "Szerepkör",
    "Scopes": "Hatókörök",
    "The API tokens this account made and the LLeMbas CLIs it signed in. Each acts as this account, with only its scopes. Revoking one deletes it and signs out whatever holds it at once.": "A fiók által létrehozott API-tokenek és az általa bejelentkeztetett LLeMbas CLI-k. Mindegyik ennek a fióknak a nevében jár el, csak a saját hatóköreivel. Visszavonáskor törlődik, és azonnal kijelentkeztet mindent, ami használja.",
    "This month": "Ebben a hónapban",
    "Tokens": "Tokenek",
    "Tokens and devices": "Tokenek és eszközök",
    "Turning this off signs them out everywhere at once, rather than waiting for a cookie to expire.": "Kikapcsolása azonnal mindenhol kijelentkezteti, ahelyett hogy megvárná egy süti lejártát.",
    "What this account can do": "Mit tehet ez a fiók",
    "Whatever holds %(name)s is signed out at once.": "Ami ezt használja (%(name)s), azonnal kijelentkezik.",
    "device": "eszköz",
    "linked now": "most összekapcsolva",
    "never": "soha",
    "not granted": "nincs megadva",
    "personal": "személyes",
    "Add an account": "Fiók hozzáadása",
    "Email": "E-mail",
    "Password": "Jelszó",
    "Search by name or email…": "Keresés név vagy e-mail alapján…",
    "Search users": "Felhasználók keresése",
    "Tokens this month": "Tokenek ebben a hónapban",
    "Without going through registration — useful when sign-up is closed.": "Regisztráció nélkül – hasznos, ha a regisztráció le van zárva.",
    "admin": "admin",
    "pending": "függőben",
    "ComfyUI API format": "ComfyUI API-formátum",
    "Lowercase letters, digits, hyphens and underscores. This is what the model writes when it picks this workflow.": "Kisbetűk, számjegyek, kötőjelek és aláhúzásjelek. Ezt írja a modell, amikor ezt a munkafolyamatot választja.",
    "Name the model uses": "A modell által használt név",
    "Offer this workflow": "Munkafolyamat felkínálása",
    "Photographic and slow. Best for people, interiors and product shots at 1024px.": "Fotószerű és lassú. Emberekhez, belső terekhez és termékfotókhoz a legjobb, 1024 px-en.",
    "Required.": "Kötelező.",
    "SDXL, photographic": "SDXL, fotószerű",
    "Shown to you, in the list.": "Önnek jelenik meg, a listában.",
    "The placeholders": "A helyőrzők",
    "The workflow": "A munkafolyamat",
    "sdxl-photo": "sdxl-photo",
    "All places": "Minden hely",
    "No directories here.": "Itt nincsenek könyvtárak.",
    "Not trusted on the device": "Nem megbízható az eszközön",
    "Places on this device": "Helyek ezen az eszközön",
    "The device will not open a session here.": "Az eszköz itt nem nyit munkamenetet.",
    "This device offers no directories: its remote roots are empty or missing.": "Ez az eszköz nem kínál könyvtárakat: a távoli gyökerei üresek vagy hiányoznak.",
    "Up a level": "Egy szinttel feljebb",
    "Sign in": "Bejelentkezés",
    "At least 8 characters.": "Legalább 8 karakter.",
    "Nobody has claimed this instance yet. The first account becomes its administrator.": "Ezt a példányt még senki sem vette birtokba. Az első fiók lesz a rendszergazdája.",
    "Copy code": "Kód másolása",
    "Dismiss": "Elvetés",
    "Canvas": "Vászon",
    "Opening…": "Megnyitás…",
    "Cancel": "Mégse",
    "/ for commands": "/ a parancsokhoz",
    "A temporary chat reads and changes nothing. Keep it to choose another mode.": "Az ideiglenes csevegés semmit sem olvas és semmit sem módosít. Tartsa meg, ha másik üzemmódot szeretne választani.",
    "Always allowed here": "Itt mindig engedélyezett",
    "Approval mode": "Jóváhagyási mód",
    "Ask me about these again": "Ezekről kérdezzen meg újra",
    "Attach": "Csatolás",
    "Choose the directory this chat works in": "A csevegés munkakönyvtárának kiválasztása",
    "Dictate a message": "Üzenet diktálása",
    "Drop to attach": "Ejtse ide a csatoláshoz",
    "Fetch a page and attach its text": "Oldal letöltése és szövegének csatolása",
    "File": "Fájl",
    "Image": "Kép",
    "Message": "Üzenet",
    "PDF, text, code": "PDF, szöveg, kód",
    "Project directory": "Projektkönyvtár",
    "Reasoning effort": "Gondolkodási erőfeszítés",
    "Send": "Küldés",
    "Sent only to vision models": "Csak képfelismerő modelleknek küldve",
    "Skills": "Készségek",
    "Edit message": "Üzenet szerkesztése",
    "Rewind and send": "Visszatekerés és küldés",
    "Rewind the conversation": "A beszélgetés visszatekerése",
    "editing": "szerkesztés alatt",
    "Close inspector": "Vizsgáló bezárása",
    "Request inspector": "Kérésvizsgáló",
    "Last reply": "Utolsó válasz",
    "None is being sent.": "Semmi sem kerül elküldésre.",
    "None. A model has to be marked as supporting tools, the user needs the permission, and the tool itself has to be turned on.": "Nincs. A modellnek eszközöket támogatóként kell megjelölve lennie, a felhasználónak szüksége van a jogosultságra, és magát az eszközt is be kell kapcsolni.",
    "Nothing has been answered in this chat yet.": "Ebben a csevegésben még nem érkezett válasz.",
    "Rebuilt now against the current configuration. This is not a recording of the request that produced the last reply — if a prompt or a setting has changed since, this shows what would be sent today.": "Most újraépítve, a jelenlegi konfiguráció alapján. Ez nem az utolsó választ előállító kérés felvétele – ha azóta egy prompt vagy beállítás megváltozott, ez azt mutatja, mi kerülne elküldésre ma.",
    "Request body": "Kérés törzse",
    "System message": "Rendszerüzenet",
    "This chat": "Ez a csevegés",
    "complete": "kész",
    "error": "hiba",
    "estimated": "becsült",
    "writing": "írás folyamatban",
    "Allow runs what is in the box. It is not checked against this chat's rules again — you typed it.": "Az Engedélyezés azt futtatja, ami a mezőben van. Nem ellenőrizzük újra a csevegés szabályai szerint – ezt Ön írta be.",
    "Change this before it runs": "Módosítás futtatás előtt",
    "Something else": "Valami más",
    "The model is asking you": "A modell ezt kérdezi Öntől",
    "Why not, and what to do instead": "Miért nem, és mit tegyen helyette",
    "Why not, and what to do instead…": "Miért nem, és mit tegyen helyette…",
    "Your own answer…": "Saját válasz…",
    "A page to read": "Elolvasandó oldal",
    "Already in this chat": "Már ebben a csevegésben",
    "Fetch this page": "Oldal letöltése",
    "Background job": "Háttérfeladat",
    "Continue": "Folytatás",
    "Continue from where it stopped": "Folytatás onnan, ahol abbamaradt",
    "Copy message": "Üzenet másolása",
    "Discard": "Elvetés",
    "Discard this message?": "Elveti ezt az üzenetet?",
    "Edit and retry from here": "Szerkesztés és újrapróbálás innen",
    "Files the device changed are not undone": "Az eszköz által módosított fájlok nem állnak vissza",
    "Read this reply aloud": "A válasz felolvasása",
    "Regenerate reply": "Válasz újragenerálása",
    "Send now": "Küldés most",
    "Thinking": "Gondolkodás",
    "Typed in the terminal on the device; this chat shows the same session": "Az eszköz termináljában gépelve; ez a csevegés ugyanazt a munkamenetet mutatja",
    "Written by": "Írta:",
    "in the terminal": "a terminálban",
    "Choose a model": "Modell kiválasztása",
    "Context window": "Kontextusablak",
    "Filter models": "Modellek szűrése",
    "Filter models…": "Modellek szűrése…",
    "In another data group than this chat (%(group)s). Start a new chat to use them:": "Más adatcsoportban, mint ez a csevegés (%(group)s). Használatukhoz indítson új csevegést:",
    "Loaded": "Betöltve",
    "Loading": "Betöltés",
    "No model matches that.": "Egyetlen modell sem felel meg ennek.",
    "Sees images": "Látja a képeket",
    "Carry it out": "Végrehajtás",
    "Switches to Edit — commands still ask.": "Átvált Edit módba – a parancsok továbbra is engedélyt kérnek.",
    "What was found": "Amit találtunk",
    "Auto: copy": "Auto: másolás",
    "Auto: off": "Auto: ki",
    "Auto: send": "Auto: küldés",
    "Close terminal": "Terminál bezárása",
    "Connecting…": "Kapcsolódás…",
    "Copy the last command and its output": "Az utolsó parancs és kimenetének másolása",
    "Put the last command and its output into the message box": "Az utolsó parancs és kimenetének beillesztése az üzenetmezőbe",
    "Resize the terminal": "A terminál átméretezése",
    "Send to chat": "Küldés a csevegésbe",
    "Terminal": "Terminál",
    "What to do when a command finishes": "Mi történjen, amikor egy parancs befejeződik",
    "What to do with each command you run": "Mi történjen minden lefuttatott paranccsal",
    "the device": "az eszköz",
    "Carried on after the instance restarted": "A példány újraindulása után folytatódott",
    "These are no longer sent to the model; a summary of them goes instead. They are kept here so nothing is lost.": "Ezeket már nem küldjük el a modellnek; helyettük egy összefoglaló megy. Itt megmaradnak, hogy semmi se vesszen el.",
    "No output.": "Nincs kimenet.",
    "Nothing was found.": "Nincs találat.",
    "Show the whole change": "A teljes módosítás megjelenítése",
    "The generated image": "A generált kép",
    "edited by you": "Ön szerkesztette",
    "failed": "sikertelen",
    "Compacted": "Tömörítve",
    "Earlier turns are summarised. They are still in the transcript; they just stop being sent.": "A korábbi fordulókat összefoglaltuk. Az átiratban továbbra is ott vannak; csak már nem küldjük el őket.",
    "In the window now": "Most az ablakban",
    "Of which sent": "Ebből elküldve",
    "Of which written": "Ebből megírva",
    "Spent in total": "Összesen elköltve",
    "Window size": "Ablakméret",
    "Chat": "Csevegés",
    "Chat settings": "Csevegés beállításai",
    "Compact": "Tömörítés",
    "Inspect this chat": "A csevegés vizsgálata",
    "Keep this chat": "Csevegés megtartása",
    "Leave a field empty to let the provider decide. Values outside the allowed range are ignored rather than clamped.": "Hagyjon üresen egy mezőt, hogy a szolgáltató döntsön. A megengedett tartományon kívüli értékeket figyelmen kívül hagyjuk, nem pedig a határra igazítjuk.",
    "Makes it an ordinary chat that can save. Otherwise it is deleted %(after)s.": "Hagyományos, menthető csevegéssé alakítja. Különben törlődik, %(after)s.",
    "Max tokens": "Max. tokenek",
    "No models available": "Nincsenek elérhető modellek",
    "Open a shell on %(device)s": "Shell megnyitása itt: %(device)s",
    "Rename chat": "Csevegés átnevezése",
    "Start a temporary chat: not listed, saves nothing, and deleted %(after)s.": "Ideiglenes csevegés indítása: nem jelenik meg a listában, semmit sem ment, és törlődik, %(after)s.",
    "Starting a temporary chat. Click to go back to a normal one.": "Ideiglenes csevegés indul. Kattintson a normál csevegéshez való visszatéréshez.",
    "Summarise the earlier turns so they stop costing context": "A korábbi fordulók összefoglalása, hogy ne foglaljanak kontextust",
    "Temperature": "Hőmérséklet",
    "Temporary chat": "Ideiglenes csevegés",
    "Temporary · read-only": "Ideiglenes · csak olvasható",
    "Top-p": "Top-p",
    "What would you ask?": "Mit kérdezne?",
    "Windows": "Ablakok",
    "device missing": "az eszköz hiányzik",
    "A program on another machine is asking to use this instance as you.": "Egy másik gépen futó program az Ön nevében szeretné használni ezt a példányt.",
    "Approve": "Jóváhagyás",
    "Asked from": "Kérés helye",
    "Back to your settings": "Vissza a beállításokhoz",
    "Deny": "Elutasítás",
    "Device": "Eszköz",
    "It may": "Ezt teheti",
    "Machine": "Gép",
    "Program": "Program",
    "Sign in a device": "Eszköz bejelentkeztetése",
    "That code is not waiting for anybody. It may have expired — codes last ten minutes — or been used already.": "Ez a kód senkire sem vár. Lehet, hogy lejárt – a kódok tíz percig érvényesek –, vagy már felhasználták.",
    "The code the device shows": "Az eszközön megjelenő kód",
    "Your account may not sign devices in. Ask an administrator for the “Use the API” permission.": "Az Ön fiókja nem jelentkeztethet be eszközöket. Kérje egy rendszergazdától az „API használata” jogosultságot.",
    "A folder inside another inherits its system prompt where it has none of its own.": "Egy másik mappán belüli mappa örökli annak rendszerpromptját, ha nincs sajátja.",
    "A folder set to one kind shows on only that side of the sidebar's switch, and opens the new-chat screen already on that fork.": "Az egy típusra állított mappa csak az oldalsáv kapcsolójának azon az oldalán jelenik meg, és az új csevegés képernyőjét már ezen az ágon nyitja meg.",
    "Agent chat": "Ügynök-csevegés",
    "Folder name": "Mappa neve",
    "For you, not for any model. It is never sent anywhere.": "Önnek, nem a modelleknek. Soha nem kerül elküldésre sehová.",
    "Inside": "Szülőmappa",
    "Leave empty to fall through to the model's prompt, then the instance's.": "Hagyja üresen, hogy a modell promptja, majd a példányé legyen érvényes.",
    "No opinion": "Nincs megkötés",
    "Nothing — a folder at the top": "Semmi – legfelső szintű mappa",
    "Precedence, not concatenation: chat, then folder, then model, then instance. The most specific one wins outright.": "Elsőbbség, nem összefűzés: csevegés, majd mappa, majd modell, majd példány. A legspecifikusabb egyértelműen nyer.",
    "Starting values: copied onto a chat when it is created, and the chat's own from then on. Anything chosen on the new-chat screen wins over these.": "Kezdőértékek: létrehozáskor rámásolódnak a csevegésre, onnantól a sajátjai. Az új csevegés képernyőjén választott bármi felülírja ezeket.",
    "Used by every chat in this folder, and by folders nested inside it, unless the chat has a prompt of its own. Read each time a reply is built rather than copied when a chat is made, so editing this reaches the chats already here.": "A mappa minden csevegése és a benne lévő almappák használják, hacsak a csevegésnek nincs saját promptja. Minden válasz összeállításakor újra beolvassuk, nem a csevegés létrehozásakor másoljuk, így a szerkesztése az itt már meglévő csevegésekre is kihat.",
    "What a new chat starts as": "Minek indul egy új csevegés",
    "What this folder is for.": "Mire való ez a mappa.",
    "Library": "Könyvtár",
    "Try again": "Újrapróbálás",
    "Delete chat": "Csevegés törlése",
    "New reply": "Új válasz",
    "Delete folder": "Mappa törlése",
    "Empty": "Üres",
    "Folder settings": "Mappa beállításai",
    "New chat here": "Új csevegés itt",
    "New chat in this folder": "Új csevegés ebben a mappában",
    "Rename folder": "Mappa átnevezése",
    "New folder": "Új mappa",
    "Close sidebar": "Oldalsáv bezárása",
    "Toggle sidebar": "Oldalsáv be/ki",
    "Which chats to show": "Mely csevegések jelenjenek meg",
    "Endpoint default": "A végpont alapértelmezése",
    "Admin settings": "Adminisztrációs beállítások",
    "Chats": "Csevegések",
    "Install as an app": "Telepítés alkalmazásként",
    "Sign out": "Kijelentkezés",
    "At": "Időpont",
    "Check whether the build is passing and summarise anything that broke since last week.": "Ellenőrizd, hogy sikeres-e a build, és foglald össze, mi romlott el a múlt hét óta.",
    "Days of the month, if you want it narrower. Optional.": "A hónap napjai, ha szűkebbre szeretné venni. Nem kötelező.",
    "Every so often": "Időközönként",
    "Leave all of them unticked for every day.": "Hagyja mindet jelöletlenül, ha minden nap fusson.",
    "Monday build check": "Hétfői build-ellenőrzés",
    "Number of runs. Leave it at 0 to keep going until you stop it.": "Futtatások száma. Hagyja 0-n, hogy addig fusson, amíg le nem állítja.",
    "On particular days": "Adott napokon",
    "On these days": "Ezeken a napokon",
    "Once": "Egyszer",
    "One or more times, separated by commas. These are wall-clock times: 09:00 stays 09:00 when the clocks change.": "Egy vagy több időpont, vesszővel elválasztva. Ezek faliórás időpontok: a 09:00 óraátállításkor is 09:00 marad.",
    "Only on these dates": "Csak ezeken a dátumokon",
    "Optional. Nothing runs after this date.": "Nem kötelező. E dátum után semmi sem fut.",
    "Or stop on": "Vagy leállás ekkor",
    "Repeat every": "Ismétlés ennyi időnként",
    "Starting": "Kezdés",
    "Stop after": "Leállás ennyi után",
    "What should happen": "Mi történjen",
    "What this appears as in the list.": "Ahogyan a listában megjelenik.",
    "Written for a model that will read it with no conversation around it, so say the whole thing. Nobody will be there to answer a question about it.": "Olyan modellnek szól, amely mindenféle beszélgetés nélkül olvassa, ezért írjon le mindent. Senki sem lesz ott, hogy kérdésekre válaszoljon.",
    "Run it now without using up the next scheduled run": "Futtatás most, a következő ütemezett futtatás felhasználása nélkül",
    "This chat belonged to a schedule that has been removed. It is kept as a record of what was done.": "Ez a csevegés egy azóta eltávolított ütemezéshez tartozott. Annak nyilvántartásaként őrizzük meg, ami történt.",
    "Nothing scheduled": "Nincs ütemezett feladat",
    "Set something to run later — a daily summary, a check every Monday morning, a reminder in an hour.": "Állítson be valamit későbbi futtatásra – napi összefoglalót, minden hétfő reggeli ellenőrzést, egy óra múlva esedékes emlékeztetőt.",
    "Work that runs on its own, whether or not you are here. Each one has its own chat, and replies into it every time it comes round.": "Magától futó munka, akár itt van, akár nem. Mindegyiknek saját csevegése van, és minden alkalommal abba válaszol, amikor sorra kerül.",
    "files a report": "jelentést iktat",
    "set up for you": "Önnek beállítva",
    "Every Monday morning, check whether the build is passing and write me a report.": "Minden hétfő reggel ellenőrizd, hogy sikeres-e a build, és írj nekem jelentést.",
    "Say it in your own words": "Mondja el a saját szavaival",
    "%(name)s loses access at once, and has to log in again.": "%(name)s azonnal elveszíti a hozzáférést, és újra be kell jelentkeznie.",
    "A group of your own, for keeping one provider away from the rest of your data. Nobody else can see it.": "Saját csoport, amellyel egy szolgáltatót távol tarthat az adatai többi részétől. Senki más nem láthatja.",
    "A register, not a character: how answers sound, never what they say.": "Hangnem, nem jellem: az számít, hogyan szólnak a válaszok, nem az, hogy mit mondanak.",
    "A reply, a filed report or a scheduled run arriving while you are looking at something else. In the page always; from the browser as well if you allow it here.": "Válasz, iktatott jelentés vagy ütemezett futtatás, amely akkor érkezik, amikor Ön mást néz. Az oldalon mindig; ha itt engedélyezi, a böngészőből is.",
    "API tokens": "API-tokenek",
    "Add one": "Hozzáadás",
    "Available to you": "Az Ön számára elérhető",
    "Change password": "Jelszó módosítása",
    "Checking what this browser allows…": "Annak ellenőrzése, mit enged ez a böngésző…",
    "Confirm new password": "Új jelszó megerősítése",
    "Connect a machine": "Gép csatlakoztatása",
    "Create": "Létrehozás",
    "Current password": "Jelenlegi jelszó",
    "Custom instructions": "Egyéni utasítások",
    "Data": "Adatok",
    "Default": "Alapértelmezett",
    "Default model": "Alapértelmezett modell",
    "Delete all chats": "Minden csevegés törlése",
    "Delete all chats?": "Törli az összes csevegést?",
    "Delete this": "Törlés",
    "Delete your own data and begin again. None of this can be undone, and nothing here touches anybody else's data. Your account, password and settings stay as they are.": "Ön a saját adatait törli, és újrakezdi. Ez semmilyen módon nem vonható vissza, és semmi sem érinti itt mások adatait. Fiókja, jelszava és beállításai változatlanok maradnak.",
    "Dictation": "Diktálás",
    "Every chat you own — archived, temporary and scheduled ones too — with its files, and your folders. A schedule that posts into a chat stops, since its chat is gone.": "Minden csevegése – az archivált, ideiglenes és ütemezett csevegéseket is beleértve – a fájljaival együtt, valamint a mappái. A csevegésbe író ütemezés leáll, mivel a csevegése megszűnik.",
    "Expires": "Lejárat",
    "Follow the instance (%(group)s)": "A példány követése (%(group)s)",
    "For a script or a program of your own: send one as Authorization: Bearer to /v1 on this instance, an OpenAI-compatible API over your models. The value is shown once, when it is made.": "Saját szkripthez vagy programhoz: küldje el Authorization: Bearer fejlécként ennek a példánynak a /v1 címére, amely az Ön modelljeihez nyújt OpenAI-kompatibilis API-t. Az értéket egyszer, létrehozáskor mutatjuk meg.",
    "Forget": "Elfelejtés",
    "Forget everything models remember": "Minden elfelejtése, amit a modellek megjegyeztek",
    "Forget everything?": "Mindent elfelejt?",
    "Forget this": "Ennek elfelejtése",
    "Forget this?": "Elfelejti ezt?",
    "Full reset": "Teljes visszaállítás",
    "How you want to be helped, and in what voice. It goes to every model after the system prompt, here and in the LLeMbas CLI signed in as you. Leave both empty to send nothing.": "Hogyan szeretné, hogy segítsenek, és milyen hangnemben. Minden modell megkapja a rendszerprompt után, itt és az Ön nevében bejelentkezett LLeMbas CLI-ben is. Hagyja mindkettőt üresen, ha nem akar semmit küldeni.",
    "In 30 days": "30 nap múlva",
    "In 90 days": "90 nap múlva",
    "In a year": "Egy év múlva",
    "In my own words": "Saját szavaimmal",
    "In the order an administrator arranged them.": "A rendszergazda által meghatározott sorrendben.",
    "Install the LLeMbas CLI on it:": "Telepítse rá a LLeMbas CLI-t:",
    "Installing needs a secure connection — HTTPS with a certificate this device trusts, or localhost — and some browsers never offer it. On iOS, use Share → Add to Home Screen.": "A telepítéshez biztonságos kapcsolat kell – HTTPS az eszköz által megbízhatónak tartott tanúsítvánnyal, vagy localhost –, és egyes böngészők soha nem kínálják fel. iOS-en használja a Megosztás → Főképernyőhöz adás lehetőséget.",
    "It dials out to this instance; nothing on your machine listens. It decides which directories and modes remote work may use, whatever is asked here.": "Ő hívja fel ezt a példányt; az Ön gépén semmi sem figyel. Ő dönti el, mely könyvtárakat és üzemmódokat használhatja a távoli munka, bármit is kérnek itt.",
    "Kept per browser, because the permission is. Nothing is shown while you are looking at the page — the toast is there for that.": "Böngészőnként tárolva, mert az engedély is böngészőnként érvényes. Amíg az oldalt nézi, semmi sem jelenik meg – arra ott van a felugró értesítés.",
    "Leave empty to use the instance default.": "Hagyja üresen a példány alapértelmezésének használatához.",
    "Make a token": "Token létrehozása",
    "No models are available to you yet.": "Még nincsenek elérhető modellek az Ön számára.",
    "Nothing to delete.": "Nincs mit törölni.",
    "Nothing yet. A model with the memory tool adds to this when you tell it something worth keeping.": "Még semmi. A memóriaeszközzel rendelkező modell akkor egészíti ki, amikor valami megjegyzésre érdemeset mond neki.",
    "Notifications": "Értesítések",
    "Only replies that arrive while you are looking at the chat.": "Csak azok a válaszok, amelyek akkor érkeznek, amikor a csevegést nézi.",
    "Overrides what the administrator chose, for you only.": "Felülírja a rendszergazda választását, csak az Ön számára.",
    "Personality": "Személyiség",
    "Prefers metric units and a 24-hour clock.": "A metrikus mértékegységeket és a 24 órás időformátumot részesíti előnyben.",
    "RESET": "TÖRLÉS",
    "Read each reply aloud as it finishes": "Minden válasz felolvasása, amint elkészül",
    "Reading replies aloud": "Válaszok felolvasása",
    "Reads: %(group)s": "Olvassa: %(group)s",
    "Remember": "Megjegyzés",
    "Runs in its own window, without browser chrome. Everything still comes from your server — there is no offline mode beyond a page saying so.": "Saját ablakban fut, a böngésző kezelőelemei nélkül. Minden továbbra is az Ön szerveréről érkezik – offline mód nincs, csak egy oldal, amely ezt közli.",
    "Save audio preferences": "Hangbeállítások mentése",
    "Saved to this browser and to your account, so it follows you.": "Ebben a böngészőben és a fiókjában tárolva, így mindenhová követi.",
    "Session": "Munkamenet",
    "Set by the administrator. Changing it for yourself needs the permission to manage your own data groups.": "A rendszergazda állította be. Saját módosításához a saját adatcsoportok kezelésére vonatkozó jogosultság szükséges.",
    "Settings sections": "Beállítási szakaszok",
    "Sign a device in": "Eszköz bejelentkeztetése",
    "Sign it in to this instance, and approve the code it shows here:": "Jelentkeztesse be ebbe a példányba, és hagyja jóvá itt az általa mutatott kódot:",
    "Sign this device out?": "Kijelentkezteti ezt az eszközt?",
    "Something worth remembering": "Valami, amit érdemes megjegyezni",
    "Start over": "Újrakezdés",
    "Start over completely?": "Teljesen újrakezdi?",
    "That is not a timezone this server knows about.": "Ezt az időzónát ez a szerver nem ismeri.",
    "The code the device shows. You see what it asks for before anything is approved.": "Az eszközön megjelenő kód. Mielőtt bármit jóváhagyna, látja, mit kér.",
    "The interface only. Models answer in the language you write to them in, whatever this says.": "Csak a felület. A modellek azon a nyelven válaszolnak, amelyen ír nekik, függetlenül ettől a beállítástól.",
    "The microphone needs HTTPS or localhost — browsers do not grant it over plain HTTP.": "A mikrofonhoz HTTPS vagy localhost szükséges – a böngészők sima HTTP-n nem engedélyezik.",
    "Theme": "Téma",
    "This deletes %(what)s. It cannot be undone.": "Ez törölve lesz (%(what)s). Nem vonható vissza.",
    "Timezone": "Időzóna",
    "To run agent chats on it from here, allow it in its config (~/.config/lembas/config.yaml) and start the service:": "Ha innen szeretne ügynök-csevegéseket futtatni rajta, engedélyezze a konfigurációjában (~/.config/lembas/config.yaml), és indítsa el a szolgáltatást:",
    "Turn on notifications": "Értesítések bekapcsolása",
    "Type %(word)s to confirm": "A megerősítéshez írja be: %(word)s",
    "Use the instance default": "A példány alapértelmezésének használata",
    "Used when the personality is “In my own words”.": "Akkor használjuk, ha a személyiség „Saját szavaimmal”.",
    "Voice": "Hang",
    "What a new chat starts with. Existing chats keep their model.": "Amivel egy új csevegés indul. A meglévő csevegések megtartják a modelljüket.",
    "What should a model know about you, and how should it answer?": "Mit tudjon Önről a modell, és hogyan válaszoljon?",
    "What this memory says": "Mit mond ez a memória",
    "What time a model is told it is, and the zone anything you schedule runs in. Leave it unset to follow the server.": "Hány órát mondunk a modellnek, és melyik időzónában futnak az ütemezett dolgai. Ha nincs beállítva, a szervert követi.",
    "What you can do": "Mit tehet",
    "What you see the interface in. Saved to your account rather than to this browser, so it follows you — and it overrides whatever the instance is set to.": "A felület nyelve az Ön számára. A fiókjában tárolódik, nem ebben a böngészőben, így mindenhová követi – és felülírja a példány beállítását.",
    "Which group each connection reads": "Melyik csoportot olvassa az egyes kapcsolatok",
    "Your choice applies to you alone. Following the instance keeps up with whatever the administrator sets. Moving a connection moves no data: from then on it reads the other group, and your chats on it that were started in the old group can no longer use it.": "A választása csak Önre vonatkozik. A példány követése lépést tart azzal, amit a rendszergazda beállít. A kapcsolat áthelyezése nem helyez át adatot: onnantól a másik csoportot olvassa, és az Ön rajta futó, a régi csoportban indított csevegései már nem használhatják.",
    "Your data groups": "Az Ön adatcsoportjai",
    "Your memories, and what each model has made of you — the two lists on the Memory tab.": "Az Ön memóriái, és amit az egyes modellek leszűrtek Önről – a Memória lap két listája.",
    "Your own words": "Saját szavai",
    "Your password": "Az Ön jelszava",
    "Your settings": "Az Ön beállításai",
    "Your timezone": "Az Ön időzónája",
    "chats": "csevegések",
    "expired": "lejárt",
    "expires %(when)s": "lejár: %(when)s",
    "folders": "mappák",
    "last used %(when)s": "utoljára használva: %(when)s",
    "memories": "memóriák",
    "messages": "üzenetek",
    "never used": "soha nem használt",
    "nothing": "semmi",
    "remembered": "megjegyezve",
    "revoked": "visszavonva",
    "schedules": "ütemezések",
    "yours": "saját",
    "Copy it now. It is shown this once and cannot be shown again; if it is lost, revoke it and make another.": "Másolja most. Csak most látható, többé nem jeleníthető meg; ha elveszik, vonja vissza, és hozzon létre újat.",
    "Done": "Kész",
    "Send it as Authorization: Bearer … to /v1 on this instance.": "Küldje el Authorization: Bearer … fejlécként ennek a példánynak a /v1 címére.",
    "Token": "Token",
    "Your new token": "Az új tokenje",
    "No expiry": "Korlátlan",
    "A panel beside an agent chat holding an interactive shell on the linked device, when the device allows it (remote.terminal: true). What somebody types there is theirs: the modes govern the model, not the person at the keyboard. The model cannot see the panel; sending it something is a button they press.": "Egy panel az ügynök-csevegés mellett, interaktív parancsértelmezővel a kapcsolt eszközön, ha az eszköz engedi (remote.terminal: true). Amit ott valaki begépel, az az övé: a módok a modellre vonatkoznak, nem a billentyűzetnél ülőre. A modell nem látja a panelt; ha valamit elküldenek neki, az egy gomb, amelyet megnyomnak.",
    "An agent chat runs on a linked LLeMbas CLI: the CLI on somebody's machine does the work, under its own limits (its remote: roots and modes), and this instance shows it and passes on what is typed here. Nothing runs on this server. What you decide here is whether the feature exists, how long an approval waits, and the terminal panel.": "Az ügynök-csevegés egy kapcsolt LLeMbas CLI-n fut: a munkát valakinek a gépén a CLI végzi, a saját korlátai között (remote: gyökerei és módjai), ez a példány pedig megjeleníti, és továbbadja, amit itt beírnak. Ezen a szerveren semmi sem fut. Itt dönti el, hogy létezik-e a funkció, mennyit vár egy jóváhagyás, és mi legyen a terminálpanellel.",
    "People also need the permission “%(permission)s”.": "Ezen felül kell a(z) „%(permission)s” jogosultság.",
    "Shells open right now: %(n)s": "Most nyitott parancsértelmezők: %(n)s",
    "This device's LLeMbas CLI is too old to list its directories. Type the path below.": "Az eszköz LLeMbas CLI-je túl régi ahhoz, hogy kilistázza a könyvtárait. Adja meg az elérési utat lent.",
}

# --- 2.2.0: the strings added in 2.2.0 ---------------------------------------------------------
MESSAGES.update(
    {
        "1 model": "1 modell",
        "%(n)s models": "%(n)s modell",
        "Test & refresh": "Tesztelés és frissítés",
        "Currently <code>%(masked)s</code>. Leave the dots alone to keep it, or clear the field to remove the key entirely.": "Jelenleg <code>%(masked)s</code>. A megtartásához hagyja a pontokat, a kulcs teljes eltávolításához ürítse ki a mezőt.",
        "No key is stored for this endpoint.": "Ehhez a végponthoz nincs kulcs tárolva.",
        "Only used by image generation's Preserve VRAM, to free this endpoint's memory while ComfyUI works. llama-swap answers <code>GET /unload</code>. Leave it empty for anything on another machine — its memory is not the memory being freed, and it would be an unexplained request.": "Csak a képgenerálás VRAM-kímélése használja, hogy felszabadítsa ennek a végpontnak a memóriáját, amíg a ComfyUI dolgozik. A llama-swap a <code>GET /unload</code> hívásra válaszol. Más gépen futó végpontnál hagyja üresen – annak a memóriája nem az, amelyet fel kell szabadítani, és a kérés megmagyarázhatatlan volna.",
        "One <code>Name: value</code> per line, sent with every request to this endpoint. OpenRouter reads <code>HTTP-Referer</code> and <code>X-Title</code> and attributes your usage with them. Leave it empty unless an endpoint has asked for something.": "Soronként egy <code>Name: value</code>, minden kéréssel elküldve erre a végpontra. Az OpenRouter a <code>HTTP-Referer</code> és az <code>X-Title</code> fejlécet olvassa, és ezek alapján tartja nyilván a használatát. Hagyja üresen, hacsak egy végpont nem kért valamit.",
        "Last checked %(when)s UTC": "Utolsó ellenőrzés: %(when)s UTC",
        "Never checked": "Még nem ellenőrizve",
        "Delete the connection “%(name)s”? Existing chats keep their history.": "Törli a(z) „%(name)s” kapcsolatot? A meglévő csevegések megtartják az előzményeiket.",
        "Groups & permissions": "Csoportok és jogosultságok",
        "1 tool": "1 eszköz",
        "%(n)s tools": "%(n)s eszköz",
        "Edit": "Szerkesztés",
        "Put the built-in wording back in this box? Your edit is lost, but nothing is saved until you press Save settings.": "Visszaállítja a beépített szöveget ebben a mezőben? A szerkesztése elvész, de semmi sem mentődik, amíg meg nem nyomja a Beállítások mentése gombot.",
        "— only appears when %(names)s has something in it.": "– csak akkor jelenik meg, ha ebben van valami: %(names)s.",
        "Leave the box empty to leave this out of the prompt entirely.": "Hagyja üresen a mezőt, ha ezt teljesen ki akarja hagyni a promptból.",
        "The preamble is %(chars)s characters and the cap is %(limit)s. Everything past the cap is cut off before it reaches the model.": "A bevezető %(chars)s karakter, a korlát %(limit)s. A korláton túli rész levágódik, mielőtt a modellhez érne.",
        "%(chars)s of %(limit)s characters before the authored prompt.": "%(chars)s / %(limit)s karakter a megírt prompt előtt.",
        "The instance prompt is shown below the line; a model or chat prompt would replace it, never stack with it.": "A példány promptja a vonal alatt látható; egy modell- vagy csevegésprompt lecserélné, sosem adódna hozzá.",
        "No instance prompt is set, so nothing follows the preamble.": "Nincs példányprompt beállítva, így a bevezetőt semmi sem követi.",
        "%(name)s answered.": "%(name)s válaszolt.",
        "People also need the permission “%(permission)s” and a linked LLeMbas CLI (Settings → Devices).": "Ezen felül kell a(z) „%(permission)s” jogosultság és egy kapcsolt LLeMbas CLI (Beállítások → Eszközök).",
        "Seconds with nobody watching <em>and</em> nothing typed. Closing the panel does not end the session — a build carries on and is still there on the way back — so this is what eventually ends one.": "Másodperc, amíg senki sem figyel <em>és</em> semmit sem gépel. A panel bezárása nem fejezi be a munkamenetet – egy build tovább fut, és visszatéréskor is ott van –, így végül ez vet neki véget.",
        "<strong>Asking another model a question uses the same switch and the same allowance below</strong>, because it costs the same thing: one reply setting another reply going. Which people may do it is a separate permission — <strong>%(permission)s</strong> — and which models may is a switch on each model's own page.": "<strong>Egy másik modellnek feltett kérdés ugyanazt a kapcsolót és ugyanazt az alábbi keretet használja</strong>, mert ugyanannyiba kerül: egy válasz elindít egy másik választ. Hogy kik tehetik meg, az külön jogosultság – <strong>%(permission)s</strong> –, hogy mely modellek, az pedig egy kapcsoló az egyes modellek saját oldalán.",
        'People also need the <strong>%(permission)s</strong> permission, and the model needs the <strong>%(capability)s</strong> capability. Off by default: a reply that spawns subagents spends model time multiplicatively, and on one local endpoint four at once is four times the queue rather than four times the speed.': 'Ezen felül kell a <strong>%(permission)s</strong> jogosultság, a modellnek pedig a <strong>%(capability)s</strong> képesség. Alapértelmezésként kikapcsolva: az alügynököket indító válasz megsokszorozza a modellidőt, és egyetlen helyi végponton négy egyszerre négyszeres sort jelent, nem négyszeres sebességet.',
        'Seconds. Past it the subagent is <em>stopped</em>, not abandoned: what it had written is kept and handed back with a note saying it is partial.': 'Másodperc. Ezen túl az alügynök <em>leáll</em>, nem marad magára: amit addig megírt, azt megtartjuk és visszaadjuk egy megjegyzéssel, hogy részleges.',
        "Add and load models": "Modellek hozzáadása és betöltése",
        "Extraction and search": "Kinyerés és keresés",
        "One extension per line, <code>.env</code> or <code>env</code>. Only needed to pick a media type — whether the bytes decode as text is what actually decides, so an unlisted extension already works.": "Soronként egy kiterjesztés, <code>.env</code> vagy <code>env</code>. Csak a médiatípus kiválasztásához kell – valójában az dönt, hogy a bájtok szövegként dekódolhatók-e, így egy listán nem szereplő kiterjesztés is működik.",
        "Keyword search finds a document that uses your words. This finds one that means the same thing — <em>\"how do I get in\"</em> reaching a note about passwords. Both run and the two rankings are fused, so nothing that keyword search found is lost.": "A kulcsszavas keresés azt a dokumentumot találja meg, amely az Ön szavait használja. Ez azt, amelyik ugyanazt jelenti – <em>„hogyan jutok be”</em> egy jelszavakról szóló jegyzetre talál. Mindkettő lefut, és a két rangsort egyesítjük, így semmi sem vész el abból, amit a kulcsszavas keresés talált.",
        "No model is marked as producing embeddings. Tick <strong>%(capability)s</strong> on one under <a href=\"/admin/models\">Models</a> — usually a small dedicated model such as <code>nomic-embed-text</code> or <code>bge-m3</code>, not a chat model.": "Egyetlen modell sincs beágyazás-előállítóként megjelölve. Jelölje be a <strong>%(capability)s</strong> képességet valamelyiknél a <a href=\"/admin/models\">Modellek</a> alatt – ez általában egy kis, erre szolgáló modell, például <code>nomic-embed-text</code> vagy <code>bge-m3</code>, nem csevegőmodell.",
        "<code>%(model)s</code> is selected but is not available — its model or its connection has gone, or it is no longer marked for embeddings. Search has fallen back to keywords.": "A(z) <code>%(model)s</code> ki van választva, de nem érhető el – a modellje vagy a kapcsolata megszűnt, vagy már nincs beágyazásra megjelölve. A keresés visszaállt kulcsszavasra.",
        "<strong>%(none)s</strong> is not a degraded mode: it is the keyword search this has always had, with nothing stored and nothing sent anywhere. Changing the model changes what a vector means, so anything already indexed is ignored until it is rebuilt.": "A <strong>%(none)s</strong> nem csökkentett mód: ez az a kulcsszavas keresés, amely mindig is megvolt, semmit sem tárol és semmit sem küld sehová. A modell módosítása megváltoztatja, mit jelent egy vektor, ezért a már indexelt adatokat figyelmen kívül hagyjuk, amíg újra nem építik.",
        "Instance mode": "Példány módja",
        "What this instance is": "Mi ez a példány",
        "Full": "Teljes",
        "API only": "Csak API",
        "This is the interface only. Models answer in whatever language you write to them in, which is a line you can edit under <a href=\"/admin/prompts\">Prompts</a>.": "Ez csak a felület. A modellek azon a nyelven válaszolnak, amelyen ír nekik – ez egy sor, amelyet a <a href=\"/admin/prompts\">Promptok</a> alatt szerkeszthet.",
        "Percent of the model's context length. <code>0</code> turns automatic compaction off; the button in each chat still works. Nothing happens for a model whose context length is unset under <a href=\"/admin/models\">Models</a> — that is \"unknown\", not \"small\", and this will not act on a number nobody supplied. The wording of the summary is under <a href=\"/admin/prompts\">Prompts</a>.": "A modell kontextushosszának százaléka. A <code>0</code> kikapcsolja az automatikus tömörítést; az egyes csevegésekben lévő gomb továbbra is működik. Nem történik semmi annál a modellnél, amelynek kontextushossza nincs beállítva a <a href=\"/admin/models\">Modellek</a> alatt – az „ismeretlen”, nem „kicsi”, és ez nem fog olyan számra hagyatkozni, amelyet senki sem adott meg. Az összefoglaló szövege a <a href=\"/admin/prompts\">Promptok</a> alatt található.",
        "All groups": "Minden csoport",
        "A group only ever <em>adds</em>. Anything already in the baseline is shown below as such, so a tick here that changes nothing looks like one.": "Egy csoport mindig csak <em>hozzáad</em>. Ami már az alapban szerepel, az alább így is jelenik meg, így egy semmit sem változtató jelölés annak is látszik.",
        "Resolved across a person's groups by <strong>maximum</strong> — the union rule applied to numbers, so a second group can only grant more.": "A személy csoportjai között a <strong>legnagyobb</strong> érték dönt – ez az unió szabálya számokra alkalmazva, így egy második csoport csak többet adhat.",
        "<strong>Leave a box empty</strong> for “no opinion”, and use <strong>0</strong> for “no limit”, which beats any number another group sets. Administrators are unlimited whatever is here.": "<strong>Hagyjon üresen egy mezőt</strong> a „nincs megkötés” jelentéshez, és használja a <strong>0</strong>-t a „nincs korlát” jelentéshez – ez felülír bármely számot, amelyet egy másik csoport megad. A rendszergazdákra az itteni értékektől függetlenül nincs korlát.",
        "Delete %(name)s? Its members keep their accounts.": "Törli a(z) %(name)s csoportot? A tagjai megtartják a fiókjukat.",
        "Delete this group": "Csoport törlése",
        "Permissions are a <strong>union</strong>: everyone starts with the baseline below, and each group they belong to can add more. A group never takes something away, so being in a second group can only widen what someone can do — which is what keeps “why can this person not do X?” answerable without simulating every group they are in. Administrators bypass all of it.": "A jogosultságok <strong>uniót</strong> alkotnak: mindenki az alábbi alapjogosultságokkal indul, és minden csoport, amelynek tagja, hozzáadhat még. Egy csoport soha nem vesz el semmit, így egy második csoporttagság csak bővítheti, amit valaki megtehet – ettől marad megválaszolható a „miért nem teheti meg ez a személy X-et?” kérdés anélkül, hogy minden csoportját végig kellene szimulálni. A rendszergazdákra ez egyáltalán nem vonatkozik.",
        "1 member": "1 tag",
        "%(n)s members": "%(n)s tag",
        "+1 permission": "+1 jogosultság",
        "+%(n)s permissions": "+%(n)s jogosultság",
        "Create group": "Csoport létrehozása",
        "Currently <code>%(masked)s</code>. Leave the dots alone to keep it, or clear the field to remove it.": "Jelenleg <code>%(masked)s</code>. A megtartásához hagyja a pontokat, az eltávolításához ürítse ki a mezőt.",
        "Remote servers speaking the Model Context Protocol over HTTP. Their tools are offered beside the built-in ones to models marked <strong>%(mcp)s</strong>. The list of tools is discovered and cached — press <strong>%(button)s</strong> after adding one, and again whenever the server changes.": "Távoli szerverek, amelyek HTTP-n keresztül beszélik a Model Context Protocolt. Eszközeiket a beépítettek mellett kínáljuk fel a <strong>%(mcp)s</strong> jelölésű modelleknek. Az eszközlistát felfedezzük és gyorsítótárazzuk – hozzáadás után nyomja meg a <strong>%(button)s</strong> gombot, és újra, valahányszor a szerver változik.",
        "Add a server": "Szerver hozzáadása",
        "New server": "Új szerver",
        "New MCP server": "Új MCP-szerver",
        "Last contacted unsuccessfully: %(error)s": "Legutóbbi sikertelen kapcsolatfelvétel: %(error)s",
        "Prefixed onto every tool name this server offers, so that two servers both exposing <code>search</code> do not collide.": "A szerver által kínált minden eszköznév elé kerül, hogy két, egyaránt <code>search</code> eszközt kínáló szerver ne ütközzön.",
        "One <code>Name: value</code> per line.": "Soronként egy <code>Name: value</code>.",
        "Encrypted at rest and never shown again.": "Tároláskor titkosítva, és többé nem jelenik meg.",
        "%(name)s on the server": "%(name)s a szerveren",
        "Nothing discovered yet. Save, then press <strong>%(button)s</strong> on the <a href=\"/admin/mcp\">list</a>.": "Még semmit sem fedeztünk fel. Mentsen, majd nyomja meg a <strong>%(button)s</strong> gombot a <a href=\"/admin/mcp\">listán</a>.",
        "Added to the system message whenever any tool from this server is offered. One piece of guidance for the server, not one per tool — the tools carry their own descriptions.": "A rendszerüzenethez adódik, valahányszor a szerver bármely eszközét felkínáljuk. Egyetlen útmutatás a szerverhez, nem eszközönként egy – az eszközöknek saját leírásuk van.",
        "<strong>Someone has overridden this wording under <a href=\"/admin/prompts\">Prompts</a></strong> — that is what the model sees, not this.": "<strong>Valaki felülírta ezt a szöveget a <a href=\"/admin/prompts\">Promptok</a> alatt</strong> – a modell azt látja, nem ezt.",
        "Tick the second only for a server on your own network. It is what stops this being aimed at %(brand)s itself, a router, or a metadata endpoint.": "A másodikat csak a saját hálózatán lévő szervernél jelölje be. Ez akadályozza meg, hogy erre irányítsák magát a(z) %(brand)s példányt, egy routert vagy egy metaadat-végpontot.",
        "No groups yet — <a href=\"/admin/groups\">create one</a> to restrict access.": "Még nincsenek csoportok – <a href=\"/admin/groups\">hozzon létre egyet</a> a hozzáférés korlátozásához.",
        "Add server": "Szerver hozzáadása",
        "Back to all servers": "Vissza az összes szerverhez",
        "Delete the server “%(name)s”? Chats that used its tools keep their transcripts.": "Törli a(z) „%(name)s” szervert? Az eszközeit használó csevegések megtartják az átirataikat.",
        "%(n)s of %(total)s": "%(n)s / %(total)s",
        "via %(connection)s": "ezen keresztül: %(connection)s",
        "default model": "alapértelmezett modell",
        "Make default": "Alapértelmezetté tétel",
        "Upload image": "Kép feltöltése",
        "Place in the picker, 1–%(total)s. Typing a number is the workable way to move a model a long distance.": "Hely a modellválasztóban, 1–%(total)s. Egy modellt nagy távolságra egy szám beírásával lehet ésszerűen áthelyezni.",
        "Detect from the endpoint": "Felismerés a végpontról",
        "The vocabulary is <strong>not the same for every model</strong>, and sending one a model does not know is not ignored — it is rendered into the model's chat template, which raises and fails the whole reply. gpt-oss takes <span class=\"mono\">low/medium/high</span>; Bonsai takes <span class=\"mono\">low/medium/xhigh</span> and refuses <span class=\"mono\">high</span>; OpenAI has added <span class=\"mono\">minimal</span>, <span class=\"mono\">xhigh</span> and <span class=\"mono\">max</span> at various points.": "A szókészlet <strong>nem minden modellnél azonos</strong>, és ha egy modellnek olyat küldünk, amelyet nem ismer, azt nem hagyja figyelmen kívül – bekerül a modell csevegéssablonjába, amely hibát dob, és az egész válasz meghiúsul. A gpt-oss a <span class=\"mono\">low/medium/high</span> értékeket fogadja; a Bonsai a <span class=\"mono\">low/medium/xhigh</span> értékeket, a <span class=\"mono\">high</span> értéket pedig elutasítja; az OpenAI különböző időpontokban hozzáadta a <span class=\"mono\">minimal</span>, az <span class=\"mono\">xhigh</span> és a <span class=\"mono\">max</span> értéket.",
        "Tick none and the common three are offered, which is right for almost everything. If an endpoint ever refuses one anyway, that reply is retried without it and this list corrects itself — so this is worth setting by hand only to save that one round trip.": "Ha egyiket sem jelöli be, a szokásos hármat kínáljuk fel, ami szinte mindenhez megfelelő. Ha egy végpont mégis elutasít egyet, a választ nélküle próbáljuk újra, és ez a lista magától kijavul – így kézzel csak azért érdemes beállítani, hogy azt az egy oda-vissza kört megspórolja.",
        "A <em>starting value</em>, not a per-request setting: it is copied onto a chat when the chat is created and when somebody switches to this model, and from then on the chat's own value is what is sent. Changing it here therefore does nothing to chats that already exist. The composer's picker shows whichever level is actually in force, so what somebody sees there is what goes out. Anyone can change it per chat with <span class=\"mono\">/effort</span>, and the control only appears on a model marked <strong>Reasoning</strong> above.": "<em>Kezdőérték</em>, nem kérésenkénti beállítás: létrehozáskor, illetve amikor valaki erre a modellre vált, rámásolódik a csevegésre, és onnantól a csevegés saját értéke kerül elküldésre. Itteni módosítása ezért a már meglévő csevegéseken semmit sem változtat. Az üzenetszerkesztő választója mindig az éppen érvényes szintet mutatja, így amit ott valaki lát, az megy ki. Bárki módosíthatja csevegésenként a <span class=\"mono\">/effort</span> paranccsal, a vezérlő pedig csak a fent <strong>Gondolkodás</strong> jelölésű modellnél jelenik meg.",
        "Shown in the chat settings panel and your users' settings — and, if any model here may ask another one a question, read by those models too.": "A csevegés beállításpaneljén és a felhasználói beállításokban jelenik meg – és ha itt bármely modell kérdést tehet fel egy másiknak, azok a modellek is olvassák.",
        "No instance prompt is set.": "Nincs példányprompt beállítva.",
        "Leave empty to fall back to the instance prompt shown above.": "Hagyja üresen, hogy a fent látható példányprompt legyen érvényes.",
        "Leave empty to send no system prompt.": "Hagyja üresen, ha nem akar rendszerpromptot küldeni.",
        "Built-in tools": "Beépített eszközök",
        "What this model is given, as opposed to what it is capable of. None of it applies unless <strong>tools</strong> is ticked above. Each one is also subject to the instance being configured for it and to the reader's own permissions — this only decides whether it is offered to <em>this</em> model.": "Amit ez a modell megkap, szemben azzal, amire képes. Ebből semmi sem érvényes, hacsak a fenti <strong>tools</strong> nincs bejelölve. Mindegyikhez az is kell, hogy a példány be legyen rá állítva, és az olvasónak meglegyenek a saját jogosultságai – ez csak azt dönti el, hogy felkínáljuk-e <em>ennek</em> a modellnek.",
        "Back to all models": "Vissza az összes modellhez",
        "No models yet. <a href=\"/admin/connections\">Add a connection</a> and run “%(button)s”.": "Még nincsenek modellek. <a href=\"/admin/connections\">Adjon hozzá kapcsolatot</a>, és futtassa a(z) „%(button)s” műveletet.",
        "Clear": "Törlés",
        "Select %(name)s": "%(name)s kijelölése",
        "Showing %(first)s–%(last)s of %(matched)s": "%(first)s–%(last)s látható, összesen %(matched)s",
        "(filtered from %(total)s)": "(szűrve, összesen %(total)s)",
        "Page %(page)s of %(pages)s": "%(page)s. / %(pages)s oldal",
        "Everything %(brand)s puts in front of a model on its own: what day it is, how to use each tool, what it has been asked to remember. These sit above whichever system prompt was authored for the instance, the model or the chat — that prompt still wins where the two disagree. Clear a box to leave that piece out altogether; press <strong>%(use_default)s</strong> to put the built-in wording back.": "Minden, amit a(z) %(brand)s magától tesz a modell elé: milyen nap van, hogyan kell használni az egyes eszközöket, mit kértek tőle, hogy jegyezzen meg. Ezek afölött állnak, amilyen rendszerprompt a példányhoz, a modellhez vagy a csevegéshez íródott – ahol a kettő ellentmond, az a prompt nyer. Ürítsen ki egy mezőt, hogy azt a részt teljesen kihagyja; nyomja meg a <strong>%(use_default)s</strong> gombot a beépített szöveg visszaállításához.",
        "Everything above is cut off past this. <code>0</code> means the built-in %(default)s. It is a backstop against a large skill index or memory list quietly eating the context window, not a budget to tune.": "Minden fenti rész levágódik ezen túl. A <code>0</code> a beépített %(default)s értéket jelenti. Ez végső biztosíték az ellen, hogy egy nagy készségindex vagy memórialista csendben felélje a kontextusablakot, nem hangolandó keret.",
        "Write these in double braces. Anything in double braces that is not on this list is left exactly as you typed it — variable names are lowercase letters, digits and underscores, so <code>{\"total\": 1}</code> and <code>${PATH}</code> are never mistaken for one. A variable with nothing in it takes its whole line with it, so a section never appears empty.": "Ezeket dupla kapcsos zárójelbe írja. Ami dupla kapcsos zárójelben áll, de nem szerepel ezen a listán, pontosan úgy marad, ahogy beírta – a változónevek kisbetűkből, számjegyekből és aláhúzásjelekből állnak, így a <code>{\"total\": 1}</code> és a <code>${PATH}</code> sosem tévesztendő össze eggyel. Az üres változó az egész sorát magával viszi, így egy szakasz sosem jelenik meg üresen.",
        "Only reaches the prompt with <code>agent</code> ticked below. The machine, directory and plan shown there are samples.": "Csak akkor kerül a promptba, ha alább be van jelölve az <code>agent</code>. Az ott látható gép, könyvtár és terv csak minta.",
        "Refresh": "Frissítés",
        "A <strong>schedule</strong> runs a piece of work because time has passed rather than because somebody asked just now — a daily summary, a check every Monday, a reminder in an hour. Each one has its own chat and replies into it, or files a report. People make their own under <strong>%(scheduled)s</strong>; what you decide here is whether the feature exists and what it may spend.": "Egy <strong>ütemezés</strong> azért futtat le egy munkát, mert eltelt az idő, nem azért, mert valaki épp most kérte – napi összefoglaló, hétfőnkénti ellenőrzés, egy óra múlva esedékes emlékeztető. Mindegyiknek saját csevegése van, és abba válaszol, vagy jelentést iktat. A felhasználók a sajátjukat a <strong>%(scheduled)s</strong> alatt hozzák létre; itt azt dönti el, hogy létezik-e a funkció, és mennyit költhet.",
        "This is the one thing here that spends model time with nobody watching. A schedule pointed at a chat that can run commands would run them unattended, so a scheduled task is never an agent chat — but everything else a model can reach, it can reach on a timer. Give <strong>%(permission)s</strong> under %(groups)s to the people who should have it; it is off for everybody by default.": "Ez az egyetlen dolog itt, amely úgy költ modellidőt, hogy senki sem figyel. Egy parancsokat futtatni képes csevegésre irányított ütemezés felügyelet nélkül futtatná őket, ezért az ütemezett feladat sosem ügynök-csevegés – de minden mást, amit egy modell elérhet, időzítve is elérhet. Adja meg a <strong>%(permission)s</strong> jogosultságot a %(groups)s alatt azoknak, akiknek kell; alapértelmezésként mindenkinél ki van kapcsolva.",
        "Off by default. Turning this off stops everything firing and deletes nothing — schedules keep their place and resume when it is turned back on.": "Alapértelmezésként kikapcsolva. Kikapcsolása mindent leállít, de semmit sem töröl – az ütemezések megtartják a helyüket, és visszakapcsoláskor folytatódnak.",
        "There is 1 schedule on this instance, %(active)s of them not paused.": "Ebben a példányban 1 ütemezés van, ebből %(active)s nincs szüneteltetve.",
        "There are %(total)s schedules on this instance, %(active)s of them not paused.": "Ebben a példányban %(total)s ütemezés van, ebből %(active)s nincs szüneteltetve.",
        "Who may use it is the permission <strong>%(permission)s</strong>, under %(groups)s.": "Hogy ki használhatja, azt a(z) <strong>%(permission)s</strong> jogosultság dönti el, a %(groups)s alatt.",
        "<code>wt-wt</code> is no region at all. <code>uk-en</code>, <code>de-de</code> and so on bias results to a country.": "A <code>wt-wt</code> egyáltalán nem régió. Az <code>uk-en</code>, a <code>de-de</code> és a többi egy ország felé tolja el a találatokat.",
        "A stock SearXNG refuses JSON. Add <code>- json</code> under <code>search.formats</code> in its <code>settings.yml</code> and restart it, or every search will fail with that message.": "Egy alapállapotú SearXNG elutasítja a JSON-t. Adja hozzá a <code>- json</code> sort a <code>search.formats</code> alá a <code>settings.yml</code> fájljában, és indítsa újra, különben minden keresés ezzel az üzenettel hiúsul meg.",
        "Applies to the composer's <strong>%(link)s</strong> option and to anything the model fetches: %(brand)s retrieves the page and keeps its text.": "Az üzenetszerkesztő <strong>%(link)s</strong> lehetőségére és mindenre vonatkozik, amit a modell letölt: a(z) %(brand)s lekéri az oldalt, és megtartja a szövegét.",
        "Offers the <code>web_fetch</code> tool, so a model can read an address it found in a search result or was given. Turning this off leaves the composer's Link option working: that one is somebody's instruction, while this is the model choosing an address — possibly one it read in a page it had just fetched.": "Felkínálja a <code>web_fetch</code> eszközt, így a modell elolvashat egy címet, amelyet egy keresési találatban talált vagy megkapott. Kikapcsolása után az üzenetszerkesztő Hivatkozás lehetősége továbbra is működik: az valakinek az utasítása, ez viszont a modell választ címet – esetleg olyat, amelyet egy épp letöltött oldalon olvasott.",
        "Off by default, and worth leaving off. This server can reach your router, your other services and %(brand)s itself; the address to fetch can come from a model, which can be talked into things by a web page it just read. Turn this on only if you actually want to archive pages from your own network.": "Alapértelmezésként kikapcsolva, és érdemes úgy hagyni. Ez a szerver eléri az Ön routerét, más szolgáltatásait és magát a(z) %(brand)s példányt is; a letöltendő cím származhat egy modelltől, amelyet egy épp elolvasott weboldal rábeszélhet dolgokra. Csak akkor kapcsolja be, ha valóban a saját hálózatáról akar oldalakat archiválni.",
        "Runs a real search against the <em>saved</em> settings, which is what a chat would do. Save first if you have just changed something.": "Valódi keresést futtat a <em>mentett</em> beállításokkal, ahogy egy csevegés tenné. Ha épp módosított valamit, előbb mentsen.",
        "Search": "Keresés",
        "Cards on the new-chat screen. Clicking one sends its prompt straight away, so each has to work on its own — write one that asks for whatever it needs, and the first reply becomes the right question rather than a guess. The first %(n)s enabled ones are shown, in this order.": "Kártyák az új csevegés képernyőjén. Kattintásra azonnal elküldik a promptjukat, ezért mindegyiknek önmagában is működnie kell – olyat írjon, amely elkér mindent, amire szüksége van, így az első válasz a helyes kérdés lesz, nem találgatás. Az első %(n)s engedélyezett jelenik meg, ebben a sorrendben.",
        "Only the first %(n)s are shown": "Csak az első %(n)s jelenik meg",
        "Delete the suggestion “%(name)s”?": "Törli a(z) „%(name)s” javaslatot?",
        "%(n)s is the limit. Delete one to add another.": "A korlát %(n)s. Új hozzáadásához töröljön egyet.",
        "New tool": "Új eszköz",
        "The name the model calls, and the key its guidance is stored under. Lowercase letters, digits, hyphens and underscores.": "A név, amelyen a modell meghívja, és a kulcs, amely alatt az útmutatása tárolódik. Kisbetűk, számjegyek, kötőjelek és aláhúzásjelek.",
        "Changing it starts its guidance afresh.": "Módosításakor az útmutatása elölről kezdődik.",
        "A JSON Schema object. Each property becomes a <code>{{name}}</code> you can use below, and a <code>description</code> on each one is worth writing — the model reads those too.": "JSON Schema objektum. Minden tulajdonságából egy alább használható <code>{{name}}</code> lesz, és érdemes mindegyikhez <code>description</code> leírást írni – a modell azokat is olvassa.",
        "One <code>Name: value</code> per line. Placeholders work here too.": "Soronként egy <code>Name: value</code>. Itt is működnek a helyőrzők.",
        "Encrypted at rest and never shown again. It is dropped if the endpoint redirects to another host.": "Tároláskor titkosítva, és többé nem jelenik meg. Elvetjük, ha a végpont másik gépre irányít át.",
        "Added to the system message whenever this tool is offered, and nowhere else. Start a line with <code>- </code> and it joins the list of tool instructions. Optional: the description above is what makes the tool usable, this is for habits.": "A rendszerüzenethez adódik, valahányszor ezt az eszközt felkínáljuk, máshol sehol. Ha egy sort <code>- </code> jellel kezd, az eszközutasítások listájához csatlakozik. Nem kötelező: a fenti leírás teszi használhatóvá az eszközt, ez a szokásokra való.",
        "Create tool": "Eszköz létrehozása",
        "Back to all tools": "Vissza az összes eszközhöz",
        "Delete the tool “%(name)s”? Chats that used it keep their transcripts.": "Törli a(z) „%(name)s” eszközt? Az azt használó csevegések megtartják az átirataikat.",
        "Calls the <em>saved</em> tool once, so what you see here is what a chat would get. Nothing is sent to a model.": "Egyszer meghívja a <em>mentett</em> eszközt, így amit itt lát, azt kapná egy csevegés. Modellnek semmi sem kerül elküldésre.",
        "Run once": "Egyszeri futtatás",
        "HTTP calls a model can make while it answers. Each one is offered to models marked <strong>%(custom)s</strong>, to people who have the permission, and — if it is restricted — only to the groups you choose. The model decides <em>when</em> to call it from the description you write, so write that as if explaining to a colleague what the tool is for.": "HTTP-hívások, amelyeket egy modell válaszadás közben indíthat. Mindegyiket a <strong>%(custom)s</strong> jelölésű modelleknek kínáljuk fel, a jogosultsággal rendelkezőknek, és – ha korlátozott – csak a kiválasztott csoportoknak. Hogy <em>mikor</em> hívja meg, azt a modell az Ön által írt leírásból dönti el, ezért úgy írja meg, mintha egy kollégának magyarázná el, mire való az eszköz.",
        "No tools yet. <a href=\"/admin/tools/new\">Define one</a> — a name, a description, and a URL with <code>{{placeholders}}</code> in it.": "Még nincsenek eszközök. <a href=\"/admin/tools/new\">Definiáljon egyet</a> – egy név, egy leírás és egy URL, benne <code>{{placeholders}}</code> helyőrzőkkel.",
        "This host follows the <strong>stable</strong> channel — the newest release tag.": "Ez a gép a <strong>stabil</strong> csatornát követi – a legújabb kiadási taget.",
        "This host follows the <strong>edge</strong> channel — the tip of <code>%(branch)s</code>, which is whatever was pushed most recently and may be half finished.": "Ez a gép az <strong>edge</strong> csatornát követi – a(z) <code>%(branch)s</code> csúcsát, vagyis azt, amit legutóbb pusholtak, és ami félkész is lehet.",
        "Checking reaches the remote; opening this page does not.": "Az ellenőrzés eléri a távoli tárolót; az oldal megnyitása nem.",
        "reports %(version)s": "jelentett verzió: %(version)s",
        "This is tagged <strong>%(tag)s</strong> but reports version <strong>%(version)s</strong>. A tag cut before the version bump names a release nobody can identify afterwards.": "Ennek a tagje <strong>%(tag)s</strong>, de a jelentett verziója <strong>%(version)s</strong>. A verzióemelés előtt készült tag olyan kiadást nevez meg, amelyet utólag senki sem tud azonosítani.",
        "Check the remote": "Távoli tároló ellenőrzése",
        "Available": "Elérhető",
        "1 commit behind": "1 committal lemaradva",
        "%(n)s commits behind": "%(n)s committal lemaradva",
        "Nothing on <code>%(branch)s</code> has been tagged as a release yet, so the stable channel has nothing to offer. Switch this host to <code>edge</code> in <code>lembas.env</code> to follow the branch instead.": "A(z) <code>%(branch)s</code> ágon még semmit sem jelöltek meg kiadásként, így a stabil csatorna nem tud mit kínálni. Állítsa át ezt a gépet <code>edge</code> csatornára a <code>lembas.env</code> fájlban, hogy inkább az ágat kövesse.",
        "<strong>%(label)s</strong> is what is running.": "<strong>%(label)s</strong> fut most.",
        "1 commit between": "1 commit különbség",
        "%(n)s commits between": "%(n)s commit különbség",
        "This page follows <strong>%(channel)s</strong> but the update helper on this host was installed for <strong>%(helper)s</strong> — so the button would deploy the second, not the first. They are set in two places (<code>lembas.env</code> and the systemd unit); re-run the installer with <code>INSTALL_UPDATE_HELPER=1</code> and the channel you want, which writes both.": "Ez az oldal a <strong>%(channel)s</strong> csatornát követi, de a frissítési segédprogramot ezen a gépen a <strong>%(helper)s</strong> csatornához telepítették – így a gomb a másodikat telepítené, nem az elsőt. Két helyen vannak beállítva (<code>lembas.env</code> és a systemd-egység); futtassa újra a telepítőt <code>INSTALL_UPDATE_HELPER=1</code> beállítással és a kívánt csatornával, ez mindkettőt beírja.",
        "This host has the update helper installed, so the button below asks it to update: a system service picks the request up and runs as root. It always installs the <strong>%(channel)s</strong> channel — the button cannot be made to install anything else.": "Ezen a gépen telepítve van a frissítési segédprogram, így az alábbi gomb frissítést kér tőle: a kérést egy rendszerszolgáltatás veszi át, és rootként fut. Mindig a <strong>%(channel)s</strong> csatornát telepíti – a gombbal semmi más nem telepíthető.",
        "The update helper is <strong>not installed on this host</strong>, so there is no button. That is the honest default: the service runs as an unprivileged account and cannot restart itself, and a web application that <em>can</em> is one whose worst day is much worse. Run this instead: <code>%(command)s</code>": "A frissítési segédprogram <strong>nincs telepítve ezen a gépen</strong>, ezért nincs gomb. Ez az őszinte alapállapot: a szolgáltatás jogosultság nélküli fiókként fut, és nem tudja újraindítani magát, egy webalkalmazás pedig, amely <em>képes</em> erre, a legrosszabb napján sokkal nagyobb kárt okoz. Futtassa inkább ezt: <code>%(command)s</code>",
        "To install it, re-run the installer with <code>INSTALL_UPDATE_HELPER=1</code>. Doing so means anybody who can administer this web interface can deploy the <code>%(channel)s</code> channel — which is the point, and worth deciding on purpose rather than arriving at.": "A telepítéséhez futtassa újra a telepítőt <code>INSTALL_UPDATE_HELPER=1</code> beállítással. Ez azt jelenti, hogy bárki, aki adminisztrálhatja ezt a webes felületet, telepítheti a <code>%(channel)s</code> csatornát – éppen ez a cél, és érdemes tudatosan dönteni róla, nem csak belesodródni.",
        "All users": "Minden felhasználó",
        "Nothing is changed on this page. Each permission is set in the <a href=\"/admin/groups\">baseline</a> or in a group; what this page adds is the <em>source</em>: where each one came from.": "Ezen az oldalon semmi sem módosítható. Minden jogosultság az <a href=\"/admin/groups\">alapjogosultságokban</a> vagy egy csoportban van beállítva; ez az oldal a <em>forrást</em> teszi hozzá: honnan származik mindegyik.",
        "being an administrator": "rendszergazdai szerepkör",
        "the baseline": "alapjogosultságok",
        "from %(sources)s": "forrás: %(sources)s",
        "%(prompt)s prompt, %(written)s written": "%(prompt)s prompt, %(written)s megírva",
        "%(month)s this month, %(today)s today": "ebben a hónapban %(month)s, ma %(today)s",
        "limit %(n)s a day": "napi korlát: %(n)s",
        "Resolved across their groups by <strong>maximum</strong> — the union rule applied to numbers, so a second group can only ever grant more. Zero means no limit and wins outright, because a group saying “unlimited” must not count for less than one saying “a million”.": "A csoportjai között a <strong>legnagyobb</strong> érték dönt – ez az unió szabálya számokra alkalmazva, így egy második csoport csak többet adhat. A nulla korlátlant jelent, és egyértelműen nyer, mert a „korlátlan”-t mondó csoport nem számíthat kevesebbnek, mint az „egymillió”-t mondó.",
        "no limit": "nincs korlát",
        "Delete this account": "Fiók törlése",
        "Every account on this instance. Open one to see what it can actually do and where each of those permissions came from. Group membership is changed on the <a href=\"/admin/groups\">group's</a> own page.": "A példány minden fiókja. Nyisson meg egyet, hogy lássa, mit tehet valójában, és honnan származnak az egyes jogosultságai. A csoporttagság a <a href=\"/admin/groups\">csoport</a> saját oldalán módosítható.",
        "Nobody matches that.": "Senki sem felel meg ennek.",
        "No accounts yet.": "Még nincsenek fiókok.",
        "%(n)s accounts": "%(n)s fiók",
        "Create account": "Fiók létrehozása",
        "New workflow": "Új munkafolyamat",
        "The only thing the model has to choose with, so say what this is <em>for</em> rather than what it contains. It never sees the graph.": "Ez az egyetlen, ami alapján a modell választhat, ezért azt írja le, <em>mire való</em>, ne azt, mit tartalmaz. A gráfot sosem látja.",
        "Export this from ComfyUI with <strong>Export (API)</strong>, not Save — the two formats are different and only the API one can be submitted.": "Ezt a ComfyUI-ból az <strong>Export (API)</strong> paranccsal exportálja, ne a Save-vel – a két formátum különbözik, és csak az API-formátum küldhető be.",
        "Then put a placeholder where each value goes. A placeholder that is the <em>whole</em> value keeps its type, so <code>\"steps\": {{steps}}</code> sends the number 20 rather than the text “20”; one inside a longer string is substituted as text, so <code>\"{{prompt}}, masterpiece\"</code> works. Anything you leave out takes its default.": "Ezután tegyen helyőrzőt minden érték helyére. Az a helyőrző, amely az <em>egész</em> érték, megtartja a típusát, így a <code>\"steps\": {{steps}}</code> a 20-as számot küldi, nem a „20” szöveget; a hosszabb karakterláncon belüli helyőrzőt szövegként helyettesítjük be, így a <code>\"{{prompt}}, masterpiece\"</code> működik. Amit kihagy, az az alapértelmezését kapja.",
        "Every hole a template may carry, what it fills, and what it resolves to right now. <code>{{prompt}}</code> is required — without it every image would be the same one, whatever anybody typed.": "Minden rés, amely egy sablonban szerepelhet, mit tölt ki, és mire oldódik fel jelenleg. A <code>{{prompt}}</code> kötelező – nélküle minden kép ugyanaz lenne, bárki bármit írt is.",
        "Two of these are not spelled the way ComfyUI spells them, which is the mistake that costs an afternoon: <code>{{model}}</code> fills <code>ckpt_name</code> and <code>{{sampler}}</code> fills <code>sampler_name</code>.": "Ezek közül kettőt nem úgy írunk, ahogy a ComfyUI – ez az a hiba, amely egy délutánba kerül: a <code>{{model}}</code> a <code>ckpt_name</code> mezőt tölti ki, a <code>{{sampler}}</code> pedig a <code>sampler_name</code> mezőt.",
        "The right-hand column is what an omitted placeholder resolves to today — the instance defaults from the image settings page, falling back to the built-in floor. A model may override any of them except <code>{{batch}}</code>, which is yours alone.": "A jobb oldali oszlop azt mutatja, mire oldódik fel ma egy kihagyott helyőrző – a képbeállítások oldalának példány-alapértelmezéseire, ezek hiányában a beépített alsó értékekre. A modell bármelyiket felülírhatja, kivéve a <code>{{batch}}</code> helyőrzőt, amely kizárólag az Öné.",
        "Add workflow": "Munkafolyamat hozzáadása",
        "Back": "Vissza",
        "Delete the workflow “%(name)s”? Chats that used it fall back to the default.": "Törli a(z) „%(name)s” munkafolyamatot? Az azt használó csevegések visszaállnak az alapértelmezettre.",
        "Set up %(name)s": "A(z) %(name)s beállítása",
        "Create administrator account": "Rendszergazdai fiók létrehozása",
        "%(name)s — a web UI for your language models.": "%(name)s – webes felület a nyelvi modelljeihez.",
        "%(n)s page": "%(n)s oldal",
        "%(n)s pages": "%(n)s oldal",
        "truncated": "csonkolva",
        "Remove %(name)s": "%(name)s eltávolítása",
        "On the device": "Az eszközön",
        "Send a message…": "Írjon üzenetet…",
        "Ask anything…": "Kérdezzen bármit…",
        "Effort and subagents": "Erőfeszítés és alügynökök",
        "Tools and skills": "Eszközök és készségek",
        "Waiting for you to confirm it on your phone…": "Várakozás a megerősítésre a telefonon…",
        "Confirm it on your phone, in the app. It is not done until you do.": "Erősítse meg a telefonján, az alkalmazásban. Addig semmi sem történik.",
        "Decline": "Elutasítás",
        "What to draw…": "Mit rajzoljon…",
        "The reply to the next message is a picture drawn from it.": "A következő üzenetre adott válasz egy abból rajzolt kép lesz.",
        "Enter to send, Shift+Enter for a new line. %(commands)s, @ for files.": "Enter a küldéshez, Shift+Enter új sorhoz. %(commands)s, @ a fájlokhoz.",
        "Drag files in, or paste an image.": "Húzzon ide fájlokat, vagy illesszen be egy képet.",
        "<strong>%(model)s has no vision</strong>, so images will not be sent — documents still will.": "<strong>A(z) %(model)s nem lát képeket</strong>, így a képek nem kerülnek elküldésre – a dokumentumok igen.",
        "Switched on the device; this chat sends no model while it runs on this one": "Az eszközön váltva; ez a csevegés nem küld modellt, amíg ezen fut",
        "on the device: %(ref)s": "az eszközön: %(ref)s",
        "Rewind here? The %(n)s message after this one will be deleted.": "Visszateker ide? Az ezt követő %(n)s üzenet törlődik.",
        "Rewind here? The %(n)s messages after this one will be deleted.": "Visszateker ide? Az ezt követő %(n)s üzenet törlődik.",
        "Send again": "Újraküldés",
        "%(n)s later message will be discarded.": "%(n)s későbbi üzenet elvész.",
        "%(n)s later messages will be discarded.": "%(n)s későbbi üzenet elvész.",
        "Inspector": "Vizsgáló",
        "Context": "Kontextus",
        "%(n)s tokens": "%(n)s token",
        "not set — <a href=\"/admin/models/%(id)s/edit\">set it</a>": "nincs beállítva – <a href=\"/admin/models/%(id)s/edit\">beállítás</a>",
        "not set": "nincs beállítva",
        "Lifetime": "Élettartam",
        "temporary": "ideiglenes",
        "%(sent)s in, %(received)s out": "%(sent)s be, %(received)s ki",
        "not reported": "nincs jelentve",
        "Elapsed": "Eltelt idő",
        "Tool calls": "Eszközhívások",
        "Rounds": "Körök",
        "State": "Állapot",
        "It says:": "Ezt mondja:",
        "recommended": "ajánlott",
        "Answer": "Válasz",
        "Send answers": "Válaszok küldése",
        "All of them at once. Leave any blank to skip it.": "Mindet egyszerre. Amelyiket kihagyná, hagyja üresen.",
        "Leave any blank to skip it.": "Amelyiket kihagyná, hagyja üresen.",
        "The plan": "A terv",
        "How to carry it out": "Hogyan hajtsa végre",
        "Approve, and let it edit": "Jóváhagyás, és szerkeszthet",
        "Edit mode: it asks only before running commands.": "Edit mód: csak parancsok futtatása előtt kérdez.",
        "Approve, and ask me each time": "Jóváhagyás, és minden alkalommal kérdezzen",
        "Manual mode: every change waits for you.": "Manual mód: minden módosítás Önre vár.",
        "Revise": "Átdolgozás",
        "What to change": "Mit változtasson",
        "What to change in the plan…": "Mit változtasson a terven…",
        "Send it back": "Visszaküldés",
        "It says: %(purpose)s": "Ezt mondja: %(purpose)s",
        "Nothing matches “%(q)s”.": "Semmi sem felel meg ennek: „%(q)s”.",
        "Nothing to mention yet.": "Még nincs mit megemlíteni.",
        "view extracted text": "kinyert szöveg megtekintése",
        "Attached in the terminal; the file is on the device": "A terminálban csatolva; a fájl az eszközön van",
        "%(kb)s KB": "%(kb)s KB",
        "on the device": "az eszközön",
        "Waiting to be sent": "Küldésre vár",
        "A message that is still waiting cannot be edited. Send it or discard it.": "A még várakozó üzenet nem szerkeszthető. Küldje el, vagy vesse el.",
        "The computer has this message and takes it in with its next turn.": "A számítógépnél van ez az üzenet, és a következő körében veszi figyelembe.",
        "It is not known whether this reached the computer. Send it again, or discard it.": "Nem tudni, hogy ez eljutott-e a számítógéphez. Küldje el újra, vagy vesse el.",
        "Estimated.": "Becsült.",
        "What the conversation now occupies: %(n)s of %(limit)s tokens (%(percent)s%%)": "Amennyit a beszélgetés most elfoglal: %(n)s / %(limit)s token (%(percent)s%%)",
        "What the conversation now occupies: %(n)s tokens; the window's size is not known": "Amennyit a beszélgetés most elfoglal: %(n)s token; az ablak mérete nem ismert",
        "in context": "a kontextusban",
        "Estimated: this endpoint reports no token counts.": "Becsült: ez a végpont nem jelent tokenszámot.",
        "What this reply cost: %(sent)s in, %(received)s out, the prompt paid for once in each of %(n)s rounds of tool calls": "Mennyibe került ez a válasz: %(sent)s be, %(received)s ki, a promptot a(z) %(n)s eszközhívási kör mindegyikében egyszer kifizetve",
        "What this reply cost: %(sent)s in, %(received)s out": "Mennyibe került ez a válasz: %(sent)s be, %(received)s ki",
        "%(n)s processed": "%(n)s feldolgozva",
        "The reply took %(total)s s, %(thinking)s s of it thinking": "A válasz %(total)s mp-ig tartott, ebből %(thinking)s mp gondolkodás",
        "The reply took %(total)s s": "A válasz %(total)s mp-ig tartott",
        "thought %(time)s": "gondolkodott: %(time)s",
        "%(n)s tokens in %(ms)s ms": "%(n)s token %(ms)s ms alatt",
        "Switch this chat to Edit mode and carry out this plan? Every command will still be shown to you before it runs.": "Átváltja ezt a csevegést Edit módra, és végrehajtja ezt a tervet? Minden parancsot futtatás előtt továbbra is megmutatunk Önnek.",
        "Carry out this plan": "A terv végrehajtása",
        "Close chat settings": "Csevegés beállításainak bezárása",
        "Switched off here only. What is on to begin with is your default for this model, in Settings → Models.": "Csak itt kikapcsolva. Hogy kezdetben mi van bekapcsolva, az ennél a modellnél az Ön alapértelmezése, a Beállítások → Modellek alatt.",
        "Instructions that apply to every message in this chat.": "Utasítások, amelyek a csevegés minden üzenetére vonatkoznak.",
        "Leave empty to use the folder prompt shown above.": "Hagyja üresen a fent látható mappaprompt használatához.",
        "Leave empty to use the model prompt shown above.": "Hagyja üresen a fent látható modellprompt használatához.",
        "Leave empty to use the instance prompt shown above.": "Hagyja üresen a fent látható példányprompt használatához.",
        "Overrides the model and instance prompts for this chat only.": "Csak ebben a csevegésben felülírja a modell- és a példánypromptot.",
        "Your defaults per model": "Az Ön alapértelmezései modellenként",
        "Thought %(label)s": "Gondolkodott: %(label)s",
        "Thought": "Gondolkodott",
        "Nothing has been run in this shell yet.": "Ebben a shellben még semmi sem futott.",
        "The previous command (Ctrl+Shift+↑)": "Előző parancs (Ctrl+Shift+↑)",
        "The previous command": "Előző parancs",
        "The next command (Ctrl+Shift+↓)": "Következő parancs (Ctrl+Shift+↓)",
        "The next command": "Következő parancs",
        "%(n)s earlier messages, summarised": "%(n)s korábbi üzenet, összefoglalva",
        "Web search failed": "A webes keresés sikertelen",
        "Searched the web for “%(query)s”": "Webes keresés: „%(query)s”",
        "Searched the web": "Keresett a weben",
        "%(tool)s failed": "%(tool)s sikertelen",
        "%(n)s result": "%(n)s találat",
        "%(n)s results": "%(n)s találat",
        "%(n)s tokens — %(percent)s%% of %(limit)s": "%(n)s token – %(percent)s%%, a korlát %(limit)s",
        "Nothing yet.": "Még semmi.",
        "Not recorded for %(model)s, so there is no percentage and this chat will never compact itself.": "A(z) %(model)s modellnél nincs megadva, így nincs százalék, és ez a csevegés sosem tömöríti magát.",
        "Not recorded for this model, so there is no percentage and this chat will never compact itself.": "Ennél a modellnél nincs megadva, így nincs százalék, és ez a csevegés sosem tömöríti magát.",
        "Set it under <a href=\"/admin/models\">Models</a>.": "Beállíthatja a <a href=\"/admin/models\">Modellek</a> alatt.",
        "%(n)s tokens across %(replies)s reply": "%(n)s token %(replies)s válaszban",
        "%(n)s tokens across %(replies)s replies": "%(n)s token %(replies)s válaszban",
        "%(n)s tokens/second": "%(n)s token/másodperc",
        "New chat": "Új csevegés",
        "What should this chat be called?": "Mi legyen ennek a csevegésnek a neve?",
        "Add an OpenAI-compatible connection and %(name)s will load its models.": "Adjon hozzá egy OpenAI-kompatibilis kapcsolatot, és a(z) %(name)s betölti a modelljeit.",
        "No model connections have been set up yet. Ask an administrator.": "Még nincs beállítva modellkapcsolat. Kérdezzen meg egy rendszergazdát.",
        "Set up a connection": "Kapcsolat beállítása",
        "Approve only a device you are signing in yourself, right now. It keeps access until you revoke it under Settings → Devices.": "Csak olyan eszközt hagyjon jóvá, amelyet most, saját maga jelentkeztet be. A hozzáférése megmarad, amíg vissza nem vonja a Beállítások → Eszközök alatt.",
        "Back to your chats": "Vissza a csevegéseihez",
        "Nothing found": "Nincs találat",
        "Offline": "Offline",
        "%(name)s answers from your server, so there is nothing to read until it can be reached again.": "A(z) %(name)s az Ön szerveréről válaszol, így nincs mit olvasni, amíg újra el nem érhető.",
        "Restore chat": "Csevegés visszaállítása",
        "Archive chat": "Csevegés archiválása",
        "Put this chat back in the list": "A csevegés visszahelyezése a listába",
        "Hide this chat without deleting it": "A csevegés elrejtése törlés nélkül",
        "Delete “%(title)s”? This cannot be undone.": "Törli ezt: „%(title)s”? Nem vonható vissza.",
        "What should this folder be called?": "Mi legyen ennek a mappának a neve?",
        "Delete the folder “%(name)s”? Chats inside it are kept.": "Törli a(z) „%(name)s” mappát? A benne lévő csevegések megmaradnak.",
        "Pinned models": "Kitűzött modellek",
        "Agent chats run on a machine with the LLeMbas CLI, signed in to this instance and linked. None is linked now.": "Az ügynök-csevegések olyan gépen futnak, amelyen a LLeMbas CLI be van jelentkezve ebbe a példányba, és össze van kapcsolva. Most egy sincs összekapcsolva.",
        "Settings → Devices": "Beállítások → Eszközök",
        "offline": "offline",
        "New agent chat on %(device)s": "Új ügynök-csevegés ezen: %(device)s",
        "No agent chats yet. Nothing is stirring out there.": "Még nincsenek ügynök-csevegések. Odakint semmi sem mozdul.",
        "No chats yet. The road begins here.": "Még nincsenek csevegések. Az út itt kezdődik.",
        "Archived": "Archivált",
        "Instance default — %(voice)s": "A példány alapértelmezése – %(voice)s",
        "%(voice)s (not currently offered)": "%(voice)s (jelenleg nem elérhető)",
        "Devices": "Eszközök",
        "Leave the date empty for a repeating schedule and it begins now. Times are %(timezone)s.": "Ismétlődő ütemezésnél hagyja üresen a dátumot, és most indul. Az időpontok %(timezone)s szerintiek.",
        "next %(when)s": "következő: %(when)s",
        "run %(n)s times": "%(n)s alkalommal futott",
        "%a %-d %b, %H:%M": "%B %-d., %A, %H:%M",
        "Paused.": "Szüneteltetve.",
        "Next run %(when)s.": "Következő futtatás: %(when)s.",
        "Nothing left to run.": "Nincs több futtatás.",
        "Run %(n)s times so far.": "Eddig %(n)s alkalommal futott.",
        "Files a report each time.": "Minden alkalommal jelentést iktat.",
        "Run now": "Futtatás most",
        "Pause": "Szüneteltetés",
        "Resume": "Folytatás",
        "Open its chat": "Csevegésének megnyitása",
        "Remove schedule": "Ütemezés eltávolítása",
        "New scheduled task": "Új ütemezett feladat",
        "What do you want to schedule?": "Mit szeretne ütemezni?",
        "Times are read as %(timezone)s. Say how often, and what should happen.": "Az időpontokat %(timezone)s szerint értelmezzük. Mondja meg, milyen gyakran, és mi történjen.",
        "Work it out": "Értelmezés",
        "This will run <strong>%(summary)s</strong>. Check it below and change anything that is not what you meant.": "Ez így fog futni: <strong>%(summary)s</strong>. Ellenőrizze alább, és módosítson mindent, ami nem úgy van, ahogy gondolta.",
        "Schedule it": "Ütemezés",
        "Appearance": "Megjelenés",
        "Security": "Biztonság",
        "Language saved.": "Nyelv mentve.",
        "Timezone saved.": "Időzóna mentve.",
        "That language is not offered here.": "Ez a nyelv itt nem érhető el.",
        "Switched off from the LLeMbas CLI: nothing is sent. Saving here switches it on again.": "A LLeMbas CLI-ből kikapcsolva: semmi sem kerül elküldésre. Az itteni mentés újra bekapcsolja.",
        "Administrator": "Rendszergazda",
        "Member": "Tag",
        "You are an administrator, so every permission applies.": "Ön rendszergazda, így minden jogosultság érvényes.",
        "From the instance baseline plus whatever your groups add.": "A példány alapjogosultságai, plusz amit a csoportjai hozzáadnak.",
        "allowed": "engedélyezve",
        "not allowed": "nincs engedélyezve",
        "Which tools a model may use with you, and how hard a reasoning model thinks when a chat starts. These apply to you only, can only narrow what this instance allows, and a chat's own settings still win.": "Mely eszközöket használhatja egy modell Önnel, és mennyire gondolkodik egy gondolkodó modell, amikor egy csevegés indul. Ezek csak Önre vonatkoznak, csak szűkíthetik azt, amit ez a példány megenged, és a csevegés saját beállításai továbbra is nyernek.",
        "%(n)s tools off": "%(n)s eszköz kikapcsolva",
        "effort %(level)s": "erőfeszítés: %(level)s",
        "Unticked ones are not offered to this model when you chat with it. Only what this instance already offers you is listed.": "A jelöletlenek nem kerülnek felkínálásra ennek a modellnek, amikor vele cseveg. Csak az szerepel a listában, amit ez a példány már felkínál Önnek.",
        "This model is offered no tools here.": "Ennek a modellnek itt nincs felkínált eszköze.",
        "As the instance sets it (%(level)s)": "Ahogy a példány beállítja (%(level)s)",
        "Where a new chat with this model starts. Change it in the chat for that chat only.": "Ahonnan egy új csevegés ezzel a modellel indul. A csevegésben módosítva csak arra a csevegésre érvényes.",
        "Follow the instance (%(language)s)": "A példány követése (%(language)s)",
        "dark": "sötét",
        "light": "világos",
        "Follow the server (%(zone)s)": "A szerver követése (%(zone)s)",
        "Saved. It is %(time)s where you are.": "Mentve. Önnél most %(time)s van.",
        "It is currently %(time)s where you are.": "Önnél jelenleg %(time)s van.",
        "Install": "Telepítés",
        "The voice list could not be read: %(error)s": "A hanglistát nem sikerült beolvasni: %(error)s",
        "%(n)s available.": "%(n)s elérhető.",
        "An ISO code such as <code>en</code> or <code>sk</code>. Empty lets the server work it out, which is usually best.": "ISO-kód, például <code>en</code> vagy <code>sk</code>. Üresen a szerver állapítja meg, általában ez a legjobb.",
        "What models remember about you": "Amit a modellek megjegyeztek Önről",
        "One fact per record, at most %(n)s characters. Never put a password or a key here — it is sent to the model with every message.": "Rekordonként egy tény, legfeljebb %(n)s karakter. Soha ne írjon ide jelszót vagy kulcsot – minden üzenettel elküldjük a modellnek.",
        "That connection no longer exists.": "Ez a kapcsolat már nem létezik.",
        "The base URL must start with http:// or https://": "Az alap-URL-nek http:// vagy https:// előtaggal kell kezdődnie",
        "%(name)s: found 1 model.": "%(name)s: 1 modell található.",
        "%(name)s: found %(count)s models.": "%(name)s: %(count)s modell található.",
        "Spoke the test phrase: %(size)s bytes of audio.": "A tesztmondat elhangzott: %(size)s bájt hang.",
        "Heard \"%(text)s\".": "Ezt hallotta: „%(text)s”.",
        "Heard nothing, as expected.": "Nem hallott semmit, ahogy várható volt.",
        "The endpoint answered. %(heard)s": "A végpont válaszolt. %(heard)s",
        "No such data group.": "Nincs ilyen adatcsoport.",
        "A data group needs a name.": "Az adatcsoportnak név kell.",
        "Extraction saved.": "Kinyerés mentve.",
        "Search saved.": "Keresés mentve.",
        "Search saved. Rebuild the index to use the new model.": "Keresés mentve. Az új modell használatához építse újra az indexet.",
        "Found 1 checkpoint, %(samplers)s samplers and %(schedulers)s schedulers.": "1 checkpoint, %(samplers)s mintavételező és %(schedulers)s ütemező található.",
        "Found %(checkpoints)s checkpoints, %(samplers)s samplers and %(schedulers)s schedulers.": "%(checkpoints)s checkpoint, %(samplers)s mintavételező és %(schedulers)s ütemező található.",
        "That workflow no longer exists.": "Ez a munkafolyamat már nem létezik.",
        "A workflow needs a name.": "A munkafolyamatnak név kell.",
        "The name the model uses must be lowercase letters, digits, hyphens or underscores, and start with a letter or digit.": "A modell által használt név csak kisbetűkből, számjegyekből, kötőjelekből vagy aláhúzásjelekből állhat, és betűvel vagy számjeggyel kell kezdődnie.",
        "There is already a workflow called “%(slug)s”.": "Már van „%(slug)s” nevű munkafolyamat.",
        "Paste the workflow, in ComfyUI's API format.": "Illessze be a munkafolyamatot a ComfyUI API-formátumában.",
        "That is not valid JSON: %(error)s": "Ez nem érvényes JSON: %(error)s",
        "A ComfyUI API workflow is a JSON object keyed by node id. Use “Export (API)” in ComfyUI rather than “Save”.": "A ComfyUI API-munkafolyamat egy csomópont-azonosítók szerint kulcsolt JSON-objektum. A ComfyUI-ban az „Export (API)” parancsot használja, ne a „Save”-et.",
        "The workflow never uses %(placeholder)s, so every image would be the same. Put it where the text prompt goes.": "A munkafolyamat sehol sem használja a(z) %(placeholder)s helyőrzőt, így minden kép ugyanaz lenne. Tegye oda, ahová a szöveges prompt kerül.",
        "Unknown placeholder %(placeholder)s.": "Ismeretlen helyőrző: %(placeholder)s.",
        "Added %(name)s.": "Hozzáadva: %(name)s.",
        "Deleted %(name)s.": "Törölve: %(name)s.",
        "Saved %(name)s.": "Mentve: %(name)s.",
        "Fetch a page": "Oldal letöltése",
        "Ask the reader": "Kérdés az olvasóhoz",
        "That model no longer exists.": "Ez a modell már nem létezik.",
        "All": "Mind",
        "Enabled": "Engedélyezve",
        "Disabled": "Letiltva",
        "Restricted": "Korlátozva",
        "%(n)s model(s) updated.": "%(n)s modell frissítve.",
        "This model's template accepts: %(efforts)s.": "A modell sablonja ezeket fogadja el: %(efforts)s.",
        "The endpoint gave up its chat template, but nothing in it names a set of reasoning efforts. Either this model does not take one, or it accepts anything and never checks.": "A végpont kiadta a csevegéssablonját, de semmi sem nevez meg benne gondolkodási erőfeszítés-készletet. Vagy ez a modell nem fogad ilyet, vagy bármit elfogad, és sosem ellenőrzi.",
        "This endpoint does not publish its chat template, so there is nothing to read. llama.cpp does; OpenAI and vLLM do not.": "Ez a végpont nem teszi közzé a csevegéssablonját, így nincs mit beolvasni. A llama.cpp közzéteszi; az OpenAI és a vLLM nem.",
        "Now the default model.": "Most ez az alapértelmezett modell.",
        "Image updated.": "Kép frissítve.",
        "Image removed.": "Kép eltávolítva.",
        "No such image.": "Nincs ilyen kép.",
        "An ordinary chat": "Hagyományos csevegés",
        "A scheduled task, running unattended": "Ütemezett feladat, felügyelet nélkül futva",
        'A subagent sent by another model': 'Egy másik modell által küldött alügynök',
        "%(provider)s returned 1 result.": "%(provider)s 1 találatot adott vissza.",
        "%(provider)s returned %(n)s results.": "%(provider)s %(n)s találatot adott vissza.",
        "That suggestion no longer exists.": "Ez a javaslat már nem létezik.",
        "A suggestion needs a name.": "A javaslatnak név kell.",
        "That is already %(n)s, which is plenty.": "Ez már %(n)s, ami bőven elég.",
        "Text — HTML reduced to prose": "Szöveg – a HTML folyó szöveggé egyszerűsítve",
        "JSON — parsed, narrowed by the path below": "JSON – feldolgozva, az alábbi útvonallal szűkítve",
        "Raw — exactly as it arrived": "Nyers – pontosan úgy, ahogy megérkezett",
        "None — this endpoint needs no credential": "Nincs – ennek a végpontnak nem kell hitelesítő adat",
        "Bearer token in a header": "Bearer token fejlécben",
        "The header named below, verbatim": "Az alább megnevezett fejléc, szó szerint",
        "A query parameter named below": "Az alább megnevezett lekérdezési paraméter",
        "That tool no longer exists.": "Ez az eszköz már nem létezik.",
        "A tool needs a name.": "Az eszköznek név kell.",
        "The identifier must be lowercase letters, digits, hyphens or underscores, start with a letter or digit, and be at most 48 characters. It is the name the model calls.": "Az azonosító csak kisbetűkből, számjegyekből, kötőjelekből vagy aláhúzásjelekből állhat, betűvel vagy számjeggyel kell kezdődnie, és legfeljebb 48 karakter lehet. Ezen a néven hívja meg a modell.",
        "“%(slug)s” is the name of a built-in tool. Choose another.": "A(z) „%(slug)s” egy beépített eszköz neve. Válasszon másikat.",
        "There is already a tool called “%(slug)s”.": "Már van „%(slug)s” nevű eszköz.",
        "%(method)s is not a method this can send.": "A(z) %(method)s nem olyan metódus, amelyet ez küldeni tud.",
        "The parameters are not valid JSON: %(error)s": "A paraméterek nem érvényes JSON: %(error)s",
        "The parameters must be a JSON object whose \"type\" is \"object\".": "A paramétereknek olyan JSON-objektumnak kell lenniük, amelynek \"type\" értéke \"object\".",
        "Arguments must be a JSON object.": "Az argumentumoknak JSON-objektumnak kell lenniük.",
        "Those arguments are not a JSON object: %(error)s": "Ezek az argumentumok nem JSON-objektum: %(error)s",
        "That server no longer exists.": "Ez a szerver már nem létezik.",
        "A server needs a name.": "A szervernek név kell.",
        "The identifier must be lowercase letters, digits, hyphens or underscores, and at most 24 characters. It prefixes every tool name this server offers.": "Az azonosító csak kisbetűkből, számjegyekből, kötőjelekből vagy aláhúzásjelekből állhat, és legfeljebb 24 karakter lehet. A szerver által kínált minden eszköznév elé kerül.",
        "There is already a server called “%(slug)s”.": "Már van „%(slug)s” nevű szerver.",
        "Added %(name)s, but it could not be reached: %(error)s": "%(name)s hozzáadva, de nem érhető el: %(error)s",
        "Added %(name)s — %(count)s tool(s).": "%(name)s hozzáadva – %(count)s eszköz.",
        "%(name)s: found 1 tool.": "%(name)s: 1 eszköz található.",
        "%(name)s: found %(count)s tools.": "%(name)s: %(count)s eszköz található.",
        "The update helper is not installed on this host.": "A frissítési segédprogram nincs telepítve ezen a gépen.",
        "Request withdrawn.": "Kérés visszavonva.",
        "That user no longer exists.": "Ez a felhasználó már nem létezik.",
        "That group no longer exists.": "Ez a csoport már nem létezik.",
        "That email is already registered.": "Ez az e-mail-cím már regisztrálva van.",
        "Created %(email)s.": "Létrehozva: %(email)s.",
        "That is the only administrator. Promote someone else first.": "Ez az egyetlen rendszergazda. Előbb léptessen elő valaki mást.",
        "Saved %(email)s.": "Mentve: %(email)s.",
        "You cannot delete your own account.": "A saját fiókját nem törölheti.",
        "That is the only administrator.": "Ez az egyetlen rendszergazda.",
        "Deleted %(email)s.": "Törölve: %(email)s.",
        "A group needs a name.": "A csoportnak név kell.",
        "A group with that name already exists.": "Már létezik ilyen nevű csoport.",
        "Created %(name)s.": "Létrehozva: %(name)s.",
        "Default permissions saved.": "Alapjogosultságok mentve.",
        "Dictation is not enabled on this instance.": "A diktálás nincs engedélyezve ebben a példányban.",
        "That recording is too long.": "Ez a felvétel túl hosszú.",
        "The recording was empty.": "A felvétel üres volt.",
        "Read-aloud is not enabled on this instance.": "A felolvasás nincs engedélyezve ebben a példányban.",
        "There is nothing to read out.": "Nincs mit felolvasni.",
        "That chat no longer exists.": "Ez a csevegés már nem létezik.",
        "That message no longer exists.": "Ez az üzenet már nem létezik.",
        "Too many failed attempts. Try again in %(seconds)s seconds.": "Túl sok sikertelen próbálkozás. Próbálja újra %(seconds)s másodperc múlva.",
        "That email and password do not match.": "Az e-mail-cím és a jelszó nem egyezik.",
        "This account has been deactivated. Ask an administrator.": "Ezt a fiókot inaktiválták. Kérdezzen meg egy rendszergazdát.",
        "Registration is closed. Ask an administrator for an account.": "A regisztráció le van zárva. Kérjen fiókot egy rendszergazdától.",
        "Please enter a name.": "Adjon meg egy nevet.",
        "Please enter a valid email address.": "Adjon meg érvényes e-mail-címet.",
        "An account with that email already exists.": "Ezzel az e-mail-címmel már létezik fiók.",
        "This chat runs on a device, which keeps its own history. Send a new message instead.": "Ez a csevegés egy eszközön fut, amely saját előzményeket vezet. Küldjön inkább új üzenetet.",
        "The inspector is restricted to administrators.": "A vizsgáló csak rendszergazdák számára érhető el.",
        "Wait for the current reply to finish, then compact.": "Várja meg, amíg az aktuális válasz elkészül, aztán tömörítsen.",
        "There is nothing here to summarise yet.": "Itt még nincs mit összefoglalni.",
        "Not compacted: %(error)s": "Nincs tömörítve: %(error)s",
        "The device returned no summary, so nothing changed.": "Az eszköz nem adott vissza összefoglalót, így semmi sem változott.",
        "Compaction is turned off: its prompt is empty under Admin → Prompts.": "A tömörítés ki van kapcsolva: a promptja üres az Adminisztráció → Promptok alatt.",
        "This chat has no model that can summarise it -- pick one in the composer first.": "Ennek a csevegésnek nincs olyan modellje, amely összefoglalhatná -- előbb válasszon egyet az üzenetszerkesztőben.",
        "Could not compact: %(error)s": "Nem sikerült tömöríteni: %(error)s",
        "The model returned no summary, so nothing changed.": "A modell nem adott vissza összefoglalót, így semmi sem változott.",
        "Say what to turn on or off.": "Mondja meg, mit kapcsoljon be vagy ki.",
        "Too many things switched off.": "Túl sok dolog van kikapcsolva.",
        "You already have 1 reply being written, which is this account's limit. Wait for one to finish.": "Már íródik 1 válasza, ami ennek a fióknak a korlátja. Várja meg, amíg elkészül.",
        "You already have %(n)s replies being written, which is this account's limit. Wait for one to finish.": "Már íródik %(n)s válasza, ami ennek a fióknak a korlátja. Várja meg, amíg egy elkészül.",
        "There are already %(n)s messages waiting to be sent.": "Már %(n)s üzenet vár küldésre.",
        "A background job's message cannot be edited.": "Háttérfeladat üzenete nem szerkeszthető.",
        "A message cannot be empty.": "Az üzenet nem lehet üres.",
        "Wait for the current reply to finish, or stop it.": "Várja meg, amíg az aktuális válasz elkészül, vagy állítsa le.",
        "There is no plan on that message.": "Ennél az üzenetnél nincs terv.",
        "That message is not waiting to be sent.": "Ez az üzenet nem vár küldésre.",
        "That question is no longer waiting for an answer.": "Ez a kérdés már nem vár válaszra.",
        "This chat will not ask about 1 more action. Clear that from the menu beside the composer.": "Ez a csevegés még 1 műveletről nem fog kérdezni. Ezt az üzenetszerkesztő melletti menüben törölheti.",
        "This chat will not ask about %(n)s more actions. Clear that from the menu beside the composer.": "Ez a csevegés még %(n)s műveletről nem fog kérdezni. Ezt az üzenetszerkesztő melletti menüben törölheti.",
        "Allowed once. A command line that runs more than one thing cannot be stored as a rule, so this chat will ask again.": "Egyszer engedélyezve. A több dolgot futtató parancssor nem tárolható szabályként, így ez a csevegés újra kérdezni fog.",
        "A chat's connection is fixed when it is created. Start a new chat to work somewhere else.": "Egy csevegés kapcsolata a létrehozásakor rögzül. Ha máshol szeretne dolgozni, indítson új csevegést.",
        "You may not change the model for a chat.": "Ön nem módosíthatja egy csevegés modelljét.",
        "That model is in another data group than this chat (%(group)s), so it cannot be given this chat's history. Start a new chat with it instead.": "Ez a modell más adatcsoportban van, mint ez a csevegés (%(group)s), így nem kaphatja meg a csevegés előzményeit. Indítson vele inkább új csevegést.",
        "That model is not available to you.": "Ez a modell nem érhető el az Ön számára.",
        "You may not set a system prompt.": "Ön nem állíthat be rendszerpromptot.",
        "You may not change sampling parameters.": "Ön nem módosíthatja a mintavételi paramétereket.",
        "That reply no longer exists.": "Ez a válasz már nem létezik.",
        "This area is restricted to administrators.": "Ez a terület csak rendszergazdák számára érhető el.",
        "You do not have permission to do that.": "Ehhez nincs jogosultsága.",
        "No such device.": "Nincs ilyen eszköz.",
        "That file no longer exists.": "Ez a fájl már nem létezik.",
        "That file is part of a sent message.": "Ez a fájl egy elküldött üzenet része.",
        "That file is no longer on disk.": "Ez a fájl már nincs a lemezen.",
        "That folder no longer exists.": "Ez a mappa már nem létezik.",
        "Folders cannot be nested more than %(n)s deep.": "A mappák legfeljebb %(n)s szint mélyen ágyazhatók egymásba.",
        "A folder cannot be moved inside itself.": "Egy mappa nem helyezhető át önmagába.",
        "Memory added.": "Memória hozzáadva.",
        "That memory no longer exists.": "Ez a memória már nem létezik.",
        "Memory updated.": "Memória frissítve.",
        "Memory removed.": "Memória eltávolítva.",
        "You cannot manage folders.": "Ön nem kezelhet mappákat.",
        "Default model updated.": "Alapértelmezett modell frissítve.",
        "Saved for %(model)s.": "Mentve ehhez: %(model)s.",
        "Audio preferences updated.": "Hangbeállítások frissítve.",
        "Your current password is not correct.": "A jelenlegi jelszava nem helyes.",
        "The new passwords do not match.": "Az új jelszavak nem egyeznek.",
        "That is already your password.": "Ez már az Ön jelszava.",
        "You may not manage your own data groups.": "Ön nem kezelheti a saját adatcsoportjait.",
        "Data groups updated.": "Adatcsoportok frissítve.",
        "Data group created.": "Adatcsoport létrehozva.",
        "Personalisation is off here.": "A személyre szabás itt ki van kapcsolva.",
        "Personalisation saved.": "Személyre szabás mentve.",
        "There is no model configured to work this out, so fill it in yourself.": "Nincs beállítva modell, amely ezt értelmezné, ezért töltse ki saját maga.",
        "That schedule is not available.": "Ez az ütemezés nem érhető el.",
        "The shell exited.": "A shell kilépett.",
        "This terminal was closed after sitting idle.": "Ez a terminál tétlenség miatt bezárult.",
        "LLeMbas restarted, so this shell was closed.": "A LLeMbas újraindult, ezért ez a shell bezárult.",
        "The connection behind this terminal was closed.": "A terminál mögötti kapcsolat bezárult.",
        "The connection to the machine was lost.": "Megszakadt a kapcsolat a géppel.",
        "You do not have permission to open a terminal.": "Nincs jogosultsága terminált nyitni.",
        "This is an ordinary chat, so it has no machine to open a shell on.": "Ez egy hagyományos csevegés, így nincs gépe, amelyen shellt nyithatna.",
        "The terminal is switched off on this instance.": "A terminál ki van kapcsolva ebben a példányban.",
        "That device is not yours.": "Ez az eszköz nem az Öné.",
        "%(device)s is not linked right now.": "%(device)s jelenleg nincs összekapcsolva.",
        "This chat is not on a linked device, so it has no shell to open.": "Ez a csevegés nem kapcsolt eszközön fut, így nincs megnyitható shellje.",
        "The shell could not be started.": "A shellt nem sikerült elindítani.",
        "Reconnecting: output arrived faster than this window could draw it.": "Újrakapcsolódás: a kimenet gyorsabban érkezett, mint ahogy ez az ablak meg tudta rajzolni.",
        "This terminal closed.": "Ez a terminál bezárult.",
        "There is no such token.": "Nincs ilyen token.",
        "Something went wrong.": "Valami hiba történt.",
        "Password must be at least %(n)s characters.": "A jelszónak legalább %(n)s karakterből kell állnia.",
        "Start chats": "Csevegések indítása",
        "Create new conversations.": "Új beszélgetések létrehozása.",
        "Delete chats": "Csevegések törlése",
        "Delete their own conversations.": "Saját beszélgetések törlése.",
        "Set system prompts": "Rendszerpromptok beállítása",
        "Give an individual chat its own system prompt.": "Saját rendszerprompt adása egy-egy csevegésnek.",
        "Adjust sampling": "Mintavétel módosítása",
        "Change temperature, top-p and similar per chat.": "A hőmérséklet, a top-p és hasonlók módosítása csevegésenként.",
        "Choose the model": "Modell kiválasztása",
        "Switch a chat to a different model. Without this, chats use the default.": "Csevegés átváltása másik modellre. Enélkül a csevegések az alapértelmezettet használják.",
        "Manage folders": "Mappák kezelése",
        "Create, rename, nest and delete folders.": "Mappák létrehozása, átnevezése, egymásba ágyazása és törlése.",
        "Attach files": "Fájlok csatolása",
        "Attach images, PDFs and text files to a message. Images only reach models marked as having vision.": "Képek, PDF-ek és szövegfájlok csatolása egy üzenethez. A képek csak a képfelismerőként jelölt modellekhez jutnak el.",
        "Search the web": "Keresés a weben",
        "Let a model look things up while it answers. Only offered to models marked as supporting tools, and only when web search is configured.": "A modell válaszadás közben utánanézhet dolgoknak. Csak az eszközöket támogatóként jelölt modelleknek kínáljuk fel, és csak akkor, ha a webes keresés be van állítva.",
        "Let a model retrieve one web page and read it, given its address. Addresses on this machine and this network are refused unless an administrator has allowed them.": "A modell a címe alapján lekérhet és elolvashat egy weboldalt. Az ezen a gépen és ezen a hálózaton lévő címeket elutasítjuk, hacsak egy rendszergazda nem engedélyezte őket.",
        "Generate images": "Képek generálása",
        "Let a model draw a picture and show it in the conversation. Only offered when an image generator has been configured, and every generation spends time on whatever machine is running it.": "A modell képet rajzolhat, és megjelenítheti a beszélgetésben. Csak akkor kínáljuk fel, ha be van állítva képgenerátor, és minden generálás időbe kerül azon a gépen, amelyik futtatja.",
        "Use custom tools": "Egyéni eszközök használata",
        "Let a model call the HTTP tools an administrator has defined. Which ones depends on the groups each tool is restricted to.": "A modell meghívhatja a rendszergazda által definiált HTTP-eszközöket. Hogy melyeket, az attól függ, mely csoportokra van korlátozva az egyes eszköz.",
        "Use MCP servers": "MCP-szerverek használata",
        "Let a model call tools from the MCP servers an administrator has added. Which ones depends on the groups each server is restricted to.": "A modell meghívhatja a rendszergazda által hozzáadott MCP-szerverek eszközeit. Hogy melyeket, az attól függ, mely csoportokra van korlátozva az egyes szerver.",
        "Let them start agent chats on a LLeMbas CLI they have linked: its model reads files, writes files and runs commands on that machine, within the CLI's own limits and the chat's mode. Nothing runs on this server.": "Ügynök-csevegéseket indíthat egy általa kapcsolt LLeMbas CLI-n: annak modellje fájlokat olvas, fájlokat ír és parancsokat futtat azon a gépen, a CLI saját korlátain és a csevegés módján belül. Ezen a szerveren semmi sem fut.",
        "Open an interactive shell on their linked device, from inside an agent chat, where the device allows it. What they type there is theirs: the chat's mode governs the model, not the person at the keyboard.": "Interaktív shellt nyithat a kapcsolt eszközén, egy ügynök-csevegésből, ahol az eszköz engedi. Amit ott begépel, az az övé: a csevegés módja a modellre vonatkozik, nem a billentyűzetnél ülőre.",
        'Let a model hand a self-contained piece of work to a second one that runs on its own and reports back — reading and searching in parallel rather than one thing at a time. A subagent cannot ask questions, cannot spawn subagents of its own, and can only do what this chat could already do without stopping to ask.': 'A modell átadhat egy önálló munkadarabot egy másodiknak, amely magától fut, és beszámol az eredményről – párhuzamosan olvasva és keresve, nem egyenként. Egy alügynök nem tehet fel kérdéseket, nem indíthat saját alügynököket, és csak azt teheti, amit ez a csevegés is megtehetett volna kérdezés nélkül.',
        "Be asked questions": "Kérdések fogadása",
        "Let a model stop mid-reply and ask you something, with answers to pick from or a box to write your own.": "A modell válasz közben megállhat, és kérdezhet Öntől valamit, választható válaszokkal vagy egy mezővel a saját válaszához.",
        "Set things to run later, on their own — once, or on a repeating timetable. This spends model time with nobody at the keyboard, so it is a capability chosen on purpose rather than one everybody has.": "Dolgok beállítása későbbi, önálló futtatásra – egyszer vagy ismétlődő menetrend szerint. Ez úgy költ modellidőt, hogy senki sem ül a billentyűzetnél, ezért tudatosan kiválasztott képesség, nem olyan, ami mindenkinek jár.",
        "Dictate messages": "Üzenetek diktálása",
        "Speak a message instead of typing it. Needs a transcription endpoint.": "Üzenet elmondása gépelés helyett. Átírási végpont szükséges hozzá.",
        "Play replies aloud": "Válaszok felolvasása",
        "Have a reply read out. Needs a speech endpoint.": "Válasz felolvastatása. Beszédvégpont szükséges hozzá.",
        "Use the library": "A könyvtár használata",
        "Remember things": "Dolgok megjegyzése",
        "Let a model record short facts about this user, shown to it on every turn.": "A modell rövid tényeket rögzíthet erről a felhasználóról, amelyeket minden fordulóban lát.",
        "Use and write skills": "Készségek használata és írása",
        "Let a model follow saved instructions, and write new ones. Every change is recorded and can be rolled back.": "A modell követheti az elmentett utasításokat, és újakat írhat. Minden módosítás rögzítésre kerül, és visszagörgethető.",
        "Record memories": "Memóriák rögzítése",
        "Let a model add and forget short facts about this person. Without it, the memories it already has are still shown to it every turn.": "A modell rövid tényeket adhat hozzá erről a személyről, és felejthet el. Enélkül a már meglévő memóriáit továbbra is minden fordulóban látja.",
        "Write skills": "Készségek írása",
        "Let a model write new skills and change existing ones. Without it, it follows the skills that are there and cannot add to them — which is the setting for an instance whose skills are curated by hand.": "A modell új készségeket írhat, és módosíthatja a meglévőket. Enélkül követi a meglévő készségeket, de nem bővítheti őket – ez a beállítás olyan példányhoz, amelynek készségeit kézzel gondozzák.",
        "Manage their own data groups": "Saját adatcsoportok kezelése",
        "Make personal data groups, choose which of them each connection reads for this person, and move their own records between groups.": "Személyes adatcsoportok létrehozása, annak kiválasztása, hogy az egyes kapcsolatok melyiket olvassák ennél a személynél, és a saját rekordok áthelyezése csoportok között.",
        "Use the API": "API használata",
        "Make API tokens and sign devices in (the LLeMbas CLI's /login): their own models through /v1, as themselves, counted in their usage.": "API-tokenek létrehozása és eszközök bejelentkeztetése (a LLeMbas CLI /login parancsa): a saját modelljeik a /v1 címen, a saját nevükben, a saját keretükbe számítva.",
        "See who signed in, who changed what and which devices were signed in, across the instance.": "Ki jelentkezett be, ki mit módosított, és mely eszközöket jelentkeztették be – a teljes példányban.",
        "Workspace": "Munkaterület",
        "Agent": "Ügynök",
        "API": "API",
        "Tools a model may use": "A modell által használható eszközök",
        "Agents, devices and the API": "Ügynökök, eszközök és az API",
        "Scheduling and reports": "Ütemezés és jelentések",
        "Other people": "Mások",
        "Start new chats.": "Új csevegések indítása.",
        "Delete your own chats.": "Saját csevegések törlése.",
        "Give a chat its own system prompt.": "Saját rendszerprompt adása egy csevegésnek.",
        "Change temperature, top-p and the like for a chat.": "A hőmérséklet, a top-p és hasonlók módosítása egy csevegésben.",
        "Switch a chat to another model.": "Csevegés átváltása másik modellre.",
        "Attach images, PDFs and text files to a message.": "Képek, PDF-ek és szövegfájlok csatolása egy üzenethez.",
        "Look things up on the web while answering.": "Utánanézés a weben válaszadás közben.",
        "Read a web page from its address.": "Weboldal elolvasása a címe alapján.",
        "Draw pictures in the conversation.": "Képek rajzolása a beszélgetésbe.",
        "Call the HTTP tools an administrator has defined.": "A rendszergazda által definiált HTTP-eszközök meghívása.",
        "Use tools from the MCP servers an administrator has added.": "A rendszergazda által hozzáadott MCP-szerverek eszközeinek használata.",
        'Hand a self-contained task to a subagent.': 'Önálló feladat átadása egy alügynöknek.',
        "Stop mid-reply and ask you a question.": "Megállás válasz közben, és kérdés feltevése Önnek.",
        "Start agent chats on a LLeMbas CLI you have linked.": "Ügynök-csevegések indítása egy Ön által kapcsolt LLeMbas CLI-n.",
        "Open a shell on your linked device from an agent chat.": "Shell megnyitása a kapcsolt eszközén egy ügynök-csevegésből.",
        "Make API tokens and sign the LLeMbas CLI in as you.": "API-tokenek létrehozása és a LLeMbas CLI bejelentkeztetése az Ön nevében.",
        "Set work to run later, once or on a timetable.": "Munka beállítása későbbi futtatásra, egyszer vagy menetrend szerint.",
        "Speak a message instead of typing it.": "Üzenet elmondása gépelés helyett.",
        "Have replies read aloud.": "Válaszok felolvastatása.",
        "Let a model see what it remembers about you.": "A modell láthatja, mit jegyzett meg Önről.",
        "Let a model add and forget facts about you.": "A modell tényeket adhat hozzá Önről, és felejthet el.",
        "Let a model follow your saved skills.": "A modell követheti az Ön elmentett készségeit.",
        "Let a model write and change skills.": "A modell készségeket írhat és módosíthat.",
        "Make your own data groups and choose what each connection reads.": "Saját adatcsoportok létrehozása, és annak kiválasztása, mit olvasnak az egyes kapcsolatok.",
        "Read the instance's audit log.": "A példány auditnaplójának olvasása.",
        "Everything is shown to you before it happens.": "Minden megtörténte előtt megmutatunk Önnek mindent.",
        "Files are read and written freely; commands are shown to you first.": "A fájlok szabadon olvashatók és írhatók; a parancsokat előbb megmutatjuk Önnek.",
        "Nothing is shown to you first. Only for work you would do yourself.": "Semmit sem mutatunk meg előre. Csak olyan munkához, amelyet saját maga is elvégezne.",
        "Reads freely, changes nothing, and finishes by proposing a plan.": "Szabadon olvas, semmit sem módosít, és egy terv javaslatával zárul.",
        "A terminal opens only on a linked LLeMbas CLI device.": "Terminál csak kapcsolt LLeMbas CLI-eszközön nyílik.",
        "This instance already has as many terminals open as it allows. Close one, or ask an administrator to raise the limit.": "Ebben a példányban már annyi terminál van nyitva, amennyit engedélyez. Zárjon be egyet, vagy kérje meg egy rendszergazdát, hogy emelje a korlátot.",
        "No audio endpoint has been configured.": "Nincs beállítva hangvégpont.",
        "The transcription endpoint returned no text.": "Az átírási végpont nem adott vissza szöveget.",
        "The endpoint returned a response that was not JSON.": "A végpont olyan választ adott, amely nem JSON.",
        "Waybread for the long road of thought.": "Útikenyér a gondolkodás hosszú útjára.",
        "Speak friend and enter.": "Szólj, barát, és lépj be.",
        "No road from here": "Innen nem vezet út",
        "The Road goes ever on and on — but not without a connection.": "Az Út csak megy tovább, tovább – de kapcsolat nélkül nem.",
        "Speak friend and enter. This door is not yours to open.": "Szólj, barát, és lépj be. Ezt az ajtót azonban nem Ön nyithatja ki.",
        "Not all those who wander are lost. This page, however, is.": "Nem mind vész el, ki vándorol. Ez az oldal viszont igen.",
        "The Road goes ever on, but this stretch of it has washed out.": "Az Út csak megy tovább, de ezt a szakaszát elmosta a víz.",
        "This chat has no model selected.": "Ebben a csevegésben nincs kiválasztva modell.",
        "No enabled connection currently offers the model '%(model)s'. Pick another model for this chat.": "Jelenleg egyetlen engedélyezett kapcsolat sem kínálja a(z) '%(model)s' modellt. Válasszon másik modellt ehhez a csevegéshez.",
        "This chat belongs to the data group %(chat_group)s, and its model is now in %(model_group)s, so it cannot be sent this chat's history. Pick a model in %(chat_group)s, or start a new chat.": "Ez a csevegés a(z) %(chat_group)s adatcsoporthoz tartozik, a modellje viszont már a(z) %(model_group)s csoportban van, így nem kaphatja meg a csevegés előzményeit. Válasszon modellt a(z) %(chat_group)s csoportból, vagy indítson új csevegést.",
        "The default group cannot be deleted.": "Az alapértelmezett csoport nem törölhető.",
        "%(n)s %(label)s": "%(label)s: %(n)s",
        "The group still holds %(listed)s. Move them out first.": "A csoportban még ez van: %(listed)s. Előbb helyezze át őket.",
        "This account cannot run agent chats.": "Ez a fiók nem futtathat ügynök-csevegéseket.",
        "This instance serves the API only; agent chats are switched off.": "Ez a példány csak az API-t szolgálja ki; az ügynök-csevegések ki vannak kapcsolva.",
        "Agent chats are switched off on this instance.": "Az ügynök-csevegések ki vannak kapcsolva ebben a példányban.",
        "You no longer have permission to run agent chats.": "Már nincs jogosultsága ügynök-csevegések futtatására.",
        "This chat's device is no longer signed in as you.": "A csevegés eszköze már nincs bejelentkezve az Ön nevében.",
        "Taking in what you just added…": "Amit az imént hozzáadott, feldolgozás alatt…",
        "The device reported an error.": "Az eszköz hibát jelzett.",
        "That image's dimensions are implausibly large.": "A kép méretei valószínűtlenül nagyok.",
        "That image could not be read. Is it corrupt?": "A képet nem sikerült beolvasni. Sérült?",
        "That file is not text, and is not a format LLeMbas can read.": "Ez a fájl nem szöveg, és nem is olyan formátum, amelyet a LLeMbas be tud olvasni.",
        "That is not an image.": "Ez nem kép.",
        "That file is empty.": "Ez a fájl üres.",
        "Files must be under %(mb)s MB.": "A fájloknak %(mb)s MB alattinak kell lenniük.",
        "Something went wrong while generating this reply.": "Hiba történt a válasz generálása közben.",
        "Summarising earlier messages…": "Korábbi üzenetek összefoglalása…",
        "Your reply is ready.": "A válasza elkészült.",
        "Waiting for your answer…": "Várakozás a válaszára…",
        "Waiting for your answers…": "Várakozás a válaszaira…",
        "Waiting for you to allow %(tool)s…": "Várakozás, hogy engedélyezze ezt: %(tool)s…",
        "Waiting for you to allow %(n)s actions…": "Várakozás, hogy engedélyezzen %(n)s műveletet…",
        "A memory cannot be empty.": "A memória nem lehet üres.",
        "There are already %(n)s memories, which is the limit, so nothing was saved. Do not remove one to make room — you are not shown all of them and would be guessing. Say that the limit has been reached, and put this in a note instead.": "Már %(n)s memória van, ez a korlát, így semmi sem mentődött. Ne távolíts el egyet, hogy helyet csinálj – nem látod mindegyiket, így csak találgatnál. Mondd meg, hogy elérted a korlátot, és tedd ezt inkább egy jegyzetbe.",
        "A reply is still being written in one of your chats. Stop it, or wait for it to finish, and try again.": "Az egyik csevegésében még íródik egy válasz. Állítsa le, vagy várja meg, amíg elkészül, és próbálja újra.",
        "%(n)s replies are still being written in your chats. Stop them, or wait for them to finish, and try again.": "A csevegéseiben még %(n)s válasz íródik. Állítsa le őket, vagy várja meg, amíg elkészülnek, és próbálja újra.",
        "Your schedule “%(title)s” is running right now. Try again when it has finished.": "A(z) „%(title)s” ütemezése éppen most fut. Próbálja újra, ha befejeződött.",
        "That does not describe a time anything could run at. Say when it should happen — a date and time, or how often.": "Ez nem ír le olyan időpontot, amikor bármi futhatna. Mondja meg, mikor történjen – dátum és időpont, vagy milyen gyakran.",
        "That schedule has no next run — its time has already passed.": "Ennek az ütemezésnek nincs következő futtatása – az ideje már elmúlt.",
        "You already have %(limit)s schedules, which is the most this instance allows. Remove one before adding another.": "Már %(limit)s ütemezése van, ennyit enged legfeljebb ez a példány. Új hozzáadása előtt távolítson el egyet.",
        "Start a session": "Munkamenet indítása",
        "Open a fresh conversation with nothing assumed.": "Friss beszélgetés megnyitása, előfeltevések nélkül.",
        "What can you do?": "Mire vagy képes?",
        "Have the model say which tools, instructions and limits it has.": "A modell elmondja, milyen eszközei, utasításai és korlátai vannak.",
        "Show me some code": "Mutass valami kódot",
        "See how the model writes, in a language of its own choosing.": "Nézze meg, hogyan ír a modell, egy általa választott nyelven.",
        "Tell me something": "Mondj valamit",
        "A fact worth knowing, from a subject picked at random.": "Egy tudnivaló tény, véletlenszerűen választott témából.",
        "Fetching pages": "Oldalak letöltése",
        "Asking you questions": "Kérdések Önhöz",
        "Generating images": "Képek generálása",
        "Scheduling work": "Munka ütemezése",
        'Sending subagents': 'Alügynökök küldése',
        "Running commands": "Parancsok futtatása",
        "Updating in a moment — try again shortly.": "Frissítés egy pillanat múlva – próbálja újra hamarosan.",
        "The backup before the update failed, so nothing was requested: %(error)s": "A frissítés előtti biztonsági mentés sikertelen volt, így semmit sem kértünk: %(error)s",
        "The file was empty.": "A fájl üres volt.",
        "Images must be under %(mb)s MB.": "A képeknek %(mb)s MB alattinak kell lenniük.",
        "That does not look like a PNG, JPEG, WEBP or GIF image.": "Ez nem tűnik PNG, JPEG, WEBP vagy GIF képnek.",
        "Switch to the light theme": "Váltás világos témára",
        "Switch to the dark theme": "Váltás sötét témára",
        "Copied": "Másolva",
        "Upload failed.": "A feltöltés sikertelen.",
        "Attach a web page": "Weboldal csatolása",
        "The page is fetched now and its text attached, so it will not change between writing this and sending it.": "Az oldalt most letöltjük, és csatoljuk a szövegét, így nem változik meg az írás és a küldés között.",
        "Fetch": "Letöltés",
        "Close": "Bezárás",
        "Where this chat works on the device: its trusted places and anything in them. The device has the last word.": "Ahol ez a csevegés dolgozik az eszközön: a megbízható helyei és bármi bennük. Az utolsó szó az eszközé.",
        "Where this chat starts, and what a relative path is measured from. You can walk anywhere the account can reach.": "Ahol ez a csevegés indul, és amihez képest a relatív útvonalakat mérjük. Bárhová eljuthat, ahová a fiók elér.",
        "Path": "Útvonal",
        "Use this directory": "Ennek a könyvtárnak a használata",
        "Could not reach that machine.": "Nem sikerült elérni azt a gépet.",
        "Already installed — you are using the installed app now.": "Már telepítve – most a telepített alkalmazást használja.",
        "This page is not a secure context, so the browser will not install it. That means plain http, or https with a certificate this device does not trust — a private or self-signed certificate has to be installed on the device before any browser will treat the site as secure.": "Ez az oldal nem biztonságos környezet, így a böngésző nem telepíti. Ez sima http-t jelent, vagy https-t olyan tanúsítvánnyal, amelyben ez az eszköz nem bízik meg – a privát vagy önaláírt tanúsítványt telepíteni kell az eszközre, mielőtt bármely böngésző biztonságosnak tekintené a webhelyet.",
        "The service worker could not be registered, so the browser will not offer an install. The usual cause is a certificate this device does not trust. The browser said: %(reason)s": "A service workert nem sikerült regisztrálni, így a böngésző nem kínálja fel a telepítést. A szokásos ok egy olyan tanúsítvány, amelyben ez az eszköz nem bízik meg. A böngésző ezt közölte: %(reason)s",
        "This browser does not support installing. On iOS, use Share → Add to Home Screen.": "Ez a böngésző nem támogatja a telepítést. iOS-en használja a Megosztás → Főképernyőhöz adás lehetőséget.",
        "Everything this end is ready and your browser has not offered an install. Some never do — Firefox and desktop Safari — and Chrome will not offer one twice for the same app.": "Ezen az oldalon minden készen áll, de a böngészője nem kínálta fel a telepítést. Egyesek sosem teszik – a Firefox és az asztali Safari –, a Chrome pedig ugyanahhoz az alkalmazáshoz kétszer nem kínálja fel.",
        "A new version is ready. Reload to use it.": "Új verzió érhető el. A használatához töltse újra az oldalt.",
        "Reload": "Újratöltés",
        "Stop recording": "Felvétel leállítása",
        "Transcription failed.": "Az átírás sikertelen.",
        "Nothing was heard in that recording.": "A felvételen semmi sem hallatszott.",
        "The microphone needs HTTPS or localhost. This page is served over plain HTTP, so the browser will not grant it.": "A mikrofonhoz HTTPS vagy localhost szükséges. Ez az oldal sima HTTP-n érkezik, így a böngésző nem engedélyezi.",
        "That reply could not be read out.": "Ezt a választ nem sikerült felolvasni.",
        "Open the command menu": "A parancsmenü megnyitása",
        "Send, from anywhere on the page": "Küldés, az oldal bármely pontjáról",
        "Dictate": "Diktálás",
        "Read the last reply aloud": "Az utolsó válasz felolvasása",
        "Sidebar": "Oldalsáv",
        "↑ in an empty box": "↑ üres mezőben",
        "Edit your last message": "Az utolsó üzenet szerkesztése",
        "Close what is open, or stop the reply": "A megnyitott bezárása, vagy a válasz leállítása",
        "Copy and paste inside the terminal": "Másolás és beillesztés a terminálban",
        "Commands and keyboard shortcuts": "Parancsok és billentyűparancsok",
        "Tokens and context used by this chat": "A csevegés által felhasznált tokenek és kontextus",
        "Usage": "Felhasználás",
        "Could not read this chat's usage.": "Nem sikerült beolvasni a csevegés felhasználását.",
        "How hard a reasoning model should think": "Mennyire gondolkodjon egy gondolkodó modell",
        "Approval mode: manual, edit, auto or plan": "Jóváhagyási mód: manual, edit, auto vagy plan",
        "Modes: manual, edit, auto, plan.": "Módok: manual, edit, auto, plan.",
        "“%(mode)s” is not a mode.": "A(z) „%(mode)s” nem mód.",
        "Mode set to %(mode)s.": "Mód beállítva: %(mode)s.",
        "Rename this chat": "A csevegés átnevezése",
        "the new title": "az új cím",
        "Give it a title: /title Something.": "Adjon neki címet: /title Valami.",
        "Renamed.": "Átnevezve.",
        "Show or hide the terminal": "A terminál megjelenítése vagy elrejtése",
        "Show or hide the request inspector": "A kérésvizsgáló megjelenítése vagy elrejtése",
        "Show or hide the sidebar": "Az oldalsáv megjelenítése vagy elrejtése",
        "Draw a picture": "Kép rajzolása",
        "what to draw": "mit rajzoljon",
        "Say what to draw: /image a red bicycle in the rain.": "Mondja meg, mit rajzoljon: /image egy piros bicikli az esőben.",
        "Could not start the image.": "Nem sikerült elindítani a képet.",
        "Start a new chat": "Új csevegés indítása",
        "Start a temporary chat that saves nothing": "Semmit sem mentő ideiglenes csevegés indítása",
        "Carry on from where the reply stopped": "Folytatás onnan, ahol a válasz abbamaradt",
        "There is no reply to continue yet.": "Még nincs folytatható válasz.",
        "Stop the reply being written": "Az íródó válasz leállítása",
        "Nothing is being written.": "Semmi sem íródik.",
        "Your devices: the LLeMbas CLI signed in as you": "Az Ön eszközei: az Ön nevében bejelentkezett LLeMbas CLI",
        "Your scheduled tasks": "Az Ön ütemezett feladatai",
        "Effort set to %(level)s.": "Erőfeszítés beállítva: %(level)s.",
        "Already summarising.": "Az összefoglalás már folyamatban van.",
        "Summarise everything before the last reply? The messages stay in the transcript; they just stop being sent to the model.": "Összefoglal mindent az utolsó válasz előtt? Az üzenetek az átiratban maradnak; csak már nem küldjük el őket a modellnek.",
        "Compact this chat": "A csevegés tömörítése",
        "Summarising the earlier messages…": "A korábbi üzenetek összefoglalása…",
        "Could not compact.": "Nem sikerült tömöríteni.",
        "Could not compact this chat.": "Nem sikerült tömöríteni ezt a csevegést.",
        "No command called “%(name)s”. It will be sent as a message.": "Nincs „%(name)s” nevű parancs. Üzenetként kerül elküldésre.",
        "Commands": "Parancsok",
        "Commands and shortcuts": "Parancsok és billentyűparancsok",
        "Keyboard": "Billentyűzet",
        "A message that starts with a slash but is not a command is sent as written. Type <span class='mono'>//</span> to start one with a literal slash.": "A perjellel kezdődő, de nem parancsnak minősülő üzenet úgy kerül elküldésre, ahogy írták. Írjon <span class='mono'>//</span> jelet, ha szó szerinti perjellel akar kezdeni egyet.",
        "↑↓ choose · Tab complete · Enter run · Esc dismiss": "↑↓ választás · Tab kiegészítés · Enter futtatás · Esc bezárás",
        "↑↓ choose · Enter attach · Esc dismiss": "↑↓ választás · Enter csatolás · Esc bezárás",
        "Esc dismiss": "Esc bezárás",
        "Could not attach that.": "Nem sikerült csatolni.",
        "Choose a connection above, and this panel will open a shell on it.": "Válasszon fent egy kapcsolatot, és ez a panel shellt nyit rajta.",
        "Could not connect. If this instance is behind a proxy, it may not be passing WebSocket upgrades through.": "Nem sikerült kapcsolódni. Ha ez a példány proxy mögött van, lehet, hogy az nem engedi át a WebSocket-upgrade kéréseket.",
        "Connected. This shell is also open in another tab, and they share a size.": "Kapcsolódva. Ez a shell egy másik lapon is nyitva van, és közös a méretük.",
        "Connected.": "Kapcsolódva.",
        "Reconnecting…": "Újrakapcsolódás…",
        "The terminal could not be loaded.": "A terminált nem sikerült betölteni.",
        "This shell did not load the LLeMbas command markers, so there is no way to tell where the output of one command ends.": "Ez a shell nem töltötte be a LLeMbas parancsjelölőit, így nem lehet megállapítani, hol ér véget egy parancs kimenete.",
        "Commands are no longer attached automatically.": "A parancsok már nem csatolódnak automatikusan.",
        "Every command you run will be put into the message box.": "Minden futtatott parancs az üzenetmezőbe kerül.",
        "Every command you run will be sent as a message on its own.": "Minden futtatott parancs külön üzenetként kerül elküldésre.",
        "Nothing to send: select some output first.": "Nincs mit küldeni: előbb jelöljön ki valamennyi kimenetet.",
        "Copied the last of the screen, as it appeared. This shell does not mark where commands begin.": "A képernyő vége átmásolva, ahogy megjelent. Ez a shell nem jelöli, hol kezdődnek a parancsok.",
        "Copied.": "Másolva.",
        "Value": "Érték",
        "OK": "OK",
        "Model switched to %(model)s": "Modell átváltva erre: %(model)s",
        "%(n)s new arrivals": "%(n)s új érkezett",
        "New message": "Új üzenet",
        "Reply ready in “%(title)s”": "Elkészült a válasz itt: „%(title)s”",
        "This browser has no notifications to offer.": "Ez a böngésző nem kínál értesítéseket.",
        "Notifications are blocked for this site in your browser's own settings, which is the only place that can be undone.": "Az értesítések le vannak tiltva ennél a webhelynél a böngésző saját beállításaiban, és csak ott lehet ezt visszavonni.",
        "Left off — nothing was changed.": "Kikapcsolva hagyva – semmi sem változott.",
        "Notifications on, including while LLeMbas is closed.": "Értesítések bekapcsolva, akkor is, ha a LLeMbas be van zárva.",
        "Notifications on while LLeMbas is open.": "Értesítések bekapcsolva, amíg a LLeMbas nyitva van.",
        "Let LLeMbas tell you when a reply, a report or a scheduled run arrives while you are looking at something else?": "Szóljon a LLeMbas, ha válasz, jelentés vagy ütemezett futtatás érkezik, miközben Ön mást néz?",
        "Turn on": "Bekapcsolás",
        "Not now": "Most nem",
        "Turn off notifications": "Értesítések kikapcsolása",
        "Blocked for this site in your browser's settings, which is the only place that can be undone.": "Le van tiltva ennél a webhelynél a böngésző beállításaiban, és csak ott lehet ezt visszavonni.",
        "On in this browser. Nothing is shown while you are looking at the page.": "Ebben a böngészőben bekapcsolva. Amíg az oldalt nézi, semmi sem jelenik meg.",
        "Off in this browser.": "Ebben a böngészőben kikapcsolva.",
        "Stop generating": "Generálás leállítása",
        "Send — it waits for its turn": "Küldés – kivárja a sorát",
        "Sent now, taken in at the reply's next step or after it": "Most elküldve, a válasz következő lépésénél vagy utána kerül feldolgozásra",
        "the connection's own default": "a kapcsolat saját alapértelmezése",
        "Choose a connection first — there is nothing to browse without one.": "Előbb válasszon kapcsolatot – nélküle nincs mit böngészni.",
    }
)

# --- 2.2.0: Anthropic connections and provider names -------------------------------------------
MESSAGES.update(
    {
        "Provider name": "Szolgáltatónév",
        "Type": "Típus",
        "How clients such as the LLeMbas CLI name this connection's models: <code>provider/model</code>, for example <code>llama/bonsai</code>. Lowercase letters, digits and hyphens, unique among connections.": "Ezen a néven nevezik meg a kliensek, például a LLeMbas CLI, ennek a kapcsolatnak a modelljeit: <code>provider/model</code>, például <code>llama/bonsai</code>. Kisbetűk, számjegyek és kötőjelek, a kapcsolatok között egyedi.",
        "llama": "llama",
        "A provider name is 1 to 32 lowercase letters, digits and hyphens, and starts with a letter or a digit.": "A szolgáltatónév 1–32 kisbetűből, számjegyből és kötőjelből áll, és betűvel vagy számjeggyel kezdődik.",
        "The connection “%(name)s” already uses the provider name “%(provider)s”.": "A(z) „%(name)s” kapcsolat már használja a(z) „%(provider)s” szolgáltatónevet.",
    }
)

# --- 2.3.0: sidebar and search -------------------------------------------
MESSAGES.update(
    {
        "Which sessions to show on %(device)s": "Mely munkamenetek jelenjenek meg ezen: %(device)s",
        "All sessions": "Minden munkamenet",
        "Active sessions": "Aktív munkamenetek",
        "Archived sessions": "Archivált munkamenetek",
        "No archived sessions.": "Nincsenek archivált munkamenetek.",
        "No active sessions.": "Nincsenek aktív munkamenetek.",
        "Search…": "Keresés…",
        "What to search": "Mit keressen",
        "Chats & agent sessions": "Csevegések és ügynök-munkamenetek",
        "Type a word or a phrase to search everything you have here.": "Írjon be egy szót vagy kifejezést, és minden, ami itt van, átkereshető.",
        "Show all": "Összes megjelenítése",
        "archived": "archivált",
        "Nothing matches “%(q)s”.": "Semmi sem felel meg ennek: „%(q)s”.",
    }
)

# --- 2.3.0: settings window and composer ---------------------------------
MESSAGES.update(
    {
        "Open as a page": "Megnyitás oldalként",
    }
)

# --- 2.4.0: credits worth money, every AI service over the API, the phone folder menu ---
MESSAGES.update(
    {
        "More for the folder %(name)s": "Továbbiak a(z) %(name)s mappához",
        "Price": "Ár",
        "Chat models answer through the API's chat completions; embedding models only through its embeddings. A model saved before this existed answers both until it is set.": "A csevegőmodellek az API chat completions végpontján válaszolnak, a beágyazómodellek csak az embeddings végponton. Az e beállítás előtt mentett modell mindkettőre válaszol, amíg be nem állítják.",
        "Cost": "Költség",
    }
)

# --- 1.1: the agent's directory, picked from the ones already used ---------------
MESSAGES.update(
    {
        "Choose a directory": "Válasszon könyvtárat",
        "Recent directories": "Legutóbbi könyvtárak",
        "Browse…": "Tallózás…",
        "Choose the directory this agent works in before sending.": "Küldés előtt válassza ki a könyvtárat, amelyben ez az ügynök dolgozik.",
    }
)

MESSAGES.update(
    {
        "Local": "Helyi",
        "This computer (%(host)s)": "Ez a számítógép (%(host)s)",
        "This computer allows no folders yet. Add one in LLeMbas Desktop, or run <code>%(command)s</code>.": "Ez a számítógép még egy mappát sem enged. Adjon hozzá egyet a LLeMbas Desktopban, vagy futtassa ezt: <code>%(command)s</code>.",
        "This device allows no folders yet. Add one there in LLeMbas Desktop, or run <code>%(command)s</code> on it.": "Ez az eszköz még egy mappát sem enged. Adjon hozzá egyet ott a LLeMbas Desktopban, vagy futtassa rajta ezt: <code>%(command)s</code>.",
    }
)

# --- 1.3: the plan in every chat, and Plan mode for a chat --------------------
MESSAGES.update(
    {
        "An older override, saved for <code>%(key)s</code> before it became part of this fragment — review it: it is no longer sent.": "Egy régebbi felülírás, amelyet a(z) <code>%(key)s</code> kulcshoz mentettek, mielőtt ennek a töredéknek a része lett — nézze át: már nem kerül elküldésre.",
        "Mode": "Mód",
        "Answers and acts as usual.": "A szokásos módon válaszol és cselekszik.",
        "Normal": "Normál",
        "Approving ends Plan mode: the model carries the plan out in this reply, keeping it current above the message box.": "A jóváhagyással véget ér a Plan mód: a modell ebben a válaszban végrehajtja a tervet, és az üzenetmező felett naprakészen tartja.",
        "Carry out this plan? The model works through it in order, and the plan stays above the message box while it does.": "Végrehajtja ezt a tervet? A modell sorban végigmegy rajta, és a terv közben az üzenetmező felett marad.",
        "Show the whole plan": "A teljes terv megjelenítése",
        "This chat has no plan.": "Ennek a csevegésnek nincs terve.",
        "Waiting for you to look at the plan…": "Várakozás, hogy megnézze a tervet…",
        "Ask it something back": "Visszakérdezés",
        "Your question for the model…": "Az Ön kérdése a modellhez…",
        "Keeping a plan": "Terv vezetése",
    }
)

# --- 1.6.0: background jobs, the helper panel, the subagent preamble ---
MESSAGES["A reply can hand a self-contained piece of work to a second model that runs on its own and reports back — several at once, which is what makes research fan out instead of queueing, and in the background, so the reply carries on and is told when the subagent is done. There are two kinds: explore, which reads and searches only, and general, which may also change things the chat itself may change. An agent chat's subagents run on its linked device instead, under the device's own limits."] = 'Egy válasz átadhat egy önálló munkát egy második modellnek, amely magában dolgozik és beszámol — több is egyszerre, ezért ágazik szét a kutatás, ahelyett hogy sorban állna; és a háttérben is, így a válasz folytatódik, és értesül, amikor az alügynök elkészült. Két fajta van: az explore, amely csak olvas és keres, és a general, amely azt is módosíthatja, amit maga a beszélgetés módosíthat. Az ügynök-beszélgetés alügynökei helyette a csatolt eszközön futnak, annak saját korlátai között.'
MESSAGES['%(job)s asks:'] = '%(job)s kérdezi:'
MESSAGES['Subagent'] = 'Alügynök'
MESSAGES['Close the subagent panel'] = 'Alügynök-panel bezárása'
MESSAGES['Open a subagent from the strip above the composer to follow it here.'] = 'Nyisson meg egy alügynököt az üzenetmező feletti sávból, hogy itt kövesse.'
MESSAGES['subagent'] = 'alügynök'
MESSAGES['Stop'] = 'Leállítás'
MESSAGES['A message to the subagent'] = 'Üzenet az alügynöknek'
MESSAGES['Message the subagent — it reads it at its next step; a finished one is started again with it'] = 'Írjon az alügynöknek — a következő lépésénél elolvassa; a befejezett ezzel újraindul'
MESSAGES['From the main agent'] = 'A főügynöktől'
MESSAGES['The task'] = 'A feladat'
MESSAGES['Working…'] = 'Dolgozik…'
MESSAGES['Background jobs'] = 'Háttérfeladatok'
MESSAGES['Running for %(time)s'] = 'Fut: %(time)s'
MESSAGES['Follow this subagent'] = 'Az alügynök követése'
MESSAGES['Follow this subagent and message it'] = 'Az alügynök követése és üzenet neki'
MESSAGES['Stop %(job)s'] = '%(job)s leállítása'
MESSAGES['Stop this job'] = 'A feladat leállítása'
MESSAGES['Scheduled run'] = 'Ütemezett futás'
MESSAGES['The device did not answer in time.'] = 'Az eszköz nem válaszolt időben.'
MESSAGES['Not done: %(error)s'] = 'Nem történt meg: %(error)s'
MESSAGES['That job is not here any more.'] = 'Ez a feladat már nincs itt.'
MESSAGES['Write something to send.'] = 'Írjon valamit az elküldéshez.'
MESSAGES["That subagent's conversation is gone, so it cannot be messaged."] = 'Az alügynök beszélgetése már nincs meg, így nem lehet neki írni.'
MESSAGES['running'] = 'fut'
MESSAGES['done'] = 'kész'
MESSAGES['lost'] = 'elveszett'

# The app's door (/api/v2) and its notifications.
MESSAGES['Read and write your chats, as the web interface does'] = 'A csevegéseid olvasása és írása, ahogy a webes felület teszi'
MESSAGES['A reply is waiting'] = 'Egy válasz vár'
MESSAGES['A reply is waiting for your answer.'] = 'Egy válasz a te válaszodra vár.'
MESSAGES['That push address cannot be used: it must be https and reachable from here.'] = 'Ez az értesítési cím nem használható: https-nek és innen elérhetőnek kell lennie.'

# Stopping a reply, and why the microphone did not open.
MESSAGES['Stopping…'] = 'Leállítás…'
MESSAGES['The reply could not be stopped. Try again.'] = 'A választ nem sikerült leállítani. Próbálja újra.'
MESSAGES["Microphone access was refused. Allow it for this site in the browser's address bar or site settings, then try again."] = 'A mikrofonhoz való hozzáférést elutasították. Engedélyezze ennél a webhelynél a böngésző címsorában vagy a webhely beállításaiban, majd próbálja újra.'
MESSAGES['No microphone was found. Connect one, or check that the system can see it, then try again.'] = 'Nem található mikrofon. Csatlakoztasson egyet, vagy ellenőrizze, hogy a rendszer látja-e, majd próbálja újra.'
MESSAGES['The microphone is in use by another application, or the system would not let the browser open it.'] = 'A mikrofont egy másik alkalmazás használja, vagy a rendszer nem engedte, hogy a böngésző megnyissa.'
MESSAGES['The microphone could not be opened (%(error)s).'] = 'A mikrofont nem sikerült megnyitni (%(error)s).'
MESSAGES['Move to folder'] = 'Áthelyezés mappába'
MESSAGES['Move'] = 'Áthelyezés'
MESSAGES['No folder'] = 'Nincs mappa'
MESSAGES['Order saved.'] = 'Sorrend mentve.'
MESSAGES['Move %(name)s: drag, or use the arrow keys'] = '%(name)s áthelyezése: húzza, vagy használja a nyílbillentyűket'
MESSAGES['Drag to put in order'] = 'Húzza a sorrendhez'
MESSAGES['That did not work.'] = 'Ez nem sikerült.'
MESSAGES['That file is not here any more.'] = 'Ez a fájl már nincs itt.'
MESSAGES['That is not a path.'] = 'Ez nem elérési út.'
MESSAGES['That did not work: %(reason)s'] = 'Ez nem sikerült: %(reason)s'
MESSAGES['Uploaded.'] = 'Feltöltve.'
MESSAGES['Nothing was uploaded.'] = 'Semmi sem lett feltöltve.'
MESSAGES['A folder needs a name without a slash.'] = 'A mappának perjel nélküli név kell.'
MESSAGES['Folder made.'] = 'Mappa létrehozva.'
MESSAGES['A name cannot be empty or hold a slash.'] = 'A név nem lehet üres, és nem tartalmazhat perjelet.'
MESSAGES['Moved.'] = 'Áthelyezve.'
MESSAGES['Moved to the trash.'] = 'A lomtárba került.'
MESSAGES['Restored.'] = 'Visszaállítva.'
MESSAGES['That version is the current one again.'] = 'Ez a változat ismét az aktuális.'
MESSAGES['This file changed since you opened it. Reload it, or save anyway.'] = 'A fájl megváltozott, mióta megnyitotta. Töltse be újra, vagy mentse mégis.'
MESSAGES['The files are back as they were.'] = 'A fájlok újra olyanok, mint voltak.'
MESSAGES['Nothing to put back.'] = 'Nincs mit visszaállítani.'
MESSAGES['No access'] = 'Nincs hozzáférés'
MESSAGES['Read only'] = 'Csak olvasás'
MESSAGES['Read and write'] = 'Olvasás és írás'
MESSAGES['Read, write and commit'] = 'Olvasás, írás és commit'
MESSAGES['That data group no longer exists.'] = 'Ez az adatcsoport már nem létezik.'
MESSAGES['What this chat may reach'] = 'Mihez férhet hozzá ez a csevegés'
MESSAGES['Tick what the chat may use, and how. Everything below a ticked folder comes with it unless you tick it differently. The chat never gets more than you have yourself, or more than its data group allows.'] = 'Jelölje be, mit használhat a csevegés, és hogyan. A bejelölt mappa alatt minden vele jár, hacsak másként nem jelöli. A csevegés soha nem kap többet, mint amennyi Önnek van, sem többet, mint amit az adatcsoportja enged.'
MESSAGES["Back to the data group's preset."] = 'Vissza az adatcsoport előbeállításához.'
MESSAGES['What a new chat in %(name)s starts with'] = 'Mivel indul egy új csevegés itt: %(name)s'
MESSAGES['A new chat in this data group may reach what is ticked here, until somebody changes it for their chat. Nothing ticked means everything its person has.'] = 'Az adatcsoport új csevegése ahhoz fér hozzá, ami itt be van jelölve, amíg valaki a saját csevegésénél meg nem változtatja. Ha semmi sincs bejelölve, mindenhez, amihez a gazdája hozzáfér.'
MESSAGES['The most any chat in %(name)s may reach'] = 'A legtöbb, amihez bármely csevegés hozzáférhet itt: %(name)s'
MESSAGES['A ceiling: no chat in this data group goes above what is ticked here, whatever it is granted. Nothing ticked means no ceiling.'] = 'Felső korlát: az adatcsoport egyik csevegése sem léphet túl azon, ami itt be van jelölve, bármit kap is. Ha semmi sincs bejelölve, nincs korlát.'
MESSAGES['Where you are'] = 'Hol van'
MESSAGES['All files'] = 'Minden fájl'
MESSAGES['Files'] = 'Fájlok'
MESSAGES['%(n)s B'] = '%(n)s B'
MESSAGES['%(n)s KB'] = '%(n)s KB'
MESSAGES['%(n)s MB'] = '%(n)s MB'
MESSAGES['This chat has not changed any file that is still as it left it.'] = 'Ez a csevegés nem módosított olyan fájlt, amely még úgy van, ahogy hagyta.'
MESSAGES['Undoing puts these files back as they were before this chat changed them. Each is a new version, so this can be undone too.'] = 'A visszavonás olyanra állítja vissza ezeket a fájlokat, amilyenek a csevegés módosítása előtt voltak. Mindegyik új változat lesz, így ez is visszavonható.'
MESSAGES['restored'] = 'visszaáll'
MESSAGES['moved to the trash'] = 'a lomtárba'
MESSAGES['changed since by someone else'] = 'azóta valaki más módosította'
MESSAGES['Undo these changes'] = 'Módosítások visszavonása'
MESSAGES['an older version'] = 'korábbi változat'
MESSAGES['Open in Files'] = 'Megnyitás a Fájlokban'
MESSAGES['Download'] = 'Letöltés'
MESSAGES['The page in %(name)s, sealed off from this application'] = 'A(z) %(name)s oldala, elzárva ettől az alkalmazástól'
MESSAGES['This file is too large to show here.'] = 'Ez a fájl túl nagy ahhoz, hogy itt megjelenjen.'
MESSAGES['This is not a text file, so it is not shown here.'] = 'Ez nem szövegfájl, ezért itt nem jelenik meg.'
MESSAGES['Contents of %(name)s'] = '%(name)s tartalma'
MESSAGES['Not here'] = 'Nincs itt'
MESSAGES['Back to all files'] = 'Vissza az összes fájlhoz'
MESSAGES['What should the folder be called?'] = 'Mi legyen a mappa neve?'
MESSAGES['Upload'] = 'Feltöltés'
MESSAGES['Trash'] = 'Lomtár'
MESSAGES['Folders'] = 'Mappák'
MESSAGES['Contents'] = 'Tartalom'
MESSAGES['Nothing here yet. Not even a hobbit hole.'] = 'Itt még nincs semmi. Még egy hobbitlyuk sem.'
MESSAGES['Size'] = 'Méret'
MESSAGES['Changed'] = 'Módosítva'
MESSAGES['Actions'] = 'Műveletek'
MESSAGES['read-only'] = 'csak olvasható'
MESSAGES['mount'] = 'csatolás'
MESSAGES['More for %(name)s'] = 'Továbbiak: %(name)s'
MESSAGES['Open'] = 'Megnyitás'
MESSAGES['New name'] = 'Új név'
MESSAGES['Rename'] = 'Átnevezés'
MESSAGES['Move “%(name)s” to the trash? It can be restored from there.'] = 'Áthelyezi a lomtárba: „%(name)s”? Onnan visszaállítható.'
MESSAGES['Move to the trash'] = 'Áthelyezés a lomtárba'
MESSAGES['The trash is empty.'] = 'A lomtár üres.'
MESSAGES["Undo this chat's changes"] = 'A csevegés módosításainak visszavonása'
MESSAGES['Versions'] = 'Változatok'
MESSAGES['by a chat'] = 'csevegésből'
MESSAGES['Make this version the current one? The current one stays in the list.'] = 'Legyen ez az aktuális változat? A mostani a listában marad.'
MESSAGES['Restore this version'] = 'Változat visszaállítása'
MESSAGES['current'] = 'aktuális'
MESSAGES['Give %(path)s a level of its own'] = 'Saját szint ennek: %(path)s'
MESSAGES['Show what is in %(path)s'] = 'A(z) %(path)s tartalmának mutatása'
MESSAGES['Passage: not listed or readable; what is ticked inside is reached by its full path.'] = 'Átjáró: nem listázható és nem olvasható; a benne bejelölt elemek csak a teljes útvonalukon érhetők el.'
MESSAGES['As above: %(level)s'] = 'Mint fent: %(level)s'
MESSAGES['Level for %(path)s'] = 'Szint ehhez: %(path)s'
MESSAGES['Access'] = 'Hozzáférés'
MESSAGES['Which rules'] = 'Melyik szabályok'
MESSAGES['Preset'] = 'Előbeállítás'
MESSAGES['Ceiling'] = 'Felső korlát'
MESSAGES["These are this chat's own grants."] = 'Ezek a csevegés saját jogosultságai.'
MESSAGES["This chat uses its data group's preset. Saving here gives it grants of its own."] = 'Ez a csevegés az adatcsoportja előbeállítását használja. Az itteni mentéssel saját jogosultságokat kap.'
MESSAGES['Another path'] = 'Másik elérési út'
MESSAGES['For a path not in the tree above.'] = 'Olyan útvonalhoz, amely nincs a fenti fában.'
MESSAGES['Level'] = 'Szint'
MESSAGES["Use the data group's preset"] = 'Az adatcsoport előbeállításának használata'
MESSAGES['Saving…'] = 'Mentés…'
MESSAGES['Not saved: the server could not be reached.'] = 'Nincs mentve: a szerver nem érhető el.'
MESSAGES['Changed meanwhile'] = 'Időközben módosult'
MESSAGES['Save anyway'] = 'Mentés mégis'
MESSAGES['Not saved yet'] = 'Még nincs mentve'
MESSAGES['What it may reach'] = 'Mihez fér hozzá'
MESSAGES['Undo its file changes'] = 'Fájlmódosításainak visszavonása'
MESSAGES['Files a chat may reach'] = 'Fájlok, amelyekhez egy csevegés hozzáférhet'
MESSAGES['The preset is what a new chat in this group may reach until its person changes it; the ceiling is the most any chat in it ever may.'] = 'Az előbeállítás az, amihez a csoport új csevegése hozzáfér, amíg a gazdája meg nem változtatja; a felső korlát a legtöbb, amihez bármely csevegése valaha hozzáférhet.'
MESSAGES['%(failed)s did not answer (%(reason)s), so %(answered)s answered instead.'] = '%(failed)s nem válaszolt (%(reason)s), ezért helyette %(answered)s válaszolt.'
MESSAGES['%(ms)s ms'] = '%(ms)s ms'
MESSAGES['%(name)s: balance read.'] = '%(name)s: egyenleg lekérdezve.'
MESSAGES['Add a fallback model'] = 'Tartalék modell hozzáadása'
MESSAGES['Add a fallback model…'] = 'Tartalék modell hozzáadása…'
MESSAGES['An admin key from the provider, used only to read what the account has spent. Never used for a reply; a reply never fails on it.'] = 'A szolgáltató adminisztrátori kulcsa, csak annak lekérdezésére, mennyit költött a fiók. Válaszhoz sosem használjuk, és egy válasz sosem hiúsul meg miatta.'
MESSAGES['Answering'] = 'Válaszol'
MESSAGES['Answering with an error'] = 'Hibával válaszol'
MESSAGES['As detected'] = 'Ahogy felismertük'
MESSAGES['As the provider reported it at %(when)s UTC.'] = 'Ahogy a szolgáltató jelentette, %(when)s UTC.'
MESSAGES['Balance at the provider'] = 'Egyenleg a szolgáltatónál'
MESSAGES['Billing key (optional)'] = 'Számlázási kulcs (nem kötelező)'
MESSAGES['Check balance'] = 'Egyenleg lekérdezése'
MESSAGES['Default currency'] = 'Alapértelmezett pénznem'
MESSAGES['Detect'] = 'Felismerés'
MESSAGES['Detected: no'] = 'Felismerve: nem'
MESSAGES['Detected: yes'] = 'Felismerve: igen'
MESSAGES['Fallback models'] = 'Tartalék modellek'
MESSAGES['Found:'] = 'Találat:'
MESSAGES['Loading a model'] = 'Modellt tölt be'
MESSAGES['No'] = 'Nem'
MESSAGES['Not checked yet'] = 'Még nincs ellenőrizve'
MESSAGES['Not detected'] = 'Nincs felismerve'
MESSAGES['Not read yet.'] = 'Még nincs lekérdezve.'
MESSAGES['Nothing at that address answered like a model server.'] = 'Ezen a címen semmi sem válaszolt modellszerverként.'
MESSAGES['Nothing reported.'] = 'Nincs jelentve semmi.'
MESSAGES['OpenAI-compatible (llama.cpp, llama-swap, vLLM, Ollama, LM Studio)'] = 'OpenAI-kompatibilis (llama.cpp, llama-swap, vLLM, Ollama, LM Studio)'
MESSAGES["OpenRouter's answer had no credits in it."] = 'Az OpenRouter válaszában nem volt kredit.'
MESSAGES['Spent at the provider, last 30 days'] = 'A szolgáltatónál elköltve az elmúlt 30 napban'
MESSAGES['The address could not be asked.'] = 'A címet nem sikerült lekérdezni.'
MESSAGES['The endpoint says %(n)s tokens (%(source)s). A number typed here wins over it; empty follows the endpoint.'] = 'A végpont szerint %(n)s token (%(source)s). Az ide írt szám felülírja; üresen a végpontot követi.'
MESSAGES['The key was refused for this.'] = 'A kulcsot ehhez elutasították.'
MESSAGES['The provider did not answer with a balance.'] = 'A szolgáltató nem egyenleggel válaszolt.'
MESSAGES["The provider's own figure. A reply's cost here is this instance's estimate from the model's prices, or the provider's when it reports one."] = 'A szolgáltató saját adata. Egy válasz költsége itt ennek a példánynak a modell árai alapján készült becslése, vagy a szolgáltatóé, ha jelenti.'
MESSAGES['This needs an admin key from the provider (the billing key).'] = 'Ehhez a szolgáltató adminisztrátori kulcsa kell (a számlázási kulcs).'
MESSAGES['This provider has no balance to read.'] = 'Ennél a szolgáltatónál nincs lekérdezhető egyenleg.'
MESSAGES['Time to answer the last check'] = 'A legutóbbi ellenőrzés válaszideje'
MESSAGES["Tried in order when this model's connection cannot be reached, times out or answers with a server error, before anything of the reply was written — never on Stop or on a refused request. A reply from a fallback says which model answered, and keeps its cost. Only models in the same data group are tried. None listed: a failed reply fails, as it always has."] = 'Sorban kipróbáljuk őket, ha a modell kapcsolata nem érhető el, túllépi az időt vagy szerverhibával válaszol, mielőtt a válaszból bármi megíródott volna — sosem Leállításkor vagy elutasított kérésnél. A tartalék modelltől érkező válasz megmondja, melyik modell válaszolt, és annak költségét viseli. Csak ugyanannak az adatcsoportnak a modelljeit próbáljuk. Ha nincs egy sem: a sikertelen válasz sikertelen marad, mint eddig.'
MESSAGES['Unreachable'] = 'Nem érhető el'
MESSAGES["What a new connection starts in, and what speech and picture prices are typed in. Each connection has its own currency for its models' prices (Connections). A reply keeps the currency it was priced in."] = 'Ezzel indul egy új kapcsolat, és ebben adjuk meg a beszéd és a képek árát. Minden kapcsolatnak saját pénzneme van a modelljei áraihoz (Kapcsolatok). Egy válasz megtartja a pénznemet, amelyben árazták.'
MESSAGES["What this connection's model prices are typed in, and what a reply on one of them costs in."] = 'Ebben adjuk meg a kapcsolat modelljeinek árát, és ebben kerül egy rajtuk írt válasz.'
MESSAGES['What this model can do. <strong>reasoning</strong> shows the thinking block, <strong>vision</strong> lets images be sent, and <strong>tools</strong> is whether a tool list may be sent at all — turn it on for a model that does not support tool calling and every one of its replies fails. <strong>embeddings</strong> is the odd one out: it says this is not a chat model at all, but one that turns text into vectors, and it is what <a href="/admin/extraction">Extraction</a> picks from.'] = 'Mire képes ez a modell. A <strong>reasoning</strong> megjeleníti a gondolkodási blokkot, a <strong>vision</strong> engedi képek küldését, a <strong>tools</strong> pedig azt, hogy egyáltalán küldhető-e eszközlista — ha bekapcsolja egy eszközhívást nem támogató modellnél, minden válasza meghiúsul. Az <strong>embeddings</strong> a kivétel: azt mondja, hogy ez nem csevegőmodell, hanem szöveget vektorrá alakító modell, és ezek közül választ a <a href="/admin/extraction">Kinyerés</a>.'
MESSAGES['Where the endpoint says (llama.cpp, Ollama, LM Studio, OpenRouter and others do), it is filled in on every refresh; what you choose here always wins.'] = 'Ahol a végpont megmondja (a llama.cpp, az Ollama, az LM Studio, az OpenRouter és mások igen), minden frissítéskor kitöltjük; amit itt választ, mindig felülírja.'
MESSAGES["With or without the trailing <code>/v1</code> — both are accepted. Empty takes the type's own address."] = 'A záró <code>/v1</code> résszel vagy anélkül — mindkettő elfogadott. Üresen a típus saját címét veszi.'
MESSAGES['Yes'] = 'Igen'
MESSAGES['loading %(model)s'] = '%(model)s betöltése'
MESSAGES['Invites'] = 'Meghívók'
MESSAGES['The search index'] = 'A keresési index'
MESSAGES['Files and chats are indexed as they change. A rebuild reads everything again — after changing the embedding model, or when a search misses something it should find.'] = 'A fájlok és csevegések változáskor indexelődnek. Az újraépítés mindent újraolvas — az embedding modell cseréje után, vagy ha a keresés nem talál meg valamit, amit kellene.'
MESSAGES['Waiting'] = 'Várakozik'
MESSAGES['Failed'] = 'Sikertelen'
MESSAGES['Pieces'] = 'Darabok'
MESSAGES['With a vector'] = 'Vektorral'
MESSAGES['The indexer is running.'] = 'Az indexelő fut.'
MESSAGES['The indexer is not running.'] = 'Az indexelő nem fut.'
MESSAGES['Search by meaning is not available on this server (sqlite-vec is not installed); keywords still work.'] = 'A jelentés szerinti keresés ezen a szerveren nem érhető el (a sqlite-vec nincs telepítve); a kulcsszavas keresés működik.'
MESSAGES['Last error: %(error)s'] = 'Utolsó hiba: %(error)s'
MESSAGES['The index could not be read.'] = 'Az indexet nem sikerült beolvasni.'
MESSAGES['Rebuild the index'] = 'Index újraépítése'
MESSAGES['Logo'] = 'Logó'
MESSAGES["Shown where the instance's name is: the sidebar, the sign-in page, the empty pages. A PNG, JPEG or WebP of at most 512 KB, square looks best. The themes stay as they are."] = 'Ott jelenik meg, ahol a példány neve: az oldalsávban, a bejelentkezési oldalon, az üres oldalakon. Legfeljebb 512 KB-os PNG, JPEG vagy WebP, lehetőleg négyzetes. A témák változatlanok maradnak.'
MESSAGES['The current logo'] = 'A jelenlegi logó'
MESSAGES['Logo image'] = 'Logókép'
MESSAGES['Use the LLeMbas mark'] = 'A LLeMbas jel használata'
MESSAGES['Python in the browser'] = 'Python a böngészőben'
MESSAGES['Offer the python tool in chats'] = 'A python eszköz felkínálása a csevegésekben'
MESSAGES["Code runs in the person's own browser (Pyodide), never on this server, with only the files the chat hands it, and only while a page of that chat is open."] = 'A kód az illető saját böngészőjében fut (Pyodide), soha nem ezen a szerveren, csak a csevegés által átadott fájlokkal, és csak amíg a csevegés egy oldala nyitva van.'
MESSAGES['Notifications when LLeMbas is closed'] = 'Értesítések, amikor a LLeMbas zárva van'
MESSAGES['Allow Web Push'] = 'Web Push engedélyezése'
MESSAGES["A browser's push goes through its maker's relay — Google's, Mozilla's or Apple's — so they learn that this server sent something, and when. What is sent says only that something is waiting, never what. Off, people still get notified while a LLeMbas page is open, and the apps are not affected."] = 'A böngésző push-értesítése a gyártó közvetítőjén megy át — Google, Mozilla vagy Apple —, így megtudják, hogy ez a szerver küldött valamit, és mikor. Az elküldött üzenet csak annyit mond, hogy valami vár, sosem azt, hogy mi. Kikapcsolva is kapnak értesítést, amíg egy LLeMbas-oldal nyitva van, és az alkalmazásokat ez nem érinti.'
MESSAGES['Nobody can sign up here on their own. Send a person an invite link: it works once, and stops working when it expires or is revoked.'] = 'Itt senki sem regisztrálhat magától. Küldjön meghívólinket: egyszer működik, és lejártakor vagy visszavonáskor megszűnik.'
MESSAGES['The invite link'] = 'A meghívólink'
MESSAGES['Copy it now: it is not shown again. Send it to the person it is for.'] = 'Másolja most: többé nem jelenik meg. Küldje el annak, akinek szól.'
MESSAGES['Copy'] = 'Másolás'
MESSAGES['New invite'] = 'Új meghívó'
MESSAGES['For one address (optional)'] = 'Egy címre (nem kötelező)'
MESSAGES['Then only that address can use it.'] = 'Ekkor csak ez a cím használhatja.'
MESSAGES['Joins as'] = 'Csatlakozik mint'
MESSAGES['Organisation administrator'] = 'Szervezeti adminisztrátor'
MESSAGES['An organisation administrator manages its folders and people, not the instance.'] = 'A szervezeti adminisztrátor a szervezet mappáit és tagjait kezeli, nem a példányt.'
MESSAGES['Expires after'] = 'Lejár'
MESSAGES['1 day'] = '1 nap'
MESSAGES['%(n)s days'] = '%(n)s nap'
MESSAGES['Make the link'] = 'Link létrehozása'
MESSAGES['Waiting to be used'] = 'Felhasználásra vár'
MESSAGES['Anyone with the link'] = 'Bárki, akinél a link van'
MESSAGES['Revoke this invite? Its link stops working at once.'] = 'Visszavonja ezt a meghívót? A linkje azonnal megszűnik működni.'
MESSAGES['Join %(name)s'] = 'Csatlakozás: %(name)s'
MESSAGES['You are invited to %(org)s.'] = 'Meghívást kapott ide: %(org)s.'
MESSAGES['Create my account'] = 'Fiókom létrehozása'
MESSAGES['Step 2 of 3: what this place is called. Next, a connection to your models.'] = '2. lépés a 3-ból: mi a hely neve. Utána egy kapcsolat a modelljeihez.'
MESSAGES['Organisation'] = 'Szervezet'
MESSAGES['Your team, your company, or your own name. People you invite join it.'] = 'A csapata, a cége vagy a saját neve. Akit meghív, ide csatlakozik.'
MESSAGES['What a device asked to sign in here is told it is signing in to. Empty is LLeMbas.'] = 'Ezt látja egy eszköz, amikor ide jelentkezik be. Üresen LLeMbas.'
MESSAGES['Next: a connection'] = 'Tovább: kapcsolat'
MESSAGES['Skip for now'] = 'Most kihagyom'
MESSAGES['Memory import'] = 'Memória importálása'
MESSAGES['Back to Memory'] = 'Vissza a Memóriához'
MESSAGES['Imported'] = 'Importálva'
MESSAGES['Nothing.'] = 'Semmi.'
MESSAGES['Left out'] = 'Kihagyva'
MESSAGES['Export, import, forget'] = 'Exportálás, importálás, felejtés'
MESSAGES['Export'] = 'Exportálás'
MESSAGES['Every data group'] = 'Minden adatcsoport'
MESSAGES['A file you can import here or on another LLeMbas.'] = 'Egy fájl, amelyet itt vagy egy másik LLeMbason importálhat.'
MESSAGES['Import'] = 'Importálás'
MESSAGES['Into which data group'] = 'Melyik adatcsoportba'
MESSAGES['The group of the same name'] = 'Az azonos nevű csoport'
MESSAGES['A memory export from LLeMbas 1.7 or later. What cannot be taken is listed, with the reason.'] = 'Memóriaexport a LLeMbas 1.7-es vagy újabb változatából. Ami nem vehető át, az indokkal együtt megjelenik.'
MESSAGES['Forget every memory in this data group? This cannot be undone; export first if you may want them.'] = 'Elfelejti az adatcsoport összes emlékét? Nem vonható vissza; ha még kellhetnek, előbb exportálja őket.'
MESSAGES['Forget all'] = 'Mindet elfelejteni'
MESSAGES['Every memory in that data group, at once.'] = 'Az adatcsoport összes emléke egyszerre.'
MESSAGES['The logo can be at most 512 KB.'] = 'A logó legfeljebb 512 KB lehet.'
MESSAGES['The logo must be a PNG, JPEG or WebP image.'] = 'A logónak PNG, JPEG vagy WebP képnek kell lennie.'
MESSAGES['Logo saved.'] = 'Logó mentve.'
MESSAGES['The LLeMbas mark is back.'] = 'Visszakerült a LLeMbas jel.'
MESSAGES['The index is being rebuilt.'] = 'Az index újraépítése folyamatban.'
MESSAGES['This invite link is not valid.'] = 'Ez a meghívólink érvénytelen.'
MESSAGES['This invite has already been used.'] = 'Ezt a meghívót már felhasználták.'
MESSAGES['This invite has expired.'] = 'Ez a meghívó lejárt.'
MESSAGES['This invite is for another email address.'] = 'Ez a meghívó egy másik e-mail-címre szól.'
MESSAGES['Only an administrator can invite.'] = 'Csak adminisztrátor hívhat meg.'
MESSAGES['That invite is not there any more.'] = 'Ez a meghívó már nincs meg.'
MESSAGES['Invite revoked.'] = 'Meghívó visszavonva.'
MESSAGES['That data group is not one of yours.'] = 'Ez az adatcsoport nem az Öné.'
MESSAGES['Forgotten.'] = 'Elfelejtve.'
MESSAGES['There was nothing to forget.'] = 'Nem volt mit elfelejteni.'
MESSAGES['Settings'] = 'Beállítások'
MESSAGES['Python is not switched on here.'] = 'A Python itt nincs bekapcsolva.'
MESSAGES['That file is too large to be a memory export.'] = 'Ez a fájl túl nagy ahhoz, hogy memóriaexport legyen.'
MESSAGES['That file is not an export: it is not JSON.'] = 'Ez a fájl nem export: nem JSON.'
MESSAGES['That file is not a LLeMbas export.'] = 'Ez a fájl nem LLeMbas-export.'
MESSAGES['That export is format version %(theirs)s; this server reads version %(ours)s.'] = 'Ez az export %(theirs)s. formátumverziójú; ez a szerver a(z) %(ours)s. verziót olvassa.'
MESSAGES["That is not a memory export; an administrator's export is imported elsewhere."] = 'Ez nem memóriaexport; az adminisztrátori exportot máshol kell importálni.'
MESSAGES['That export has no items.'] = 'Ebben az exportban nincsenek elemek.'
MESSAGES['not an item'] = 'nem elem'
MESSAGES['not a memory (%(type)s)'] = 'nem emlék (%(type)s)'
MESSAGES['already remembered'] = 'már megjegyezve'
MESSAGES['Go to'] = 'Ugrás'
MESSAGES['Go to a chat, a file, a model or a setting…'] = 'Ugrás egy csevegésre, fájlra, modellre vagy beállításra…'
MESSAGES['Commands…'] = 'Parancsok…'
MESSAGES['Something new is waiting for you.'] = 'Valami új vár Önre.'

# --- Import from 1.x and backups (2.0) ---
MESSAGES['%(count)s memories were left in the 1.x database; they come across only when asked for, into the account with the same email address.'] = '%(count)s emlék maradt az 1.x adatbázisban; csak kérésre jönnek át, az azonos e-mail-című fiókba.'
MESSAGES['%(count)s values'] = '%(count)s érték'
MESSAGES['%(field)s did not open with the passphrase'] = '%(field)s nem nyílt meg a jelmondattal'
MESSAGES['%(field)s was left out of the file (%(why)s)'] = '%(field)s hiányzik a fájlból (%(why)s)'
MESSAGES['%(n)s notes, reports, skills and documents'] = '%(n)s jegyzet, jelentés, készség és dokumentum'
MESSAGES['%(name)s in the backup does not match its manifest.'] = '%(name)s a mentésben nem egyezik a manifesztjével.'
MESSAGES['%(name)s in the backup failed its integrity check.'] = '%(name)s a mentésben nem ment át az integritásellenőrzésen.'
MESSAGES['%(path)s belongs to someone else; the import cannot write there.'] = '%(path)s valaki másé; az importálás nem írhat oda.'
MESSAGES['%d %B %Y, %H:%M UTC'] = '%Y. %B %d., %H:%M UTC'
MESSAGES['2.0 has no credits'] = 'a 2.0-ban nincsenek kreditek'
MESSAGES['A backup from the list'] = 'Egy mentés a listából'
MESSAGES["A backup is one file: both databases, the uploaded files, and a manifest with every file's size and checksum. Taken while the instance runs, without stopping anything."] = 'Egy mentés egyetlen fájl: mindkét adatbázis, a feltöltött fájlok és egy manifeszt minden fájl méretével és ellenőrzőösszegével. Működés közben készül, semmit sem állít le.'
MESSAGES['A restore is waiting: the backup of %(when)s (LLeMbas %(version)s). It is put in place when the service restarts; the data it replaces is kept in a pre-restore folder.'] = 'Visszaállítás vár: a(z) %(when)s mentés (LLeMbas %(version)s). A szolgáltatás újraindításakor kerül a helyére; az általa lecserélt adatok egy pre-restore mappában maradnak.'
MESSAGES['Also bring memories across'] = 'Az emlékeket is hozza át'
MESSAGES["An administrator's export; a memory export is imported under Settings → Memory."] = 'Adminisztrátori export; a memóriaexportot a Beállítások → Memória alatt lehet importálni.'
MESSAGES['And the newest of each of the last this many weeks. Both 0 keeps every backup.'] = 'És az utolsó ennyi hét mindegyikének legújabbját. Ha mindkettő 0, minden mentés megmarad.'
MESSAGES['Back to Import'] = 'Vissza az importáláshoz'
MESSAGES['Back up every day'] = 'Mentés minden nap'
MESSAGES['Back up now'] = 'Mentés most'
MESSAGES['Backed up: %(name)s'] = 'Elmentve: %(name)s'
MESSAGES['Backups'] = 'Mentések'
MESSAGES['Backups go to <code>%(dir)s</code> (set by <code>LEMBAS_BACKUP_DIR</code>).'] = 'A mentések ide kerülnek: <code>%(dir)s</code> (a <code>LEMBAS_BACKUP_DIR</code> állítja).'
MESSAGES['Cancel the restore'] = 'Visszaállítás megszakítása'
MESSAGES["Chats, attachments, connections and models are not imported from the 1.x database. Connections and models come from an administrator's export file."] = 'A csevegések, mellékletek, kapcsolatok és modellek nem jönnek át az 1.x adatbázisból. A kapcsolatok és modellek egy adminisztrátori exportfájlból jönnek.'
MESSAGES['Check and stage'] = 'Ellenőrzés és előkészítés'
MESSAGES['Choose a backup, or upload one.'] = 'Válasszon egy mentést, vagy töltsön fel egyet.'
MESSAGES['Custom tool'] = 'Egyéni eszköz'
MESSAGES['Days to keep'] = 'Megtartott napok'
MESSAGES['Delete this backup? It cannot be brought back.'] = 'Törli ezt a mentést? Nem hozható vissza.'
MESSAGES['Deleted.'] = 'Törölve.'
MESSAGES['Document'] = 'Dokumentum'
MESSAGES['Every 1.x account, a folder each'] = 'Minden 1.x fiók, mindegyik saját mappában'
MESSAGES['Export file'] = 'Exportfájl'
MESSAGES['From an export file'] = 'Exportfájlból'
MESSAGES['From the 1.x database'] = 'Az 1.x adatbázisból'
MESSAGES['Image workflow'] = 'Képfolyamat'
MESSAGES['Import the file'] = 'Fájl importálása'
MESSAGES['Import the library'] = 'Könyvtár importálása'
MESSAGES['Imported skills are files, not live skills yet: move one into <code>/skills/</code> or your own <code>skills/</code> folder to use it.'] = 'Az importált készségek egyelőre fájlok, nem élő készségek: a használathoz helyezzen át egyet a <code>/skills/</code> vagy a saját <code>skills/</code> mappájába.'
MESSAGES["In the server's time."] = 'A szerver idejében.'
MESSAGES['Into the 2.0 account with the same email address only, as memories rather than files.'] = 'Csak az azonos e-mail-című 2.0 fiókba, emlékként, nem fájlként.'
MESSAGES['It failed: %(error)s'] = 'Nem sikerült: %(error)s'
MESSAGES['Its passphrase (optional)'] = 'A jelmondata (nem kötelező)'
MESSAGES['Key'] = 'Kulcs'
MESSAGES['Keys to enter again'] = 'Újra megadandó kulcsok'
MESSAGES['LLeMbas 2.0 started on a new database. What you want to keep from 1.x comes across here, by hand: the library from the old database, and the connections, models and services from an export file made on 1.7.'] = 'A LLeMbas 2.0 új adatbázissal indult. Amit az 1.x-ből meg szeretne tartani, itt hozza át kézzel: a könyvtárat a régi adatbázisból, a kapcsolatokat, modelleket és szolgáltatásokat pedig egy 1.7-en készült exportfájlból.'
MESSAGES['Last run: %(day)s.'] = 'Legutóbb: %(day)s.'
MESSAGES['MCP server'] = 'MCP-szerver'
MESSAGES['None yet.'] = 'Még nincs.'
MESSAGES['None: upload one instead'] = 'Egyik sem: inkább feltöltök egyet'
MESSAGES['Note'] = 'Jegyzet'
MESSAGES['Notes, reports, skills and knowledge from <code>lembas.db.old</code> become files in the home folder of the person you choose, under <code>Imported/</code>, private to them. The old file is only read. Running it again skips what is already there.'] = 'A <code>lembas.db.old</code> jegyzetei, jelentései, készségei és tudásanyaga fájlok lesznek a kiválasztott személy saját mappájában, az <code>Imported/</code> alatt, és csak ő látja őket. A régi fájlt csak olvassa. Újrafuttatáskor kihagyja, ami már megvan.'
MESSAGES['Only the library of (optional)'] = 'Csak ennek a könyvtára (nem kötelező)'
MESSAGES['Or a backup file'] = 'Vagy egy mentésfájl'
MESSAGES['Passphrase'] = 'Jelmondat'
MESSAGES['Passphrase for the secret key'] = 'Jelmondat a titkos kulcshoz'
MESSAGES['Passphrase for the secret key (optional)'] = 'Jelmondat a titkos kulcshoz (nem kötelező)'
MESSAGES['Report'] = 'Jelentés'
MESSAGES['Schedule'] = 'Ütemezés'
MESSAGES['Scheduled backups carry the secret key under this passphrase. Empty leaves it out. Keep the passphrase somewhere other than this server.'] = 'Az ütemezett mentések e jelmondat alatt tartalmazzák a titkos kulcsot. Üresen kimarad. A jelmondatot ne ezen a szerveren tárolja.'
MESSAGES['Skill'] = 'Készség'
MESSAGES['Stage this backup? At the next restart it replaces everything here.'] = 'Előkészíti ezt a mentést? A következő újraindításkor mindent lecserél itt.'
MESSAGES['That account is not here.'] = 'Ez a fiók nincs itt.'
MESSAGES['That backup is format version %(theirs)s; this server reads version %(ours)s.'] = 'Ez a mentés %(theirs)s formátumverziójú; ez a szerver a(z) %(ours)s verziót olvassa.'
MESSAGES['That backup is from LLeMbas %(theirs)s; only a backup from %(major)s.x can be restored here.'] = 'Ez a mentés a LLeMbas %(theirs)s verziójából való; itt csak %(major)s.x mentés állítható vissza.'
MESSAGES['That backup is not there any more.'] = 'Ez a mentés már nincs meg.'
MESSAGES['That file carries no encrypted keys.'] = 'Ebben a fájlban nincsenek titkosított kulcsok.'
MESSAGES['That file is not a LLeMbas 1.x database.'] = 'Ez a fájl nem LLeMbas 1.x adatbázis.'
MESSAGES['That file is not a LLeMbas backup.'] = 'Ez a fájl nem LLeMbas-mentés.'
MESSAGES["That file is too large to be an administrator's export."] = 'Ez a fájl túl nagy egy adminisztrátori exporthoz.'
MESSAGES["That is not an administrator's export; memories are imported under Settings."] = 'Ez nem adminisztrátori export; az emlékeket a Beállítások alatt lehet importálni.'
MESSAGES['The 1.x database could not be read: %(error)s'] = 'Az 1.x adatbázist nem sikerült beolvasni: %(error)s'
MESSAGES['The 1.x database has no account %(email)s.'] = 'Az 1.x adatbázisban nincs %(email)s fiók.'
MESSAGES["The backup carries its secret key, but no passphrase was given: stored keys will open only if this instance's secret key is the one the backup was taken under."] = 'A mentés tartalmazza a titkos kulcsát, de nem adott meg jelmondatot: a tárolt kulcsok csak akkor nyílnak meg, ha ennek a példánynak ugyanaz a titkos kulcsa, mint amellyel a mentés készült.'
MESSAGES["The backup does not carry its secret key: stored keys will open only if this instance's secret key is the one the backup was taken under."] = 'A mentés nem tartalmazza a titkos kulcsát: a tárolt kulcsok csak akkor nyílnak meg, ha ennek a példánynak ugyanaz a titkos kulcsa, mint amellyel a mentés készült.'
MESSAGES['The backup failed: %(error)s'] = 'A mentés nem sikerült: %(error)s'
MESSAGES['The backup has no database in it.'] = 'A mentésben nincs adatbázis.'
MESSAGES['The backup holds a file its manifest does not name: %(name)s'] = 'A mentés olyan fájlt tartalmaz, amelyet a manifesztje nem nevez meg: %(name)s'
MESSAGES['The backup is checked and staged. It is put in place when the service restarts.'] = 'A mentés ellenőrizve és előkészítve. A szolgáltatás újraindításakor kerül a helyére.'
MESSAGES["The backup is checked first: its manifest, every file's checksum, both databases' integrity, and that it is from this major version. Then it waits until the service restarts, and the data it replaces is moved aside, not deleted."] = 'A mentést először ellenőrzi: a manifesztet, minden fájl ellenőrzőösszegét, mindkét adatbázis integritását, és hogy ebből a főverzióból való-e. Utána megvárja a szolgáltatás újraindítását, a lecserélt adatokat pedig félreteszi, nem törli.'
MESSAGES['The backup is missing files its manifest names: %(names)s'] = 'A mentésből hiányoznak a manifesztjében megnevezett fájlok: %(names)s'
MESSAGES["The backup's manifest is damaged."] = 'A mentés manifesztje sérült.'
MESSAGES['The database in the backup is not a 2.x database.'] = 'A mentésben lévő adatbázis nem 2.x adatbázis.'
MESSAGES['The file 1.7 writes under Admin → Updates → Export the configuration: connections and their models, data groups, speech, web search, image generation, custom tools and MCP servers. Anything 2.0 has no place for is listed, with the reason.'] = 'A fájl, amelyet az 1.7 az Adminisztráció → Frissítések → Konfiguráció exportálása alatt ír: kapcsolatok és modelljeik, adatcsoportok, beszéd, webes keresés, képgenerálás, egyéni eszközök és MCP-szerverek. Aminek a 2.0-ban nincs helye, az indoklással együtt megjelenik.'
MESSAGES['The newest backup of each of the last this many days.'] = 'Az utolsó ennyi nap mindegyikének legújabb mentése.'
MESSAGES["The one chosen at export, if the file's keys were encrypted. Without one, the keys were left out and are listed to be entered again."] = 'Az exportáláskor választott, ha a fájl kulcsai titkosítva lettek. Nélküle a kulcsok kimaradtak, és újbóli megadásra listázódnak.'
MESSAGES['The staged restore is cancelled.'] = 'Az előkészített visszaállítás megszakítva.'
MESSAGES['The time must be HH:MM, for example 03:00.'] = 'Az időnek ÓÓ:PP alakúnak kell lennie, például 03:00.'
MESSAGES['There is no 1.x database here (lembas.db.old) to import from.'] = 'Itt nincs 1.x adatbázis (lembas.db.old), amelyből importálni lehetne.'
MESSAGES['There is no <code>lembas.db.old</code> in the data directory. The update to 2.0 leaves the 1.x database there under that name; a new installation has none.'] = 'Az adatkönyvtárban nincs <code>lembas.db.old</code>. A 2.0-ra frissítés ezen a néven ott hagyja az 1.x adatbázist; egy új telepítésnek nincs ilyen.'
MESSAGES["They go into this person's organisation, and only this person can see them until they share them."] = 'Ennek a személynek a szervezetébe kerülnek, és csak ő látja őket, amíg meg nem osztja.'
MESSAGES['This backup is zstd-compressed and the zstandard module is not installed here.'] = 'Ez a mentés zstd-vel tömörített, és a zstandard modul itt nincs telepítve.'
MESSAGES["This file's keys are encrypted: enter the passphrase it was exported with."] = 'A fájl kulcsai titkosítottak: adja meg a jelmondatot, amellyel exportálták.'
MESSAGES['This instance runs on a temporary secret key, so no backup carries one.'] = 'Ez a példány ideiglenes titkos kulccsal fut, ezért egyik mentés sem tartalmaz ilyet.'
MESSAGES['Weeks to keep'] = 'Megtartott hetek'
MESSAGES["When the backup carries its secret key, the stored keys are re-encrypted for this instance. Without it, they open only if this instance's secret key is the one the backup was taken under."] = 'Ha a mentés tartalmazza a titkos kulcsát, a tárolt kulcsok ehhez a példányhoz újra titkosítódnak. Nélküle csak akkor nyílnak meg, ha ennek a példánynak ugyanaz a titkos kulcsa, mint amellyel a mentés készült.'
MESSAGES['Whose files they become'] = 'Kié lesznek a fájlok'
MESSAGES["With more than one account, each one's files go into a folder named after it."] = 'Több fiók esetén mindegyik fájljai egy róla elnevezett mappába kerülnek.'
MESSAGES["With one, the secret key goes into the backup, encrypted, and a restore on another machine can read the stored keys. Empty uses the schedule's passphrase, if one is set."] = 'Ezzel a titkos kulcs titkosítva bekerül a mentésbe, és egy másik gépen végzett visszaállítás is olvassa a tárolt kulcsokat. Üresen az ütemezés jelmondatát használja, ha van ilyen.'
MESSAGES['Worth knowing'] = 'Jó tudni'
MESSAGES['Wrong passphrase for the secret key in this backup.'] = 'Hibás jelmondat a mentés titkos kulcsához.'
MESSAGES["Wrong passphrase, or the file's encryption is damaged."] = 'Hibás jelmondat, vagy a fájl titkosítása sérült.'
MESSAGES['a connection with the provider name %(provider)s is already here'] = 'már van kapcsolat %(provider)s szolgáltatónévvel'
MESSAGES['a data group of that name is already here'] = 'már van ilyen nevű adatcsoport'
MESSAGES['already here'] = 'már megvan'
MESSAGES['already imported'] = 'már importálva'
MESSAGES['as %(type)s'] = 'mint %(type)s'
MESSAGES['capabilities as set by hand'] = 'kézzel beállított képességek'
MESSAGES['it could not be saved: %(error)s'] = 'nem sikerült menteni: %(error)s'
MESSAGES['it failed in 1.x'] = 'az 1.x-ben nem sikerült'
MESSAGES['it has no model id'] = 'nincs modellazonosítója'
MESSAGES['it has no name'] = 'nincs neve'
MESSAGES['it has no name or no http(s) address'] = 'nincs neve vagy http(s)-címe'
MESSAGES['its connection was not imported'] = 'a kapcsolatát nem importálta'
MESSAGES["its name cannot be a skill's name"] = 'a neve nem lehet készség neve'
MESSAGES['its prices were credits, which 2.0 does not have'] = 'az árai kreditben voltak, ami a 2.0-ban nincs'
MESSAGES['neither the original file nor any extracted text is left'] = 'sem az eredeti fájl, sem kinyert szöveg nem maradt'
MESSAGES['no account with that email address here (%(count)s memories)'] = 'itt nincs ilyen e-mail-című fiók (%(count)s emlék)'
MESSAGES['no place here for: %(keys)s'] = 'itt nincs helye ezeknek: %(keys)s'
MESSAGES['not a server this release can use'] = 'nem olyan szerver, amelyet ez a verzió használni tud'
MESSAGES['not a tool this release can use'] = 'nem olyan eszköz, amelyet ez a verzió használni tud'
MESSAGES['not a workflow this release can use'] = 'nem olyan folyamat, amelyet ez a verzió használni tud'
MESSAGES["the default group is this instance's own"] = 'az alapértelmezett csoport ennek a példánynak a sajátja'
MESSAGES['this release does not know what that is'] = 'ez a verzió nem tudja, mi ez'
MESSAGES['this release has no such settings'] = 'ennek a verziónak nincsenek ilyen beállításai'
MESSAGES['unknown kind %(kind)s'] = 'ismeretlen fajta: %(kind)s'
MESSAGES['user groups not here: %(names)s'] = 'itt nem létező felhasználói csoportok: %(names)s'
MESSAGES['with %(count)s earlier versions'] = '%(count)s korábbi verzióval'
# --- 2.0: files, memory and money in place of the library and credits ---------
MESSAGES["Its models read only this group's memories, and a chat started on one of them stays in it. Moving a connection does not move any data: it starts reading the other group."] = 'Modelljei csak ennek a csoportnak a memóriáit olvassák, és az egyikükkel indított csevegés ebben a csoportban marad. Egy kapcsolat áthelyezése nem helyez át adatot: egyszerűen a másik csoportot kezdi olvasni.'
MESSAGES["A subagent cannot ask anybody anything, so nothing in its chat can stop for approval. It therefore gets only what this chat could already do <em>without</em> asking: it reads and searches files and the web, and the general kind writes what the chat may write. It cannot send subagents of its own; it can message the main agent, and be messaged, while it works. <strong>%(mode)s</strong> is not inherited: a subagent's task text can have come from a page it read."] = 'Az alügynök senkitől nem kérdezhet semmit, így a beszélgetésében semmi nem állhat meg jóváhagyásra. Ezért csak azt kapja, amit ez a beszélgetés már kérdezés <em>nélkül</em> is megtehetett: olvas és keres a fájlokban és a weben, a general fajta pedig írja, amit a beszélgetés írhat. Saját alügynököket nem küldhet; munka közben írhat a főügynöknek, és az is neki. A(z) <strong>%(mode)s</strong> mód nem öröklődik: az alügynök feladatának szövege egy általa olvasott oldalról is származhat.'
MESSAGES["A data group keeps one provider's models away from the data another provider's models have been given. Every connection is in one group. Its models read only that group's memories and personalities, and a chat stays in the group it was started in."] = 'Az adatcsoport távol tartja az egyik szolgáltató modelljeit azoktól az adatoktól, amelyeket egy másik szolgáltató modelljei kaptak. Minden kapcsolat egy csoportban van. Modelljei csak ennek a csoportnak a memóriáit és személyiségeit olvassák, és a csevegés abban a csoportban marad, amelyben elindították.'
MESSAGES['Prices'] = 'Árak'
MESSAGES['API only switches off chats, agent chats, scheduled tasks and the MCP server; the API, device sign-in, Settings and Admin keep working.'] = 'A Csak API kikapcsolja a csevegéseket, az ügynök-csevegéseket, az ütemezett feladatokat és az MCP-szervert; az API, az eszközök bejelentkeztetése, a Beállítások és az Adminisztráció továbbra is működik.'
MESSAGES['Several tools can be called in one round, so this is not a count of tools. Leave room for at least two: <code>search</code> finds a passage and <code>read</code> reads the file around it, so a ceiling of one leaves files searchable and not readable. <code>0</code> means no ceiling, which is how an agent chat already works — those are bounded under <a href="/admin/agents">Agents</a> by time and tokens instead.'] = 'Egy körben több eszköz is meghívható, így ez nem az eszközök száma. Hagyjon helyet legalább kettőnek: a <code>search</code> megtalál egy részletet, a <code>read</code> pedig beolvassa körülötte a fájlt, így az egyes korlát mellett a fájlokban lehet keresni, de olvasni nem. A <code>0</code> korlátlant jelent – az ügynök-csevegések már így működnek, őket az <a href="/admin/agents">Ügynökök</a> alatt idő és tokenek korlátozzák.'
MESSAGES['A temporary chat is not listed in the sidebar, may read files and memories but cannot change anything — no files, memories, skills or schedules — and is deleted when its time is up. Keep this chat turns one into an ordinary chat.'] = 'Az ideiglenes csevegés nem jelenik meg az oldalsávban, olvashatja a fájlokat és a memóriát, de semmit sem változtathat meg – se fájlt, se memóriát, se készséget, se ütemezést –, és az ideje lejártával törlődik. A Csevegés megtartása hagyományos csevegéssé alakítja.'
MESSAGES['%d %B %Y'] = '%Y. %B %-d.'
MESSAGES["What a reply on this model costs, in %(currency)s. Per million tokens, except per reply. Each reply's cost is worked out when it is written and kept with it, so a new price does not change old replies. Leave everything empty to make it free — a local model, say."] = 'Mennyibe kerül egy válasz ezen a modellen %(currency)s pénznemben. Millió tokenenként, kivéve a válaszonkénti árat. Minden válasz költsége a megírásakor számolódik ki, és vele együtt tárolódik, így egy új ár nem változtatja meg a régi válaszokat. Ha mindent üresen hagy, a modell ingyenes — például egy helyi modell.'
MESSAGES['Delete %(email)s? Their chats and folders go with them.'] = 'Törli a(z) %(email)s fiókot? A csevegései és mappái is vele együtt törlődnek.'
MESSAGES['Their chats and folders go too.'] = 'A csevegései és mappái is törlődnek.'
MESSAGES['Tools, skills, prompt, sampling'] = 'Eszközök, készségek, prompt, mintavétel'
MESSAGES['Not listed in the sidebar. It may read your files but saves nothing, and is deleted %(after)s.'] = 'Nem jelenik meg az oldalsávban. Olvashatja a fájljait, de semmit sem ment, és törlődik, %(after)s.'
MESSAGES['This instance serves the API only; chats and scheduled tasks are switched off.'] = 'Ez a példány csak az API-t szolgálja ki; a csevegések és az ütemezett feladatok ki vannak kapcsolva.'
MESSAGES['Short facts, shown to every model you talk to on every turn — so they are few and short on purpose. Anything longer belongs in a file. Nothing here is shared with anyone else, ever.'] = 'Rövid tények, amelyeket minden modell, amellyel beszél, minden fordulóban lát – ezért szándékosan kevés és rövid. Ami hosszabb, az egy fájlba való. Semmit sem osztunk meg innen senkivel, soha.'
MESSAGES['The LLeMbas CLI on your machines, signed in as you. Each uses your models, your memory and your usage, and an agent chat here runs on one of them — under its own limits — while it is linked.'] = 'A gépein futó, az Ön nevében bejelentkezett LLeMbas CLI. Mindegyik az Ön modelljeit, memóriáját és keretét használja, és egy itteni ügynök-csevegés valamelyikükön fut – annak saját korlátai között –, amíg össze van kapcsolva.'
MESSAGES["A model reads only the memories of the data group its connection is in, and a chat stays in the group it was started in. Two providers in different groups never see each other's."] = 'A modell csak annak az adatcsoportnak a memóriáit olvassa, amelyben a kapcsolata van, és a csevegés abban a csoportban marad, amelyben elindították. Két, különböző csoportban lévő szolgáltató soha nem látja egymás adatait.'
MESSAGES['Both of the above, and your schedules. Kept: your account, password, settings, groups, usage, and your files, which you delete from the file tree.'] = 'A fenti kettő, valamint ütemezései. Megmarad: a fiókja, jelszava, beállításai, csoportjai, felhasználása és a fájljai, amelyeket a fájlfában törölhet.'
MESSAGES['Read and write your memory'] = 'A memória olvasása és írása'
MESSAGES['Keep memories and skills of their own.'] = 'Saját memóriák és készségek tartása.'
MESSAGES['Keep memories and skills of your own.'] = 'Saját memóriák és készségek tartása.'
MESSAGES['Working with files'] = 'Fájlkezelés'
MESSAGES['Running Python'] = 'Python futtatása'
MESSAGES['Recalling earlier results'] = 'Korábbi eredmények előhívása'
# --- Pyodide by download, apps beside devices (2.0) ---
MESSAGES['Pyodide %(version)s'] = 'Pyodide %(version)s'
MESSAGES['Downloading Pyodide'] = 'A Pyodide letöltése'
MESSAGES['Downloading: %(done)s of %(total)s'] = 'Letöltés: %(done)s / %(total)s'
MESSAGES['On this server: %(count)s files, %(size)s, each checked against its pinned SHA-256.'] = 'Ezen a szerveren: %(count)s fájl, %(size)s, mindegyik a rögzített SHA-256 alapján ellenőrizve.'
MESSAGES["Not on this server. Downloading fetches %(count)s files (%(size)s) once, from the Pyodide release's own address, and refuses them unless each matches the SHA-256 pinned in this version of LLeMbas. Nothing is loaded from anywhere else afterwards."] = 'Nincs ezen a szerveren. A letöltés egyszer lehoz %(count)s fájlt (%(size)s) a Pyodide kiadás saját címéről, és elutasítja őket, ha bármelyik nem egyezik a LLeMbas ezen verziójában rögzített SHA-256-tal. Utána semmi sem töltődik be máshonnan.'
MESSAGES['The last download was refused: %(why)s'] = 'A legutóbbi letöltés elutasítva: %(why)s'
MESSAGES['Remove Pyodide?'] = 'Eltávolítja a Pyodide-ot?'
MESSAGES['The python tool is switched off, and its files are deleted from this server. It can be downloaded again.'] = 'A python eszköz kikapcsol, és a fájljai törlődnek erről a szerverről. Újra letölthető.'
MESSAGES['Download Pyodide'] = 'Pyodide letöltése'
MESSAGES['Pyodide is not on this server yet, so there is nothing to switch on.'] = 'A Pyodide még nincs ezen a szerveren, így nincs mit bekapcsolni.'
MESSAGES['app'] = 'alkalmazás'
MESSAGES['Its agent may'] = 'Az ügynöke ezt teheti'
MESSAGES['Apps'] = 'Alkalmazások'
MESSAGES['Sign this app out?'] = 'Kijelentkezteti ezt az alkalmazást?'
MESSAGES['Pyodide is already on this server.'] = 'A Pyodide már ezen a szerveren van.'
MESSAGES['Downloading Pyodide.'] = 'A Pyodide letöltése folyamatban.'
MESSAGES['There is no Pyodide on this server to remove.'] = 'Ezen a szerveren nincs eltávolítható Pyodide.'
MESSAGES['Pyodide removed, and the python tool switched off.'] = 'A Pyodide eltávolítva, a python eszköz kikapcsolva.'
MESSAGES['The download was answered with %(status)s.'] = 'A letöltésre ez a válasz érkezett: %(status)s.'
MESSAGES['%(name)s is larger than its pinned size.'] = '%(name)s nagyobb a rögzített méreténél.'
MESSAGES['%(name)s is not its pinned size.'] = '%(name)s mérete nem a rögzített méret.'
MESSAGES['%(name)s does not match its pinned SHA-256.'] = '%(name)s nem egyezik a rögzített SHA-256-tal.'
MESSAGES['The download failed: %(why)s'] = 'A letöltés nem sikerült: %(why)s'
MESSAGES['LLeMbas %(label)s, a new major version, is out. It is not offered here: moving to a new major version is done by hand.'] = 'Megjelent a LLeMbas %(label)s, egy új főverzió. Itt nem kínáljuk fel: új főverzióra kézzel kell átállni.'
MESSAGES['The update helper on this host was installed by an older release and does not keep to one major version: it would install a new major version as soon as one is out. Re-run the installer with <code>INSTALL_UPDATE_HELPER=1</code> to replace it.'] = 'A gépen lévő frissítési segédet egy régebbi kiadás telepítette, és nem marad egy főverziónál: egy új főverziót azonnal telepítene, amint megjelenik. Cserélje le a telepítő újbóli futtatásával, <code>INSTALL_UPDATE_HELPER=1</code> beállítással.'
MESSAGES['The update helper on this host would install %(label)s, a new major version. Re-run the installer with INSTALL_UPDATE_HELPER=1 to replace it; nothing was requested.'] = 'A gépen lévő frissítési segéd a(z) %(label)s új főverziót telepítené. Cserélje le a telepítő újbóli futtatásával, INSTALL_UPDATE_HELPER=1 beállítással; semmit sem kértünk.'

# The explorer in the whole window, new files, and Run (2.0.0-beta.2).
MESSAGES['A file needs a name without a slash.'] = 'Egy fájlnak perjel nélküli név kell.'
MESSAGES['Back to the current one'] = 'Vissza a jelenlegihez'
MESSAGES['Back to your files'] = 'Vissza a fájljaihoz'
MESSAGES['Failed after %(s)s s'] = '%(s)s mp után hibával leállt'
MESSAGES['Finished in %(s)s s'] = 'Kész %(s)s mp alatt'
MESSAGES['Home'] = 'Kezdőlap'
MESSAGES['Make a file or a folder above, or drop files here to upload them.'] = 'Hozzon létre fent egy fájlt vagy mappát, vagy húzzon ide fájlokat a feltöltéshez.'
MESSAGES['New file'] = 'Új fájl'
MESSAGES['Run'] = 'Futtatás'
MESSAGES['Run %(name)s with Python in this browser'] = '%(name)s futtatása Pythonnal ebben a böngészőben'
MESSAGES['Run with Python (Pyodide), in this browser'] = 'Futtatás Pythonnal (Pyodide), ebben a böngészőben'
MESSAGES['Running…'] = 'Fut…'
MESSAGES['Starting Python… (the first run downloads it)'] = 'A Python indul… (az első futtatás letölti)'
MESSAGES['Stopped'] = 'Leállítva'
MESSAGES['There is already something called %(name)s here.'] = 'Már van itt valami %(name)s néven.'
MESSAGES['What should the file be called? With its extension, such as notes.md.'] = 'Mi legyen a fájl neve? Kiterjesztéssel együtt, például notes.md.'
MESSAGES['folder'] = 'mappa'

# One way to say what an action did, and confirmations (2.0.0-beta.3).
MESSAGES['Not saved'] = 'Nincs mentve'
MESSAGES['Remove the uploaded logo and show the LLeMbas mark again?'] = 'Eltávolítja a feltöltött logót, és újra a LLeMbas jelet mutatja?'
MESSAGES['Remove this model’s image? It gets its generated badge again.'] = 'Eltávolítja a modell képét? Újra a generált jelvényét kapja.'

# Teams: subagents that work together (2.0.0-beta.5, harness spec 3.2.0).
MESSAGES['Stop %(name)s'] = '%(name)s leállítása'
MESSAGES['Stop %(name)s and the members under it? They leave the team.'] = 'Leállítja %(name)s tagot és az alatta lévőket? Kilépnek a csapatból.'
MESSAGES['Room'] = 'Szoba'
MESSAGES['report'] = 'jelentés'
MESSAGES['Nothing has been said in the room yet.'] = 'A szobában még senki nem mondott semmit.'
MESSAGES['That member is not on the team.'] = 'Ez a tag nincs a csapatban.'
MESSAGES["You may not change the team's size."] = 'Ön nem módosíthatja a csapat méretét.'
MESSAGES['Team size for new chats saved.'] = 'Az új csevegések csapatmérete elmentve.'
MESSAGES['working'] = 'dolgozik'
# The activity panel: context, outputs, background tasks and the team's room.
MESSAGES['Outputs'] = 'Kimenetek'
MESSAGES['No files written in this chat yet.'] = 'Ebben a csevegésben még nem íródott fájl.'
MESSAGES['Background tasks'] = 'Háttérfeladatok'
MESSAGES['Not measured.'] = 'Nincs mérve.'
MESSAGES['%(percent)s%% used'] = '%(percent)s%% foglalt'
MESSAGES['%(tokens)s tokens'] = '%(tokens)s token'
MESSAGES['window unknown'] = 'az ablak ismeretlen'
MESSAGES['%(percent)s%% of the context window used'] = 'A kontextusablak %(percent)s%%-a foglalt'
MESSAGES['Counted by the model at the last reply; the categories are estimated.'] = 'A modell számolta az utolsó válasznál; a kategóriák becslések.'
MESSAGES['Estimated: no reply has been counted yet.'] = 'Becslés: még egy válasz sem lett megszámolva.'
MESSAGES['%(n)s tools offered.'] = '%(n)s eszköz felkínálva.'
MESSAGES['Activity'] = 'Tevékenység'
MESSAGES['Close the activity panel'] = 'A tevékenységpanel bezárása'
MESSAGES['Loading…'] = 'Betöltés…'
MESSAGES['%(steps)s steps, %(tools)s tools'] = '%(steps)s lépés, %(tools)s eszköz'
MESSAGES['Open its conversation'] = 'A beszélgetésének megnyitása'
MESSAGES["Nothing runs in the background. Subagents, commands and a team's members show here while they work."] = 'A háttérben semmi sem fut. Az alügynökök, a parancsok és egy csapat tagjai itt jelennek meg, amíg dolgoznak.'
MESSAGES['Nothing running.'] = 'Semmi sem fut.'
MESSAGES['Team: %(size)s of %(max)s agents'] = 'Csapat: %(size)s / %(max)s ügynök'
MESSAGES['Show %(n)s more'] = 'Még %(n)s megjelenítése'
MESSAGES['%(n)s finished'] = '%(n)s befejezve'
MESSAGES['team member'] = 'csapattag'
MESSAGES['Open the activity panel'] = 'A tevékenységpanel megnyitása'
MESSAGES['Context, outputs, background tasks and the plan'] = 'Kontextus, kimenetek, háttérfeladatok és a terv'
MESSAGES['That agent is not here.'] = 'Ez az ügynök nincs itt.'
MESSAGES['That agent is not running.'] = 'Ez az ügynök nem fut.'
MESSAGES['queued'] = 'sorban áll'
MESSAGES['waiting'] = 'várakozik'
MESSAGES['%(n)s queued'] = '%(n)s sorban áll'
MESSAGES['%(n)s waiting'] = '%(n)s várakozik'
MESSAGES['Messages'] = 'Üzenetek'
MESSAGES['Memory and personal'] = 'Memória és személyes adatok'
MESSAGES['Instruction files'] = 'Utasításfájlok'
MESSAGES['MCP tools'] = 'MCP-eszközök'
MESSAGES['Since the last reply'] = 'Az utolsó válasz óta'
MESSAGES['Compaction buffer'] = 'Tömörítési tartalék'
MESSAGES['Free space'] = 'Szabad hely'

# Effort levels and the thinking switch, requests at once (2.0.0-beta.5, harness spec 3.2.0).
MESSAGES['Can switch thinking off'] = 'Ki tudja kapcsolni a gondolkodást'
MESSAGES['Tick this when the model\'s server turns thinking off for a request that sends <span class="mono">chat_template_kwargs.enable_thinking: false</span> — Qwen3 and Nemotron 3 models on llama.cpp, vLLM or SGLang. A chat then offers <em>off</em>, which sends exactly that and no effort. Without it there is no off: sending no effort leaves such a model thinking at its server\'s default.'] = 'Jelölje be, ha a modell szervere kikapcsolja a gondolkodást egy olyan kérésnél, amely ezt küldi: <span class="mono">chat_template_kwargs.enable_thinking: false</span> — Qwen3 és Nemotron 3 modellek llama.cpp, vLLM vagy SGLang alatt. Egy csevegés ekkor felkínálja a <em>ki</em> szintet, amely pontosan ezt küldi, erőfeszítést pedig nem. Enélkül nincs kikapcsolás: ha nem küldünk erőfeszítést, egy ilyen modell a szervere alapértelmezése szerint gondolkodik.'
MESSAGES['Not set — medium where offered, else the first effort'] = 'Nincs beállítva — medium, ahol elérhető, különben az első erőfeszítés'
MESSAGES['off — thinking switched off'] = 'ki — gondolkodás kikapcsolva'
MESSAGES["default — the model's own"] = 'alapértelmezett — a modell sajátja'
MESSAGES['Sent two ways at once, because there is no one field that works: OpenAI and vLLM read <span class="mono">reasoning_effort</span>, while llama.cpp drops it silently and reads only <span class="mono">chat_template_kwargs</span> — which is the route by which it reaches gpt-oss. Both go out on every chat with a model marked <strong>Reasoning</strong>: not set here, a chat starts at medium where the model takes it, else at its first effort. <em>Off</em> sends only <span class="mono">enable_thinking: false</span>, and a model not marked <strong>Reasoning</strong> is sent no effort at all.'] = 'Egyszerre kétféleképpen küldjük, mert nincs egyetlen mező, amely mindenhol működne: az OpenAI és a vLLM a <span class="mono">reasoning_effort</span> mezőt olvassa, a llama.cpp viszont csendben elveti, és csak a <span class="mono">chat_template_kwargs</span> mezőt olvassa – ezen az úton jut el a gpt-oss-hoz. Mindkettő kimegy minden olyan csevegésben, amelynek modellje <strong>Reasoning</strong> jelölésű: ha itt nincs beállítva semmi, a csevegés medium szinten indul, ahol a modell elfogadja, különben az első erőfeszítésén. A <em>ki</em> csak ezt küldi: <span class="mono">enable_thinking: false</span>, a <strong>Reasoning</strong> jelölés nélküli modell pedig semmilyen erőfeszítést nem kap.'
MESSAGES['Requests at once'] = 'Egyszerre kiszolgált kérések'
MESSAGES["How many requests the model's server answers at the same time — llama.cpp's slots, a vLLM batch. Empty is no limit, right for a hosted API. At 1 the model cannot be its own subagent, because the subagent would take the only slot and push out the conversation the server has cached, so the waiting reply would have to read it all again. Other models can still be its subagents."] = 'Hány kérést válaszol meg egyszerre a modell szervere — a llama.cpp slotjai, egy vLLM-köteg. Üresen nincs korlát, ez a helyes egy hosztolt API-nál. 1 esetén a modell nem lehet a saját alügynöke, mert az alügynök elfoglalná az egyetlen slotot, és kiszorítaná a szerver által gyorsítótárazott beszélgetést, így a várakozó válasznak mindent újra be kellene olvasnia. Más modellek továbbra is lehetnek az alügynökei.'
MESSAGES['Think before answering'] = 'Gondolkodjon válasz előtt'
MESSAGES['thinking off'] = 'gondolkodás kikapcsolva'
MESSAGES["This model offers no choice of effort. An administrator sets what it takes on the model's page."] = 'Ennél a modellnél nem lehet erőfeszítést választani. Hogy mit fogad el, azt egy rendszergazda állítja be a modell oldalán.'
MESSAGES['Effort is %(level)s. /effort %(levels)s.'] = 'Az erőfeszítés: %(level)s. /effort %(levels)s.'
MESSAGES['“%(level)s” is not a level this model offers. Try %(levels)s.'] = 'A(z) „%(level)s” nem olyan szint, amelyet ez a modell kínál. Próbálja ezeket: %(levels)s.'
MESSAGES['Thinking switched off.'] = 'Gondolkodás kikapcsolva.'
MESSAGES['Models for scheduled work'] = 'Modellek az ütemezett munkához'
MESSAGES["A run takes its schedule's own model when it is free, else the first free one of these, in this order. A model is free when it is hosted, when it has a slot nobody is using, or — on a server that holds one model at a time — when nothing is being answered there. When none is free, the run waits and tries again. People can untick any of these for their own runs."] = 'Egy futtatás az ütemezése saját modelljét használja, ha az szabad, különben ezek közül az első szabadot, ebben a sorrendben. Egy modell szabad, ha hosztolt, ha van olyan slotja, amelyet senki sem használ, vagy — egyszerre egy modellt tartó szerveren — ha ott éppen semmire sem válaszol. Ha egyik sem szabad, a futtatás vár, és újra próbálkozik. Bárki kiveheti közülük bármelyiket a saját futtatásaihoz.'
MESSAGES['one model at a time'] = 'egyszerre egy modell'
MESSAGES['%(n)s at once'] = 'egyszerre %(n)s'
MESSAGES['no stated limit'] = 'nincs megadott korlát'
MESSAGES['Order'] = 'Sorrend'
MESSAGES['Tick the models scheduled work may use and number them in the order they are tried. With none ticked, a run uses its own model only.'] = 'Jelölje be a modelleket, amelyeket az ütemezett munka használhat, és számozza meg őket abban a sorrendben, ahogy kipróbálandók. Ha egyik sincs bejelölve, a futtatás csak a saját modelljét használja.'
MESSAGES['There are no chat models yet.'] = 'Még nincsenek csevegőmodellek.'
MESSAGES['History'] = 'Előzmények'
MESSAGES["Keep each run's record for"] = 'Minden futtatás nyilvántartásának megőrzése'
MESSAGES["Days. Older runs are forgotten, and the chats of fresh runs with them; a schedule's current chat is kept."] = 'Nap. A régebbi futtatások törlődnek, velük együtt az önálló futtatások csevegései is; az ütemezés aktuális csevegése megmarad.'
MESSAGES['Or by its place in the month'] = 'Vagy a hónapon belüli helye szerint'
MESSAGES['Not used'] = 'Nincs használva'
MESSAGES['First'] = 'Első'
MESSAGES['Second'] = 'Második'
MESSAGES['Third'] = 'Harmadik'
MESSAGES['Fourth'] = 'Negyedik'
MESSAGES['Fifth'] = 'Ötödik'
MESSAGES['Last'] = 'Utolsó'
MESSAGES['Day'] = 'Nap'
MESSAGES['day of the month'] = 'napja a hónapnak'
MESSAGES['The second Monday, the last Friday, the last day of the month. When set, it replaces the days and dates above.'] = 'A második hétfő, az utolsó péntek, a hónap utolsó napja. Ha be van állítva, a fenti napok és dátumok helyére lép.'
MESSAGES['Show the next runs'] = 'A következő futtatások megjelenítése'
MESSAGES['How it runs'] = 'Hogyan fut'
MESSAGES['The first free one of your scheduling models'] = 'Az ütemezési modelljei közül az első szabad'
MESSAGES['Tried first. When it is busy answering someone, the next free model runs it instead.'] = 'Először ezzel próbálkozik. Ha éppen valakinek válaszol, a következő szabad modell futtatja helyette.'
MESSAGES['Each run'] = 'Minden futtatás'
MESSAGES['A fresh chat is told what the previous run found.'] = 'Az új csevegés megtudja, mit talált az előző futtatás.'
MESSAGES["The model's own"] = 'A modell sajátja'
MESSAGES['Used when the model that runs it offers it.'] = 'Akkor használatos, ha a futtató modell kínálja.'
MESSAGES['When a run was missed'] = 'Ha egy futtatás elmaradt'
MESSAGES['A run up to half its period late still runs; past that, this decides.'] = 'A legfeljebb fél periódusnyit késő futtatás még lefut; azon túl ez dönt.'
MESSAGES['Still run when late by up to'] = 'Futtatás késés esetén is legfeljebb'
MESSAGES['automatic'] = 'automatikus'
MESSAGES['Minutes. Empty: half the time between runs, from 2 minutes to 2 hours.'] = 'Perc. Üresen: a futtatások közötti idő fele, 2 perctől 2 óráig.'
MESSAGES['Tools a run may use'] = 'Eszközök, amelyeket egy futtatás használhat'
MESSAGES['Nobody is there to answer a question during a run, and a run never sets up schedules of its own.'] = 'Futtatás közben senki sem válaszol a kérdésekre, és egy futtatás soha nem hoz létre saját ütemezést.'
MESSAGES['Last run'] = 'Utolsó futtatás'
MESSAGES['Paused'] = 'Szüneteltetve'
MESSAGES['This does not describe a time anything could run at yet.'] = 'Ez még nem ír le olyan időpontot, amikor bármi lefuthatna.'
MESSAGES['%a %-d %b %Y, %H:%M'] = '%Y. %B %-d., %A, %H:%M'
MESSAGES['Times are %(timezone)s.'] = 'Az időpontok időzónája: %(timezone)s.'
MESSAGES['It has not run yet.'] = 'Még nem futott.'
MESSAGES['missed ×%(n)s'] = 'elmaradt ×%(n)s'
MESSAGES['%(name)s was busy'] = '%(name)s foglalt volt'
MESSAGES['tries again at %(when)s'] = 'újra próbálja: %(when)s'
MESSAGES['Open the report'] = 'Jelentés megnyitása'
MESSAGES['Older runs'] = 'Régebbi futtatások'
MESSAGES['%H:%M'] = '%H:%M'
MESSAGES['A run takes its own model when it is free, else the first free one of these, in this order. Untick the ones your runs should not use.'] = 'Egy futtatás a saját modelljét használja, ha szabad, különben ezek közül az első szabadot, ebben a sorrendben. Vegye ki a jelölést azokról, amelyeket a futtatásai ne használjanak.'
MESSAGES['Every run'] = 'Minden futtatásnál'
MESSAGES['A fresh chat each time'] = 'Minden alkalommal új csevegés'
MESSAGES['One chat that keeps growing'] = 'Egy folyamatosan bővülő csevegés'
MESSAGES['Run once when it can'] = 'Egyszer lefuttatni, amint lehet'
MESSAGES['Skip it'] = 'Kihagyás'
MESSAGES['Earlier results'] = 'Korábbi eredmények'
MESSAGES['Reading web pages'] = 'Weboldalak olvasása'
MESSAGES['Pictures'] = 'Képek'
MESSAGES['Monday'] = 'hétfő'
MESSAGES['Tuesday'] = 'kedd'
MESSAGES['Wednesday'] = 'szerda'
MESSAGES['Thursday'] = 'csütörtök'
MESSAGES['Friday'] = 'péntek'
MESSAGES['Saturday'] = 'szombat'
MESSAGES['Sunday'] = 'vasárnap'
MESSAGES['Nothing new'] = 'Nincs újdonság'
MESSAGES['Skipped'] = 'Kihagyva'
MESSAGES['Missed'] = 'Elmaradt'
MESSAGES['on time'] = 'időben'
MESSAGES['late'] = 'késve'
MESSAGES['caught up'] = 'pótolva'
MESSAGES['run by hand'] = 'kézzel indítva'
MESSAGES['Say what you want to happen.'] = 'Írja le, mi történjen.'
MESSAGES['That run is not available.'] = 'Ez a futtatás nem érhető el.'
MESSAGES['A scheduled task failed 3 times in a row. Pause it?'] = 'Egy ütemezett feladat 3-szor egymás után sikertelen volt. Szünetelteti?'
MESSAGES['A scheduled task failed.'] = 'Egy ütemezett feladat sikertelen volt.'
MESSAGES['A scheduled task has finished.'] = 'Egy ütemezett feladat befejeződött.'
MESSAGES['That model is not one you can use.'] = 'Ezt a modellt nem használhatja.'
MESSAGES['Planning'] = 'Tervezés'

# --- 2.0.0-beta.7: Subagents (harness spec 3.3.0), the activity panel's compaction and tasks ---
MESSAGES.update(
    {
        'This model serves one request at a time: subagents need another model, on another server, named in the chat.': 'Ez a modell egyszerre egy kérést szolgál ki: az alügynököknek másik modell kell, egy másik szerveren, a beszélgetésben megnevezve.',
        '%(tokens)s until auto-compact': '%(tokens)s az automatikus tömörítésig',
        'Automatic compaction is off.': 'Az automatikus tömörítés ki van kapcsolva.',
        'Tasks: %(n)s': 'Feladatok: %(n)s',
        'Finished': 'Befejezve',
        '%(n)s running': '%(n)s fut',
    }
)

# --- 2.0.0 Unreleased: the Subagents setting as one Min/Max range; 1 is the agent alone ---
MESSAGES.update(
    {
        'Min': 'Min',
        'Max': 'Max',
        "Counted with this chat's own agent: 1 is the agent alone, no subagents; Max 4 is the agent and up to 3 subagents, which do the work while it leads them.": 'A beszélgetés saját ügynöke is beleszámít: 1 az ügynök egyedül, alügynökök nélkül; Max 4 az ügynök és legfeljebb 3 alügynök, akik elvégzik a munkát, amíg ő vezeti őket.',
        "How many agents a new chat may have, counted with its own: 1 is the agent alone, no subagents; Max 4 is the agent and up to 3 subagents, working beside it while it leads them. With Min 2 or more it leads from the start. A subagent runs on the chat's own model, or on another only when you name it in the chat. Existing chats keep their own.": 'Hány ügynöke lehet egy új beszélgetésnek, a sajátját is beleszámítva: 1 az ügynök egyedül, alügynökök nélkül; Max 4 az ügynök és legfeljebb 3 alügynök, akik mellette dolgoznak, amíg ő vezeti őket. Min 2 vagy több esetén kezdettől vezet. Egy alügynök a beszélgetés saját modelljén fut, másikon csak akkor, ha azt a beszélgetésben megnevezi. A meglévő beszélgetések megtartják a sajátjukat.',
        "Max agents on a run, counted with its own: 1 is the agent alone, no subagents; 4 is the agent and up to 3 subagents. Only where its model can serve more than one request at once: a run's subagents run on its model, since nobody names another.": 'Max ügynök egy futáson, a sajátját is beleszámítva: 1 az ügynök egyedül, alügynökök nélkül; 4 az ügynök és legfeljebb 3 alügynök. Csak ha a modellje egyszerre több kérést is kiszolgál: egy futás alügynökei a modelljén futnak, mivel mást senki sem nevez meg.',
        'Max agents in a chat': 'Max ügynök egy beszélgetésben',
        "Each subagent is a whole generation of its own. People choose Min and Max for a chat, counted with its own agent (1 is the agent alone, no subagents), up to this. Offered where some model can serve as a subagent: the chat's own, serving two requests at once, or another off its one-model server, named by the person in the chat. Nobody sets a subagent's model.": 'Minden alügynök egy teljes, önálló generálás. A felhasználók egy beszélgetéshez Min és Max értéket választanak, a saját ügynökét is beleszámítva (1 az ügynök egyedül, alügynökök nélkül), legfeljebb eddig. Ott kínált, ahol valamely modell alügynökként szolgálhat: a beszélgetés saját modellje, ha egyszerre két kérést kiszolgál, vagy egy másik az egymodelles szerverén kívül, amelyet a felhasználó a beszélgetésben megnevez. Az alügynök modelljét senki sem állítja be.',
        "Min and Max are 1 to %(cap)s, counted with the chat's own agent, and Min cannot be more than Max.": 'A Min és a Max 1 és %(cap)s között lehet, a beszélgetés saját ügynökét is beleszámítva, és a Min nem lehet nagyobb a Maxnál.',
    }
)

# Progress (harness spec 3.4.0, progress.md): the shared texts every client
# draws a reply's phase with, keyed by the spec's English with its {{fields}}.
MESSAGES.update(
    {
        'Queued': 'Sorban áll',
        'Queued: {{ahead}} ahead': 'Sorban áll: {{ahead}} van előtte',
        'Waiting for {{model}}: {{reason}}': 'Várakozás a(z) {{model}} modellre: {{reason}}',
        'Loading {{model}}': '{{model}} betöltése',
        'Reading the prompt: {{done}} / {{total}} tokens ({{percent}}%)': 'A prompt olvasása: {{done}} / {{total}} token ({{percent}}%)',
        'Reading the prompt': 'A prompt olvasása',
        'Writing: {{rate}} tok/s': 'Írás: {{rate}} token/s',
        'Writing': 'Írás',
        'Running {{tool}}: {{what}}': '{{tool}} futtatása: {{what}}',
        'Running {{tool}}': '{{tool}} futtatása',
        'Waiting for you: {{what}}': 'Rád vár: {{what}}',
        'Waiting for subagents: {{running}} running': 'Az alügynökökre vár: {{running}} dolgozik',
        'Compacting the conversation': 'A beszélgetés tömörítése',
        'Retrying in {{in}} s: {{reason}}': 'Újrapróbálás {{in}} mp múlva: {{reason}}',
        'Stopped: {{reason}}': 'Leállítva: {{reason}}',
        'Failed: {{reason}}': 'Sikertelen: {{reason}}',
        'it serves one request at a time and is answering another': 'egyszerre egy kérést szolgál ki, és éppen egy másikat válaszol meg',
        'all its slots are in use': 'minden helye foglalt',
        'its server holds another model now': 'a szervere most egy másik modellt tart betöltve',
        'allow {{tool}}?': 'engedélyezed ezt: {{tool}}?',
        'an approval': 'egy jóváhagyás',
        'a question': 'egy kérdés',
        'the plan': 'a terv',
        'by you': 'általad',
        'step limit': 'lépéskorlát',
        'budget': 'keret',
    }
)

# Subagents in agent chats (harness spec 3.4.0).
MESSAGES.update(
    {
        'Subagent %(name)s (%(id)s), %(position)s, asks:': 'A(z) %(name)s alügynök (%(id)s), %(position)s, kérdezi:',
        'The computer this chat runs on does not run subagents: update its LLeMbas CLI.': 'A számítógép, amelyen ez a beszélgetés fut, nem futtat alügynököket: frissítsd rajta a LLeMbas CLI-t.',
    }
)

# The subagent tree in the activity panel (harness spec 3.4.0).
MESSAGES.update(
    {
        'the main agent': 'a fő ügynök',
        'Context used': 'Felhasznált kontextus',
        'Stop %(name)s and the subagents under it?': 'Leállítod: %(name)s, és az alatta lévő alügynököket?',
        'messages: %(n)s': 'üzenetek: %(n)s',
        'findings: %(n)s': 'megállapítások: %(n)s',
        'Findings': 'Megállapítások',
        '%(size)s of %(max)s': '%(size)s / %(max)s',
        'Open slots: %(n)s': 'Szabad helyek: %(n)s',
        'They run on the computer this chat runs on.': 'Azon a számítógépen futnak, amelyen ez a beszélgetés fut.',
        'Ended': 'Befejezett',
        'No findings yet.': 'Még nincsenek megállapítások.',
        'No subagent with that id in this chat.': 'Ebben a beszélgetésben nincs ilyen azonosítójú alügynök.',
        'That is kept on the computer this chat runs on, which is not linked right now.': 'Ez azon a számítógépen van, amelyen ez a beszélgetés fut, és az most nincs csatlakoztatva.',
        'Choose a directory, and the terminal opens there.': 'Válassz mappát, és ott nyílik meg a terminál.',
        'waiting for a slot': 'szabad helyre vár',
        'finished': 'kész',
        'idle': 'tétlen',
        'paused: context full': 'szüneteltetve: tele a kontextus',
        'out of context': 'elfogyott a kontextus',
    }
)

# Scheduled-run notifications: the full and the lock screen's version.
MESSAGES.update(
    {
        'Scheduled task': 'Ütemezett feladat',
        'Failed 3 times in a row. Pause it?': 'Háromszor egymás után nem sikerült. Szüneteltessük?',
        'Run again': 'Futtatás újra',
    }
)

# Monitor mode: a schedule that watches a web address.
MESSAGES.update(
    {
        'Only when this page changes': 'Csak ha ez az oldal megváltozik',
        'Optional. Each run first looks at this address; when nothing changed since the last look, the run stops there and you are not told.': 'Nem kötelező. Minden futás először megnézi ezt a címet; ha a legutóbbi óta semmi sem változott, a futás ott véget ér, és nem kap értesítést.',
        'Unchanged': 'Változatlan',
        'Say which address to watch.': 'Adja meg, melyik címet figyelje.',
        'That address is too long.': 'Ez a cím túl hosszú.',
        'Only http and https addresses can be watched.': 'Csak http és https címek figyelhetők.',
    }
)

# Pinned chats.
MESSAGES.update(
    {
        'Pinned chats': 'Kitűzött beszélgetések',
        'Pin chat': 'Beszélgetés kitűzése',
        'Unpin chat': 'Kitűzés megszüntetése',
    }
)

# /api/v2 parity: folders, language and theme.
MESSAGES.update(
    {
        'A folder needs a name.': 'A mappának név kell.',
        'That language is not offered.': 'Ez a nyelv nem érhető el.',
        'That theme is not offered.': 'Ez a téma nem érhető el.',
    }
)

# Scheduled work on a linked computer (harness spec 3.5.0).
MESSAGES.update(
    {
        'Only a web address or a command can be watched.': 'Csak webcím vagy parancs figyelhető.',
        'Say which command to watch.': 'Adja meg, melyik parancsot figyelje.',
        'That command is too long.': 'Ez a parancs túl hosszú.',
        'A command is watched on a linked computer: choose the computer it runs on.': 'A parancsot egy összekapcsolt számítógépen figyeljük: válassza ki a számítógépet, amelyen fut.',
        'Say which computer to run it on.': 'Adja meg, melyik számítógépen fusson.',
        'Only a linked computer can say "this" computer.': 'Csak egy összekapcsolt számítógép mondhatja, hogy „ez” a számítógép.',
        'That computer is not one of your linked computers.': 'Ez a számítógép nem tartozik az Ön összekapcsolt számítógépei közé.',
        'Say which folder on the computer, as a full path.': 'Adja meg a mappát a számítógépen teljes elérési úttal.',
        'A scheduled run cannot use plan mode: nobody is there to approve a plan.': 'Ütemezett futás nem használhat tervmódot: nincs ott senki, aki jóváhagyná a tervet.',
        'Choose Manual, Edit or Auto.': 'Válasszon: Manual, Edit vagy Auto.',
        "That computer's LLeMbas CLI is too old to run scheduled work. Update it.": 'A számítógép LLeMbas CLI-je túl régi az ütemezett munkához. Frissítse.',
        'Where it runs': 'Hol fut',
        'Computer': 'Számítógép',
        'not linked now': 'most nincs összekapcsolva',
        'does not accept scheduled work': 'nem fogad ütemezett munkát',
        'Folder on the computer': 'Mappa a számítógépen',
        'A full path, inside a folder the computer allows remote work in.': 'Teljes elérési út, olyan mappán belül, ahol a számítógép engedi a távoli munkát.',
        'Edit unless you choose otherwise; Auto runs commands without asking. The computer may lower it.': 'Edit, hacsak mást nem választ; az Auto kérdezés nélkül futtat parancsokat. A számítógép csökkentheti.',
        'An approval waits (minutes)': 'Egy jóváhagyás vár (perc)',
        'A command the run needs approved comes to your phone as a card. Unanswered by then, it counts as denied.': 'A futás által jóváhagyást igénylő parancs kártyaként érkezik a telefonjára. Ha addig nem válaszol, elutasítottnak számít.',
        "Only when this command's output changes": 'Csak ha ennek a parancsnak a kimenete változik',
        'Optional, on the computer. Run in the folder before each run; when its output is the same as last time, the run stops there. A command the mode would ask about is refused.': 'Nem kötelező, a számítógépen. Minden futás előtt lefut a mappában; ha a kimenete ugyanaz, mint legutóbb, a futás ott leáll. Az a parancs, amelyre a mód rákérdezne, elutasításra kerül.',
        'The command may take (seconds)': 'A parancs ennyi ideig tarthat (másodperc)',
        'Stopped after this; the run then fails.': 'Ezután leáll, és a futás sikertelen.',
        'a computer no longer signed in': 'egy már nem bejelentkezett számítógép',
        'Earlier messages': 'Korábbi üzenetek',
        'Name one thing to attach: an attachment, a path or a URL.': 'Egyetlen csatolandó dolgot adjon meg: mellékletet, útvonalat vagy URL-t.',
        'That is not available to attach here.': 'Ez itt nem csatolható.',
        'That file is too large to attach.': 'Ez a fájl túl nagy a csatoláshoz.',
        'End this shell': 'A shell befejezése',
        'Your open shells': 'Az Ön nyitott shelljei',
        'Reconnect': 'Újracsatlakozás',
        'This shell was ended.': 'Ez a shell befejeződött.',
        "%(device)s does not open terminals. Switch it on there: in LLeMbas Desktop's settings, or with the LLeMbas CLI's remote.terminal setting.": '%(device)s nem nyit terminált. Kapcsolja be ott: a LLeMbas Desktop beállításaiban vagy a LLeMbas CLI remote.terminal beállításával.',
        'That shell is no longer open.': 'Ez a shell már nincs nyitva.',
        'You already have as many terminals open as you may (%(n)s). End one first.': 'Már annyi terminál van nyitva, amennyi megengedett (%(n)s). Előbb fejezzen be egyet.',
        'Disconnected.': 'Kapcsolat bontva.',
        'Reconnected. This is a new shell: the one before ended with the connection.': 'Újracsatlakozva. Ez egy új shell: az előző a kapcsolattal együtt véget ért.',
        '%(why)s Press Reconnect to try again.': '%(why)s Nyomja meg az Újracsatlakozás gombot az újrapróbáláshoz.',
        '%(why)s Trying again in %(n)s s…': '%(why)s Újrapróbálás %(n)s mp múlva…',
        'just now': 'az imént',
        '%(n)s min': '%(n)s perc',
        '%(n)s h': '%(n)s óra',
        'End': 'Befejezés',
        'End the shell on %(device)s in %(dir)s': 'A shell befejezése itt: %(device)s, %(dir)s',
        'End this shell?': 'Befejezi ezt a shellt?',
        'Whatever is running in it stops, and what it showed is gone.': 'Ami benne fut, leáll, és amit mutatott, eltűnik.',
        'End shell': 'Shell befejezése',
        'The browser did not allow reading the clipboard. Use its own paste (the menu, or Shift+Insert).': 'A böngésző nem engedte a vágólap olvasását. Használja a saját beillesztését (a menü vagy Shift+Insert).',
        'running': 'fut',
        'not run': 'nem futott',
        'Still running.': 'Még fut.',
        'Where this chat runs': 'Hol fut ez a csevegés',
        'Folder': 'Mappa',
        'Allow once': 'Engedélyezés egyszer',
        'Always allow': 'Mindig engedélyezve',
        'Deny, and say why': 'Elutasítás indoklással',
        'Details': 'Részletek',
        'Back to the report': 'Vissza a jelentéshez',
        'Reports': 'Jelentések',
        'All schedules': 'Minden ütemezés',
        'Unread only': 'Csak olvasatlanok',
        'No reports match.': 'Nincs egyező jelentés.',
        'No reports yet. A scheduled task files one when it has something to tell you.': 'Még nincs jelentés. Egy ütemezett feladat akkor készít egyet, ha van mit közölnie.',
        'Unread': 'Olvasatlan',
        'Important': 'Fontos',
        'Continue this report as a conversation. It stays under Reports.': 'Folytassa ezt a jelentést beszélgetésként. A Jelentések között marad.',
        'Reply': 'Válasz',
        'Delete this report? The conversation that continued it goes with it.': 'Törli ezt a jelentést? A belőle folytatott beszélgetés is törlődik.',
        'Open the conversation': 'Beszélgetés megnyitása',
        'Also save each report as a file': 'Minden jelentés mentése fájlként is',
        'In your reports folder, as Markdown, beside the report under Reports.': 'A jelentések mappájába, Markdown formátumban, a Jelentések alatti jelentés mellett.',
        'Notify when': 'Értesítés, amikor',
        'A report every time, also when nothing was found.': 'Minden alkalommal jelentés, akkor is, ha semmi sem volt.',
        'When…': 'Amikor…',
        'A report only when this holds; otherwise the run leaves one line in the history.': 'Jelentés csak akkor, ha ez teljesül; különben a futás egy sort hagy az előzményekben.',
        'When to write a report': 'Mikor készüljön jelentés',
        'No report and no notification: each run is only a line in the history.': 'Nincs jelentés és nincs értesítés: minden futás csak egy sor az előzményekben.',
        'Also saved as a file in your reports folder': 'Fájlként is mentve a jelentések mappájába',
        'Open the run': 'Futás megnyitása',
        'Open the file': 'Fájl megnyitása',
        'That report no longer exists.': 'Ez a jelentés már nem létezik.',
        'New report': 'Új jelentés',
        'Stops it running and removes the chats its runs worked in. Its reports stay under Reports.': 'Leállítja, és eltávolítja azokat a csevegéseket, amelyekben a futásai dolgoztak. A jelentései a Jelentések között maradnak.',
        'Remove this schedule? It will stop running, and the chats of its runs are removed. Its reports stay.': 'Eltávolítja ezt az ütemezést? Nem fut tovább, és a futásainak csevegései törlődnek. A jelentései megmaradnak.',
        'HTML pages in answers (experimental)': 'HTML-oldalak a válaszokban (kísérleti)',
        'Let models add pages to their answers': 'A modellek oldalakat adhatnak a válaszaikhoz',
        'Can write HTML pages': 'Tud HTML-oldalakat írni',
        'Pages in answers': 'Oldalak a válaszokban',
        'Experimental. The model may add a small page — a chart, a diagram — to an answer, shown here in a sealed frame without scripts or network access.': 'Kísérleti. A modell egy kis oldalt — diagramot, ábrát — adhat a válaszhoz, amely itt lezárt keretben, szkriptek és hálózati hozzáférés nélkül jelenik meg.',
        'Pages in answers are switched off here.': 'A válaszokban lévő oldalak itt ki vannak kapcsolva.',
        'Writing the page…': 'Az oldal írása…',
        'The page “%(title)s”, sealed off from this application': 'A(z) „%(title)s” oldal, elzárva ettől az alkalmazástól',
        'This answer has a page: %(title)s': 'Ennek a válasznak van egy oldala: %(title)s',
        'Open larger': 'Megnyitás nagyobban',
        'View source': 'Forrás megtekintése',
        'Pages in answers are not offered in this chat.': 'Ebben a csevegésben nem érhetők el oldalak a válaszokban.',
        'New report: %(title)s': 'Új jelentés: %(title)s',
        "A report's conversation stays with its report: it cannot be archived, pinned or moved.": 'Egy jelentés beszélgetése a jelentésénél marad: nem archiválható, nem rögzíthető és nem helyezhető át.',
        "A model may then put a small page — a chart, a diagram, a table laid out with colour — into its answer, shown in a sealed frame at that place. This switch is all it takes: pages are then on in every chat, and a person can switch them off in a chat's settings. The page is shown without scripts and without any network access: HTML, CSS and drawings only. On a phone and in a terminal there is a one-line note in its place. Experimental: off by default, and it may change.": 'A modell ekkor egy kis oldalt — diagramot, ábrát, színekkel elrendezett táblázatot — tehet a válaszába, amely azon a helyen, lezárt keretben jelenik meg. Ez az egy kapcsoló elég: az oldalak ekkor minden csevegésben be vannak kapcsolva, és a felhasználó a csevegés beállításaiban kikapcsolhatja őket. Az oldal szkriptek és hálózati hozzáférés nélkül jelenik meg: csak HTML, CSS és rajzok. Telefonon és terminálban egysoros megjegyzés áll a helyén. Kísérleti: alapértelmezés szerint kikapcsolva, és változhat.',
        'Tick this for a model that writes a working, self-contained page when asked — the larger models do, the small ones mostly do not. It matters where pages in answers are offered on chosen models only (<a href="/admin/general">General</a>): there an unticked model is simply not asked to. Where they are offered on all models, every model has them.': 'Jelölje be olyan modellnél, amely kérésre működő, önálló oldalt ír — a nagyobb modellek tudnak, a kicsik többnyire nem. Ott számít, ahol a válaszokban csak a kiválasztott modelleknek ajánlunk fel oldalakat (<a href="/admin/general">Általános</a>): ott a jelöletlen modellt egyszerűen nem kérjük erre. Ahol minden modellnek felajánljuk, ott minden modellnek van.',
        'Which models may write pages': 'Mely modellek írhatnak oldalakat',
        'Only the models marked “Can write HTML pages”': 'Csak a „Tud HTML-oldalakat írni” jelölésű modellek',
        'Pages are off: no model is offered them.': 'Az oldalak ki vannak kapcsolva: egyik modellnek sem ajánljuk fel.',
        '%(able)s of %(all)s chat models are offered pages now.': 'Jelenleg %(all)s csevegőmodellből %(able)s kap oldalakat.',
        'A model is marked on its own page, under <a href="/admin/models">Models</a>.': 'Egy modellt a saját oldalán lehet megjelölni, a <a href="/admin/models">Modellek</a> alatt.',
        "Not available with this model: pages are offered only on models an administrator chose (Admin → General).": "Ezzel a modellel nem érhető el: oldalakat csak az adminisztrátor által kiválasztott modellek kapnak (Adminisztráció → Általános).",
        'Not available in an agent chat.': 'Ügynökcsevegésben nem érhető el.',
        'Not available in this chat.': 'Ebben a csevegésben nem érhető el.',
        'Open in viewer': 'Megnyitás a megjelenítőben',
        'Run page': 'Oldal futtatása',
        'This page has scripts or other parts that only work when it runs, so it is not shown until you run it. It runs sealed off from LLeMbas.': 'Ez az oldal szkripteket vagy más, csak futás közben működő részeket tartalmaz, ezért csak akkor jelenik meg, ha futtatja. A LLeMbastól elzárva fut.',
    }
)

MESSAGES.update(
    {
        "The provider has no balance to read with a model key and does not say what a reply cost: a cost here is this instance's estimate from the model's prices.": 'A szolgáltatónál nincs modellkulccsal lekérdezhető egyenleg, és azt sem mondja meg, mennyibe került egy válasz: az itt látható költség ennek a példánynak a becslése a modell áraiból.',
        'Region': 'Régió',
        'As typed above': 'Ahogy fent be van írva',
        "Fills the base URL, which stays editable. A key works only with the address of its own product and region; for a workspace's own host, change the host and keep the path.": 'Kitölti az alap-URL-t, amely szerkeszthető marad. Egy kulcs csak a saját termékének és régiójának címével működik; egy munkaterület saját gazdagépéhez a gazdagépet írja át, az útvonalat hagyja meg.',
        "This key does not look like one for this type: a plan's key starts with sk-sp-, a pay-as-you-go key does not. A key works only with its own product's address.": 'Ez a kulcs nem ehhez a típushoz valónak látszik: egy csomag kulcsa sk-sp- előtaggal kezdődik, a használat alapján fizetett kulcs nem. Egy kulcs csak a saját termékének címével működik.',
        "This model's connection is a subscription. Its replies are counted — tokens, cached tokens, time — and never priced: a figure per token would be made up. What the plan has left is in the provider's console.": 'Ennek a modellnek a kapcsolata előfizetés. A válaszait számoljuk — tokenek, gyorsítótárazott tokenek, idő —, de soha nem árazzuk: a tokenenkénti összeg kitalált volna. Hogy a csomagból mennyi maradt, az a szolgáltató konzoljában látható.',
        "Replace {WorkspaceId} in the base URL with your workspace's id: the provider's console shows the whole host.": 'Cserélje a(z) {WorkspaceId} részt az alap-URL-ben a munkaterülete azonosítójára: a szolgáltató konzolja a teljes gazdagépet megmutatja.',
        "%(model)s is on a connection for interactive use only: its provider's terms do not allow scheduled or background work. Choose a model on a pay-as-you-go connection.": 'A(z) %(model)s csak interaktív használatra szóló kapcsolaton van: a szolgáltatója feltételei nem engednek ütemezett vagy háttérmunkát. Válasszon modellt használat alapján fizetett kapcsolaton.',
        "This chat's model is on a connection for interactive use only, and compacting is background work its provider's terms do not allow. It needs the same model on a pay-as-you-go connection, or a default model that is not interactive-only.": 'Ennek a csevegésnek a modellje csak interaktív használatra szóló kapcsolaton van, a tömörítés pedig háttérmunka, amelyet a szolgáltatója feltételei nem engednek. Ugyanez a modell kell egy használat alapján fizetett kapcsolaton, vagy egy olyan alapértelmezett modell, amely nem csak interaktív.',
        'Singapore (international)': 'Szingapúr (nemzetközi)',
        'China (Beijing)': 'Kína (Peking)',
        'US (Virginia)': 'USA (Virginia)',
        'China (Hong Kong)': 'Kína (Hongkong)',
        "Germany (Frankfurt), your workspace's host": 'Németország (Frankfurt), a munkaterülete gazdagépe',
        "Japan (Tokyo), your workspace's host": 'Japán (Tokió), a munkaterülete gazdagépe',
        'Token Plan, Singapore': 'Token Plan, Szingapúr',
        'Token Plan, China (Beijing)': 'Token Plan, Kína (Peking)',
        'Coding Plan (international)': 'Coding Plan (nemzetközi)',
        'Alibaba Cloud Model Studio (pay-as-you-go)': 'Alibaba Cloud Model Studio (használat alapján fizetett)',
        'Alibaba Cloud Model Studio (Token Plan, Coding Plan)': 'Alibaba Cloud Model Studio (Token Plan, Coding Plan)',
        "The plan's quota is used up. The provider does not fall back to pay-as-you-go: wait for the plan's next month, add to the plan, or choose a model on another connection.": 'A csomag kvótája elfogyott. A szolgáltató nem vált át használat alapú fizetésre: várja meg a csomag következő hónapját, bővítse a csomagot, vagy válasszon modellt egy másik kapcsolaton.',
        "That model is on a connection for interactive use only: its provider's terms do not allow scheduled work. Choose a model on a pay-as-you-go connection.": 'Ez a modell csak interaktív használatra szóló kapcsolaton van: a szolgáltatója feltételei nem engednek ütemezett munkát. Válasszon modellt használat alapján fizetett kapcsolaton.',
    }
)

MESSAGES.update(
    {
        'Last used here: %(model)s. A new chat in this directory starts on it unless you choose another.': 'Itt legutóbb használt: %(model)s. Egy új csevegés ebben a mappában ezzel indul, hacsak nem választ másikat.',
        "Runs on this server, like a chat: with the server's tools (search, your files here, memory) and on a scheduling model.": 'Ezen a szerveren fut, mint egy csevegés: a szerver eszközeivel (keresés, az itteni fájljai, memória) és egy ütemezési modellen.',
        'Agentic': 'Ügynöki',
        "Runs on one of your computers, in one folder there, as an agent: with the agent's tools on that computer — its files and its shell — under the computer's own limits. It belongs to that computer and folder.": 'Az egyik számítógépén fut, annak egy mappájában, ügynökként: az ügynök eszközeivel azon a számítógépen — a fájljaival és a shelljével — a számítógép saját korlátain belül. Ahhoz a számítógéphez és mappához tartozik.',
        'None of your computers accepts scheduled work now. Link one and switch on “Accept scheduled work” in its LLeMbas CLI (lembas service scheduled on).': 'Egyik számítógépe sem fogad most ütemezett munkát. Kapcsoljon össze egyet, és kapcsolja be az „Accept scheduled work” beállítást a LLeMbas CLI-jében (lembas service scheduled on).',
        "The computer must allow it: “Accept scheduled work” in its LLeMbas CLI (lembas service scheduled on). When it is not linked at the time of a run, the run waits for it; if it has not come back before the run's time has passed, the run is recorded as missed and you are told.": 'A számítógépnek engedélyeznie kell: „Accept scheduled work” a LLeMbas CLI-jében (lembas service scheduled on). Ha egy futás idején nincs összekapcsolva, a futás megvárja; ha nem tér vissza, mielőtt a futás ideje letelik, a futás kihagyottként kerül feljegyzésre, és erről értesítést kap.',
        'Browse': 'Tallózás',
        "The folder's usual model": 'A mappa szokásos modellje',
        "The folder's usual model is the one you last used in that folder on that computer — the computer remembers it, and each run asks it — or your default model where there is none. A model chosen here is the run's, whatever the folder's is. A run never changes the folder's model.": 'A mappa szokásos modellje az, amelyet abban a mappában azon a számítógépen legutóbb használt — a számítógép megjegyzi, és minden futás megkérdezi tőle —, vagy az alapértelmezett modellje, ha nincs ilyen. Az itt választott modell a futásé, bármi is a mappáé. Egy futás soha nem változtatja meg a mappa modelljét.',
        "the folder's usual model": 'a mappa szokásos modellje',
    }
)

MESSAGES.update(
    {
        "Interactive use only: the provider's terms forbid automated services, batch scripts and scheduled background jobs on a plan, and a key used for them can be suspended. So this server sends no scheduled or background work of its own to this connection — it goes to a pay-as-you-go one, or is not done — and refuses its models to personal API keys. A linked LLeMbas CLI may use them and is trusted to keep its own scheduled and background calls off them. A plan is sold for its subscriber's own use in coding and agent tools; whether this instance's use fits is yours to judge.": 'Csak interaktív használatra: a szolgáltató feltételei előfizetéses csomagnál tiltják az automatizált szolgáltatásokat, a kötegelt szkripteket és az ütemezett háttérfeladatokat, és az ilyenre használt kulcsot felfüggeszthetik. Ezért ez a szerver semmilyen saját ütemezett vagy háttérmunkát nem küld erre a kapcsolatra — az használat alapján fizetett kapcsolatra megy, vagy elmarad —, és a modelljeit megtagadja a személyes API-kulcsoktól. Egy összekapcsolt LLeMbas CLI használhatja őket, és megbízunk benne, hogy a saját ütemezett és háttérhívásait távol tartja tőlük. A csomagot az előfizető saját használatára adják el programozó- és ügynökeszközökben; hogy ennek a példánynak a használata megfelel-e ennek, azt Önnek kell megítélnie.',
        'The earlier turns of this chat were not summarised: its model is on a connection for interactive use only, and there is no other model to ask for the summary. Switch model or start a new chat before the conversation outgrows this one.': 'Ennek a csevegésnek a korábbi fordulói nem lettek összefoglalva: a modellje csak interaktív használatra szóló kapcsolaton van, és nincs másik modell, amelytől az összefoglalót kérni lehetne. Váltson modellt, vagy kezdjen új csevegést, mielőtt a beszélgetés kinövi ezt a modellt.',
    }
)

# Media from connections: speech and pictures a connection carries itself.
MESSAGES.update(
    {
        "Use this connection's own speech models for its chats": 'A kapcsolat saját beszédmodelljeinek használata a csevegéseihez',
        "Use this connection's own image model for its chats": 'A kapcsolat saját képmodelljének használata a csevegéseihez',
        'On': 'Be',
        'Speech to text': 'Beszédből szöveg',
        'Text to speech': 'Szövegből beszéd',
        'model id': 'modellazonosító',
        'voice': 'hang',
        'per minute': 'percenként',
        'per 1M characters': '1 millió karakterenként',
        'per picture': 'képenként',
        "On a plan this is for a person's own turns only — dictation, a reply they asked to hear, a picture inside their own reply — never for scheduled work or a personal API key, and it is counted, not priced.": 'Előfizetéses csomagon ez csak egy személy saját lépéseire való — diktálás, egy válasz, amelyet meg akart hallgatni, egy kép a saját válaszában —, ütemezett munkára vagy személyes API-kulcsra soha, és számolva van, nem árazva.',
        'QwenCloud, Singapore': 'QwenCloud, Szingapúr',
        'QwenCloud, US (Virginia)': 'QwenCloud, USA (Virginia)',
        'QwenCloud, Germany (Frankfurt)': 'QwenCloud, Németország (Frankfurt)',
        'QwenCloud, Japan (Tokyo)': 'QwenCloud, Japán (Tokió)',
        'QwenCloud, China (Hong Kong)': 'QwenCloud, Kína (Hongkong)',
        'QwenCloud, China (Beijing)': 'QwenCloud, Kína (Peking)',
        'Token Plan, QwenCloud': 'Token Plan, QwenCloud',
        "This connection's base URL is not an address.": 'A kapcsolat alap-URL-je nem cím.',
        '%(name)s answered %(status)s: %(said)s': '%(name)s válasza %(status)s: %(said)s',
        "The provider's answer named no result.": 'A szolgáltató válasza nem nevezett meg eredményt.',
        "The provider's result could not be fetched: %(why)s": 'A szolgáltató eredményét nem sikerült letölteni: %(why)s',
        "The provider's result is larger than this server keeps.": 'A szolgáltató eredménye nagyobb, mint amit ez a kiszolgáló megtart.',
        'Nothing is configured to do that on this instance.': 'Ezen a példányon semmi sincs beállítva ehhez.',
        'The image endpoint returned a picture that could not be read.': 'A képvégpont olyan képet adott vissza, amelyet nem lehetett beolvasni.',
        'The image endpoint returned no picture.': 'A képvégpont nem adott vissza képet.',
        'That recording is longer than this provider transcribes at once.': 'Ez a felvétel hosszabb, mint amit ez a szolgáltató egyszerre átír.',
        'The speech endpoint returned audio that could not be read.': 'A beszédvégpont olyan hangot adott vissza, amelyet nem lehetett beolvasni.',
        'The speech endpoint returned no audio.': 'A beszédvégpont nem adott vissza hangot.',
        "Transcribed by %(source)s: this chat's own speech model did not answer.": 'Átírta: %(source)s — a csevegés saját beszédmodellje nem válaszolt.',
        "Read by %(source)s: this chat's own speech model did not answer.": 'Felolvasta: %(source)s — a csevegés saját beszédmodellje nem válaszolt.',
    }
)
MESSAGES["The endpoint's answer is larger than this server reads."] = 'A végpont válasza nagyobb, mint amit ez a kiszolgáló beolvas.'
MESSAGES['The image endpoint returned something that is not a picture.'] = 'A képvégpont olyasmit adott vissza, ami nem kép.'
MESSAGES['The picture is larger than this instance stores.'] = 'A kép nagyobb, mint amit ez a példány tárol.'

# Files: copy, the folder picker, selecting several, the trash for good, limits.
MESSAGES['The limits of the file tree itself, apart from what a chat may be handed above.'] = 'Magának a fájlfának a korlátai, attól függetlenül, hogy fent mi adható át egy csevegésnek.'
MESSAGES['Largest file uploaded to Files'] = 'A Fájlokba feltölthető legnagyobb fájl'
MESSAGES['Megabytes. A larger file is refused, with a message that says so.'] = 'Megabájt. A nagyobb fájlt a rendszer elutasítja, és üzenetben meg is mondja.'
MESSAGES['Largest download as a zip'] = 'A legnagyobb letöltés zipként'
MESSAGES['Megabytes of files, before they are packed. A larger selection is refused before anything is sent.'] = 'A fájlok mérete megabájtban, csomagolás előtt. A nagyobb kijelölést a rendszer elutasítja, mielőtt bármit küldene.'
MESSAGES['Selected'] = 'Kijelölve'
MESSAGES['Copy to…'] = 'Másolás ide…'
MESSAGES['Download as a zip'] = 'Letöltés zipként'
MESSAGES['Clear the selection'] = 'Kijelölés törlése'
MESSAGES['Select everything here'] = 'Minden kijelölése itt'
MESSAGES['Remove everything in the trash for good? This cannot be undone.'] = 'Véglegesen eltávolítja a lomtár teljes tartalmát? Ez nem vonható vissza.'
MESSAGES['Empty the trash'] = 'Lomtár ürítése'
MESSAGES['Remove “%(name)s” for good? This cannot be undone.'] = 'Véglegesen eltávolítja ezt: „%(name)s”? Ez nem vonható vissza.'
MESSAGES['Remove for good'] = 'Végleges eltávolítás'
MESSAGES['Remove %(name)s for good'] = '%(name)s végleges eltávolítása'
MESSAGES['%(name)s is larger than %(n)s MB, the most that can be uploaded here.'] = '%(name)s nagyobb, mint %(n)s MB, ami az ide feltölthető legnagyobb méret.'
MESSAGES['Copied as %(name)s.'] = 'Másolva %(name)s néven.'
MESSAGES['Choose at least one file or folder.'] = 'Válasszon legalább egy fájlt vagy mappát.'
MESSAGES['Done: %(done)s. Not done: %(failed)s. %(reason)s'] = 'Kész: %(done)s. Nem sikerült: %(failed)s. %(reason)s'
MESSAGES['Moved: %(n)s.'] = 'Áthelyezve: %(n)s.'
MESSAGES['Copied: %(n)s.'] = 'Másolva: %(n)s.'
MESSAGES['Moved to the trash: %(n)s.'] = 'A lomtárba került: %(n)s.'
MESSAGES['That is more than %(n)s MB, the most a zip may hold. Choose less.'] = 'Ez több mint %(n)s MB, amennyit egy zip legfeljebb tartalmazhat. Válasszon kevesebbet.'
MESSAGES['Removed for good.'] = 'Véglegesen eltávolítva.'
MESSAGES['There is no text to save.'] = 'Nincs menthető szöveg.'
MESSAGES['At most %(n)s files or folders at once.'] = 'Egyszerre legfeljebb %(n)s fájl vagy mappa.'
MESSAGES['That is not something to do.'] = 'Ez nem végezhető el.'
MESSAGES['Choose a folder.'] = 'Válasszon mappát.'
MESSAGES['No folder chosen yet.'] = 'Még nincs mappa kiválasztva.'
MESSAGES['Move to which folder?'] = 'Melyik mappába kerüljön át?'
MESSAGES['Move here'] = 'Áthelyezés ide'
MESSAGES['Copy to which folder?'] = 'Melyik mappába másolja?'
MESSAGES['Copy here'] = 'Másolás ide'
MESSAGES['%(n)s selected'] = 'Kijelölve: %(n)s'
MESSAGES['Move the %(n)s selected to the trash? They can be restored from there.'] = 'A lomtárba helyezi a kijelölteket (%(n)s)? Onnan visszaállíthatók.'
MESSAGES['shared sign-in'] = 'közös bejelentkezés'
MESSAGES['each person signs in'] = 'mindenki maga jelentkezik be'
MESSAGES['%(count)s signed in'] = '%(count)s bejelentkezve'
MESSAGES['How it is signed in to'] = 'Hogyan lehet bejelentkezni'
MESSAGES['Nothing — the server is open'] = 'Sehogy — a szerver nyitott'
MESSAGES['A secret this instance sends'] = 'Titok, amelyet ez a példány küld'
MESSAGES["OAuth — people sign in at the server's provider"] = 'OAuth — az emberek a szerver szolgáltatójánál jelentkeznek be'
MESSAGES['Where to sign in is read from the server itself. Most servers also register this instance by themselves, and the three fields below stay empty.'] = 'A bejelentkezés helyét magáról a szerverről olvassuk ki. A legtöbb szerver ezt a példányt magától is regisztrálja, és az alábbi három mező üres marad.'
MESSAGES['Client ID'] = 'Kliensazonosító'
MESSAGES['Only for a provider where applications are registered by hand. The redirect address to register there is <code>%(address)s</code>.'] = 'Csak olyan szolgáltatóhoz, ahol az alkalmazásokat kézzel regisztrálják. Az ott regisztrálandó átirányítási cím: <code>%(address)s</code>.'
MESSAGES['Client secret'] = 'Klienstitok'
MESSAGES['Separated by spaces. Empty asks for what the server itself names.'] = 'Szóközzel elválasztva. Üresen azt kéri, amit maga a szerver megnevez.'
MESSAGES['One shared sign-in for everyone allowed to use this server'] = 'Egy közös bejelentkezés mindenkinek, aki ezt a szervert használhatja'
MESSAGES["Off, each person signs in with an account of their own, and a person who has not is not offered this server's tools. On, an administrator signs in once and everyone acts as that account: whatever it may read or change there, every one of them may, through a model."] = 'Kikapcsolva mindenki a saját fiókjával jelentkezik be, és aki nem tette meg, annak a szerver eszközei nem érhetők el. Bekapcsolva egy rendszergazda egyszer bejelentkezik, és mindenki ennek a fióknak a nevében jár el: amit az ott olvashat vagy módosíthat, azt egy modellen keresztül mindegyikük megteheti.'
MESSAGES['Signed in now: %(count)s. Changing the address or the client signs everyone out.'] = 'Most bejelentkezve: %(count)s. A cím vagy a kliens módosítása mindenkit kijelentkeztet.'
MESSAGES['Sign in to an MCP server'] = 'Bejelentkezés egy MCP-szerverre'
MESSAGES["Signed in. The server's tools are offered in your chats from now on. You can close this tab."] = 'Bejelentkezve. A szerver eszközei mostantól elérhetők a csevegéseiben. Ezt a lapot bezárhatja.'
MESSAGES['Server'] = 'Szerver'
MESSAGES['Address'] = 'Cím'
MESSAGES['This server has one shared sign-in. Everyone allowed to use it acts as the account you sign in with.'] = 'Ennek a szervernek egy közös bejelentkezése van. Mindenki, aki használhatja, annak a fióknak a nevében jár el, amellyel Ön bejelentkezik.'
MESSAGES['You reached this instance over plain HTTP. Most providers only send a sign-in back to an https address, and may refuse this one.'] = 'Ezt a példányt titkosítatlan HTTP-n érte el. A legtöbb szolgáltató csak https-címre küldi vissza a bejelentkezést, és ezt elutasíthatja.'
MESSAGES["The provider's page is ready."] = 'A szolgáltató oldala készen áll.'
MESSAGES['Continue to the provider'] = 'Tovább a szolgáltatóhoz'
MESSAGES["You are sent to the server's own sign-in page and come back here. This instance keeps the sign-in encrypted and never shows it."] = 'A szerver saját bejelentkezési oldalára kerül, majd ide tér vissza. Ez a példány a bejelentkezést titkosítva őrzi, és soha nem jeleníti meg.'
MESSAGES['This server has one shared sign-in, which an administrator makes.'] = 'Ennek a szervernek egy közös bejelentkezése van, amelyet egy rendszergazda végez el.'
MESSAGES['Back to settings'] = 'Vissza a beállításokhoz'
MESSAGES['signed in'] = 'bejelentkezve'
MESSAGES['as %(account)s'] = 'mint %(account)s'
MESSAGES['by %(who)s'] = 'bejelentkeztette: %(who)s'
MESSAGES['renewed by itself'] = 'magától megújul'
MESSAGES['until %(when)s'] = 'eddig: %(when)s'
MESSAGES['needs sign-in'] = 'be kell jelentkezni'
MESSAGES['not signed in'] = 'nincs bejelentkezve'
MESSAGES['%Y-%m-%d %H:%M'] = '%Y-%m-%d %H:%M'
MESSAGES['Sign-ins to MCP servers'] = 'Bejelentkezések MCP-szerverekre'
MESSAGES["These servers are used with an account of your own there. A server's tools are offered in your chats while you are signed in to it."] = 'Ezeket a szervereket az ottani saját fiókjával használja. Egy szerver eszközei addig érhetők el a csevegéseiben, amíg be van jelentkezve rá.'
MESSAGES['Added %(name)s. Sign in to it to discover its tools.'] = '%(name)s hozzáadva. Jelentkezzen be rá, hogy kiderüljenek az eszközei.'
MESSAGES['Signed out of %(name)s, and its provider withdrew the sign-in.'] = 'Kijelentkezett innen: %(name)s, és a szolgáltató visszavonta a bejelentkezést.'
MESSAGES['Signed out of %(name)s.'] = 'Kijelentkezett innen: %(name)s.'
MESSAGES['This cell is longer than is shown here.'] = 'Ez a cella hosszabb, mint ami itt látszik.'
MESSAGES['A picture the notebook made'] = 'Egy kép, amelyet a jegyzetfüzet készített'
MESSAGES['An output of the type %(type)s is not shown here.'] = 'A(z) %(type)s típusú kimenet itt nem jelenik meg.'
MESSAGES['This notebook has no cells.'] = 'Ennek a jegyzetfüzetnek nincsenek cellái.'
MESSAGES['%(n)s more cells are not shown.'] = 'További %(n)s cella nem jelenik meg.'
MESSAGES['Show as text'] = 'Megjelenítés szövegként'
MESSAGES['%(name)s, drawn sealed off from this application'] = '%(name)s, ettől az alkalmazástól elzárva kirajzolva'
MESSAGES['What is inside this kind of archive cannot be listed here.'] = 'Az ilyen fajta archívum tartalma itt nem listázható.'
MESSAGES['This archive could not be read.'] = 'Ezt az archívumot nem sikerült beolvasni.'
MESSAGES['Only the first %(n)s entries are listed.'] = 'Csak az első %(n)s bejegyzés szerepel a listában.'
MESSAGES['%(n)s entries. Nothing is unpacked here.'] = '%(n)s bejegyzés. Itt semmi sincs kicsomagolva.'
MESSAGES['There is no viewer for this kind of file.'] = 'Ehhez a fájlfajtához nincs megjelenítő.'
MESSAGES['Only the first rows and columns are laid out. The text has all of it.'] = 'Csak az első sorok és oszlopok kerültek táblázatba. A szöveg mindent tartalmaz.'
MESSAGES['Show as a table'] = 'Megjelenítés táblázatként'
MESSAGES['This file could not be shown here. It can still be downloaded.'] = 'Ezt a fájlt itt nem sikerült megjeleníteni. Továbbra is letölthető.'
MESSAGES['More pages'] = 'További oldalak'
MESSAGES['This model is stored in a way this viewer cannot read. It can still be downloaded.'] = 'Ez a modell olyan módon van tárolva, amelyet ez a megjelenítő nem tud olvasni. Továbbra is letölthető.'
MESSAGES['This model keeps its data in other files, which cannot be read here. It can still be downloaded.'] = 'Ez a modell más fájlokban tartja az adatait, amelyek itt nem olvashatók. Továbbra is letölthető.'
MESSAGES['This browser cannot draw 3D here.'] = 'Ez a böngésző itt nem tud 3D-t rajzolni.'
MESSAGES['Drag to turn it, scroll to zoom.'] = 'Húzással forgatható, görgetéssel nagyítható.'
MESSAGES['Only part of this model is drawn.'] = 'Ennek a modellnek csak egy része van kirajzolva.'

# --- The unified Connections, Models and Media pages (2.x): 171 strings ---
MESSAGES['Test'] = 'Tesztelés'
MESSAGES['Media'] = 'Média'
MESSAGES['%(name)s is on. Switch it off — applies at once.'] = 'A(z) %(name)s be van kapcsolva. Kikapcsolás – azonnal érvénybe lép.'
MESSAGES['%(name)s is off. Switch it on — applies at once.'] = 'A(z) %(name)s ki van kapcsolva. Bekapcsolás – azonnal érvénybe lép.'
MESSAGES['Applies at once'] = 'Azonnal érvénybe lép'
MESSAGES['Off'] = 'Ki'
MESSAGES['Sections'] = 'Szakaszok'
MESSAGES['Where it is'] = 'Hol található'
MESSAGES['Enabled — its models are offered'] = 'Engedélyezve – modelljei elérhetők'
MESSAGES['Options'] = 'Opciók'
MESSAGES['Longest generation, in seconds'] = 'Leghosszabb generálás, másodpercben'
MESSAGES['A generation is tens of seconds, and a queue in front of it can be minutes. After this long the reply stops waiting.'] = 'Egy generálás több tíz másodpercig tart, az előtte álló sor pedig percekig is. Ennyi idő után a válasz nem vár tovább.'
MESSAGES["Preserve VRAM: unload the chat's model while this ComfyUI draws"] = 'VRAM kímélése: a csevegés modelljének kiürítése, amíg ez a ComfyUI rajzol'
MESSAGES["For a machine that cannot hold a chat model and a checkpoint at once. The chat's connection is asked to unload (its Unload URL), and the ComfyUI is freed afterwards. It makes every picture slower; leave it off where there is memory for both."] = 'Olyan géphez, amely nem tud egyszerre csevegőmodellt és checkpointot betöltve tartani. A csevegés kapcsolatát megkérjük a kiürítésre (a kiürítési URL-jén), utána pedig a ComfyUI-t szabadítjuk fel. Minden képet lassabbá tesz; hagyja kikapcsolva, ahol mindkettőre van memória.'
MESSAGES['What it was found to have'] = 'Amit találtunk rajta'
MESSAGES['%(samplers)s samplers and %(schedulers)s schedulers. Its checkpoints are under Models. Test asks again.'] = '%(samplers)s mintavételező és %(schedulers)s ütemező. A checkpointjai a Modellek alatt vannak. A Tesztelés újra lekérdezi.'
MESSAGES["Everything this connection offers: the chat models it lists, and the speech and picture models added to it. A line opens the model's own page."] = 'Minden, amit ez a kapcsolat kínál: az általa listázott csevegőmodellek, valamint a hozzáadott beszéd- és képmodellek. Egy sor a modell saját oldalát nyitja meg.'
MESSAGES["A ComfyUI's models are its checkpoints. Refresh asks it which it has; a new one arrives switched off, so a list you narrowed stays narrow."] = 'Egy ComfyUI modelljei a checkpointjai. A Frissítés megkérdezi tőle, melyek vannak meg neki; az új kikapcsolva érkezik, így a leszűkített lista szűk marad.'
MESSAGES["A speech server's models are the ids it is asked with: one that transcribes, one that reads aloud. They are typed, not found."] = 'Egy beszédszerver modelljei azok az azonosítók, amelyekkel megszólítjuk: egy, amely átír, és egy, amely felolvas. Ezeket be kell írni, nem a rendszer találja meg őket.'
MESSAGES['Refresh from the provider'] = 'Frissítés a szolgáltatótól'
MESSAGES['No models here yet.'] = 'Itt még nincsenek modellek.'
MESSAGES['Add a model'] = 'Modell hozzáadása'
MESSAGES['Capability'] = 'Képesség'
MESSAGES['Model id'] = 'Modellazonosító'
MESSAGES['As the provider spells it: the name sent with every request.'] = 'Ahogy a szolgáltató írja: a minden kéréssel elküldött név.'
MESSAGES['This provider documents: %(models)s.'] = 'A szolgáltató dokumentációja szerint: %(models)s.'
MESSAGES['Add model'] = 'Modell hozzáadása'
MESSAGES['Speech and pictures for its own chats'] = 'Beszéd és képek a saját csevegéseihez'
MESSAGES["A chat whose model is on this connection uses these when the switch is on and a model of that kind is ticked — the first ticked one. Otherwise, and once when this connection's own does not answer, the instance's default under Media is used; the result says which answered. A chat on another connection is never sent here unless you make one of these the default there."] = 'Az a csevegés, amelynek modellje ezen a kapcsolaton van, ezeket használja, ha a kapcsoló be van kapcsolva, és be van jelölve egy ilyen típusú modell – az első bejelölt. Egyébként, illetve egyszer akkor, ha a kapcsolat sajátja nem válaszol, a példány Média alatti alapértelmezettje lép életbe; az eredmény megmondja, melyik válaszolt. Másik kapcsolaton lévő csevegés soha nem kerül ide, hacsak Ön ott alapértelmezetté nem teszi ezek egyikét.'
MESSAGES['Its media models'] = 'Médiamodelljei'
MESSAGES["Ticked is on. A model's voice, options and price are on its own page; new ones are added under Models."] = 'A bejelölt be van kapcsolva. Egy modell hangja, opciói és ára a saját oldalán található; újakat a Modellek alatt lehet hozzáadni.'
MESSAGES['None yet. Add a speech or picture model under Models.'] = 'Még nincs. Adjon hozzá beszéd- vagy képmodellt a Modellek alatt.'
MESSAGES['A workflow is a ComfyUI graph with holes where the prompt, the checkpoint and the numbers go. A model picks one by the name and description you give it.'] = 'A munkafolyamat egy ComfyUI-gráf, amelyben üres helyek várják a promptot, a checkpointot és a számokat. A modell az Ön által megadott név és leírás alapján választ egyet.'
MESSAGES['every ComfyUI'] = 'minden ComfyUI'
MESSAGES['The first in the list'] = 'A lista első eleme'
MESSAGES['Used when neither the model nor the chat names one.'] = 'Akkor használjuk, ha sem a modell, sem a csevegés nem nevez meg egyet.'
MESSAGES['No workflow yet. Without one this ComfyUI has nothing to draw with.'] = 'Még nincs munkafolyamat. Enélkül ennek a ComfyUI-nak nincs mivel rajzolnia.'
MESSAGES['Remove this connection'] = 'Kapcsolat eltávolítása'
MESSAGES['Its models go with it: %(chat)s listed and %(media)s added. Existing chats keep their history, and a chat on one of its models has to be moved to another model to go on.'] = 'A modelljei vele együtt eltűnnek: %(chat)s listázott és %(media)s hozzáadott. A meglévő csevegések megőrzik előzményeiket, de az egyik modelljét használó csevegést a folytatáshoz másik modellre kell áthelyezni.'
MESSAGES['Its workflows stay, for every ComfyUI.'] = 'A munkafolyamatai megmaradnak, minden ComfyUI számára.'
MESSAGES['One of its models is a default under Media. Removing it leaves that default pointing at nothing until you choose another there: nothing is quietly served in its place.'] = 'Az egyik modellje alapértelmezett a Média alatt. Az eltávolítása után ez az alapértelmezés semmire sem mutat, amíg ott másikat nem választ: helyette csendben semmi sem lép életbe.'
MESSAGES['Add connection'] = 'Kapcsolat hozzáadása'
MESSAGES['What kind of connection'] = 'Milyen típusú kapcsolat'
MESSAGES['What is at the address? The kind decides which questions the form asks, and what the connection can offer.'] = 'Mi található a címen? A típus dönti el, mit kérdez az űrlap, és mit kínálhat a kapcsolat.'
MESSAGES['http://workstation:8188'] = 'http://workstation:8188'
MESSAGES['http://workstation:8000/v1'] = 'http://workstation:8000/v1'
MESSAGES['Where the ComfyUI answers, without a path. Its checkpoints, samplers and schedulers are asked for as soon as it is added.'] = 'Ahol a ComfyUI válaszol, útvonal nélkül. A checkpointjait, mintavételezőit és ütemezőit a hozzáadás után azonnal lekérdezzük.'
MESSAGES['The address whose <code>/audio/transcriptions</code> and <code>/audio/speech</code> are asked, usually ending in <code>/v1</code>. One server may do both, or only one.'] = 'Az a cím, amelynek <code>/audio/transcriptions</code> és <code>/audio/speech</code> végpontját megszólítjuk; általában <code>/v1</code>-re végződik. Egy szerver tudhatja mindkettőt, vagy csak az egyiket.'
MESSAGES['Speech'] = 'Beszéd'
MESSAGES["A connection is anything this instance reaches at an address: a provider of chat models, a ComfyUI that draws, a server that transcribes and reads aloud. What each one offers are models, listed under Models; a line here opens the connection's own page."] = 'Kapcsolat minden, amit ez a példány egy címen elér: csevegőmodellek szolgáltatója, egy rajzoló ComfyUI, egy átíró és felolvasó szerver. Amit mindegyik kínál, azok modellek, a Modellek alatt felsorolva; itt egy sor a kapcsolat saját oldalát nyitja meg.'
MESSAGES['No roads lead anywhere yet. Add a connection and its models appear under Models.'] = 'Még egyetlen út sem vezet sehová. Adjon hozzá egy kapcsolatot, és a modelljei megjelennek a Modellek alatt.'
MESSAGES['no models'] = 'nincs modell'
MESSAGES['Speech and pictures, for the whole instance: whether each is on, which model is the default, and what is not any one model\'s. Where it comes from is a <a href="/admin/connections">connection</a>, and how a model is asked is on the <a href="/admin/models">model\'s</a> own page.'] = 'Beszéd és képek az egész példányra: be van-e kapcsolva az egyes funkció, melyik modell az alapértelmezett, és mi az, ami nem egyetlen modellé. Hogy honnan származik, azt egy <a href="/admin/connections">kapcsolat</a> adja meg, az pedig, hogy egy modellt hogyan szólítunk meg, a <a href="/admin/models">modell</a> saját oldalán található.'
MESSAGES['Dictation is on'] = 'A diktálás be van kapcsolva'
MESSAGES['Read-aloud is on'] = 'A felolvasás be van kapcsolva'
MESSAGES['Image generation is on'] = 'A képgenerálás be van kapcsolva'
MESSAGES["Off is off for every source, a connection's own included."] = 'A kikapcsolás minden forrásra érvényes, a kapcsolat sajátjára is.'
MESSAGES['An address from an older release (it becomes a connection at the next start)'] = 'Egy korábbi kiadásból származó cím (a következő indításkor kapcsolattá válik)'
MESSAGES['Not chosen yet'] = 'Még nincs kiválasztva'
MESSAGES['(no longer available)'] = '(már nem érhető el)'
MESSAGES['Chosen from the models that are added and switched on. It serves every chat whose own connection has none of its own.'] = 'A hozzáadott és bekapcsolt modellek közül választható. Minden olyan csevegést kiszolgál, amelynek saját kapcsolatán nincs saját modell.'
MESSAGES["Open the default model's page"] = 'Az alapértelmezett modell oldalának megnyitása'
MESSAGES['The model chosen as the default can no longer serve: it was removed, switched off, or its connection was. Until you choose again nothing is served by default.'] = 'Az alapértelmezettnek választott modell már nem tud kiszolgálni: eltávolították, kikapcsolták, vagy ez történt a kapcsolatával. Amíg újra nem választ, alapértelmezésként semmi sem szolgál ki.'
MESSAGES['No model of this kind is added yet. Add one on a <a href="/admin/connections">connection</a>\'s Models tab.'] = 'Ilyen típusú modell még nincs hozzáadva. Adjon hozzá egyet egy <a href="/admin/connections">kapcsolat</a> Modellek lapján.'
MESSAGES['The order sources are tried in'] = 'A források kipróbálásának sorrendje'
MESSAGES["The chat's own connection, where that connection is set to use its own:"] = 'A csevegés saját kapcsolata, ha az a kapcsolat a sajátjai használatára van állítva:'
MESSAGES['none is, at present.'] = 'jelenleg egyik sem.'
MESSAGES['The default above:'] = 'A fenti alapértelmezett:'
MESSAGES['nothing.'] = 'semmi.'
MESSAGES["One step, in this direction only, and the answer says which source gave it. A chat on a local model is never sent to a provider unless that provider's model is the default here."] = 'Egyetlen lépés, csak ebben az irányban, és a válasz megmondja, melyik forrás adta. Helyi modellen futó csevegés soha nem kerül szolgáltatóhoz, hacsak nem annak a szolgáltatónak a modellje itt az alapértelmezett.'
MESSAGES['Read replies aloud by default'] = 'Válaszok felolvasása alapértelmezésként'
MESSAGES["Where each person's own setting starts. It forces nothing on anyone."] = 'Innen indul mindenki saját beállítása. Senkire sem kényszerít rá semmit.'
MESSAGES['Review of generated pictures'] = 'A generált képek ellenőrzése'
MESSAGES["A vision model looks at what a ComfyUI drew and says whether to keep it. A provider's model is never reviewed: every retry would be a picture somebody pays for."] = 'Egy képfelismerő modell megnézi, mit rajzolt a ComfyUI, és megmondja, megtartandó-e. Szolgáltató modelljét soha nem ellenőrizzük: minden újrapróbálkozás egy kép lenne, amelyért valaki fizet.'
MESSAGES['Review each picture before it is kept'] = 'Minden kép ellenőrzése, mielőtt megtartjuk'
MESSAGES["The chat's own, when it has vision"] = 'A csevegés sajátja, ha képfelismerő'
MESSAGES['Only models marked as having vision can review.'] = 'Csak a képfelismerőként jelölt modellek ellenőrizhetnek.'
MESSAGES['Tries'] = 'Próbálkozások'
MESSAGES['How many pictures may be drawn for one request before the last is kept.'] = 'Hány kép rajzolható egy kérésre, mielőtt az utolsót megtartjuk.'
MESSAGES['Limits and price'] = 'Korlátok és ár'
MESSAGES['Pictures per API request'] = 'Képek API-kérésenként'
MESSAGES['The most one <code>/v1/images/generations</code> may ask for.'] = 'A legtöbb, amit egy <code>/v1/images/generations</code> kérés kérhet.'
MESSAGES['Price per picture'] = 'Ár képenként'
MESSAGES['For a picture a ComfyUI draws, unless its checkpoint has a price of its own.'] = 'ComfyUI által rajzolt képre, hacsak a checkpointjának nincs saját ára.'
MESSAGES['Instructions to the model'] = 'Utasítások a modellnek'
MESSAGES["Given to every model that can draw, beside the tool's own guidance. Where “always add these words to the negative prompt” lives."] = 'Minden rajzolni tudó modell megkapja, az eszköz saját útmutatása mellett. Ide való az, hogy „ezeket a szavakat mindig add hozzá a negatív prompthoz”.'
MESSAGES['Drawing defaults for a ComfyUI'] = 'Rajzolási alapértékek ComfyUI-hoz'
MESSAGES["What a generation uses when neither the request nor the checkpoint's own page says. Empty is no opinion: the built-in floor applies."] = 'Amit egy generálás használ, ha sem a kérés, sem a checkpoint saját oldala nem mond mást. Az üres mező azt jelenti, nincs megkötés: a beépített alsó határ érvényes.'
MESSAGES['CFG'] = 'CFG'
MESSAGES['Pictures per run'] = 'Kép futtatásonként'
MESSAGES['What to keep out of every picture, unless the request says its own.'] = 'Aminek minden képről ki kell maradnia, hacsak a kérés nem ad meg sajátot.'
MESSAGES['Kept and listed. Nothing on this instance asks a model of this capability for anything yet.'] = 'Megőrizve és listázva. Ezen a példányon még semmi sem kér semmit ilyen képességű modelltől.'
MESSAGES["There is no Test for a provider's picture model: the only test would be a picture somebody pays for."] = 'Szolgáltató képmodelljéhez nincs Tesztelés: az egyetlen teszt egy kép lenne, amelyért valaki fizet.'
MESSAGES['For whoever administers this instance next: what it is, and why it is here.'] = 'Annak, aki legközelebb felügyeli ezt a példányt: mi ez, és miért van itt.'
MESSAGES['On — may be used'] = 'Be – használható'
MESSAGES['Off, it cannot be the default and is not offered to a chat.'] = 'Kikapcsolva nem lehet alapértelmezett, és csevegésnek sem kínáljuk fel.'
MESSAGES["Off, it serves neither its connection's own chats nor as the default."] = 'Kikapcsolva sem a kapcsolata saját csevegéseit nem szolgálja ki, sem alapértelmezettként nem szolgál.'
MESSAGES["This model's connection is a subscription. What it does is counted and never priced: a figure would be made up."] = 'Ennek a modellnek a kapcsolata előfizetés. Amit végez, azt számoljuk, de soha nem árazzuk: az összeg kitalált volna.'
MESSAGES["What one picture from this checkpoint costs. Empty takes the instance's price per picture, under Media."] = 'Mennyibe kerül egy kép ebből a checkpointból. Üresen a példány képenkénti árát veszi át a Média alól.'
MESSAGES["In the connection's currency, in the unit the provider bills in. Empty is free, which is what a server of your own is."] = 'A kapcsolat pénznemében, abban az egységben, amelyben a szolgáltató számláz. Az üres ingyenest jelent, ami egy saját szerverre igaz is.'
MESSAGES['How this model is asked'] = 'Hogyan szólítjuk meg ezt a modellt'
MESSAGES["Each of these is this model's own. An empty box is no opinion: the instance's setting, or the provider's own default, applies."] = 'Ezek mindegyike ennek a modellnek a sajátja. Az üres mező azt jelenti, nincs megkötés: a példány beállítása vagy a szolgáltató saját alapértelmezése érvényes.'
MESSAGES["The server's own"] = 'A szerver sajátja'
MESSAGES['Read in when a person has chosen none of their own.'] = 'Ezzel olvasunk fel, ha valaki nem választott sajátot.'
MESSAGES["0.25 to 4. A person's own speed wins."] = '0,25 és 4 között. A személy saját sebessége az erősebb.'
MESSAGES['Audio format'] = 'Hangformátum'
MESSAGES['What the model is asked to answer in.'] = 'Amilyen formátumban a modelltől a választ kérjük.'
MESSAGES['Language hint'] = 'Nyelvi tipp'
MESSAGES['A code such as en or sk. Empty lets the model detect it, which it usually does best.'] = 'Egy kód, például en vagy sk. Üresen a modell ismeri fel, és ez általában a legjobb.'
MESSAGES['More is slower, not always better.'] = 'A több lassabb, de nem mindig jobb.'
MESSAGES['How closely to follow the prompt.'] = 'Mennyire szorosan kövesse a promptot.'
MESSAGES['Voices'] = 'Hangok'
MESSAGES['one voice per line'] = 'soronként egy hang'
MESSAGES['The voices this model has, one per line: what a person chooses from where this model is the default. Empty asks the server each time.'] = 'A modell hangjai, soronként egy: ezek közül választhat valaki ott, ahol ez a modell az alapértelmezett. Üresen minden alkalommal a szervert kérdezzük meg.'
MESSAGES['Ask the server for its voices'] = 'A szerver hangjainak lekérdezése'
MESSAGES['Sizes'] = 'Méretek'
MESSAGES['Width x height, one per line; the first is what a picture is drawn at when nothing asks for a size.'] = 'Szélesség x magasság, soronként egy; az első az a méret, amelyben a kép készül, ha semmi sem kér méretet.'
MESSAGES['Remove this model'] = 'Modell eltávolítása'
MESSAGES['It is taken off its connection, with its options and its price. Nothing is deleted at the provider.'] = 'Lekerül a kapcsolatáról, az opcióival és az árával együtt. A szolgáltatónál semmi sem törlődik.'
MESSAGES['A checkpoint the ComfyUI still has comes back, switched off, at the next refresh.'] = 'Az a checkpoint, amely még megvan a ComfyUI-nak, a következő frissítéskor kikapcsolva visszatér.'
MESSAGES['This is a default under Media. Removing it leaves that default pointing at nothing until you choose another there: nothing is quietly served in its place.'] = 'Ez alapértelmezett a Média alatt. Az eltávolítása után ez az alapértelmezés semmire sem mutat, amíg ott másikat nem választ: helyette csendben semmi sem lép életbe.'
MESSAGES['Remove the model “%(name)s” from %(connection)s?'] = 'Eltávolítja a(z) „%(name)s” modellt innen: %(connection)s?'
MESSAGES['Icon'] = 'Ikon'
MESSAGES['Limits'] = 'Korlátok'
MESSAGES['Longest reply'] = 'Leghosszabb válasz'
MESSAGES['The endpoint says this model writes at most %(n)s tokens in one reply. A ceiling only: no request asks for all of it by default.'] = 'A végpont szerint ez a modell egy válaszban legfeljebb %(n)s tokent ír. Ez csak felső határ: alapértelmezésként egyetlen kérés sem kéri az egészet.'
MESSAGES['The endpoint does not say how much this model can write in one reply.'] = 'A végpont nem közli, mennyit tud ez a modell egy válaszban írni.'
MESSAGES['Pages and plans'] = 'Oldalak és csomagok'
MESSAGES['Interactive use only'] = 'Csak interaktív használat'
MESSAGES['Yes — from its connection, <a href="/admin/connections/%(id)s">%(name)s</a>, a provider\'s plan: a person\'s own turns only, never scheduled or background work.'] = 'Igen – a kapcsolata, a(z) <a href="/admin/connections/%(id)s">%(name)s</a> miatt, amely egy szolgáltató csomagja: csak egy személy saját lépései, ütemezett vagy háttérmunka soha.'
MESSAGES['No. Its connection allows scheduled and background work.'] = 'Nem. A kapcsolata engedélyezi az ütemezett és a háttérmunkát.'
MESSAGES["Every model of every connection, whatever it is for: chat, embedding, speech, pictures. A line opens the model's own page; the switch at its end turns it on or off at once."] = 'Minden kapcsolat minden modellje, bármire való is: csevegés, beágyazás, beszéd, képek. Egy sor a modell saját oldalát nyitja meg; a sor végén lévő kapcsoló azonnal be- vagy kikapcsolja.'
MESSAGES['The order of the chat models here is the order people see in the picker, and the <strong>default</strong> is what a new chat starts with.'] = 'A csevegőmodellek itteni sorrendje az, amelyet a felhasználók a modellválasztóban látnak, az <strong>alapértelmezett</strong> pedig az, amellyel egy új csevegés indul.'
MESSAGES['Every capability'] = 'Minden képesség'
MESSAGES['On or off'] = 'Be vagy ki'
MESSAGES['On and off'] = 'Be és ki'
MESSAGES['Select every chat model on this page'] = 'Az oldal összes csevegőmodelljének kijelölése'
MESSAGES["Drag a chat model's handle to put the picker in order."] = 'A modellválasztó sorrendjéhez húzza a csevegőmodell fogantyúját.'
MESSAGES['Every ComfyUI'] = 'Minden ComfyUI'
MESSAGES["The ComfyUI this graph was written for: it needs that one's nodes and models. Offered only where that ComfyUI draws."] = 'Az a ComfyUI, amelyhez ez a gráf készült: annak a csomópontjaira és modelljeire van szüksége. Csak ott kínáljuk fel, ahol az a ComfyUI rajzol.'
MESSAGES['%(name)s was a default under Media. Choose another there: until then nothing is served by default.'] = 'A(z) %(name)s alapértelmezett volt a Média alatt. Válasszon ott másikat: addig alapértelmezésként semmi sem szolgál ki.'
MESSAGES['Overview'] = 'Áttekintés'
MESSAGES['That page does not exist.'] = 'Ez az oldal nem létezik.'
MESSAGES["A server of your own, or any cloud that speaks OpenAI's API. Chat and embedding models; speech and pictures too where it has them."] = 'Saját szerver vagy bármely felhő, amely az OpenAI API-ját beszéli. Csevegő- és beágyazómodellek; beszéd és képek is, ahol vannak.'
MESSAGES['Chat models, and its speech and picture models.'] = 'Csevegőmodellek, valamint a beszéd- és képmodelljei.'
MESSAGES['Chat models.'] = 'Csevegőmodellek.'
MESSAGES['Chat models, with a balance to read.'] = 'Csevegőmodellek, lekérdezhető egyenleggel.'
MESSAGES["Many providers' chat models behind one key."] = 'Sok szolgáltató csevegőmodelljei egyetlen kulcs mögött.'
MESSAGES['Qwen and more, paid as used: chat, speech and picture models.'] = 'Qwen és mások, használat alapján fizetve: csevegő-, beszéd- és képmodellek.'
MESSAGES["A subscription, for a person's own turns only."] = 'Előfizetés, csak egy személy saját lépéseihez.'
MESSAGES['A server that transcribes and reads aloud, such as whisper.cpp or Kokoro. No chat models.'] = 'Átíró és felolvasó szerver, például whisper.cpp vagy Kokoro. Csevegőmodellek nélkül.'
MESSAGES['Pictures drawn with your own workflows and checkpoints. No chat models.'] = 'A saját munkafolyamataival és checkpointjaival rajzolt képek. Csevegőmodellek nélkül.'
MESSAGES['This connection cannot have a model of that kind.'] = 'Ennek a kapcsolatnak nem lehet ilyen típusú modellje.'
MESSAGES["Type the model's id."] = 'Írja be a modell azonosítóját.'
MESSAGES['That model is already here.'] = 'Ez a modell már itt van.'
MESSAGES['This connection has as many models as it can keep.'] = 'Ennek a kapcsolatnak már annyi modellje van, amennyit tárolni tud.'
MESSAGES["%(name)s · the chat's checkpoint, or its first"] = '%(name)s · a csevegés checkpointja, vagy az első'
MESSAGES['The server listed no voices. Type them below.'] = 'A szerver nem sorolt fel hangokat. Írja be őket alább.'
MESSAGES['Found %(count)s voices.'] = '%(count)s hang található.'
MESSAGES['Only a model that is switched on, on a connection that is on, can be the default.'] = 'Csak bekapcsolt kapcsolaton lévő, bekapcsolt modell lehet alapértelmezett.'
MESSAGES['Removed.'] = 'Eltávolítva.'
MESSAGES['Limits and reasoning'] = 'Korlátok és gondolkodás'
MESSAGES['Speech server (OpenAI-compatible transcriptions and speech)'] = 'Beszédszerver (OpenAI-kompatibilis átírás és beszéd)'
MESSAGES['Picture editing'] = 'Képszerkesztés'
MESSAGES['Video'] = 'Videó'
MESSAGES['Music'] = 'Zene'
MESSAGES['3D models'] = '3D-modellek'
MESSAGES['The ComfyUI has this checkpoint.'] = 'A ComfyUI-nak megvan ez a checkpoint.'
MESSAGES['The ComfyUI answered, and does not list this checkpoint.'] = 'A ComfyUI válaszolt, de nem sorolja fel ezt a checkpointot.'
MESSAGES['There is nothing to try for this model without generating something.'] = 'Ennél a modellnél nincs mit kipróbálni anélkül, hogy valami generálódna.'
MESSAGES['%(name)s has no model switched on yet. Add one under Models, then test again.'] = 'A(z) %(name)s kapcsolaton még nincs bekapcsolt modell. Adjon hozzá egyet a Modellek alatt, majd tesztelje újra.'
MESSAGES['Import a workflow'] = 'Munkafolyamat importálása'
MESSAGES['Starters for the other kinds'] = 'Kiinduló sablonok a többi fajtához'
MESSAGES["One way to make each kind of thing, built on ComfyUI's own nodes. Each names model files you must have, and none has been run against your ComfyUI: add one, press Test on its page, and switch it on once Test passes."] = 'Egy-egy mód minden fajta dolog elkészítésére, a ComfyUI saját csomópontjaira építve. Mindegyik megnevez modellfájlokat, amelyekkel rendelkeznie kell, és egyiket sem futtattuk az Ön ComfyUI-ján: adjon hozzá egyet, nyomja meg az oldalán a Tesztelés gombot, és kapcsolja be, amint a Tesztelés sikeres.'
MESSAGES['For pictures. Which workflow makes an edit, a video, music or a 3D model is chosen under Media.'] = 'Képekhez. Azt, hogy melyik munkafolyamat készít szerkesztést, videót, zenét vagy 3D modellt, a Média alatt lehet kiválasztani.'
MESSAGES['This is on'] = 'Be van kapcsolva'
MESSAGES['On a ComfyUI, add a workflow of this kind on its Workflows tab: a starter is offered there.'] = 'ComfyUI esetén adjon hozzá ilyen fajtájú munkafolyamatot annak Munkafolyamatok lapján: ott kiinduló sablont is talál.'
MESSAGES['This takes minutes, so it runs as a job: the chat is answered at once and told when it is ready.'] = 'Ez percekig tart, ezért feladatként fut: a csevegés azonnal választ kap, és értesül, amikor elkészült.'
MESSAGES["A ComfyUI makes these with a workflow of this kind; a provider with a model of this kind. A provider's model has its own price on its page."] = 'A ComfyUI ilyen fajtájú munkafolyamattal készíti ezeket, a szolgáltató ilyen fajtájú modellel. A szolgáltató modelljének saját ára van a saját oldalán.'
MESSAGES['Price on a ComfyUI'] = 'Ár ComfyUI esetén'
MESSAGES['Longest, in seconds'] = 'Leghosszabb, másodpercben'
MESSAGES['Largest file kept, in MB'] = 'Legnagyobb megőrzött fájl, MB-ban'
MESSAGES['Jobs one person may have at once'] = 'Egy személy egyidejű feladatainak száma'
MESSAGES['For video, music and 3D models together.'] = 'Videóra, zenére és 3D modellekre együtt.'
MESSAGES['Give up after, in minutes'] = 'Feladás ennyi perc után'
MESSAGES["A starter: it was written from ComfyUI's stock nodes and has not been run against your ComfyUI. It is added switched off."] = 'Kiinduló sablon: a ComfyUI alapcsomópontjaiból készült, és nem futtattuk az Ön ComfyUI-ján. Kikapcsolva kerül hozzáadásra.'
MESSAGES['Imported and not saved yet: look the placeholders over, give it a name, and add it. It is added switched off.'] = 'Importálva, de még nincs mentve: nézze át a helyőrzőket, adjon neki nevet, és adja hozzá. Kikapcsolva kerül hozzáadásra.'
MESSAGES['After adding it, press Test on its page; switch it on once Test passes.'] = 'Hozzáadás után nyomja meg az oldalán a Tesztelés gombot; kapcsolja be, amint a Tesztelés sikeres.'
MESSAGES['What it makes'] = 'Mit készít'
MESSAGES['A picture, an edited picture, a video, music or a 3D model. It decides which tool uses it and which file is taken from what the run saves.'] = 'Képet, szerkesztett képet, videót, zenét vagy 3D modellt. Ez dönti el, melyik eszköz használja, és melyik fájlt vesszük abból, amit a futtatás elment.'
MESSAGES['What this workflow uses'] = 'Mit használ ez a munkafolyamat'
MESSAGES['Placeholders it uses'] = 'Az általa használt helyőrzők'
MESSAGES['Its kind requires'] = 'A fajtája megköveteli'
MESSAGES['(missing)'] = '(hiányzik)'
MESSAGES['Model files it expects'] = 'Az általa várt modellfájlok'
MESSAGES['None named outright.'] = 'Egy sincs kifejezetten megnevezve.'
MESSAGES["The files must be in the ComfyUI's model folders under exactly these names. Nothing here checks that: Test does."] = 'A fájloknak pontosan ezeken a neveken kell a ComfyUI modellmappáiban lenniük. Ezt itt semmi sem ellenőrzi: a Tesztelés igen.'
MESSAGES['Last test failed: %(why)s'] = 'Az utolsó teszt sikertelen volt: %(why)s'
MESSAGES['Last test passed.'] = 'Az utolsó teszt sikeres volt.'
MESSAGES['Not tested against a ComfyUI yet.'] = 'Még nem volt ComfyUI-n tesztelve.'
MESSAGES['Runs the saved workflow once against its ComfyUI. It can take minutes.'] = 'Egyszer lefuttatja a mentett munkafolyamatot a saját ComfyUI-ján. Ez percekig is eltarthat.'
MESSAGES['Test this workflow'] = 'A munkafolyamat tesztelése'
MESSAGES['Paste or choose a workflow exported from ComfyUI with <strong>Export (API)</strong>. You are shown where placeholders would go before anything is changed, and nothing is saved until you add it.'] = 'Illesszen be vagy válasszon ki egy munkafolyamatot, amelyet a ComfyUI-ból az <strong>Export (API)</strong> paranccsal exportáltak. Mielőtt bármi megváltozna, megmutatjuk, hová kerülnének a helyőrzők, és semmi sem kerül mentésre, amíg hozzá nem adja.'
MESSAGES['A file'] = 'Fájl'
MESSAGES['Or pasted'] = 'Vagy beillesztve'
MESSAGES['Read it'] = 'Beolvasás'
MESSAGES['%(n)s nodes were read. Below is each place a placeholder is proposed, from what kind of node it is. Untick what you do not want; nothing else in the workflow is touched.'] = '%(n)s csomópontot olvastunk be. Alább látható minden hely, ahová helyőrzőt javaslunk, a csomópont fajtája alapján. Vegye ki a jelölést abból, amit nem szeretne; a munkafolyamatban semmi máshoz nem nyúlunk.'
MESSAGES['Read from its save nodes. Change it if that is wrong.'] = 'A mentő csomópontjaiból kiolvasva. Módosítsa, ha téves.'
MESSAGES['in node %(node)s (%(cls)s), input %(input)s'] = 'a(z) %(node)s csomópontban (%(cls)s), bemenet: %(input)s'
MESSAGES['now: %(value)s'] = 'most: %(value)s'
MESSAGES['Nothing was proposed.'] = 'Nem volt javaslat.'
MESSAGES['Use these and continue'] = 'Ezek használata és folytatás'
MESSAGES['Waiting to start'] = 'Indulásra vár'
MESSAGES['Being made'] = 'Készül'
MESSAGES['Cancelled'] = 'Megszakítva'
MESSAGES['Given up on'] = 'Feladva'
MESSAGES['A workflow of this kind needs %(placeholder)s, and this one never uses it.'] = 'Az ilyen fajtájú munkafolyamathoz szükséges: %(placeholder)s, és ez sehol sem használja.'
MESSAGES['There is no ComfyUI connection to test it on.'] = 'Nincs ComfyUI-kapcsolat, amelyen tesztelni lehetne.'
MESSAGES['It did not pass: %(why)s'] = 'Nem volt sikeres: %(why)s'
MESSAGES['It ran on %(name)s and made: %(what)s'] = 'Lefutott itt: %(name)s, és ezt készítette: %(what)s'
MESSAGES['That job no longer exists.'] = 'Ez a feladat már nem létezik.'
MESSAGES['per second'] = 'másodpercenként'
MESSAGES['per track'] = 'zeneszámonként'
MESSAGES['per model'] = 'modellenként'
MESSAGES['What came back is not a picture.'] = 'Ami visszaérkezett, az nem kép.'
MESSAGES['What came back is not a video.'] = 'Ami visszaérkezett, az nem videó.'
MESSAGES['What came back is not sound.'] = 'Ami visszaérkezett, az nem hang.'
MESSAGES['What came back is not a 3D model this instance knows.'] = 'Ami visszaérkezett, az nem olyan 3D modell, amelyet ez a példány ismer.'
MESSAGES['The file could not be given a name.'] = 'A fájlnak nem sikerült nevet adni.'
MESSAGES['That is not a picture this instance can send.'] = 'Ez nem olyan kép, amelyet ez a példány el tud küldeni.'
MESSAGES['That picture is larger than the provider takes for editing.'] = 'Ez a kép nagyobb, mint amekkorát a szolgáltató szerkesztésre elfogad.'
MESSAGES['The provider accepted the request but named no task.'] = 'A szolgáltató elfogadta a kérést, de nem nevezett meg feladatot.'
MESSAGES['The provider could not make it.'] = 'A szolgáltató nem tudta elkészíteni.'
MESSAGES['The provider no longer knows this task.'] = 'A szolgáltató már nem ismeri ezt a feladatot.'
MESSAGES['Resolutions'] = 'Felbontások'
MESSAGES['Of 480P, 720P and 1080P, the ones this model takes, separated by commas. The first is the one asked for.'] = 'A 480P, 720P és 1080P közül azok, amelyeket ez a modell elfogad, vesszővel elválasztva. Az elsőt kérjük.'
MESSAGES['Sign-in provider'] = 'Bejelentkezési szolgáltató'
MESSAGES['This client ID is pinned to <code>%(issuer)s</code>, the provider this server named when the client was first used. A sign-in is refused, and the secret sent nowhere, if the server later names another.'] = 'Ez az ügyfélazonosító ehhez van kötve: <code>%(issuer)s</code> – ezt a szolgáltatót nevezte meg a kiszolgáló, amikor az ügyfelet először használták. Ha a kiszolgáló később másikat nevez meg, a bejelentkezés elutasításra kerül, és a titok sehová sem lesz elküldve.'
MESSAGES['Re-pin at the next sign-in'] = 'Újrakötés a következő bejelentkezéskor'
MESSAGES['Re-pinning signs everyone out of this server.'] = 'Az újrakötés mindenkit kijelentkeztet erről a kiszolgálóról.'
MESSAGES['Too many archives are being read at the moment. Open it again shortly.'] = 'Jelenleg túl sok archívum olvasása folyik. Nyissa meg újra egy pillanat múlva.'
MESSAGES['%(name)s takes the provider it names at the next sign-in.'] = '%(name)s a következő bejelentkezéskor az általa megnevezett szolgáltatót veszi át.'
MESSAGES['The reply to this was not recorded.'] = 'Az erre adott válasz nem lett rögzítve.'

# --- An editor's models: autocomplete and main ---
MESSAGES['Autocomplete'] = 'Automatikus kiegészítés'
MESSAGES['autocomplete default'] = 'alapértelmezett a kiegészítéshez'
MESSAGES['What an editor asks for while a person types: the text to insert at the cursor. A small, fast model suits it best.'] = 'Amit egy szerkesztő kér, miközben valaki gépel: a kurzornál beszúrandó szöveget. Egy kicsi, gyors modell a legalkalmasabb rá.'
MESSAGES['Allowed for autocomplete'] = 'Engedélyezett automatikus kiegészítéshez'
MESSAGES['While no model is ticked, people may choose any of their chat models for autocomplete. Once one is ticked, only the ticked models can be chosen.'] = 'Amíg egyetlen modell sincs bejelölve, bárki bármelyik csevegőmodelljét választhatja automatikus kiegészítéshez. Amint egy be van jelölve, csak a bejelölt modellek választhatók.'
MESSAGES["The instance's autocomplete model"] = 'A példány automatikus kiegészítő modellje'
MESSAGES['Stop using this model as the default'] = 'Ne ez a modell legyen az alapértelmezett'
MESSAGES['Make this the autocomplete default'] = 'Legyen ez a kiegészítés alapértelmezése'
MESSAGES['This model is what a person completes with until they choose their own in their settings.'] = 'Ezzel a modellel történik a kiegészítés, amíg valaki a saját beállításaiban nem választ sajátot.'
MESSAGES['The default is %(model)s: what a person completes with until they choose their own in their settings.'] = 'Az alapértelmezett a(z) %(model)s: ezzel történik a kiegészítés, amíg valaki a saját beállításaiban nem választ sajátot.'
MESSAGES["No default is set: autocomplete waits for each person's own choice in their settings."] = 'Nincs alapértelmezés beállítva: a kiegészítés arra vár, hogy mindenki maga válasszon a beállításaiban.'
MESSAGES['Models in an editor'] = 'Modellek a szerkesztőben'
MESSAGES['What LLeMbas uses in an editor signed in as you: Neovim, VS Code and the workspace of LLeMbas Desktop. Two separate choices, which may be the same model.'] = 'Amit a LLeMbas az Ön nevében bejelentkezett szerkesztőben használ: Neovim, VS Code és a LLeMbas Desktop munkaterülete. Két külön választás, amely lehet ugyanaz a modell.'
MESSAGES['Autocomplete model'] = 'Automatikus kiegészítő modell'
MESSAGES['Use the instance default (%(model)s)'] = 'A példány alapértelmezésének használata (%(model)s)'
MESSAGES['Use the instance default (none is set)'] = 'A példány alapértelmezésének használata (nincs beállítva)'
MESSAGES['Writes the text an editor offers while you type. A small, fast model suits it best.'] = 'Azt a szöveget írja, amelyet a szerkesztő gépelés közben felkínál. Egy kicsi, gyors modell a legalkalmasabb rá.'
MESSAGES['An administrator chose which models can be used for it.'] = 'Egy rendszergazda választotta ki, mely modellek használhatók erre.'
MESSAGES['Main model'] = 'Fő modell'
MESSAGES['No choice: start as a new session does'] = 'Nincs választás: úgy indul, mint egy új munkamenet'
MESSAGES['Answers a question about your code, rewrites a selection and starts a chat in an editor.'] = 'Válaszol a kódjával kapcsolatos kérdésre, átírja a kijelölést, és csevegést indít a szerkesztőben.'
MESSAGES['The instance has no autocomplete model now.'] = 'A példánynak most nincs automatikus kiegészítő modellje.'
MESSAGES['An embedding model cannot write text.'] = 'Egy beágyazó modell nem tud szöveget írni.'
MESSAGES["Now the instance's autocomplete model."] = 'Most ez a példány automatikus kiegészítő modellje.'
MESSAGES['Editor models updated.'] = 'A szerkesztő modelljei frissítve.'
MESSAGES['That is an embedding model: it cannot write text.'] = 'Ez egy beágyazó modell: nem tud szöveget írni.'
MESSAGES['That model is not allowed for autocomplete here.'] = 'Ez a modell itt nem engedélyezett automatikus kiegészítéshez.'
MESSAGES['A model is named by its id, or null for none.'] = 'A modellt az azonosítójával kell megadni, vagy null, ha nincs.'

# --- A linked computer's files ---
MESSAGES['Nothing here.'] = 'Itt nincs semmi.'
MESSAGES['This computer shares no folder. Its LLeMbas CLI decides which it shares.'] = 'Ez a számítógép egyetlen mappát sem oszt meg. Hogy melyiket osztja meg, azt a LLeMbas CLI-je dönti el.'
MESSAGES['protected'] = 'védett'
MESSAGES['outside the shared folders'] = 'a megosztott mappákon kívül'
MESSAGES['Download %(name)s'] = '%(name)s letöltése'
MESSAGES['Only the first entries of this folder are listed.'] = 'Csak a mappa első elemei vannak felsorolva.'
MESSAGES['Back to this computer'] = 'Vissza ehhez a számítógéphez'
MESSAGES['Linked computers'] = 'Összekapcsolt számítógépek'
MESSAGES['linked computer'] = 'összekapcsolt számítógép'
MESSAGES['A linked computer'] = 'Összekapcsolt számítógép'
MESSAGES['No file was named.'] = 'Nincs megadva fájl.'
MESSAGES['That text is over 1 MB: too large to save from an editor here.'] = 'Ez a szöveg nagyobb 1 MB-nál: túl nagy ahhoz, hogy itt szerkesztőből menteni lehessen.'
MESSAGES['This save does not say what it is based on.'] = 'Ez a mentés nem mondja meg, mire épül.'
MESSAGES['This file changed on the computer since you opened it. Reload it, or save anyway.'] = 'Ez a fájl megváltozott a számítógépen, mióta megnyitotta. Töltse be újra, vagy mentse mégis.'
MESSAGES['No folder was named.'] = 'Nincs megadva mappa.'
MESSAGES['%(n)s file(s) uploaded.'] = '%(n)s fájl feltöltve.'
MESSAGES['`%(name)s` is required: a path on the computer.'] = 'A `%(name)s` kötelező: egy útvonal a számítógépen.'
MESSAGES['`base` is a hash, or null for a new file.'] = 'A `base` egy hash, vagy null új fájl esetén.'
MESSAGES["`text` is required: the file's text."] = 'A `text` kötelező: a fájl szövege.'
MESSAGES['An uploaded file has no name.'] = 'Egy feltöltött fájlnak nincs neve.'
MESSAGES['%(name)s is larger than this instance takes in one upload (%(mb)s MB).'] = 'A(z) %(name)s nagyobb annál, amit ez a példány egy feltöltésben elfogad (%(mb)s MB).'
MESSAGES['That computer is not one of yours, or is not linked to this account.'] = 'Ez a számítógép nem az Öné, vagy nincs összekapcsolva ezzel a fiókkal.'
MESSAGES['This computer is not linked right now.'] = 'Ez a számítógép most nincs összekapcsolva.'
MESSAGES["This computer's LLeMbas CLI is too old to show its files here. Update it there."] = 'Ennek a számítógépnek a LLeMbas CLI-je túl régi ahhoz, hogy itt megmutassa a fájljait. Frissítse ott.'
MESSAGES['The computer did not answer.'] = 'A számítógép nem válaszolt.'
MESSAGES['The computer answered with something this server cannot read.'] = 'A számítógép olyasmivel válaszolt, amit ez a kiszolgáló nem tud elolvasni.'
MESSAGES['That file is larger than can be sent through this server.'] = 'Ez a fájl nagyobb annál, mint ami ezen a kiszolgálón át küldhető.'
MESSAGES['The file changed on the computer while it was read.'] = 'A fájl olvasás közben megváltozott a számítógépen.'

# --- A linked computer's files: names, batches, files that run code ---
MESSAGES['A name is one name: no slash in it.'] = 'A név egyetlen név: perjel nélkül.'
MESSAGES['`paths` is required: a list of paths.'] = 'A `paths` kötelező: útvonalak listája.'
MESSAGES['Too many paths in one request.'] = 'Túl sok útvonal egy kérésben.'
MESSAGES['this computer does not let files that run code be changed from here'] = 'ez a számítógép innen nem engedi módosítani a kódot futtató fájlokat'
MESSAGES['This computer does not let files that run code be changed from here.'] = 'Ez a számítógép innen nem engedi módosítani a kódot futtató fájlokat.'

# --- The editor's context with a message ---
MESSAGES['`editor` is an object: what is open in the editor.'] = 'Az `editor` egy objektum: ami a szerkesztőben nyitva van.'

# --- Skills and Notes: the central store, its queue and its settings ---
MESSAGES['Skills and notes'] = 'Készségek és jegyzetek'
MESSAGES['As for all notes'] = 'Mint minden jegyzetnél'
MESSAGES['Manual: only a person edits'] = 'Kézi: csak ember szerkeszt'
MESSAGES["Approve: an agent's change waits"] = 'Jóváhagyás: az ügynök módosítása vár'
MESSAGES['Auto: applied at once'] = 'Automatikus: azonnal érvényes'
MESSAGES['One collection of skills and notes for every agent connected to this instance, kept as files in a git repository in the data folder. Every change is a commit that says who made it.'] = 'A készségek és jegyzetek egyetlen gyűjteménye minden, ehhez a példányhoz kapcsolódó ügynöknek, fájlokként egy git-tárolóban az adatmappában. Minden módosítás egy commit, amely megmondja, ki végezte.'
MESSAGES['Who may change what'] = 'Ki mit módosíthat'
MESSAGES["The level alone decides, on every route: the MCP tools, a chat's skill tools and these pages. A skill is an instruction agents follow, so who changes one matters."] = 'Egyedül a szint dönt, minden úton: az MCP-eszközöknél, egy csevegés készségeszközeinél és ezeken az oldalakon. A készség utasítás, amelyet az ügynökök követnek, ezért számít, ki módosítja.'
MESSAGES['Changing skills'] = 'Készségek módosítása'
MESSAGES["Adding, editing and removing a skill, and the main skill's prose."] = 'Készség hozzáadása, szerkesztése és eltávolítása, valamint a fő készség szövege.'
MESSAGES['Adding notes'] = 'Jegyzetek hozzáadása'
MESSAGES['A new note, adding to one, and confirming one.'] = 'Új jegyzet, jegyzet kiegészítése és megerősítése.'
MESSAGES["Changing somebody else's note"] = 'Más jegyzetének módosítása'
MESSAGES['Changing, archiving or removing what another account or another agent wrote.'] = 'Annak módosítása, archiválása vagy eltávolítása, amit másik fiók vagy másik ügynök írt.'
MESSAGES['Who approves skills'] = 'Ki hagyja jóvá a készségeket'
MESSAGES['Instance administrators'] = 'A példány rendszergazdái'
MESSAGES["Administrators, and each organisation's owners and admins"] = 'A rendszergazdák, valamint minden szervezet tulajdonosai és adminjai'
MESSAGES["They also edit skills by hand; anybody else's edit waits."] = 'Ők kézzel is szerkesztik a készségeket; bárki más szerkesztése vár.'
MESSAGES['Who approves changes to notes'] = 'Ki hagyja jóvá a jegyzetek módosításait'
MESSAGES["The note's author, the account that asked, or an administrator"] = 'A jegyzet szerzője, a kérő fiók vagy egy rendszergazda'
MESSAGES['Only somebody who can see the note: a data group stays closed to everybody outside it.'] = 'Csak az, aki látja a jegyzetet: az adatcsoport zárva marad mindenki előtt, aki kívül van.'
MESSAGES['By kind of note'] = 'A jegyzet fajtája szerint'
MESSAGES['Seen in every data group'] = 'Minden adatcsoportban látható'
MESSAGES['Remote repository'] = 'Távoli tároló'
MESSAGES["Optional. A git repository of yours that keeps a second copy of the store, reached over https or ssh — on a hosting service or on a server of your own. LLeMbas sends every change there, and takes in the changes made there when they continue from its own. When both sides have changed it stops and says so here; it never merges."] = "Nem kötelező. Egy saját git-tároló, amely a tár második másolatát őrzi, https-en vagy ssh-n elérve – egy tárhelyszolgáltatónál vagy saját szerveren. A LLeMbas minden módosítást elküld oda, és átveszi az ott végzett módosításokat, ha azok a sajátjaira épülnek. Ha mindkét oldal változott, megáll, és itt jelzi; soha nem olvaszt össze."
MESSAGES['Whoever can read the remote repository reads every skill and every note in it, whatever data group a note belongs to. Data groups are kept by LLeMbas, not by git.'] = 'Aki olvashatja a távoli tárolót, az minden benne lévő készséget és jegyzetet olvas, bármelyik adatcsoporthoz tartozik is a jegyzet. Az adatcsoportokat a LLeMbas őrzi, nem a git.'
MESSAGES['In sync'] = 'Szinkronban'
MESSAGES['Diverged: syncing has stopped'] = 'Eltértek: a szinkronizálás leállt'
MESSAGES['Refused what the remote sent'] = 'Elutasítva, amit a távoli tároló küldött'
MESSAGES['Could not reach the remote'] = 'A távoli tároló nem volt elérhető'
MESSAGES['Not synced yet'] = 'Még nincs szinkronizálva'
MESSAGES['%(when)s UTC'] = '%(when)s UTC'
MESSAGES['Sync now'] = 'Szinkronizálás most'
MESSAGES["Take the remote's side? What this instance has is first kept as a branch in the remote, then the store follows the remote."] = 'Átveszi a távoli tároló oldalát? Ami ezen a példányon van, előbb ágként megmarad a távoli tárolóban, azután a tár a távolit követi.'
MESSAGES["Take the remote's side"] = 'A távoli oldal átvétele'
MESSAGES['https://… or ssh://… (or user@host:path). Empty: no remote.'] = 'https://… vagy ssh://… (vagy user@host:path). Üresen: nincs távoli tároló.'
MESSAGES['Branch'] = 'Ág'
MESSAGES['User name (https)'] = 'Felhasználónév (https)'
MESSAGES['Many hosts take any name with a token.'] = 'Sok kiszolgáló tokennel bármilyen nevet elfogad.'
MESSAGES['Token (https)'] = 'Token (https)'
MESSAGES['Set. Leave empty to keep it.'] = 'Beállítva. A megtartásához hagyja üresen.'
MESSAGES['Stored encrypted and never shown again.'] = 'Titkosítva tárolva, és többé nem jelenik meg.'
MESSAGES['Private key (ssh)'] = 'Privát kulcs (ssh)'
MESSAGES["A key without a passphrase, made for this purpose only. Stored encrypted and never shown again. The first connection remembers the host's key; if the host later shows another, the connection is refused until you forget the remembered keys below."] = 'Jelmondat nélküli kulcs, amely csak erre a célra készült. Titkosítva tárolva, és többé nem jelenik meg. Az első kapcsolat megjegyzi a kiszolgáló kulcsát; ha a kiszolgáló később másikat mutat, a kapcsolat elutasításra kerül, amíg lent el nem felejteti a megjegyzett kulcsokat.'
MESSAGES['Save and sync'] = 'Mentés és szinkronizálás'
MESSAGES['Upkeep'] = 'Karbantartás'
MESSAGES['%(skills)s skills in the store; %(waiting)s changes waiting. The files are the truth: the index used for lookups can be made again from them at any time.'] = '%(skills)s készség a tárban; %(waiting)s módosítás vár. A fájlok az igazság: a kereséshez használt index bármikor újra elkészíthető belőlük.'
MESSAGES['Forget remembered host keys'] = 'A megjegyzett kiszolgálókulcsok elfelejtése'
MESSAGES['Notes'] = 'Jegyzetek'
MESSAGES['What agents and people found out and wrote down: plans, findings, incidents. A note belongs to the data group it was written under and is seen there, unless it is shared.'] = 'Amit ügynökök és emberek megtudtak és leírtak: tervek, megállapítások, incidensek. A jegyzet ahhoz az adatcsoporthoz tartozik, amelyben írták, és ott látható, hacsak nincs megosztva.'
MESSAGES['Subject'] = 'Téma'
MESSAGES['All kinds'] = 'Minden fajta'
MESSAGES['Status'] = 'Állapot'
MESSAGES['Current'] = 'Aktuális'
MESSAGES['No notes match.'] = 'Egy jegyzet sem felel meg.'
MESSAGES['No notes yet.'] = 'Még nincsenek jegyzetek.'
MESSAGES['Shared'] = 'Megosztva'
MESSAGES['confirmed %(date)s'] = 'megerősítve: %(date)s'
MESSAGES['New note'] = 'Új jegyzet'
MESSAGES['Title'] = 'Cím'
MESSAGES['Subjects'] = 'Témák'
MESSAGES['The words it is looked up by, with commas between.'] = 'A szavak, amelyek alapján keresik, vesszővel elválasztva.'
MESSAGES['Summary'] = 'Összefoglaló'
MESSAGES['One line: what a lookup shows.'] = 'Egy sor: amit a keresés mutat.'
MESSAGES['Text'] = 'Szöveg'
MESSAGES['Markdown. Never a password, a key or a token.'] = 'Markdown. Soha ne legyen benne jelszó, kulcs vagy token.'
MESSAGES['Add the note'] = 'Jegyzet hozzáadása'
MESSAGES['Say you checked this note and it is still true.'] = 'Jelezze, hogy ellenőrizte ezt a jegyzetet, és még mindig igaz.'
MESSAGES['Confirm'] = 'Megerősítés'
MESSAGES['said by the caller'] = 'a hívó szerint'
MESSAGES['Created'] = 'Létrehozva'
MESSAGES['Updated'] = 'Frissítve'
MESSAGES['Last confirmed'] = 'Utoljára megerősítve'
MESSAGES['Add to this note'] = 'Kiegészítés ehhez a jegyzethez'
MESSAGES['Goes at the end, dated and signed. Nothing already there changes.'] = 'A végére kerül, dátummal és aláírással. Ami már ott van, nem változik.'
MESSAGES['Keeping'] = 'Megőrzés'
MESSAGES['Bring back'] = 'Visszahozás'
MESSAGES['Archive'] = 'Archiválás'
MESSAGES['A shared note is seen in every data group, by every provider.'] = 'A megosztott jegyzetet minden adatcsoport és minden szolgáltató látja.'
MESSAGES['Stop sharing'] = 'Megosztás leállítása'
MESSAGES['Share with every data group'] = 'Megosztás minden adatcsoporttal'
MESSAGES['Remove this note? It stays in the history.'] = 'Eltávolítja ezt a jegyzetet? Az előzményekben megmarad.'
MESSAGES['Remove the note'] = 'A jegyzet eltávolítása'
MESSAGES['from the remote'] = 'a távoli tárolóból'
MESSAGES['brought in'] = 'átvéve'
MESSAGES['approved by %(name)s'] = 'jóváhagyta: %(name)s'
MESSAGES['Change %(sha)s'] = '%(sha)s módosítás'
MESSAGES['Nothing to show for this change.'] = 'Ehhez a módosításhoz nincs mit mutatni.'
MESSAGES['Main skill'] = 'Fő készség'
MESSAGES["How things are done here, written down once for every agent connected to this instance. Agents read them over the instance's MCP endpoint, and change them as the policy allows."] = 'Hogyan mennek itt a dolgok, egyszer leírva minden, ehhez a példányhoz kapcsolódó ügynöknek. Az ügynökök a példány MCP-végpontján olvassák, és úgy módosítják, ahogy a szabályok engedik.'
MESSAGES['Category'] = 'Kategória'
MESSAGES['All categories'] = 'Minden kategória'
MESSAGES['No skills match.'] = 'Egy készség sem felel meg.'
MESSAGES['No skills yet. Write the first one below, or let an agent add one.'] = 'Még nincsenek készségek. Írja meg lent az elsőt, vagy hagyja, hogy egy ügynök adjon hozzá egyet.'
MESSAGES['Pinned'] = 'Kitűzve'
MESSAGES['%(count)s reads in 30 days'] = '%(count)s olvasás 30 nap alatt'
MESSAGES['New skill'] = 'Új készség'
MESSAGES['Lowercase letters, digits and dashes.'] = 'Kisbetűk, számjegyek és kötőjelek.'
MESSAGES['Group in the category'] = 'Csoport a kategórián belül'
MESSAGES['When to use it'] = 'Mikor használandó'
MESSAGES['One line. It is what an agent reads to decide whether to open the skill.'] = 'Egy sor. Ez alapján dönti el az ügynök, megnyitja-e a készséget.'
MESSAGES['Instructions'] = 'Utasítások'
MESSAGES['Markdown. Headings make the sections an agent reads one at a time.'] = 'Markdown. A címsorok adják a szakaszokat, amelyeket az ügynök egyenként olvas.'
MESSAGES['Add the skill'] = 'Készség hozzáadása'
MESSAGES["A skill is shared by everyone here, so what you write waits for an administrator's approval."] = 'A készséget itt mindenki közösen használja, ezért amit ír, rendszergazdai jóváhagyásra vár.'
MESSAGES['Waiting for approval'] = 'Jóváhagyásra vár'
MESSAGES['Changes agents asked for that the policy holds until a person says yes. Nothing here is applied yet.'] = 'Módosítások, amelyeket ügynökök kértek, és amelyeket a szabályok visszatartanak, amíg egy ember igent nem mond. Itt még semmi sincs alkalmazva.'
MESSAGES['Nothing is waiting.'] = 'Semmi sem vár.'
MESSAGES['skill'] = 'készség'
MESSAGES['note'] = 'jegyzet'
MESSAGES['Reason'] = 'Indok'
MESSAGES['Through'] = 'Ezen keresztül'
MESSAGES['The text changed since this was proposed, so it can no longer be applied as it is.'] = 'A szöveg a javaslat óta megváltozott, ezért már nem alkalmazható úgy, ahogy van.'
MESSAGES['This would remove it.'] = 'Ez eltávolítaná.'
MESSAGES['A word back (optional)'] = 'Üzenet vissza (nem kötelező)'
MESSAGES['The agent that asked can read it.'] = 'A kérő ügynök elolvashatja.'
MESSAGES['Reject'] = 'Elutasítás'
MESSAGES['Decided lately'] = 'Nemrég eldöntve'
MESSAGES['Approved'] = 'Jóváhagyva'
MESSAGES['Rejected'] = 'Elutasítva'
MESSAGES['Set aside'] = 'Félretéve'
MESSAGES['decided by %(name)s'] = 'döntött: %(name)s'
MESSAGES['%-d %b %Y, %H:%M'] = '%Y. %b %-d., %H:%M'
MESSAGES['A pinned skill is listed first among the main skills.'] = 'A kitűzött készség elsőként szerepel a fő készségek között.'
MESSAGES['Unpin'] = 'Kitűzés megszüntetése'
MESSAGES['Pin'] = 'Kitűzés'
MESSAGES['Last changed by %(name)s'] = 'Utoljára módosította: %(name)s'
MESSAGES['The main skill is what every agent reads first: your conventions for how skills and notes are used here. Only this prose is edited; the list of skills below it is made by LLeMbas.'] = 'A fő készséget minden ügynök elsőként olvassa: az Ön szokásai arról, hogyan használják itt a készségeket és a jegyzeteket. Csak ez a szöveg szerkeszthető; az alatta lévő készséglistát a LLeMbas készíti.'
MESSAGES['Why (optional)'] = 'Miért (nem kötelező)'
MESSAGES['Kept with the change in the history.'] = 'A módosítással együtt megmarad az előzményekben.'
MESSAGES['The list agents are given'] = 'A lista, amelyet az ügynökök kapnak'
MESSAGES['No skills yet.'] = 'Még nincsenek készségek.'
MESSAGES['Remove this skill? It stays in the history.'] = 'Eltávolítja ezt a készséget? Az előzményekben megmarad.'
MESSAGES['Remove the skill'] = 'A készség eltávolítása'
MESSAGES['The store has no remote now.'] = 'A tárnak most nincs távoli tárolója.'
MESSAGES['The store and its remote agree.'] = 'A tár és a távoli tárolója megegyezik.'
MESSAGES['The remote could not be reached.'] = 'A távoli tároló nem volt elérhető.'
MESSAGES['The remembered host keys were forgotten.'] = 'A megjegyzett kiszolgálókulcsok el lettek felejtve.'
MESSAGES['The index was rebuilt from the files.'] = 'Az index újra elkészült a fájlokból.'
MESSAGES['Not applied yet: the change waits in the queue for approval.'] = 'Még nincs alkalmazva: a módosítás a sorban vár jóváhagyásra.'
MESSAGES['Nothing changed.'] = 'Semmi sem változott.'
MESSAGES['That change is no longer waiting.'] = 'Ez a módosítás már nem vár.'
MESSAGES['Approved and applied.'] = 'Jóváhagyva és alkalmazva.'
MESSAGES['Rejected.'] = 'Elutasítva.'
MESSAGES['That skill no longer exists.'] = 'Ez a készség már nem létezik.'
MESSAGES['That note no longer exists.'] = 'Ez a jegyzet már nem létezik.'
MESSAGES["This file's header names a field more than once (%(fields)s). The first is the one that is read."] = 'A fájl fejléce egy mezőt többször is megnevez (%(fields)s). Az elsőt olvassuk.'
MESSAGES['This request is larger than %(size)s, the most this address takes.'] = 'Ez a kérés nagyobb, mint %(size)s, ennél többet ez a cím nem fogad.'
MESSAGES['Changing your password signs out your other browser sessions; you stay signed in here. Apps and linked computers stay signed in unless you tick the box below.'] = 'A jelszó módosítása kijelentkezteti a többi böngészős munkamenetét; itt bejelentkezve marad. Az alkalmazások és az összekapcsolt számítógépek bejelentkezve maradnak, hacsak be nem jelöli az alábbi négyzetet.'
MESSAGES['Also sign out every app and linked computer'] = 'Minden alkalmazás és összekapcsolt számítógép kijelentkeztetése is'
MESSAGES['Every API token is revoked, linked computers have to be linked again, and open terminals close.'] = 'Minden API-token visszavonásra kerül, az összekapcsolt számítógépeket újra össze kell kapcsolni, a nyitott terminálok pedig bezárulnak.'
MESSAGES['Signs them out everywhere: every browser session, every app and linked computer (their API tokens are revoked), and open terminals close. An administrator resetting a password usually means the account is compromised or the person has gone.'] = 'Mindenhol kijelentkezteti: minden böngészős munkamenetből, alkalmazásból és összekapcsolt számítógépről (az API-tokenjei visszavonásra kerülnek), a nyitott terminálok pedig bezárulnak. Ha egy rendszergazda jelszót állít vissza, az általában azt jelenti, hogy a fiók veszélybe került, vagy az illető távozott.'
MESSAGES['Password reset. Every browser session, app and linked computer of this account is signed out, and its open terminals are closed.'] = 'Jelszó visszaállítva. A fiók minden böngészős munkamenete, alkalmazása és összekapcsolt számítógépe ki van jelentkeztetve, a nyitott terminálok bezárultak.'
MESSAGES['Password changed. Your other browser sessions are signed out; apps and linked computers stay signed in.'] = 'Jelszó módosítva. A többi böngészős munkamenete ki lett jelentkeztetve; az alkalmazások és az összekapcsolt számítógépek bejelentkezve maradnak.'
MESSAGES['Password changed. Your other browser sessions, every app and every linked computer are signed out, and open terminals are closed.'] = 'Jelszó módosítva. A többi böngészős munkamenete, minden alkalmazás és minden összekapcsolt számítógép ki lett jelentkeztetve, a nyitott terminálok bezárultak.'
