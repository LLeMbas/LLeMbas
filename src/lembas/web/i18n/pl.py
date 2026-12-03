"""Polski (Polish).

Keyed by the English source text, as `web/i18n/__init__.py` explains: a missing
entry renders the English. Made in 2.1.0 from the Slovak catalogue's set of
strings; `tests/test_translations.py` keeps it honest (no orphans, placeholders
kept, nothing empty).
"""

from __future__ import annotations

# What this language calls itself, as the language menus show it.
NAME = "Polski"

# Dates: the month in the form a date with a day number wants, and the days, Monday first.
MONTHS = ("stycznia", "lutego", "marca", "kwietnia", "maja", "czerwca", "lipca", "sierpnia", "września", "października", "listopada", "grudnia")
DAYS = ("poniedziałek", "wtorek", "środa", "czwartek", "piątek", "sobota", "niedziela")

MESSAGES: dict[str, str] = {
    "Currency": "Waluta",
    "Chat models": "Modele w czatach",
    "Embedding": "Embeddingi",
    "Image review": "Ocena obrazów",
    "connections": "połączenia",
    "Added to every reply, whatever its length.": "Doliczana do każdej odpowiedzi, niezależnie od jej długości.",
    "Cached input": "Wejście z pamięci podręcznej",
    "Input": "Wejście",
    "Output": "Wyjście",
    "Per million prompt tokens.": "Za milion tokenów promptu.",
    "Per million the server had cached; the input price when empty.": "Za milion tokenów z pamięci podręcznej serwera; puste = cena wejścia.",
    "Per million tokens of thinking; the output price when empty.": "Za milion tokenów rozumowania; puste = cena wyjścia.",
    "Per million tokens written.": "Za milion wygenerowanych tokenów.",
    "Per reply": "Za odpowiedź",
    "Backed up and requested. The service will restart in a moment.": "Kopia zapasowa wykonana, żądanie wysłane. Usługa za chwilę uruchomi się ponownie.",
    "It will be installed as soon as nothing is running and nobody is active.": "Zostanie zainstalowana, gdy nic nie będzie uruchomione i nikt nie będzie aktywny.",
    "Approved. The device is signing in now; you can close this page.": "Zatwierdzono. Urządzenie właśnie się loguje; tę stronę można zamknąć.",
    "Denied. The device was not signed in.": "Odrzucono. Urządzenie nie zostało zalogowane.",
    "The device did not answer.": "Urządzenie nie odpowiedziało.",
    "This device is not linked right now.": "To urządzenie nie jest teraz połączone.",
    "You may not sign devices in to this instance.": "Brak uprawnień do logowania urządzeń w tej instancji.",
    "%H:%M on %A %-d %B": "%H:%M, %A, %-d %B",
    "Everything models remembered about you has been forgotten.": "Modele zapomniały wszystko, co o użytkowniku zapamiętały.",
    "Nothing was deleted.": "Nic nie zostało usunięte.",
    "There is no such reset.": "Nie ma takiego resetu.",
    "There was nothing to delete.": "Nie było nic do usunięcia.",
    "Type %(word)s to confirm a full reset. Nothing was deleted.": "Aby potwierdzić pełny reset, należy wpisać %(word)s. Nic nie zostało usunięte.",
    "You have started over. Your account and settings are as they were.": "Zaczęto od nowa. Konto i ustawienia pozostały bez zmian.",
    "Your chats and folders have been deleted.": "Czaty i foldery zostały usunięte.",
    "Your password is not correct, so nothing was deleted.": "Hasło jest nieprawidłowe, więc nic nie zostało usunięte.",
    "Choose at least one thing the token may do.": "Należy wybrać co najmniej jedną czynność, którą token może wykonywać.",
    "Revoked.": "Unieważniono.",
    "Revoked. Anything using it is signed out now.": "Unieważniono. Wszystko, co go używało, zostało teraz wylogowane.",
    "You may not make API tokens.": "Brak uprawnień do tworzenia tokenów API.",
    "You may not read the audit log.": "Brak uprawnień do odczytu dziennika audytu.",
    "Accept work from this instance as a linked device": "Przyjmowanie pracy z tej instancji jako połączone urządzenie",
    "Read every account and its usage": "Odczyt wszystkich kont i ich zużycia",
    "Read the audit log": "Odczyt dziennika audytu",
    "Use your models, and spend your usage": "Korzystanie z modeli i wykorzystywanie limitu zużycia",
    "%(n)s hours after the last message": "%(n)s godz. po ostatniej wiadomości",
    "%(n)s minutes after the last message": "%(n)s min po ostatniej wiadomości",
    "1 hour after the last message": "godzinę po ostatniej wiadomości",
    "when you leave it": "po jego opuszczeniu",
    "API key": "Klucz API",
    "Base URL": "Bazowy URL",
    "Data group": "Grupa danych",
    "Extra headers": "Dodatkowe nagłówki",
    "GET": "GET",
    "HTTP-Referer: https://example.org": "HTTP-Referer: https://example.org",
    "Holds one model at a time": "Mieści jeden model naraz",
    "How to ask it to unload": "Jak poprosić o zwolnienie",
    "Name": "Nazwa",
    "No key set": "Klucz nie jest ustawiony",
    "No unload call": "Bez wywołania zwalniającego",
    "POST": "POST",
    "Save": "Zapisz",
    'Tick this for llama-swap in front of one GPU, or anything else that unloads one model to serve another. A model here may then be its own subagent, but never send a subagent to another model on this connection: loading it would unload the model whose reply is waiting.': 'Zaznacz dla llama-swap przed jednym GPU lub czegokolwiek innego, co zwalnia jeden model, by obsłużyć inny. Model może wtedy być własnym podagentem, ale nigdy nie wysyła podagenta do innego modelu na tym połączeniu: jego załadowanie zwolniłoby model, na którego odpowiedź się czeka.',
    "Unload URL": "URL zwalniania",
    "disabled": "wyłączone",
    "Administration": "Administracja",
    "Agents": "Agenci",
    "Audio": "Dźwięk",
    "Audit log": "Dziennik audytu",
    "Back to chats": "Wróć do czatów",
    "Connections": "Połączenia",
    "Data groups": "Grupy danych",
    "Extraction": "Ekstrakcja",
    "General": "Ogólne",
    "Image generation": "Generowanie obrazów",
    "MCP servers": "Serwery MCP",
    "Models": "Modele",
    "Prompts": "Prompty",
    "Scheduling": "Harmonogramy",
    "Suggestions": "Sugestie",
    "Switch theme": "Przełącz motyw",
    "Tools": "Narzędzia",
    "Updated to %(version)s.": "Zaktualizowano do %(version)s.",
    "Updates": "Aktualizacje",
    "Users": "Użytkownicy",
    "Web search": "Wyszukiwanie w sieci",
    "What changed": "Co się zmieniło",
    "private network": "sieć prywatna",
    "restricted": "ograniczone",
    "Use default": "Użyj domyślnego",
    "edited": "zmieniony",
    "with tools": "z narzędziami",
    "Chat title request": "Prośba o tytuł czatu",
    "Empty, so no model is asked to name a chat. Chats are named from the first thing said in them.": "Puste, więc żaden model nie jest proszony o nazwanie czatu. Czaty otrzymują nazwę od pierwszych słów, które w nich padną.",
    "Sent on its own after the first reply, not as part of any conversation.": "Wysyłane osobno po pierwszej odpowiedzi, nie jako część rozmowy.",
    "This is what the model would read back:": "Oto, co model by odczytał:",
    "A backstop, as it is above. The clock and the token ceiling are what normally end one.": "Zabezpieczenie, tak jak powyżej. Zwykle przebieg kończy zegar i limit tokenów.",
    "Allow agent chats": "Zezwalaj na czaty agenta",
    "Allow the terminal panel": "Zezwalaj na panel terminala",
    "Ask another model": "Zapytaj inny model",
    "Asking you things": "Pytania do użytkownika",
    "Auto": "Automatycznie",
    "Close a shell after": "Zamknij powłokę po",
    'Delegate to a subagent': 'Deleguj do podagenta',
    "Each is a whole generation against the same endpoint the reply that asked for it is waiting on. Past this a model is told to do the work itself rather than made to wait.": "Każdy to pełne generowanie na tym samym punkcie końcowym, na który czeka odpowiedź, która go zażądała. Powyżej tej liczby model dostaje polecenie, by wykonał pracę sam, zamiast czekać.",
    "Fanning out across a handful of independent questions is what this is for. A reply that wants twenty has misread the tool. Questions put to other models count against this same number, so one reply cannot spend the allowance twice.": "Służy to rozgałęzieniu na kilka niezależnych pytań. Odpowiedź, która chce dwudziestu, źle zrozumiała narzędzie. Pytania zadane innym modelom wliczają się do tej samej liczby, więc jedna odpowiedź nie może wykorzystać limitu dwukrotnie.",
    'Subagents': 'Podagenci',
    "How long a question waits": "Jak długo czeka pytanie",
    'In tokens, across every round. A subagent answers one question, so this should run out well before the reply that asked does. Zero means no ceiling.': 'W tokenach, łącznie ze wszystkich rund. Podagent odpowiada na jedno pytanie, więc ten limit powinien wyczerpać się znacznie wcześniej niż odpowiedź, która pytała. Zero oznacza brak limitu.',
    "Keep a subagent's own chat afterwards": 'Zachowaj potem własny czat podagenta',
    "Let a model delegate": "Pozwól modelowi delegować",
    "Let people write their own answer": "Pozwól użytkownikom wpisać własną odpowiedź",
    'Longest a subagent may take': 'Najdłuższy czas pracy podagenta',
    'Most a subagent may write': 'Najwięcej, ile może napisać podagent',
    'Most subagents one reply may send': 'Najwięcej podagentów na jedną odpowiedź',
    "Most rounds of tool calls": "Najwięcej rund wywołań narzędzi",
    "Most shells at once": "Najwięcej powłok naraz",
    "Most shells per person": "Najwięcej powłok na osobę",
    "Off means it is deleted once its answer has been handed over, which is what keeps this cheap to use. Turn it on to work out why one came back with something odd. Kept chats are temporary either way and are swept a day later, and neither appears in anybody's sidebar.": "Wyłączone oznacza, że czat jest usuwany po przekazaniu odpowiedzi, i dlatego korzystanie z tego jest tanie. Włączenie pozwala sprawdzić, dlaczego któryś wrócił z czymś dziwnym. Zachowane czaty i tak są tymczasowe i są sprzątane dzień później, a żaden nie pojawia się na niczyim pasku bocznym.",
    "Off, nobody can start one, whatever permissions they hold.": "Wyłączone — nikt nie może go rozpocząć, bez względu na posiadane uprawnienia.",
    "One per chat. Each keeps a shell open on the linked device, fed over its link.": "Jedna na czat. Każda utrzymuje otwartą powłokę na połączonym urządzeniu, przez jego połączenie.",
    "Open a terminal": "Otwórz terminal",
    "Run commands": "Uruchamiaj polecenia",
    "Running at once, instance-wide": "Działające naraz, w całej instancji",
    "Save changes": "Zapisz zmiany",
    "Saved.": "Zapisano.",
    "Seconds. After this the reply carries on without an answer and says so. At least a minute, whatever is typed here.": "Sekundy. Po tym czasie odpowiedź kontynuuje bez odpowiedzi i informuje o tym. Co najmniej minuta, bez względu na wpisaną wartość.",
    "Set per chat and switchable at any time. This is what each one means; the two lists below adjust them.": "Ustawiany dla każdego czatu i przełączany w dowolnej chwili. Oto, co oznacza każdy z nich; dwie listy poniżej je dostosowują.",
    "Switch": "Włączenie",
    "The modes": "Tryby",
    "The terminal": "Terminal",
    "When a model asks a question it can offer answers to pick from, and by default a box to write something else. Turn this off if you would rather nobody typed free text into a prompt a model composed.": "Gdy model zadaje pytanie, może zaproponować odpowiedzi do wyboru, a domyślnie także pole na wpisanie czegoś innego. Wyłączenie sprawi, że nikt nie wpisze dowolnego tekstu do promptu ułożonego przez model.",
    "and": "i",
    "stopped": "zatrzymane",
    "Default voice": "Domyślny głos",
    "Encrypted at rest. Clear the field to remove it.": "Szyfrowany w spoczynku. Wyczyszczenie pola go usuwa.",
    "Language": "Język",
    "Model": "Model",
    "Save settings": "Zapisz ustawienia",
    "Speed": "Szybkość",
    "detect": "wykryj",
    "off": "wył.",
    "on": "wł.",
    "%(total)s events · page %(page)s of %(pages)s": "%(total)s zdarzeń · strona %(page)s z %(pages)s",
    "A prefix: auth finds every sign-in.": "Prefiks: auth znajduje każde logowanie.",
    "Action": "Akcja",
    "Before": "Przed",
    "Download CSV": "Pobierz CSV",
    "Filter": "Filtruj",
    "From": "Od",
    "Kept for %(days)s days.": "Przechowywane przez %(days)s dni.",
    "Kept for ever.": "Przechowywane bezterminowo.",
    "Newer": "Nowsze",
    "Nothing matches.": "Nic nie pasuje.",
    "Older": "Starsze",
    "Pages": "Strony",
    "Part of an email, or an account id.": "Fragment adresu e-mail lub ID konta.",
    "Per page": "Na stronę",
    "Show": "Pokaż",
    "What": "Co",
    "When": "Kiedy",
    "Who": "Kto",
    "Who did what, when and from where: sign-ins and failed ones, tokens and devices, every change an administrator makes, people starting over, updates. It names things and never quotes them — no chat, note or password is ever in it.": "Kto co zrobił, kiedy i skąd: logowania, także nieudane, tokeny i urządzenia, każda zmiana wprowadzona przez administratora, rozpoczęcia od nowa, aktualizacje. Rzeczy nazywa, nigdy ich nie cytuje — nie ma w nim żadnego czatu, notatki ani hasła.",
    "token": "token",
    "Encrypted before it is stored, and never sent back to the browser. Leave empty for endpoints that need no key.": "Szyfrowany przed zapisaniem i nigdy nie odsyłany do przeglądarki. Dla punktów końcowych, które nie wymagają klucza, należy zostawić puste.",
    "Local LM Studio": "Lokalne LM Studio",
    "http://localhost:1234/v1": "http://localhost:1234/v1",
    "sk-…": "sk-…",
    "Account": "Konto",
    "Delete": "Usuń",
    "None": "Brak",
    "Plan": "Plan",
    "A connection leaves the default group by being put into another one.": "Połączenie opuszcza domyślną grupę, gdy zostanie przypisane do innej.",
    "A personal group of %(who)s.": "Osobista grupa użytkownika %(who)s.",
    "All data groups": "Wszystkie grupy danych",
    "Changing it leaves this group's search keyword-only until the index is rebuilt on the Extraction page.": "Po zmianie wyszukiwanie w tej grupie działa tylko po słowach kluczowych, dopóki indeks nie zostanie przebudowany na stronie Ekstrakcja.",
    "Connections in this group": "Połączenia w tej grupie",
    "Delete the data group “%(name)s”?": "Usunąć grupę danych „%(name)s”?",
    "Embedding model": "Model embeddingów",
    "Every provider this group's data is sent to, as the instance has it set. A person holding “Manage their own data groups” may have arranged their own differently. Speech to text and text to speech are not grouped: audio is sent and not kept.": "Każdy dostawca, do którego trafiają dane tej grupy, zgodnie z ustawieniami instancji. Osoba z uprawnieniem „Zarządzanie własnymi grupami danych” mogła ustawić swoje inaczej. Zamiana mowy na tekst i tekstu na mowę nie jest przypisana do grup: dźwięk jest wysyłany i nie jest przechowywany.",
    "Holds": "Zawiera",
    "Image reviewer": "Model oceniający obrazy",
    "Nothing: no connection is in this group, and no service reads it.": "Nigdzie: w tej grupie nie ma żadnego połączenia i żadna usługa jej nie czyta.",
    "Only models that can see images are listed.": "Wyświetlane są tylko modele, które widzą obrazy.",
    "Services that read this group": "Usługi, które czytają tę grupę",
    "Settings saved.": "Ustawienia zapisane.",
    "The embedding model is sent the full text of every document, note, skill and report it indexes, and the reviewer is sent every generated picture with its prompt. A group can name its own, so its data does not have to go to the instance's.": "Model embeddingów otrzymuje pełny tekst każdego indeksowanego dokumentu, notatki, umiejętności i raportu, a model oceniający — każdy wygenerowany obraz wraz z jego promptem. Grupa może wskazać własne, by jej dane nie musiały trafiać do tych wybranych dla instancji.",
    "The instance's choice": "Wybór instancji",
    "Their models read this group's data and nothing else. A connection taken out of a group goes back to the default one. Moving a connection moves no data: it starts reading the other group's.": "Ich modele czytają dane tej grupy i nic poza nimi. Połączenie wyjęte z grupy wraca do domyślnej. Przeniesienie połączenia nie przenosi żadnych danych: zaczyna ono czytać dane drugiej grupy.",
    "There are no connections yet.": "Nie ma jeszcze żadnych połączeń.",
    "What it is for": "Do czego służy",
    "Where this group's data goes": "Dokąd trafiają dane tej grupy",
    "its connection is in %(group)s": "jego połączenie jest w grupie %(group)s",
    "%(n)s chats": "czaty: %(n)s",
    "%(n)s connections": "połączenia: %(n)s",
    "A new group holds nothing and reads nothing until a connection is put into it. Nothing moves on its own.": "Nowa grupa niczego nie zawiera i niczego nie czyta, dopóki nie zostanie do niej przypisane połączenie. Nic nie przenosi się samo.",
    "Create data group": "Utwórz grupę danych",
    "Data group deleted.": "Grupa danych usunięta.",
    "Instance groups": "Grupy instancji",
    "New data group name": "Nazwa nowej grupy danych",
    "Personal groups": "Grupy osobiste",
    "default": "domyślna",
    "own embedding model": "własny model embeddingów",
    "own reviewer": "własny model oceniający",
    "Also treat as text": "Traktuj jako tekst także",
    "Characters. Roughly four to a token, so 120,000 is about 30,000 tokens — already most of a small context window. The rest is cut and the model is told so.": "Znaki. Mniej więcej cztery na token, więc 120 000 to około 30 000 tokenów — już większość małego okna kontekstu. Reszta jest odcinana, a model zostaje o tym poinformowany.",
    "Every number here is a trade, and a large one usually breaks a request rather than being slow — the text of a whole book does not fit in a context window, and a model handed it fails the request outright rather than reading the first half.": "Każda liczba tutaj to kompromis, a duża wartość zwykle psuje żądanie, a nie je spowalnia — tekst całej książki nie zmieści się w oknie kontekstu, a model, który go otrzyma, od razu odrzuci żądanie, zamiast przeczytać pierwszą połowę.",
    "Extraction is slow and happens once, at upload. Beyond this the file is still stored; only its text stops.": "Ekstrakcja jest powolna i odbywa się raz, przy przesyłaniu. Powyżej tego limitu plik nadal jest zapisywany; urywa się tylko jego tekst.",
    "Hours. A file chosen in the composer and never sent is deleted once it is this old, the next time the server starts.": "Godziny. Plik wybrany w polu wiadomości i nigdy niewysłany jest po tym czasie usuwany przy następnym starcie serwera.",
    "JPEG quality": "Jakość JPEG",
    "Keep abandoned uploads for": "Przechowuj porzucone pliki przez",
    "Largest upload": "Największy plik",
    "Longest image edge": "Najdłuższa krawędź obrazu",
    "Lower this if the endpoint refuses large requests; raise it if a rebuild is slow and the far side has room.": "Zmniejsz, jeśli punkt końcowy odrzuca duże żądania; zwiększ, jeśli przebudowa jest powolna, a druga strona ma zapas.",
    "Megabytes, before anything is done to it.": "Megabajty, zanim cokolwiek zostanie z nim zrobione.",
    "None — keyword search only": "Brak — tylko wyszukiwanie po słowach",
    "Off, a scanned PDF is stored with an explanation saying why it contributes nothing — there is no OCR here. That is usually what somebody wants: the file is still attached and still downloadable.": "Wyłączone: zeskanowany PDF jest zapisywany z wyjaśnieniem, dlaczego nic nie wnosi — nie ma tu OCR. Zwykle właśnie tego się chce: plik nadal jest załączony i nadal można go pobrać.",
    "Pages read from a PDF": "Strony odczytywane z PDF",
    "Pieces per request": "Fragmentów na żądanie",
    "Pixels. Images are made smaller before they are sent, because a photo from a phone is several megabytes.": "Piksele. Obrazy są zmniejszane przed wysłaniem, bo zdjęcie z telefonu ma kilka megabajtów.",
    "Refuse a PDF whose text cannot be read": "Odrzucaj PDF, którego tekstu nie da się odczytać",
    "Save extraction": "Zapisz ekstrakcję",
    "Save search": "Zapisz wyszukiwanie",
    "Searching by meaning": "Wyszukiwanie według znaczenia",
    "Text kept per file": "Tekst zachowywany na plik",
    "What a file may cost": "Ile może kosztować plik",
    "What happens to a file between the upload and the model, and how anything is found again afterwards. The two are the same pipeline: what is extracted decides what there is to search.": "Co dzieje się z plikiem między przesłaniem a modelem i jak potem cokolwiek znaleźć ponownie. To jeden i ten sam potok: to, co zostanie wyodrębnione, decyduje o tym, w czym można szukać.",
    "embeddings": "embeddingi",
    "A long conversation eventually fills the model's context. When it gets close, the earlier turns are summarised and the summary is sent in their place. The messages themselves are kept and stay readable in the transcript — they simply stop being sent.": "Długa rozmowa w końcu zapełnia kontekst modelu. Gdy jest blisko, wcześniejsze tury są streszczane, a zamiast nich wysyłane jest streszczenie. Same wiadomości zostają i nadal można je czytać w zapisie rozmowy — po prostu przestają być wysyłane.",
    "A model ends its own turn the moment it stops asking for tools — that is it saying it has what it needs, and nothing here overrides it. This is a ceiling for the case where it never says so.": "Model kończy swoją turę w chwili, gdy przestaje prosić o narzędzia — w ten sposób sygnalizuje, że ma, czego potrzebuje, i nic tutaj tego nie nadpisuje. To pułap na wypadek, gdyby nigdy tego nie zasygnalizował.",
    "Applied to every chat that does not have a prompt of its own. A model's prompt overrides this, and a chat's prompt overrides both — most specific wins outright rather than the three being stacked together.": "Stosowany do każdego czatu, który nie ma własnego promptu. Prompt modelu go nadpisuje, a prompt czatu nadpisuje oba — wygrywa w całości najbardziej szczegółowy, zamiast łączenia wszystkich trzech.",
    "Compact at": "Streszczaj przy",
    "Compaction": "Streszczanie",
    "Default system prompt": "Domyślny prompt systemowy",
    "Delete a temporary chat after": "Usuń czat tymczasowy po",
    "Each person then chooses for themselves, under Settings → Account: how they want to be helped, and a personality (concise, pragmatic, optimistic, funny, formal, Socratic, or their own words). It applies to every model, after the system prompt. Nothing is sent for anybody who has not chosen.": "Każdy wybiera wtedy sam, w Ustawienia → Konto: w jaki sposób chce otrzymywać pomoc, oraz osobowość (zwięzła, pragmatyczna, optymistyczna, zabawna, formalna, sokratejska lub własnymi słowami). Dotyczy to każdego modelu, po prompcie systemowym. Dla nikogo, kto nie dokonał wyboru, nic nie jest wysyłane.",
    "Instance name": "Nazwa instancji",
    "Instance-wide settings. These are stored in the database and take effect immediately — no restart, and they survive one.": "Ustawienia dla całej instancji. Są przechowywane w bazie danych i obowiązują natychmiast — bez restartu, a restart przetrwają.",
    "Interface language": "Język interfejsu",
    "Leave empty to send no system prompt at all.": "Puste oznacza brak jakiegokolwiek promptu systemowego.",
    "Let people set custom instructions and a personality": "Pozwól użytkownikom ustawiać własne instrukcje i osobowość",
    "Minutes after its last message, up to 1440 (a day). 0 deletes it a minute after the person leaves it; one left open in a tab that was closed without saying so goes ten minutes after its last message.": "Minuty od ostatniej wiadomości, najwyżej 1440 (doba). 0 usuwa czat minutę po jego opuszczeniu; czat pozostawiony w karcie zamkniętej bez uprzedzenia znika dziesięć minut po ostatniej wiadomości.",
    "Personalisation": "Personalizacja",
    "System prompt": "Prompt systemowy",
    "Temporary chats": "Czaty tymczasowe",
    "Tool calls in an ordinary chat": "Wywołania narzędzi w zwykłym czacie",
    "What a device asked to sign in here is told it is signing in to, and what the LLeMbas CLI names this connection after. Empty is LLeMbas.": "Co urządzenie logujące się tutaj usłyszy jako miejsce, do którego się loguje, i od czego LLeMbas CLI nazwie to połączenie. Puste oznacza LLeMbas.",
    "What the interface is in for anybody who has not chosen for themselves. Everyone can pick their own under Appearance in their settings, and that choice wins here.": "W jakim języku jest interfejs dla każdego, kto nie wybrał sam. Każdy może wybrać własny w ustawieniach, w sekcji Wygląd, i ten wybór ma pierwszeństwo.",
    "You are a helpful assistant.": "Jesteś pomocnym asystentem.",
    "A model marked public is available to everyone; one that is not is available to the groups named here. Model access is separate from permissions — one says what somebody may do, the other what with.": "Model oznaczony jako publiczny jest dostępny dla wszystkich; pozostałe są dostępne dla wymienionych tu grup. Dostęp do modeli jest niezależny od uprawnień — jedno mówi, co ktoś może robić, drugie: czym.",
    "Members": "Członkowie",
    "Members keep their accounts and lose whatever this group granted them.": "Członkowie zachowują swoje konta i tracą to, co dawała im ta grupa.",
    "Models this group unlocks": "Modele odblokowywane przez tę grupę",
    "Permissions this group adds": "Uprawnienia dodawane przez tę grupę",
    "Quotas": "Limity",
    "Remove": "Usuń",
    "Save group": "Zapisz grupę",
    "Membership is changed here, and nowhere else.": "Członkostwo zmienia się tutaj i nigdzie indziej.",
    "already in the baseline": "już w podstawie",
    "no opinion": "bez zdania",
    "Baseline permissions": "Uprawnienia podstawowe",
    "New group name": "Nazwa nowej grupy",
    "No groups yet. Everybody gets the baseline above and nothing more.": "Brak grup. Każdy dostaje powyższą podstawę i nic więcej.",
    "Save baseline": "Zapisz podstawę",
    "What every signed-in user can do before any group is considered. Turn something off here and grant it through a group to make it opt-in.": "Co może każdy zalogowany użytkownik, zanim zostanie wzięta pod uwagę jakakolwiek grupa. Wyłączenie czegoś tutaj i przyznanie tego przez grupę sprawia, że staje się to opcjonalne.",
    "quotas": "limity",
    "ComfyUI": "ComfyUI",
    "Default workflow": "Domyślny workflow",
    "Denoise": "Odszumianie",
    "Height": "Wysokość",
    "Memory": "Pamięć",
    "Model that reviews": "Model oceniający",
    "Negative prompt": "Prompt negatywny",
    "Sampler": "Sampler",
    "Scheduler": "Scheduler",
    "Steps": "Kroki",
    "Timeout (seconds)": "Limit czasu (sekundy)",
    "Width": "Szerokość",
    "Workflows": "Workflowy",
    "A server's tool names and descriptions are sent to the model as instructions, and what it returns is read back as fact. Add servers you trust, the way you would a dependency.": "Nazwy i opisy narzędzi serwera trafiają do modelu jako instrukcje, a to, co zwraca, jest odczytywane jako fakt. Należy dodawać serwery zaufane, tak jak dodaje się zależność.",
    "No servers yet. You will need the URL of an MCP endpoint that speaks streamable HTTP — local ones launched as a subprocess are not supported.": "Brak serwerów. Potrzebny jest URL punktu końcowego MCP obsługującego streamable HTTP — lokalne serwery uruchamiane jako podproces nie są obsługiwane.",
    "- Use the GitHub tools for anything about our repositories.": "- Do wszystkiego, co dotyczy naszych repozytoriów, używaj narzędzi GitHuba.",
    "All servers": "Wszystkie serwery",
    "Availability": "Dostępność",
    "Available to everyone": "Dostępny dla wszystkich",
    "Credential": "Dane uwierzytelniające",
    "Discovered at the last refresh. Untick one to withhold it — a tool this server adds later is offered by default.": "Wykryte przy ostatnim odświeżeniu. Odznaczenie wstrzymuje narzędzie — narzędzie dodane przez serwer później jest domyślnie oferowane.",
    "Enabled — offered in chats": "Włączony — oferowany w czatach",
    "Endpoint URL": "URL punktu końcowego",
    "GitHub": "GitHub",
    "Groups with access": "Grupy z dostępem",
    "Guidance": "Wskazówki",
    "Header or parameter name": "Nazwa nagłówka lub parametru",
    "How it is sent": "Sposób wysyłania",
    "Identifier": "Identyfikator",
    "Ignored while the server is available to everyone.": "Ignorowane, dopóki serwer jest dostępny dla wszystkich.",
    "May reach private and loopback addresses": "Może łączyć się z adresami prywatnymi i loopback",
    "Most characters to keep per call": "Maksymalna liczba znaków zachowywanych na wywołanie",
    "No secret set": "Sekret nie jest ustawiony",
    "Position": "Pozycja",
    "Secret": "Sekret",
    "The server": "Serwer",
    "The streamable-HTTP endpoint itself, the one that accepts a POST. A server that answers with a redirect to somewhere else will be refused.": "Sam punkt końcowy streamable HTTP, ten, który przyjmuje POST. Serwer, który odpowie przekierowaniem w inne miejsce, zostanie odrzucony.",
    "Tools it offers": "Oferowane narzędzia",
    "github": "github",
    "https://mcp.example.com/mcp": "https://mcp.example.com/mcp",
    "All models": "Wszystkie modele",
    "Capabilities": "Możliwości",
    "Context length": "Długość kontekstu",
    "Default reasoning effort": "Domyślny poziom rozumowania",
    "Description": "Opis",
    "Display name": "Nazwa wyświetlana",
    "Facts for other models": "Informacje dla innych modeli",
    "How many tokens this model can hold, filled in from the endpoint where it says. Leave it empty if you do not know: the context percentage and automatic compaction both stay off rather than working from a guess.": "Ile tokenów ten model mieści; uzupełniane z punktu końcowego, jeśli ten to podaje. Jeśli nie wiadomo, należy zostawić puste: procent kontekstu i automatyczne streszczanie pozostaną wyłączone, zamiast działać na podstawie zgadywania.",
    "Ignored while the model is available to everyone.": "Ignorowane, dopóki model jest dostępny dla wszystkich.",
    "Model image": "Obraz modelu",
    "Never shown to a person. It goes into the list of the other models that a model sees when it is allowed to ask one of them a question, so write what would help it choose: size, what this one is good and bad at, a score you trust. Leave it empty and the description above carries that on its own.": "Nigdy nie jest pokazywane człowiekowi. Trafia na listę innych modeli, którą widzi model, gdy może zadać któremuś pytanie — warto więc wpisać to, co pomoże mu wybrać: rozmiar, w czym ten jest dobry, a w czym słaby, wiarygodny wynik. Jeśli pole zostanie puste, wystarczy sam opis powyżej.",
    "PNG, JPEG, WEBP or GIF, under 2 MB. Without one, the model gets a generated badge whose colour is derived from its id.": "PNG, JPEG, WEBP lub GIF, poniżej 2 MB. Bez obrazu model dostaje wygenerowaną plakietkę, której kolor wynika z jego id.",
    "Parameters, quantisation, a benchmark figure, what it is bad at": "Parametry, kwantyzacja, wynik benchmarku, w czym jest słaby",
    "Pinned — shortcut in the chat sidebar": "Przypięty — skrót na pasku bocznym czatu",
    "Presentation": "Prezentacja",
    "Reasoning": "Rozumowanie",
    "Reasoning efforts this model accepts": "Poziomy rozumowania akceptowane przez ten model",
    "Remove image": "Usuń obraz",
    "Shown instead of the raw id. Empty uses the id.": "Wyświetlana zamiast surowego id. Puste = id.",
    "Uncheck to restrict this model to chosen groups. Administrators always have access.": "Odznaczenie ogranicza ten model do wybranych grup. Administratorzy mają dostęp zawsze.",
    "Used by chats on this model that have no prompt of their own. A chat's own prompt overrides this; this overrides the instance prompt.": "Używany przez czaty na tym modelu, które nie mają własnego promptu. Własny prompt czatu go nadpisuje; ten nadpisuje prompt instancji.",
    "What is this model good at?": "W czym ten model jest dobry?",
    "needs tools": "wymaga narzędzi",
    "unknown": "nieznana",
    "All connections": "Wszystkie połączenia",
    "Connection": "Połączenie",
    "Disable": "Wyłącz",
    "Enable": "Włącz",
    "Make public": "Upublicznij",
    "Next": "Dalej",
    "Nothing matches that filter.": "Nic nie pasuje do tego filtra.",
    "Previous": "Wstecz",
    "Restrict": "Ogranicz",
    "Search models": "Szukaj modeli",
    "Search models…": "Szukaj modeli…",
    "Select all": "Zaznacz wszystko",
    "With selected:": "Zaznaczone:",
    "pinned": "przypięty",
    "Agent mode": "Tryb agenta",
    "Answering model": "Odpowiadający model",
    "Attached files": "Załączone pliki",
    "Built in, and not edited here: each one states what its tool does, so it changes only when the tool does. A custom tool's description is edited on the tool's own page.": "Wbudowane i nieedytowalne tutaj: każdy mówi, co robi jego narzędzie, więc zmienia się tylko razem z narzędziem. Opis własnego narzędzia edytuje się na stronie tego narzędzia.",
    "Length": "Długość",
    "No models configured": "Brak skonfigurowanych modeli",
    "Preamble character cap": "Limit znaków preambuły",
    "Preview": "Podgląd",
    "Prompt groups": "Grupy promptów",
    "Prompts saved.": "Prompty zapisane.",
    "Put every prompt back to its built-in wording? Everything you have edited here is lost.": "Przywrócić wbudowane brzmienie każdego promptu? Wszystkie zmiany wprowadzone tutaj zostaną utracone.",
    "Restore": "Przywróć",
    "Restore all defaults": "Przywróć wszystkie domyślne",
    "Restore defaults": "Przywróć domyślne",
    "The whole system message, assembled from what is in the boxes below — including changes you have not saved yet. Your own memories and skills are used, because a preview against invented ones cannot tell you whether it reads well against what is actually there.": "Cała wiadomość systemowa, złożona z zawartości pól poniżej — łącznie z jeszcze niezapisanymi zmianami. Używana jest prawdziwa pamięć i umiejętności zalogowanego użytkownika, bo podgląd na zmyślonych nie pokaże, czy tekst dobrze się czyta z tym, co naprawdę tam jest.",
    "This chat is": "Ten czat jest",
    "Tool descriptions": "Opisy narzędzi",
    "Tools offered": "Oferowane narzędzia",
    "Variables": "Zmienne",
    "empty": "puste",
    "only in the title request": "tylko w prośbie o tytuł",
    "A schedule that comes round faster than its chat can answer would build a backlog for ever. Past this, a run is skipped and says so on the schedule rather than joining the queue.": "Harmonogram, który wraca szybciej, niż jego czat zdąży odpowiedzieć, w nieskończoność tworzyłby zaległości. Powyżej tej liczby przebieg jest pomijany i harmonogram to odnotowuje, zamiast dołączać do kolejki.",
    "Check for due work every": "Sprawdzaj zaległą pracę co",
    "Fifty schedules due at nine o'clock must not open fifty replies against one endpoint. The rest wait their turn rather than being dropped.": "Pięćdziesiąt harmonogramów przypadających na dziewiątą nie może otworzyć pięćdziesięciu odpowiedzi na jednym punkcie końcowym. Pozostałe czekają na swoją kolej, zamiast przepaść.",
    "How often it looks": "Jak często sprawdza",
    "Let scheduled work run": "Pozwól na wykonywanie zaplanowanej pracy",
    "Nothing may repeat faster than": "Nic nie może powtarzać się częściej niż co",
    "Refused at the point of creation, with the reason. Existing schedules over a lowered limit keep running; only new ones are refused.": "Odrzucane w chwili tworzenia, z podaniem powodu. Istniejące harmonogramy powyżej obniżonego limitu działają dalej; odrzucane są tylko nowe.",
    "Runs at once": "Przebiegów naraz",
    "Schedule work": "Planuj pracę",
    "Scheduled": "Zaplanowane",
    "Schedules per person": "Harmonogramów na osobę",
    "Seconds. A floor on how often one schedule may come round. Raise it if people are setting things to run more often than the work takes.": "Sekundy. Dolna granica tego, jak często jeden harmonogram może się powtarzać. Warto ją podnieść, jeśli ludzie ustawiają zadania częściej, niż trwa praca.",
    "Seconds. This is how late a run can be, not how often anything happens: the finest a schedule can be set to is one minute, so anything under that buys nothing.": "Sekundy. Chodzi o to, o ile przebieg może się spóźnić, a nie jak często coś się dzieje: najmniejsza jednostka harmonogramu to jedna minuta, więc wartość poniżej niczego nie daje.",
    "Turns that may pile up in one chat": "Tury, które mogą się nagromadzić w jednym czacie",
    "What it may spend": "Ile może wydać",
    "A ceiling — a model asking for more gets this.": "Pułap — model, który prosi o więcej, dostaje tyle.",
    "API URL": "URL API",
    "Allow fetching addresses on this machine and this network": "Zezwalaj na pobieranie adresów na tej maszynie i w tej sieci",
    "Change only for a self-hosted Firecrawl.": "Zmieniać tylko w przypadku własnego Firecrawl.",
    "DuckDuckGo region": "Region DuckDuckGo",
    "Firecrawl": "Firecrawl",
    "Instance URL": "URL instancji",
    "Let a model fetch a page itself": "Pozwól modelowi samodzielnie pobrać stronę",
    "Lets a model look things up while it answers. It is offered as a tool the model chooses to call, so nothing changes for a question that does not need it — and it is only offered to models marked as supporting tools, because sending a tool list to one that does not fails the whole request.": "Pozwala modelowi wyszukiwać informacje podczas odpowiadania. Jest oferowane jako narzędzie, które model sam decyduje się wywołać, więc przy pytaniu, które tego nie wymaga, nic się nie zmienia — i jest oferowane tylko modelom oznaczonym jako obsługujące narzędzia, bo wysłanie listy narzędzi do modelu, który ich nie obsługuje, psuje całe żądanie.",
    "Link": "Link",
    "Offer web search to models that support tools": "Oferuj wyszukiwanie w sieci modelom obsługującym narzędzia",
    "Only used when SearXNG is the chosen provider. Your own instance, so no third party sees the queries.": "Używany tylko wtedy, gdy wybranym dostawcą jest SearXNG. Własna instancja, więc żadna strona trzecia nie widzi zapytań.",
    "Provider": "Dostawca",
    "Results per search": "Wyników na wyszukiwanie",
    "Safe search": "Bezpieczne wyszukiwanie",
    "Saving links": "Zapisywanie linków",
    "SearXNG": "SearXNG",
    "Search settings saved.": "Ustawienia wyszukiwania zapisane.",
    "Try it": "Wypróbuj",
    "http://127.0.0.1:8888": "http://127.0.0.1:8888",
    "https://api.firecrawl.dev": "https://api.firecrawl.dev",
    "mallorn tree": "drzewo mallorn",
    "no setup": "bez konfiguracji",
    "wt-wt": "wt-wt",
    "Add": "Dodaj",
    "Add a suggestion": "Dodaj sugestię",
    "Delete suggestion": "Usuń sugestię",
    "No suggestions": "Brak sugestii",
    "One line under the name, saying what it is for.": "Jeden wiersz pod nazwą, mówiący, do czego to służy.",
    "Order on the screen, lowest first.": "Kolejność na ekranie, od najniższej.",
    "Prompt": "Prompt",
    "Sent as the first message when the card is clicked.": "Wysyłany jako pierwsza wiadomość po kliknięciu karty.",
    "Sent as the first message. Nothing is added to it, so a prompt that needs material should ask for it.": "Wysyłany jako pierwsza wiadomość. Nic nie jest do niego dodawane, więc prompt, który potrzebuje materiału, powinien o niego poprosić.",
    "Show this one": "Pokazuj tę sugestię",
    "Summarise a document": "Streść dokument",
    "The heading on the card.": "Nagłówek na karcie.",
    "The new-chat screen shows its empty state instead.": "Ekran nowego czatu pokazuje zamiast tego swój pusty stan.",
    "What it is for, in one line.": "Do czego służy, w jednym wierszu.",
    "below the cut": "poniżej linii",
    "hidden": "ukryta",
    "- Check the weather rather than guessing at it.": "- Sprawdzaj pogodę, zamiast zgadywać.",
    "Accept: application/json": "Accept: application/json",
    "All tools": "Wszystkie narzędzia",
    "Arguments": "Argumenty",
    "Body": "Treść",
    "Dotted; a number indexes a list. Leave empty for the whole document. A path that leads nowhere gives the whole document rather than nothing.": "Z kropkami; liczba indeksuje listę. Puste oznacza cały dokument. Ścieżka, która prowadzi donikąd, daje cały dokument, a nie nic.",
    "Headers": "Nagłówki",
    "Ignored for GET. Placeholders are escaped for JSON, so a value cannot end the string it sits in and add a field.": "Ignorowana przy GET. Symbole zastępcze są escapowane dla JSON, więc wartość nie może zakończyć ciągu, w którym się znajduje, i dodać pola.",
    "Ignored while the tool is available to everyone.": "Ignorowane, dopóki narzędzie jest dostępne dla wszystkich.",
    "Leave the second unticked unless this tool points at something on your own network. It is what stops a tool being aimed at this server, a router, or a cloud metadata endpoint.": "Drugie pole należy zostawić niezaznaczone, chyba że to narzędzie wskazuje na coś we własnej sieci. To właśnie ono zapobiega wycelowaniu narzędzia w ten serwer, router lub punkt końcowy metadanych chmury.",
    "Look up the current weather for a city.": "Sprawdź aktualną pogodę w danym mieście.",
    "Method": "Metoda",
    "Most characters to keep": "Maksymalna liczba zachowywanych znaków",
    "Parameters": "Parametry",
    "Path into the JSON": "Ścieżka w JSON",
    "Placeholders are filled from the arguments and escaped, so a value cannot add a path segment or a query of its own. The scheme and host must be written out — they cannot come from an argument.": "Symbole zastępcze są wypełniane z argumentów i escapowane, więc wartość nie może dodać własnego segmentu ścieżki ani własnego zapytania. Schemat i host muszą być wpisane wprost — nie mogą pochodzić z argumentu.",
    "Read the response as": "Odczytaj odpowiedź jako",
    "Sent to the model verbatim. This is the whole basis on which it decides whether to call this tool, so say what it does and when it is the right thing to use.": "Wysyłany do modelu dosłownie. To cała podstawa, na której model decyduje, czy wywołać to narzędzie, więc warto napisać, co robi i kiedy jest właściwym wyborem.",
    "Shown in the transcript when the model uses it.": "Wyświetlana w zapisie rozmowy, gdy model go używa.",
    "Spent out of the context window on every call. The rest is cut off, and the model is told so.": "Zużywane z okna kontekstu przy każdym wywołaniu. Reszta jest odcinana, a model zostaje o tym poinformowany.",
    "The answer": "Odpowiedź",
    "The call": "Wywołanie",
    "URL": "URL",
    "Uncheck to restrict this tool to chosen groups. Administrators always have access.": "Odznaczenie ogranicza to narzędzie do wybranych grup. Administratorzy mają dostęp zawsze.",
    "Weather": "Pogoda",
    "What it is": "Czym jest",
    "data.items.0.title": "data.items.0.title",
    "weather": "weather",
    "Custom tools": "Własne narzędzia",
    "Search tools": "Szukaj narzędzi",
    "Search tools…": "Szukaj narzędzi…",
    "last call failed": "ostatnie wywołanie nie powiodło się",
    "%(want)s in %(label)s": "%(want)s w wersji %(label)s",
    "An update has been requested and is waiting for the helper to pick it up. The service restarts when it does.": "Zażądano aktualizacji, która czeka, aż pomocnik ją przejmie. Wtedy usługa uruchomi się ponownie.",
    "Applying an update": "Instalowanie aktualizacji",
    "Automatic updates": "Automatyczne aktualizacje",
    "Check every (hours)": "Sprawdzaj co (godzin)",
    "Check for releases on a schedule and install the ones the policy allows — only when nothing is running and nobody has been active for a while, and always after a backup. Off by default.": "Regularnie sprawdzaj wydania i instaluj te, na które pozwala zasada — tylko gdy nic nie działa i nikt od pewnego czasu nie był aktywny, i zawsze po wykonaniu kopii zapasowej. Domyślnie wyłączone.",
    "Checkout": "Checkout",
    "Commit": "Commit",
    "Every release": "Każde wydanie",
    "Every restart ends every open terminal session — a command still running on the far side is cut off. A reply being written is saved with whatever it has.": "Każdy restart kończy każdą otwartą sesję terminala — polecenie wciąż działające po drugiej stronie zostaje przerwane. Odpowiedź w trakcie pisania jest zapisywana z tym, co ma.",
    "Fixes and features": "Poprawki i nowe funkcje",
    "Fixes only": "Tylko poprawki",
    "Agent specification shared with the LLeMbas CLI: %(have)s here": "Specyfikacja agenta wspólna z LLeMbas CLI: tutaj %(have)s",
    "Hold new replies after (minutes)": "Wstrzymaj nowe odpowiedzi po (minutach)",
    "Idle for (minutes)": "Bezczynność przez (minut)",
    "If it is never idle, new replies wait so the running ones can finish. 0: never hold.": "Jeśli nigdy nie ma bezczynności, nowe odpowiedzi czekają, by trwające mogły się zakończyć. 0: nigdy nie wstrzymuj.",
    "Install automatically": "Instaluj automatycznie",
    "Judged on the newest release, because that is the one installed. A new major version is never installed automatically.": "Oceniane na podstawie najnowszego wydania, bo to ono jest instalowane. Nowa wersja główna nigdy nie jest instalowana automatycznie.",
    "Last checked %(when)s UTC.": "Ostatnio sprawdzono %(when)s UTC.",
    "Never": "Nigdy",
    "New replies are held until it is done.": "Nowe odpowiedzi są wstrzymane do zakończenia.",
    "Nobody opened a page or sent anything for this long.": "Przez tyle czasu nikt nie otworzył strony ani niczego nie wysłał.",
    "Nothing known about the remote yet. Check it above.": "Nic jeszcze nie wiadomo o zdalnym repozytorium. Należy je sprawdzić powyżej.",
    "Nothing released": "Nic nie wydano",
    "Nothing to apply": "Nie ma czego instalować",
    "Now": "Teraz",
    "Only between": "Tylko między",
    "Replies being written are saved with what they have; open terminals are cut off. A backup is taken first.": "Odpowiedzi w trakcie pisania są zapisywane z tym, co mają; otwarte terminale zostają przerwane. Najpierw wykonywana jest kopia zapasowa.",
    "Running": "Działa",
    "Server time. Empty: any time.": "Czas serwera. Puste: o dowolnej porze.",
    "Still: %(what)s.": "Nadal: %(what)s.",
    "Files of this installation were changed by hand, and updating discards those changes. Nothing here is meant to be edited in place, so this usually means somebody was trying something out on the server.": "Pliki tej instalacji zostały ręcznie zmienione, a aktualizacja odrzuci te zmiany. Nic tutaj nie jest przeznaczone do edycji na miejscu, więc zwykle oznacza to, że ktoś coś sprawdzał na serwerze.",
    "This was not installed from a git checkout — a container image, or a wheel — so there is nothing here to compare or update. Pull a new image instead.": "Tej instancji nie zainstalowano z checkoutu git — to obraz kontenera albo wheel — więc nie ma tu czego porównywać ani aktualizować. Zamiast tego należy pobrać nowy obraz.",
    "Update now": "Aktualizuj teraz",
    "Update now?": "Zaktualizować teraz?",
    "Update to %(label)s when idle": "Aktualizuj do %(label)s przy bezczynności",
    "Version": "Wersja",
    "Waiting to install %(label)s.": "Oczekuje na instalację %(label)s.",
    "Withdraw the request": "Wycofaj żądanie",
    "nothing released yet": "jeszcze nic nie wydano",
    "uncommitted changes": "niezatwierdzone zmiany",
    "up to date": "aktualna",
    "Active": "Aktywne",
    "An administrator bypasses every permission and every quota below.": "Administrator omija wszystkie uprawnienia i limity poniżej.",
    "Counted from the first of the month, UTC. Recorded for every reply including one that was stopped or failed — an endpoint charges for tokens it generated whether or not anybody wanted them.": "Liczone od pierwszego dnia miesiąca, UTC. Rejestrowane dla każdej odpowiedzi, także zatrzymanej lub nieudanej — punkt końcowy nalicza opłatę za wygenerowane tokeny bez względu na to, czy ktoś ich chciał.",
    "Changed on the group's own page.": "Zmienia się na stronie samej grupy.",
    "Groups": "Grupy",
    "Images": "Obrazy",
    "In no group. They get the baseline and nothing more.": "Brak grupy. Dostaje podstawę i nic więcej.",
    "Kind": "Rodzaj",
    "Last used": "Ostatnio użyty",
    "Limits in force": "Obowiązujące limity",
    "Model access is separate from permissions: a permission says what somebody may do, this says what they may do it with.": "Dostęp do modeli jest niezależny od uprawnień: uprawnienie mówi, co ktoś może robić, a to — czym może to robić.",
    "Models they can use": "Dostępne modele",
    "New password": "Nowe hasło",
    "None.": "Brak.",
    "None. They cannot start a chat at all.": "Brak. Nie można w ogóle rozpocząć czatu.",
    "Password and removal": "Hasło i usunięcie",
    "Replies": "Odpowiedzi",
    "Reset password": "Zresetuj hasło",
    "Revoke": "Unieważnij",
    "Revoke this token?": "Unieważnić ten token?",
    "Role": "Rola",
    "Scopes": "Zakresy",
    "The API tokens this account made and the LLeMbas CLIs it signed in. Each acts as this account, with only its scopes. Revoking one deletes it and signs out whatever holds it at once.": "Tokeny API utworzone przez to konto i zalogowane przez nie instancje LLeMbas CLI. Każdy działa jako to konto, tylko w swoich zakresach. Unieważnienie usuwa go i natychmiast wylogowuje wszystko, co go używa.",
    "This month": "Ten miesiąc",
    "Tokens": "Tokeny",
    "Tokens and devices": "Tokeny i urządzenia",
    "Turning this off signs them out everywhere at once, rather than waiting for a cookie to expire.": "Wyłączenie wylogowuje tę osobę wszędzie od razu, zamiast czekać, aż wygaśnie ciasteczko.",
    "What this account can do": "Co może to konto",
    "Whatever holds %(name)s is signed out at once.": "Wszystko, co używa %(name)s, zostanie natychmiast wylogowane.",
    "device": "urządzenie",
    "linked now": "połączone teraz",
    "never": "nigdy",
    "not granted": "nieprzyznane",
    "personal": "osobisty",
    "Add an account": "Dodaj konto",
    "Email": "E-mail",
    "Password": "Hasło",
    "Search by name or email…": "Szukaj po nazwie lub adresie e-mail…",
    "Search users": "Szukaj użytkowników",
    "Tokens this month": "Tokeny w tym miesiącu",
    "Without going through registration — useful when sign-up is closed.": "Bez przechodzenia przez rejestrację — przydatne, gdy rejestracja jest zamknięta.",
    "admin": "administrator",
    "pending": "oczekuje",
    "ComfyUI API format": "Format ComfyUI API",
    "Lowercase letters, digits, hyphens and underscores. This is what the model writes when it picks this workflow.": "Małe litery, cyfry, łączniki i podkreślenia. Tę nazwę model wpisuje, gdy wybiera ten workflow.",
    "Name the model uses": "Nazwa używana przez model",
    "Offer this workflow": "Oferuj ten workflow",
    "Photographic and slow. Best for people, interiors and product shots at 1024px.": "Fotograficzny i powolny. Najlepszy do zdjęć ludzi, wnętrz i produktów w 1024 px.",
    "Required.": "Wymagane.",
    "SDXL, photographic": "SDXL, fotograficzny",
    "Shown to you, in the list.": "Wyświetlana administratorowi na liście.",
    "The placeholders": "Symbole zastępcze",
    "The workflow": "Workflow",
    "sdxl-photo": "cała",
    "All places": "Wszystkie miejsca",
    "No directories here.": "Brak katalogów.",
    "Not trusted on the device": "Niezaufane na urządzeniu",
    "Places on this device": "Miejsca na tym urządzeniu",
    "The device will not open a session here.": "Urządzenie nie otworzy tutaj sesji.",
    "This device offers no directories: its remote roots are empty or missing.": "To urządzenie nie udostępnia żadnych katalogów: jego zdalne katalogi główne są puste lub ich brak.",
    "Up a level": "Poziom wyżej",
    "Sign in": "Zaloguj się",
    "At least 8 characters.": "Co najmniej 8 znaków.",
    "Nobody has claimed this instance yet. The first account becomes its administrator.": "Nikt jeszcze nie przejął tej instancji. Pierwsze konto zostanie jej administratorem.",
    "Copy code": "Kopiuj kod",
    "Dismiss": "Zamknij",
    "Canvas": "Kanwa",
    "Opening…": "Otwieranie…",
    "Cancel": "Anuluj",
    "/ for commands": "/ — polecenia",
    "A temporary chat reads and changes nothing. Keep it to choose another mode.": "Czat tymczasowy tylko czyta i niczego nie zmienia. Aby wybrać inny tryb, należy go zachować.",
    "Always allowed here": "Tutaj zawsze dozwolone",
    "Approval mode": "Tryb zatwierdzania",
    "Ask me about these again": "Pytaj o to ponownie",
    "Attach": "Załącz",
    "Choose the directory this chat works in": "Wybierz katalog, w którym pracuje ten czat",
    "Dictate a message": "Podyktuj wiadomość",
    "Drop to attach": "Upuść, aby załączyć",
    "Fetch a page and attach its text": "Pobierz stronę i załącz jej tekst",
    "File": "Plik",
    "Image": "Obraz",
    "Message": "Wiadomość",
    "PDF, text, code": "PDF, tekst, kod",
    "Project directory": "Katalog projektu",
    "Reasoning effort": "Poziom rozumowania",
    "Send": "Wyślij",
    "Sent only to vision models": "Wysyłany tylko do modeli widzących obrazy",
    "Skills": "Umiejętności",
    "Edit message": "Edytuj wiadomość",
    "Rewind and send": "Cofnij i wyślij",
    "Rewind the conversation": "Cofnij rozmowę",
    "editing": "edycja",
    "Close inspector": "Zamknij inspektor",
    "Request inspector": "Inspektor żądania",
    "Last reply": "Ostatnia odpowiedź",
    "None is being sent.": "Nic nie jest wysyłane.",
    "None. A model has to be marked as supporting tools, the user needs the permission, and the tool itself has to be turned on.": "Brak. Model musi być oznaczony jako obsługujący narzędzia, użytkownik musi mieć uprawnienie, a samo narzędzie musi być włączone.",
    "Nothing has been answered in this chat yet.": "W tym czacie nie było jeszcze żadnej odpowiedzi.",
    "Rebuilt now against the current configuration. This is not a recording of the request that produced the last reply — if a prompt or a setting has changed since, this shows what would be sent today.": "Złożone teraz na podstawie bieżącej konfiguracji. To nie jest zapis żądania, które dało ostatnią odpowiedź — jeśli od tego czasu zmienił się prompt lub ustawienie, widać tu, co zostałoby wysłane dzisiaj.",
    "Request body": "Treść żądania",
    "System message": "Wiadomość systemowa",
    "This chat": "Ten czat",
    "complete": "ukończona",
    "error": "błąd",
    "estimated": "szacunkowo",
    "writing": "pisze",
    "Allow runs what is in the box. It is not checked against this chat's rules again — you typed it.": "Zezwolenie uruchamia to, co jest w polu. Nie jest to ponownie sprawdzane z regułami tego czatu — zostało wpisane ręcznie.",
    "Change this before it runs": "Zmień to przed uruchomieniem",
    "Something else": "Coś innego",
    "The model is asking you": "Model pyta",
    "Why not, and what to do instead": "Dlaczego nie i co zrobić zamiast tego",
    "Why not, and what to do instead…": "Dlaczego nie i co zrobić zamiast tego…",
    "Your own answer…": "Własna odpowiedź…",
    "A page to read": "Strona do przeczytania",
    "Already in this chat": "Już w tym czacie",
    "Fetch this page": "Pobierz tę stronę",
    "Background job": "Zadanie w tle",
    "Continue": "Kontynuuj",
    "Continue from where it stopped": "Kontynuuj od miejsca, w którym się zatrzymał",
    "Copy message": "Kopiuj wiadomość",
    "Discard": "Odrzuć",
    "Discard this message?": "Odrzucić tę wiadomość?",
    "Edit and retry from here": "Edytuj i ponów od tego miejsca",
    "Files the device changed are not undone": "Pliki zmienione przez urządzenie nie są cofane",
    "Read this reply aloud": "Odczytaj tę odpowiedź na głos",
    "Regenerate reply": "Wygeneruj odpowiedź ponownie",
    "Send now": "Wyślij teraz",
    "Thinking": "Rozumowanie",
    "Typed in the terminal on the device; this chat shows the same session": "Wpisane w terminalu na urządzeniu; ten czat pokazuje tę samą sesję",
    "Written by": "Autor:",
    "in the terminal": "w terminalu",
    "Choose a model": "Wybierz model",
    "Context window": "Okno kontekstu",
    "Filter models": "Filtruj modele",
    "Filter models…": "Filtruj modele…",
    "In another data group than this chat (%(group)s). Start a new chat to use them:": "W innej grupie danych niż ten czat (%(group)s). Aby ich użyć, należy rozpocząć nowy czat:",
    "Loaded": "Załadowany",
    "Loading": "Ładowanie",
    "No model matches that.": "Żaden model nie pasuje.",
    "Sees images": "Widzi obrazy",
    "Carry it out": "Wykonaj",
    "Switches to Edit — commands still ask.": "Przełącza na tryb Edit — polecenia nadal wymagają zgody.",
    "What was found": "Co znaleziono",
    "Auto: copy": "Automatycznie: kopiuj",
    "Auto: off": "Automatycznie: nic",
    "Auto: send": "Automatycznie: wyślij",
    "Close terminal": "Zamknij terminal",
    "Connecting…": "Łączenie…",
    "Copy the last command and its output": "Kopiuj ostatnie polecenie i jego wynik",
    "Put the last command and its output into the message box": "Wstaw ostatnie polecenie i jego wynik do pola wiadomości",
    "Resize the terminal": "Zmień rozmiar terminala",
    "Send to chat": "Wyślij do czatu",
    "Terminal": "Terminal",
    "What to do when a command finishes": "Co zrobić po zakończeniu polecenia",
    "What to do with each command you run": "Co zrobić z każdym uruchomionym poleceniem",
    "the device": "urządzenie",
    "Carried on after the instance restarted": "Kontynuowano po restarcie instancji",
    "These are no longer sent to the model; a summary of them goes instead. They are kept here so nothing is lost.": "Te wiadomości nie są już wysyłane do modelu; zamiast nich wysyłane jest ich streszczenie. Pozostają tutaj, by nic nie przepadło.",
    "No output.": "Brak wyniku.",
    "Nothing was found.": "Nic nie znaleziono.",
    "Show the whole change": "Pokaż całą zmianę",
    "The generated image": "Wygenerowany obraz",
    "edited by you": "zmienione ręcznie",
    "failed": "nie powiodło się",
    "Compacted": "Streszczono",
    "Earlier turns are summarised. They are still in the transcript; they just stop being sent.": "Wcześniejsze tury są streszczone. Nadal są w zapisie rozmowy; po prostu przestały być wysyłane.",
    "In the window now": "Teraz w oknie",
    "Of which sent": "W tym wysłane",
    "Of which written": "W tym napisane",
    "Spent in total": "Łącznie zużyte",
    "Window size": "Rozmiar okna",
    "Chat": "Czat",
    "Chat settings": "Ustawienia czatu",
    "Compact": "Streść",
    "Inspect this chat": "Zbadaj ten czat",
    "Keep this chat": "Zachowaj ten czat",
    "Leave a field empty to let the provider decide. Values outside the allowed range are ignored rather than clamped.": "Puste pole oznacza, że decyduje dostawca. Wartości spoza dozwolonego zakresu są ignorowane, a nie przycinane.",
    "Makes it an ordinary chat that can save. Otherwise it is deleted %(after)s.": "Zmienia go w zwykły czat, który może zapisywać. W przeciwnym razie zostanie usunięty %(after)s.",
    "Max tokens": "Maks. tokenów",
    "No models available": "Brak dostępnych modeli",
    "Open a shell on %(device)s": "Otwórz powłokę na %(device)s",
    "Rename chat": "Zmień nazwę czatu",
    "Start a temporary chat: not listed, saves nothing, and deleted %(after)s.": "Rozpocznij czat tymczasowy: niewidoczny na liście, niczego nie zapisuje i zostanie usunięty %(after)s.",
    "Starting a temporary chat. Click to go back to a normal one.": "Rozpoczynanie czatu tymczasowego. Kliknięcie przywraca zwykły czat.",
    "Summarise the earlier turns so they stop costing context": "Streść wcześniejsze tury, by przestały zajmować kontekst",
    "Temperature": "Temperatura",
    "Temporary chat": "Czat tymczasowy",
    "Temporary · read-only": "Tymczasowy · tylko do odczytu",
    "Top-p": "Top-p",
    "What would you ask?": "O co zapytać?",
    "Windows": "Okna",
    "device missing": "brak urządzenia",
    "A program on another machine is asking to use this instance as you.": "Program na innym komputerze prosi o możliwość korzystania z tej instancji w imieniu tego konta.",
    "Approve": "Zatwierdź",
    "Asked from": "Prośba z",
    "Back to your settings": "Wróć do ustawień",
    "Deny": "Odrzuć",
    "Device": "Urządzenie",
    "It may": "Może",
    "Machine": "Komputer",
    "Program": "Program",
    "Sign in a device": "Zaloguj urządzenie",
    "That code is not waiting for anybody. It may have expired — codes last ten minutes — or been used already.": "Na ten kod nikt nie czeka. Mógł wygasnąć — kody są ważne dziesięć minut — albo został już użyty.",
    "The code the device shows": "Kod wyświetlany przez urządzenie",
    "Your account may not sign devices in. Ask an administrator for the “Use the API” permission.": "To konto nie może logować urządzeń. Należy poprosić administratora o uprawnienie „Korzystanie z API”.",
    "A folder inside another inherits its system prompt where it has none of its own.": "Folder wewnątrz innego dziedziczy jego prompt systemowy, jeśli nie ma własnego.",
    "A folder set to one kind shows on only that side of the sidebar's switch, and opens the new-chat screen already on that fork.": "Folder ustawiony na jeden rodzaj pojawia się tylko po tej stronie przełącznika na pasku bocznym i otwiera ekran nowego czatu już na tej gałęzi.",
    "Agent chat": "Czat agenta",
    "Folder name": "Nazwa folderu",
    "For you, not for any model. It is never sent anywhere.": "Dla użytkownika, nie dla modelu. Nigdy nie jest nigdzie wysyłany.",
    "Inside": "Wewnątrz",
    "Leave empty to fall through to the model's prompt, then the instance's.": "Puste oznacza przejście do promptu modelu, a potem instancji.",
    "No opinion": "Bez zdania",
    "Nothing — a folder at the top": "Nic — folder na najwyższym poziomie",
    "Precedence, not concatenation: chat, then folder, then model, then instance. The most specific one wins outright.": "Pierwszeństwo, nie łączenie: czat, potem folder, potem model, potem instancja. Najbardziej szczegółowy wygrywa w całości.",
    "Starting values: copied onto a chat when it is created, and the chat's own from then on. Anything chosen on the new-chat screen wins over these.": "Wartości początkowe, kopiowane do czatu przy jego utworzeniu i od tej chwili należące do niego. Wszystko, co zostanie wybrane na ekranie nowego czatu, ma pierwszeństwo.",
    "Used by every chat in this folder, and by folders nested inside it, unless the chat has a prompt of its own. Read each time a reply is built rather than copied when a chat is made, so editing this reaches the chats already here.": "Używany przez każdy czat w tym folderze i w zagnieżdżonych w nim folderach, chyba że czat ma własny prompt. Odczytywany przy każdym budowaniu odpowiedzi, a nie kopiowany przy tworzeniu czatu, więc jego edycja dociera też do czatów, które już tu są.",
    "What a new chat starts as": "Jako co zaczyna się nowy czat",
    "What this folder is for.": "Do czego służy ten folder.",
    "Library": "Biblioteka",
    "Try again": "Spróbuj ponownie",
    "Delete chat": "Usuń czat",
    "New reply": "Nowa odpowiedź",
    "Delete folder": "Usuń folder",
    "Empty": "Pusty",
    "Folder settings": "Ustawienia folderu",
    "New chat here": "Nowy czat tutaj",
    "New chat in this folder": "Nowy czat w tym folderze",
    "Rename folder": "Zmień nazwę folderu",
    "New folder": "Nowy folder",
    "Close sidebar": "Zamknij pasek boczny",
    "Toggle sidebar": "Przełącz pasek boczny",
    "Which chats to show": "Które czaty pokazać",
    "Endpoint default": "Domyślny dla punktu końcowego",
    "Admin settings": "Ustawienia administracyjne",
    "Chats": "Czaty",
    "Install as an app": "Zainstaluj jako aplikację",
    "Sign out": "Wyloguj się",
    "At": "O",
    "Check whether the build is passing and summarise anything that broke since last week.": "Sprawdź, czy build przechodzi, i streść wszystko, co zepsuło się od zeszłego tygodnia.",
    "Days of the month, if you want it narrower. Optional.": "Dni miesiąca, jeśli trzeba zawęzić. Opcjonalne.",
    "Every so often": "Co pewien czas",
    "Leave all of them unticked for every day.": "Wszystkie niezaznaczone oznaczają każdy dzień.",
    "Monday build check": "Poniedziałkowa kontrola buildu",
    "Number of runs. Leave it at 0 to keep going until you stop it.": "Liczba przebiegów. 0 oznacza działanie aż do ręcznego zatrzymania.",
    "On particular days": "W określone dni",
    "On these days": "W te dni",
    "Once": "Raz",
    "One or more times, separated by commas. These are wall-clock times: 09:00 stays 09:00 when the clocks change.": "Jedna lub więcej godzin, rozdzielonych przecinkami. To godziny zegarowe: 09:00 pozostaje 09:00 po zmianie czasu.",
    "Only on these dates": "Tylko w te dni",
    "Optional. Nothing runs after this date.": "Opcjonalne. Po tej dacie nic się nie uruchamia.",
    "Or stop on": "Lub zatrzymaj dnia",
    "Repeat every": "Powtarzaj co",
    "Starting": "Początek",
    "Stop after": "Zatrzymaj po",
    "What should happen": "Co ma się stać",
    "What this appears as in the list.": "Jak będzie widoczny na liście.",
    "Written for a model that will read it with no conversation around it, so say the whole thing. Nobody will be there to answer a question about it.": "Pisane dla modelu, który przeczyta to bez otaczającej rozmowy, więc należy powiedzieć wszystko. Nikogo nie będzie, by odpowiedzieć na pytanie.",
    "Run it now without using up the next scheduled run": "Uruchom teraz, nie zużywając następnego zaplanowanego przebiegu",
    "This chat belonged to a schedule that has been removed. It is kept as a record of what was done.": "Ten czat należał do harmonogramu, który został usunięty. Zostaje jako zapis tego, co zrobiono.",
    "Nothing scheduled": "Nic nie zaplanowano",
    "Set something to run later — a daily summary, a check every Monday morning, a reminder in an hour.": "Można zaplanować coś na później — codzienne podsumowanie, kontrolę w każdy poniedziałek rano, przypomnienie za godzinę.",
    "Work that runs on its own, whether or not you are here. Each one has its own chat, and replies into it every time it comes round.": "Praca, która działa sama, bez względu na obecność użytkownika. Każdy harmonogram ma własny czat i odpowiada w nim przy każdym powtórzeniu.",
    "files a report": "składa raport",
    "set up for you": "przygotowany dla tego konta",
    "Every Monday morning, check whether the build is passing and write me a report.": "W każdy poniedziałek rano sprawdź, czy build przechodzi, i napisz mi raport.",
    "Say it in your own words": "Opisz to własnymi słowami",
    "%(name)s loses access at once, and has to log in again.": "%(name)s natychmiast traci dostęp i musi zalogować się ponownie.",
    "A group of your own, for keeping one provider away from the rest of your data. Nobody else can see it.": "Własna grupa, by odgrodzić jednego dostawcę od reszty danych. Nikt inny jej nie widzi.",
    "A register, not a character: how answers sound, never what they say.": "Rejestr, nie postać: jak brzmią odpowiedzi, nigdy co mówią.",
    "A reply, a filed report or a scheduled run arriving while you are looking at something else. In the page always; from the browser as well if you allow it here.": "Odpowiedź, złożony raport lub zaplanowany przebieg, które nadejdą, gdy uwaga jest skupiona gdzie indziej. Na stronie zawsze; z przeglądarki również, jeśli zostanie to tu dozwolone.",
    "API tokens": "Tokeny API",
    "Add one": "Dodaj",
    "Available to you": "Dostępne",
    "Change password": "Zmień hasło",
    "Checking what this browser allows…": "Sprawdzanie, na co pozwala ta przeglądarka…",
    "Confirm new password": "Potwierdź nowe hasło",
    "Connect a machine": "Połącz komputer",
    "Create": "Utwórz",
    "Current password": "Obecne hasło",
    "Custom instructions": "Własne instrukcje",
    "Data": "Dane",
    "Default": "Domyślny",
    "Default model": "Domyślny model",
    "Delete all chats": "Usuń wszystkie czaty",
    "Delete all chats?": "Usunąć wszystkie czaty?",
    "Delete this": "Usuń to",
    "Delete your own data and begin again. None of this can be undone, and nothing here touches anybody else's data. Your account, password and settings stay as they are.": "Usunięcie własnych danych i rozpoczęcie od nowa. Niczego z tego nie da się cofnąć i nic tutaj nie dotyka danych innych osób. Konto, hasło i ustawienia pozostają bez zmian.",
    "Dictation": "Dyktowanie",
    "Every chat you own — archived, temporary and scheduled ones too — with its files, and your folders. A schedule that posts into a chat stops, since its chat is gone.": "Każdy własny czat — także zarchiwizowane, tymczasowe i zaplanowane — z jego plikami, oraz foldery. Harmonogram, który pisze do czatu, zostaje zatrzymany, bo jego czatu już nie ma.",
    "Expires": "Wygasa",
    "Follow the instance (%(group)s)": "Zgodnie z instancją (%(group)s)",
    "For a script or a program of your own: send one as Authorization: Bearer to /v1 on this instance, an OpenAI-compatible API over your models. The value is shown once, when it is made.": "Dla skryptu lub własnego programu: należy go wysyłać jako Authorization: Bearer na /v1 tej instancji — API zgodne z OpenAI, obejmujące dostępne modele. Wartość jest pokazywana raz, przy utworzeniu.",
    "Forget": "Zapomnij",
    "Forget everything models remember": "Zapomnij wszystko, co pamiętają modele",
    "Forget everything?": "Zapomnieć wszystko?",
    "Forget this": "Zapomnij to",
    "Forget this?": "Zapomnieć to?",
    "Full reset": "Pełny reset",
    "How you want to be helped, and in what voice. It goes to every model after the system prompt, here and in the LLeMbas CLI signed in as you. Leave both empty to send nothing.": "Oczekiwany sposób pomocy i ton. Trafia to do każdego modelu po prompcie systemowym, tutaj i w LLeMbas CLI zalogowanym na to konto. Oba pola puste oznaczają, że nic nie jest wysyłane.",
    "In 30 days": "Za 30 dni",
    "In 90 days": "Za 90 dni",
    "In a year": "Za rok",
    "In my own words": "Własnymi słowami",
    "In the order an administrator arranged them.": "W kolejności ustalonej przez administratora.",
    "Install the LLeMbas CLI on it:": "Należy zainstalować na nim LLeMbas CLI:",
    "Installing needs a secure connection — HTTPS with a certificate this device trusts, or localhost — and some browsers never offer it. On iOS, use Share → Add to Home Screen.": "Instalacja wymaga bezpiecznego połączenia — HTTPS z certyfikatem, któremu to urządzenie ufa, albo localhost — a niektóre przeglądarki nigdy jej nie oferują. Na iOS: Udostępnij → Do ekranu początkowego.",
    "It dials out to this instance; nothing on your machine listens. It decides which directories and modes remote work may use, whatever is asked here.": "Sam łączy się z tą instancją; na komputerze nic nie nasłuchuje. To on decyduje, których katalogów i trybów może używać praca zdalna, bez względu na to, o co prosi się tutaj.",
    "Kept per browser, because the permission is. Nothing is shown while you are looking at the page — the toast is there for that.": "Zapisywane osobno dla każdej przeglądarki, bo tak działa uprawnienie. Gdy strona jest na wierzchu, nic się nie wyświetla — od tego jest dymek.",
    "Leave empty to use the instance default.": "Puste oznacza domyślne ustawienie instancji.",
    "Make a token": "Utwórz token",
    "No models are available to you yet.": "Nie ma jeszcze dostępnych modeli.",
    "Nothing to delete.": "Nie ma nic do usunięcia.",
    "Nothing yet. A model with the memory tool adds to this when you tell it something worth keeping.": "Jeszcze nic. Model z narzędziem pamięci dodaje tu wpis, gdy usłyszy coś, co warto zachować.",
    "Notifications": "Powiadomienia",
    "Only replies that arrive while you are looking at the chat.": "Tylko odpowiedzi, które nadejdą, gdy czat jest na wierzchu.",
    "Overrides what the administrator chose, for you only.": "Zastępuje wybór administratora, tylko dla tego konta.",
    "Personality": "Osobowość",
    "Prefers metric units and a 24-hour clock.": "Woli jednostki metryczne i zegar 24-godzinny.",
    "RESET": "USUŃ",
    "Read each reply aloud as it finishes": "Odczytuj każdą odpowiedź na głos po jej ukończeniu",
    "Reading replies aloud": "Odczytywanie odpowiedzi na głos",
    "Reads: %(group)s": "Czyta: %(group)s",
    "Remember": "Zapamiętaj",
    "Runs in its own window, without browser chrome. Everything still comes from your server — there is no offline mode beyond a page saying so.": "Działa we własnym oknie, bez elementów interfejsu przeglądarki. Wszystko nadal pochodzi z serwera — nie ma trybu offline poza stroną, która o tym informuje.",
    "Save audio preferences": "Zapisz ustawienia dźwięku",
    "Saved to this browser and to your account, so it follows you.": "Zapisywane w tej przeglądarce i na koncie, więc działa na każdym urządzeniu.",
    "Session": "Sesja",
    "Set by the administrator. Changing it for yourself needs the permission to manage your own data groups.": "Ustawione przez administratora. Zmiana tylko dla siebie wymaga uprawnienia do zarządzania własnymi grupami danych.",
    "Settings sections": "Sekcje ustawień",
    "Sign a device in": "Zaloguj urządzenie",
    "Sign it in to this instance, and approve the code it shows here:": "Należy zalogować je do tej instancji i zatwierdzić tutaj wyświetlony przez nie kod:",
    "Sign this device out?": "Wylogować to urządzenie?",
    "Something worth remembering": "Coś, co warto zapamiętać",
    "Start over": "Zacznij od nowa",
    "Start over completely?": "Zacząć zupełnie od nowa?",
    "That is not a timezone this server knows about.": "Ten serwer nie zna takiej strefy czasowej.",
    "The code the device shows. You see what it asks for before anything is approved.": "Kod wyświetlany przez urządzenie. Zanim cokolwiek zostanie zatwierdzone, widać, o co prosi.",
    "The interface only. Models answer in the language you write to them in, whatever this says.": "Tylko interfejs. Modele odpowiadają w języku, w którym się do nich pisze, bez względu na to ustawienie.",
    "The microphone needs HTTPS or localhost — browsers do not grant it over plain HTTP.": "Mikrofon wymaga HTTPS lub localhost — przeglądarki nie udostępniają go przez zwykłe HTTP.",
    "Theme": "Motyw",
    "This deletes %(what)s. It cannot be undone.": "To usunie: %(what)s. Nie można tego cofnąć.",
    "Timezone": "Strefa czasowa",
    "To run agent chats on it from here, allow it in its config (~/.config/lembas/config.yaml) and start the service:": "Aby uruchamiać na nim czaty agenta stąd, należy na to zezwolić w jego konfiguracji (~/.config/lembas/config.yaml) i uruchomić usługę:",
    "Turn on notifications": "Włącz powiadomienia",
    "Type %(word)s to confirm": "Aby potwierdzić, należy wpisać %(word)s",
    "Use the instance default": "Użyj domyślnego ustawienia instancji",
    "Used when the personality is “In my own words”.": "Używane, gdy osobowość to „Własnymi słowami”.",
    "Voice": "Głos",
    "What a new chat starts with. Existing chats keep their model.": "Od czego zaczyna się nowy czat. Istniejące czaty zachowują swój model.",
    "What should a model know about you, and how should it answer?": "Co model powinien wiedzieć o użytkowniku i jak powinien odpowiadać?",
    "What this memory says": "Treść tego wspomnienia",
    "What time a model is told it is, and the zone anything you schedule runs in. Leave it unset to follow the server.": "Jaka godzina jest podawana modelowi i w jakiej strefie działa wszystko, co zostanie zaplanowane. Bez ustawienia obowiązuje czas serwera.",
    "What you can do": "Uprawnienia",
    "What you see the interface in. Saved to your account rather than to this browser, so it follows you — and it overrides whatever the instance is set to.": "Język, w którym wyświetla się interfejs. Zapisywany na koncie, a nie w tej przeglądarce, więc działa na każdym urządzeniu — i ma pierwszeństwo przed ustawieniem instancji.",
    "Which group each connection reads": "Którą grupę czyta każde połączenie",
    "Your choice applies to you alone. Following the instance keeps up with whatever the administrator sets. Moving a connection moves no data: from then on it reads the other group, and your chats on it that were started in the old group can no longer use it.": "Ten wybór dotyczy tylko tego konta. Opcja „zgodnie z instancją” podąża za ustawieniem administratora. Przeniesienie połączenia nie przenosi żadnych danych: od tej chwili czyta ono drugą grupę, a czaty na nim rozpoczęte w poprzedniej grupie nie mogą go już używać.",
    "Your data groups": "Własne grupy danych",
    "Your memories, and what each model has made of you — the two lists on the Memory tab.": "Pamięć oraz to, co każdy model wywnioskował o użytkowniku — dwie listy na karcie Pamięć.",
    "Your own words": "Własne słowa",
    "Your password": "Hasło",
    "Your settings": "Ustawienia",
    "Your timezone": "Strefa czasowa",
    "chats": "czaty",
    "expired": "wygasł",
    "expires %(when)s": "wygasa %(when)s",
    "folders": "foldery",
    "last used %(when)s": "ostatnio użyty %(when)s",
    "memories": "wpisy w pamięci",
    "messages": "wiadomości w czatach",
    "never used": "nigdy nieużyty",
    "nothing": "nic",
    "remembered": "zapamiętane",
    "revoked": "unieważniony",
    "schedules": "harmonogramy",
    "yours": "własna",
    "Copy it now. It is shown this once and cannot be shown again; if it is lost, revoke it and make another.": "Należy skopiować go teraz. Jest pokazywany tylko ten jeden raz i nie można go wyświetlić ponownie; w razie utraty należy go unieważnić i utworzyć nowy.",
    "Done": "Gotowe",
    "Send it as Authorization: Bearer … to /v1 on this instance.": "Należy go wysyłać jako Authorization: Bearer … na /v1 tej instancji.",
    "Token": "Token",
    "Your new token": "Nowy token",
    "No expiry": "Bez ograniczeń",
    "A panel beside an agent chat holding an interactive shell on the linked device, when the device allows it (remote.terminal: true). What somebody types there is theirs: the modes govern the model, not the person at the keyboard. The model cannot see the panel; sending it something is a button they press.": "Panel obok czatu agenta z interaktywną powłoką na połączonym urządzeniu, jeśli urządzenie na to pozwala (remote.terminal: true). To, co ktoś tam wpisze, należy do niego: tryby dotyczą modelu, nie osoby przy klawiaturze. Model nie widzi panelu; przesłanie mu czegoś to przycisk, który się naciska.",
    "An agent chat runs on a linked LLeMbas CLI: the CLI on somebody's machine does the work, under its own limits (its remote: roots and modes), and this instance shows it and passes on what is typed here. Nothing runs on this server. What you decide here is whether the feature exists, how long an approval waits, and the terminal panel.": "Czat agenta działa na połączonym LLeMbas CLI: pracę wykonuje CLI na czyimś komputerze, w ramach własnych ograniczeń (swoich katalogów remote: i trybów), a ta instancja ją wyświetla i przekazuje to, co zostanie tu wpisane. Na tym serwerze nic nie działa. Tutaj decyduje się, czy funkcja istnieje, jak długo czeka zatwierdzenie oraz o panelu terminala.",
    "People also need the permission “%(permission)s”.": "Potrzebne jest też uprawnienie „%(permission)s”.",
    "Shells open right now: %(n)s": "Otwarte powłoki: %(n)s",
    "This device's LLeMbas CLI is too old to list its directories. Type the path below.": "LLeMbas CLI tego urządzenia jest zbyt stare, by wyświetlić swoje katalogi. Wpisz ścieżkę poniżej.",
}

# --- 2.2.0: the strings added in 2.2.0 ---------------------------------------------------------
MESSAGES.update(
    {
        "1 model": "1 model",
        "%(n)s models": "Modele: %(n)s",
        "Test & refresh": "Testuj i odśwież",
        "Currently <code>%(masked)s</code>. Leave the dots alone to keep it, or clear the field to remove the key entirely.": "Obecnie <code>%(masked)s</code>. Aby go zachować, należy zostawić kropki bez zmian; wyczyszczenie pola usunie klucz całkowicie.",
        "No key is stored for this endpoint.": "Dla tego punktu końcowego nie zapisano żadnego klucza.",
        "Only used by image generation's Preserve VRAM, to free this endpoint's memory while ComfyUI works. llama-swap answers <code>GET /unload</code>. Leave it empty for anything on another machine — its memory is not the memory being freed, and it would be an unexplained request.": "Używany tylko przez opcję Oszczędzaj VRAM przy generowaniu obrazów, by zwolnić pamięć tego punktu końcowego, gdy pracuje ComfyUI. llama-swap odpowiada na <code>GET /unload</code>. Dla wszystkiego na innej maszynie należy zostawić puste — jej pamięć nie jest tą, którą się zwalnia, a żądanie byłoby niewyjaśnione.",
        "One <code>Name: value</code> per line, sent with every request to this endpoint. OpenRouter reads <code>HTTP-Referer</code> and <code>X-Title</code> and attributes your usage with them. Leave it empty unless an endpoint has asked for something.": "Jedno <code>Name: value</code> w wierszu, wysyłane z każdym żądaniem do tego punktu końcowego. OpenRouter czyta <code>HTTP-Referer</code> i <code>X-Title</code> i na ich podstawie przypisuje zużycie. Należy zostawić puste, chyba że punkt końcowy czegoś zażądał.",
        "Last checked %(when)s UTC": "Ostatnio sprawdzono %(when)s UTC",
        "Never checked": "Nigdy nie sprawdzono",
        "Delete the connection “%(name)s”? Existing chats keep their history.": "Usunąć połączenie „%(name)s”? Istniejące czaty zachowają historię.",
        "Groups & permissions": "Grupy i uprawnienia",
        "1 tool": "1 narzędzie",
        "%(n)s tools": "Narzędzia: %(n)s",
        "Edit": "Edytuj",
        "Put the built-in wording back in this box? Your edit is lost, but nothing is saved until you press Save settings.": "Przywrócić w tym polu wbudowane brzmienie? Wprowadzona zmiana przepadnie, ale nic nie zostanie zapisane przed naciśnięciem Zapisz ustawienia.",
        "— only appears when %(names)s has something in it.": "— pojawia się tylko wtedy, gdy %(names)s coś zawiera.",
        "Leave the box empty to leave this out of the prompt entirely.": "Puste pole oznacza, że ta część w ogóle nie trafi do promptu.",
        "The preamble is %(chars)s characters and the cap is %(limit)s. Everything past the cap is cut off before it reaches the model.": "Preambuła ma %(chars)s znaków, a limit to %(limit)s. Wszystko powyżej limitu jest odcinane, zanim dotrze do modelu.",
        "%(chars)s of %(limit)s characters before the authored prompt.": "%(chars)s z %(limit)s znaków przed napisanym promptem.",
        "The instance prompt is shown below the line; a model or chat prompt would replace it, never stack with it.": "Prompt instancji jest pokazany pod linią; prompt modelu lub czatu by go zastąpił, nigdy się z nim nie łączy.",
        "No instance prompt is set, so nothing follows the preamble.": "Prompt instancji nie jest ustawiony, więc po preambule nic nie następuje.",
        "%(name)s answered.": "%(name)s odpowiedział.",
        "People also need the permission “%(permission)s” and a linked LLeMbas CLI (Settings → Devices).": "Użytkownicy potrzebują też uprawnienia „%(permission)s” i połączonego LLeMbas CLI (Ustawienia → Urządzenia).",
        "Seconds with nobody watching <em>and</em> nothing typed. Closing the panel does not end the session — a build carries on and is still there on the way back — so this is what eventually ends one.": "Sekundy, gdy nikt nie patrzy <em>i</em> nic nie jest wpisywane. Zamknięcie panelu nie kończy sesji — build trwa dalej i czeka po powrocie — więc to właśnie ostatecznie ją kończy.",
        "<strong>Asking another model a question uses the same switch and the same allowance below</strong>, because it costs the same thing: one reply setting another reply going. Which people may do it is a separate permission — <strong>%(permission)s</strong> — and which models may is a switch on each model's own page.": "<strong>Zadanie pytania innemu modelowi korzysta z tego samego przełącznika i tego samego limitu poniżej</strong>, bo kosztuje tyle samo: jedna odpowiedź uruchamia drugą. Kto może to robić, to osobne uprawnienie — <strong>%(permission)s</strong> — a które modele mogą, to przełącznik na stronie każdego modelu.",
        'People also need the <strong>%(permission)s</strong> permission, and the model needs the <strong>%(capability)s</strong> capability. Off by default: a reply that spawns subagents spends model time multiplicatively, and on one local endpoint four at once is four times the queue rather than four times the speed.': 'Użytkownicy potrzebują też uprawnienia <strong>%(permission)s</strong>, a model — możliwości <strong>%(capability)s</strong>. Domyślnie wyłączone: odpowiedź, która uruchamia podagentów, zużywa czas modelu wielokrotnie, a na jednym lokalnym punkcie końcowym cztery naraz to czterokrotnie dłuższa kolejka, a nie czterokrotna prędkość.',
        'Seconds. Past it the subagent is <em>stopped</em>, not abandoned: what it had written is kept and handed back with a note saying it is partial.': 'Sekundy. Po ich upływie podagent zostaje <em>zatrzymany</em>, nie porzucony: to, co napisał, jest zachowywane i oddawane z adnotacją, że jest niepełne.',
        "Add and load models": "Dodaj i załaduj modele",
        "Extraction and search": "Ekstrakcja i wyszukiwanie",
        "One extension per line, <code>.env</code> or <code>env</code>. Only needed to pick a media type — whether the bytes decode as text is what actually decides, so an unlisted extension already works.": "Jedno rozszerzenie w wierszu, <code>.env</code> lub <code>env</code>. Potrzebne tylko do wyboru typu mediów — o tym, czy bajty dają się odczytać jako tekst, decyduje co innego, więc nieuwzględnione rozszerzenie już działa.",
        "Keyword search finds a document that uses your words. This finds one that means the same thing — <em>\"how do I get in\"</em> reaching a note about passwords. Both run and the two rankings are fused, so nothing that keyword search found is lost.": "Wyszukiwanie słów kluczowych znajduje dokument, który używa tych samych słów. To znajduje taki, który znaczy to samo — <em>„jak się dostać do środka”</em> trafia na notatkę o hasłach. Działają oba, a ich rankingi są łączone, więc nic, co znalazło wyszukiwanie słów kluczowych, nie przepada.",
        "No model is marked as producing embeddings. Tick <strong>%(capability)s</strong> on one under <a href=\"/admin/models\">Models</a> — usually a small dedicated model such as <code>nomic-embed-text</code> or <code>bge-m3</code>, not a chat model.": "Żaden model nie jest oznaczony jako tworzący embeddingi. Zaznacz <strong>%(capability)s</strong> przy jednym z nich w <a href=\"/admin/models\">Modelach</a> — zwykle przy małym, wyspecjalizowanym modelu, takim jak <code>nomic-embed-text</code> czy <code>bge-m3</code>, nie przy modelu czatu.",
        "<code>%(model)s</code> is selected but is not available — its model or its connection has gone, or it is no longer marked for embeddings. Search has fallen back to keywords.": "<code>%(model)s</code> jest wybrany, ale niedostępny — jego model lub połączenie zniknęły albo nie jest już oznaczony do embeddingów. Wyszukiwanie wróciło do słów kluczowych.",
        "<strong>%(none)s</strong> is not a degraded mode: it is the keyword search this has always had, with nothing stored and nothing sent anywhere. Changing the model changes what a vector means, so anything already indexed is ignored until it is rebuilt.": "<strong>%(none)s</strong> to nie tryb awaryjny: to wyszukiwanie słów kluczowych, które było tu zawsze, bez niczego zapisanego i niczego wysyłanego. Zmiana modelu zmienia znaczenie wektora, więc wszystko, co już zaindeksowano, jest ignorowane aż do przebudowy.",
        "Instance mode": "Tryb instancji",
        "What this instance is": "Czym jest ta instancja",
        "Full": "Pełny",
        "API only": "Tylko API",
        "This is the interface only. Models answer in whatever language you write to them in, which is a line you can edit under <a href=\"/admin/prompts\">Prompts</a>.": "To dotyczy tylko interfejsu. Modele odpowiadają w języku, w którym się do nich pisze, a ten wiersz można edytować w <a href=\"/admin/prompts\">Promptach</a>.",
        "Percent of the model's context length. <code>0</code> turns automatic compaction off; the button in each chat still works. Nothing happens for a model whose context length is unset under <a href=\"/admin/models\">Models</a> — that is \"unknown\", not \"small\", and this will not act on a number nobody supplied. The wording of the summary is under <a href=\"/admin/prompts\">Prompts</a>.": "Procent długości kontekstu modelu. <code>0</code> wyłącza automatyczne streszczanie; przycisk w każdym czacie nadal działa. Nic się nie dzieje dla modelu, którego długość kontekstu nie jest ustawiona w <a href=\"/admin/models\">Modelach</a> — to „nieznana”, nie „mała”, a ta funkcja nie zadziała na liczbie, której nikt nie podał. Brzmienie streszczenia jest w <a href=\"/admin/prompts\">Promptach</a>.",
        "All groups": "Wszystkie grupy",
        "A group only ever <em>adds</em>. Anything already in the baseline is shown below as such, so a tick here that changes nothing looks like one.": "Grupa zawsze tylko <em>dodaje</em>. To, co już jest w podstawie, jest poniżej tak oznaczone, więc zaznaczenie, które niczego nie zmienia, tak właśnie wygląda.",
        "Resolved across a person's groups by <strong>maximum</strong> — the union rule applied to numbers, so a second group can only grant more.": "Rozstrzygane spośród grup danej osoby według <strong>maksimum</strong> — reguła sumy zastosowana do liczb, więc druga grupa może tylko przyznać więcej.",
        "<strong>Leave a box empty</strong> for “no opinion”, and use <strong>0</strong> for “no limit”, which beats any number another group sets. Administrators are unlimited whatever is here.": "<strong>Puste pole</strong> oznacza „bez zdania”, a <strong>0</strong> — „bez limitu”, co wygrywa z każdą liczbą ustawioną przez inną grupę. Administratorzy nie mają limitów niezależnie od tego, co tu jest.",
        "Delete %(name)s? Its members keep their accounts.": "Usunąć %(name)s? Jej członkowie zachowają konta.",
        "Delete this group": "Usuń tę grupę",
        "Permissions are a <strong>union</strong>: everyone starts with the baseline below, and each group they belong to can add more. A group never takes something away, so being in a second group can only widen what someone can do — which is what keeps “why can this person not do X?” answerable without simulating every group they are in. Administrators bypass all of it.": "Uprawnienia to <strong>suma</strong>: każdy zaczyna od poniższej podstawy, a każda grupa, do której należy, może dodać więcej. Grupa nigdy niczego nie odbiera, więc członkostwo w drugiej grupie może tylko poszerzyć możliwości — i dzięki temu na pytanie „dlaczego ta osoba nie może zrobić X?” da się odpowiedzieć bez symulowania wszystkich jej grup. Administratorzy omijają to wszystko.",
        "1 member": "1 członek",
        "%(n)s members": "Członkowie: %(n)s",
        "+1 permission": "+1 uprawnienie",
        "+%(n)s permissions": "Uprawnienia: +%(n)s",
        "Create group": "Utwórz grupę",
        "Currently <code>%(masked)s</code>. Leave the dots alone to keep it, or clear the field to remove it.": "Obecnie <code>%(masked)s</code>. Aby go zachować, należy zostawić kropki bez zmian; wyczyszczenie pola go usunie.",
        "Remote servers speaking the Model Context Protocol over HTTP. Their tools are offered beside the built-in ones to models marked <strong>%(mcp)s</strong>. The list of tools is discovered and cached — press <strong>%(button)s</strong> after adding one, and again whenever the server changes.": "Zdalne serwery obsługujące Model Context Protocol przez HTTP. Ich narzędzia są oferowane obok wbudowanych modelom oznaczonym <strong>%(mcp)s</strong>. Lista narzędzi jest wykrywana i zapisywana w pamięci podręcznej — po dodaniu serwera należy nacisnąć <strong>%(button)s</strong>, i ponownie przy każdej zmianie serwera.",
        "Add a server": "Dodaj serwer",
        "New server": "Nowy serwer",
        "New MCP server": "Nowy serwer MCP",
        "Last contacted unsuccessfully: %(error)s": "Ostatni kontakt nieudany: %(error)s",
        "Prefixed onto every tool name this server offers, so that two servers both exposing <code>search</code> do not collide.": "Dodawany przed nazwą każdego narzędzia oferowanego przez ten serwer, by dwa serwery udostępniające <code>search</code> nie kolidowały.",
        "One <code>Name: value</code> per line.": "Jedno <code>Name: value</code> w wierszu.",
        "Encrypted at rest and never shown again.": "Szyfrowane w spoczynku i nigdy więcej nie pokazywane.",
        "%(name)s on the server": "%(name)s na serwerze",
        "Nothing discovered yet. Save, then press <strong>%(button)s</strong> on the <a href=\"/admin/mcp\">list</a>.": "Nic jeszcze nie wykryto. Należy zapisać, a potem nacisnąć <strong>%(button)s</strong> na <a href=\"/admin/mcp\">liście</a>.",
        "Added to the system message whenever any tool from this server is offered. One piece of guidance for the server, not one per tool — the tools carry their own descriptions.": "Dodawane do wiadomości systemowej, ilekroć oferowane jest jakiekolwiek narzędzie z tego serwera. Jedna wskazówka dla serwera, nie po jednej na narzędzie — narzędzia mają własne opisy.",
        "<strong>Someone has overridden this wording under <a href=\"/admin/prompts\">Prompts</a></strong> — that is what the model sees, not this.": "<strong>Ktoś nadpisał to brzmienie w <a href=\"/admin/prompts\">Promptach</a></strong> — model widzi tamto, nie to.",
        "Tick the second only for a server on your own network. It is what stops this being aimed at %(brand)s itself, a router, or a metadata endpoint.": "Drugie pole należy zaznaczyć tylko dla serwera we własnej sieci. To ono zapobiega wycelowaniu tego w samo %(brand)s, router lub punkt końcowy metadanych.",
        "No groups yet — <a href=\"/admin/groups\">create one</a> to restrict access.": "Brak grup — <a href=\"/admin/groups\">utwórz jedną</a>, aby ograniczyć dostęp.",
        "Add server": "Dodaj serwer",
        "Back to all servers": "Wróć do wszystkich serwerów",
        "Delete the server “%(name)s”? Chats that used its tools keep their transcripts.": "Usunąć serwer „%(name)s”? Czaty, które używały jego narzędzi, zachowają zapisy.",
        "%(n)s of %(total)s": "%(n)s z %(total)s",
        "via %(connection)s": "przez %(connection)s",
        "default model": "model domyślny",
        "Make default": "Ustaw jako domyślny",
        "Upload image": "Prześlij obraz",
        "Place in the picker, 1–%(total)s. Typing a number is the workable way to move a model a long distance.": "Pozycja w wyborze modelu, 1–%(total)s. Wpisanie liczby to praktyczny sposób, by przenieść model daleko.",
        "Detect from the endpoint": "Wykryj z punktu końcowego",
        "The vocabulary is <strong>not the same for every model</strong>, and sending one a model does not know is not ignored — it is rendered into the model's chat template, which raises and fails the whole reply. gpt-oss takes <span class=\"mono\">low/medium/high</span>; Bonsai takes <span class=\"mono\">low/medium/xhigh</span> and refuses <span class=\"mono\">high</span>; OpenAI has added <span class=\"mono\">minimal</span>, <span class=\"mono\">xhigh</span> and <span class=\"mono\">max</span> at various points.": "Słownik <strong>nie jest taki sam dla każdego modelu</strong>, a wartość, której model nie zna, nie jest ignorowana — trafia do szablonu czatu modelu, który zgłasza błąd i psuje całą odpowiedź. gpt-oss przyjmuje <span class=\"mono\">low/medium/high</span>; Bonsai przyjmuje <span class=\"mono\">low/medium/xhigh</span> i odrzuca <span class=\"mono\">high</span>; OpenAI w różnych momentach dodało <span class=\"mono\">minimal</span>, <span class=\"mono\">xhigh</span> i <span class=\"mono\">max</span>.",
        "Tick none and the common three are offered, which is right for almost everything. If an endpoint ever refuses one anyway, that reply is retried without it and this list corrects itself — so this is worth setting by hand only to save that one round trip.": "Gdy nic nie jest zaznaczone, oferowane są trzy typowe poziomy, co pasuje prawie do wszystkiego. Jeśli punkt końcowy mimo to któryś odrzuci, odpowiedź jest ponawiana bez niego, a ta lista sama się poprawia — więc ręczne ustawianie ma sens tylko po to, by zaoszczędzić tę jedną rundę.",
        "A <em>starting value</em>, not a per-request setting: it is copied onto a chat when the chat is created and when somebody switches to this model, and from then on the chat's own value is what is sent. Changing it here therefore does nothing to chats that already exist. The composer's picker shows whichever level is actually in force, so what somebody sees there is what goes out. Anyone can change it per chat with <span class=\"mono\">/effort</span>, and the control only appears on a model marked <strong>Reasoning</strong> above.": "To <em>wartość początkowa</em>, nie ustawienie dla każdego żądania: jest kopiowana do czatu przy jego utworzeniu i gdy ktoś przełącza na ten model, a od tej chwili wysyłana jest własna wartość czatu. Zmiana tutaj nie wpływa więc na istniejące czaty. Wybór w polu wiadomości pokazuje poziom faktycznie obowiązujący, więc to, co ktoś tam widzi, jest tym, co zostanie wysłane. Każdy może to zmienić w danym czacie przez <span class=\"mono\">/effort</span>, a kontrolka pojawia się tylko przy modelu oznaczonym powyżej jako <strong>Reasoning</strong>.",
        "Shown in the chat settings panel and your users' settings — and, if any model here may ask another one a question, read by those models too.": "Pokazywane w panelu ustawień czatu i w ustawieniach użytkowników — a jeśli któryś model może zadawać pytania innemu, czytane także przez te modele.",
        "No instance prompt is set.": "Prompt instancji nie jest ustawiony.",
        "Leave empty to fall back to the instance prompt shown above.": "Puste pole oznacza powrót do powyższego promptu instancji.",
        "Leave empty to send no system prompt.": "Puste pole oznacza brak promptu systemowego.",
        "Built-in tools": "Wbudowane narzędzia",
        "What this model is given, as opposed to what it is capable of. None of it applies unless <strong>tools</strong> is ticked above. Each one is also subject to the instance being configured for it and to the reader's own permissions — this only decides whether it is offered to <em>this</em> model.": "Co ten model dostaje, w odróżnieniu od tego, co potrafi. Nic z tego nie obowiązuje, jeśli powyżej nie zaznaczono <strong>tools</strong>. Każde z nich zależy też od konfiguracji instancji i od uprawnień czytającego — to decyduje tylko o tym, czy jest oferowane <em>temu</em> modelowi.",
        "Back to all models": "Wróć do wszystkich modeli",
        "No models yet. <a href=\"/admin/connections\">Add a connection</a> and run “%(button)s”.": "Brak modeli. <a href=\"/admin/connections\">Dodaj połączenie</a> i użyj „%(button)s”.",
        "Clear": "Wyczyść",
        "Select %(name)s": "Zaznacz %(name)s",
        "Showing %(first)s–%(last)s of %(matched)s": "Wyświetlono %(first)s–%(last)s z %(matched)s",
        "(filtered from %(total)s)": "(przefiltrowane z %(total)s)",
        "Page %(page)s of %(pages)s": "Strona %(page)s z %(pages)s",
        "Everything %(brand)s puts in front of a model on its own: what day it is, how to use each tool, what it has been asked to remember. These sit above whichever system prompt was authored for the instance, the model or the chat — that prompt still wins where the two disagree. Clear a box to leave that piece out altogether; press <strong>%(use_default)s</strong> to put the built-in wording back.": "Wszystko, co %(brand)s samo umieszcza przed modelem: jaki jest dzień, jak używać każdego narzędzia, co ma zapamiętać. To wszystko stoi nad promptem systemowym napisanym dla instancji, modelu lub czatu — ten prompt nadal wygrywa, gdy się różnią. Wyczyszczenie pola całkowicie pomija dany fragment; <strong>%(use_default)s</strong> przywraca wbudowane brzmienie.",
        "Everything above is cut off past this. <code>0</code> means the built-in %(default)s. It is a backstop against a large skill index or memory list quietly eating the context window, not a budget to tune.": "Wszystko powyżej jest odcinane po przekroczeniu tej wartości. <code>0</code> oznacza wbudowane %(default)s. To zabezpieczenie przed dużym indeksem umiejętności lub listą wspomnień, które po cichu zjadają okno kontekstu, a nie budżet do strojenia.",
        "Write these in double braces. Anything in double braces that is not on this list is left exactly as you typed it — variable names are lowercase letters, digits and underscores, so <code>{\"total\": 1}</code> and <code>${PATH}</code> are never mistaken for one. A variable with nothing in it takes its whole line with it, so a section never appears empty.": "Należy je zapisywać w podwójnych nawiasach klamrowych. Wszystko w podwójnych nawiasach, czego nie ma na tej liście, zostaje dokładnie tak, jak wpisano — nazwy zmiennych to małe litery, cyfry i podkreślenia, więc <code>{\"total\": 1}</code> i <code>${PATH}</code> nigdy nie zostaną z nimi pomylone. Pusta zmienna zabiera ze sobą cały wiersz, więc sekcja nigdy nie pojawia się pusta.",
        "Only reaches the prompt with <code>agent</code> ticked below. The machine, directory and plan shown there are samples.": "Trafia do promptu tylko wtedy, gdy poniżej zaznaczono <code>agent</code>. Maszyna, katalog i plan pokazane tam są przykładowe.",
        "Refresh": "Odśwież",
        "A <strong>schedule</strong> runs a piece of work because time has passed rather than because somebody asked just now — a daily summary, a check every Monday, a reminder in an hour. Each one has its own chat and replies into it, or files a report. People make their own under <strong>%(scheduled)s</strong>; what you decide here is whether the feature exists and what it may spend.": "<strong>Harmonogram</strong> uruchamia pracę dlatego, że minął czas, a nie dlatego, że ktoś właśnie o nią poprosił — codzienne podsumowanie, sprawdzenie w każdy poniedziałek, przypomnienie za godzinę. Każdy ma własny czat i odpowiada w nim albo składa raport. Użytkownicy tworzą własne w <strong>%(scheduled)s</strong>; tutaj decyduje się, czy funkcja istnieje i ile może wydać.",
        "This is the one thing here that spends model time with nobody watching. A schedule pointed at a chat that can run commands would run them unattended, so a scheduled task is never an agent chat — but everything else a model can reach, it can reach on a timer. Give <strong>%(permission)s</strong> under %(groups)s to the people who should have it; it is off for everybody by default.": "To jedyna rzecz tutaj, która zużywa czas modelu, gdy nikt nie patrzy. Harmonogram skierowany na czat, który może uruchamiać polecenia, uruchamiałby je bez nadzoru, więc zaplanowane zadanie nigdy nie jest czatem agenta — ale wszystko inne, do czego model ma dostęp, jest dostępne także z zegarem. Uprawnienie <strong>%(permission)s</strong> należy nadać w %(groups)s osobom, które powinny je mieć; domyślnie jest wyłączone dla wszystkich.",
        "Off by default. Turning this off stops everything firing and deletes nothing — schedules keep their place and resume when it is turned back on.": "Domyślnie wyłączone. Wyłączenie zatrzymuje wszystkie uruchomienia i niczego nie usuwa — harmonogramy pozostają na miejscu i wznawiają się po ponownym włączeniu.",
        "There is 1 schedule on this instance, %(active)s of them not paused.": "W tej instancji jest 1 harmonogram; niewstrzymane: %(active)s.",
        "There are %(total)s schedules on this instance, %(active)s of them not paused.": "Harmonogramy w tej instancji: %(total)s; niewstrzymane: %(active)s.",
        "Who may use it is the permission <strong>%(permission)s</strong>, under %(groups)s.": "O tym, kto może z tego korzystać, decyduje uprawnienie <strong>%(permission)s</strong> w %(groups)s.",
        "<code>wt-wt</code> is no region at all. <code>uk-en</code>, <code>de-de</code> and so on bias results to a country.": "<code>wt-wt</code> to brak regionu. <code>uk-en</code>, <code>de-de</code> i tak dalej faworyzują wyniki z danego kraju.",
        "A stock SearXNG refuses JSON. Add <code>- json</code> under <code>search.formats</code> in its <code>settings.yml</code> and restart it, or every search will fail with that message.": "Standardowy SearXNG odmawia JSON. Należy dodać <code>- json</code> pod <code>search.formats</code> w jego <code>settings.yml</code> i go zrestartować, inaczej każde wyszukiwanie zakończy się tym komunikatem.",
        "Applies to the composer's <strong>%(link)s</strong> option and to anything the model fetches: %(brand)s retrieves the page and keeps its text.": "Dotyczy opcji <strong>%(link)s</strong> w polu wiadomości i wszystkiego, co pobiera model: %(brand)s pobiera stronę i zachowuje jej tekst.",
        "Offers the <code>web_fetch</code> tool, so a model can read an address it found in a search result or was given. Turning this off leaves the composer's Link option working: that one is somebody's instruction, while this is the model choosing an address — possibly one it read in a page it had just fetched.": "Udostępnia narzędzie <code>web_fetch</code>, by model mógł przeczytać adres znaleziony w wynikach wyszukiwania lub podany. Wyłączenie tego zostawia działającą opcję Link w polu wiadomości: tamta to czyjeś polecenie, a to — model wybierający adres, być może taki, który przeczytał na właśnie pobranej stronie.",
        "Off by default, and worth leaving off. This server can reach your router, your other services and %(brand)s itself; the address to fetch can come from a model, which can be talked into things by a web page it just read. Turn this on only if you actually want to archive pages from your own network.": "Domyślnie wyłączone i warto tak zostawić. Ten serwer ma dostęp do routera, innych usług i samego %(brand)s; adres do pobrania może pochodzić od modelu, którego strona internetowa, właśnie przez niego przeczytana, może do czegoś namówić. Należy to włączyć tylko wtedy, gdy naprawdę trzeba archiwizować strony z własnej sieci.",
        "Runs a real search against the <em>saved</em> settings, which is what a chat would do. Save first if you have just changed something.": "Wykonuje prawdziwe wyszukiwanie z <em>zapisanymi</em> ustawieniami, tak jak zrobiłby to czat. Jeśli coś właśnie zmieniono, należy najpierw zapisać.",
        "Search": "Szukaj",
        "Cards on the new-chat screen. Clicking one sends its prompt straight away, so each has to work on its own — write one that asks for whatever it needs, and the first reply becomes the right question rather than a guess. The first %(n)s enabled ones are shown, in this order.": "Karty na ekranie nowego czatu. Kliknięcie od razu wysyła jej prompt, więc każda musi działać samodzielnie — należy pisać tak, by prosiła o wszystko, czego potrzebuje, a pierwsza odpowiedź stanie się właściwym pytaniem zamiast zgadywania. Pokazywanych jest pierwszych %(n)s włączonych, w tej kolejności.",
        "Only the first %(n)s are shown": "Pokazywanych jest tylko pierwszych %(n)s",
        "Delete the suggestion “%(name)s”?": "Usunąć sugestię „%(name)s”?",
        "%(n)s is the limit. Delete one to add another.": "Limit to %(n)s. Aby dodać kolejną, należy usunąć jedną.",
        "New tool": "Nowe narzędzie",
        "The name the model calls, and the key its guidance is stored under. Lowercase letters, digits, hyphens and underscores.": "Nazwa, którą wywołuje model, i klucz, pod którym zapisane są jego wskazówki. Małe litery, cyfry, łączniki i podkreślenia.",
        "Changing it starts its guidance afresh.": "Zmiana sprawia, że wskazówki zaczynają się od nowa.",
        "A JSON Schema object. Each property becomes a <code>{{name}}</code> you can use below, and a <code>description</code> on each one is worth writing — the model reads those too.": "Obiekt JSON Schema. Każda właściwość staje się <code>{{name}}</code>, którego można użyć poniżej, a <code>description</code> przy każdej warto napisać — model też je czyta.",
        "One <code>Name: value</code> per line. Placeholders work here too.": "Jedno <code>Name: value</code> w wierszu. Symbole zastępcze działają i tutaj.",
        "Encrypted at rest and never shown again. It is dropped if the endpoint redirects to another host.": "Szyfrowane w spoczynku i nigdy więcej nie pokazywane. Jest pomijane, jeśli punkt końcowy przekierowuje na inny host.",
        "Added to the system message whenever this tool is offered, and nowhere else. Start a line with <code>- </code> and it joins the list of tool instructions. Optional: the description above is what makes the tool usable, this is for habits.": "Dodawane do wiadomości systemowej, ilekroć to narzędzie jest oferowane, i nigdzie indziej. Wiersz zaczynający się od <code>- </code> dołącza do listy instrukcji narzędzi. Opcjonalne: to opis powyżej czyni narzędzie użytecznym, to jest na nawyki.",
        "Create tool": "Utwórz narzędzie",
        "Back to all tools": "Wróć do wszystkich narzędzi",
        "Delete the tool “%(name)s”? Chats that used it keep their transcripts.": "Usunąć narzędzie „%(name)s”? Czaty, które go używały, zachowają zapisy.",
        "Calls the <em>saved</em> tool once, so what you see here is what a chat would get. Nothing is sent to a model.": "Wywołuje <em>zapisane</em> narzędzie raz, więc to, co tu widać, dostałby czat. Nic nie jest wysyłane do modelu.",
        "Run once": "Uruchom raz",
        "HTTP calls a model can make while it answers. Each one is offered to models marked <strong>%(custom)s</strong>, to people who have the permission, and — if it is restricted — only to the groups you choose. The model decides <em>when</em> to call it from the description you write, so write that as if explaining to a colleague what the tool is for.": "Wywołania HTTP, które model może wykonać podczas odpowiadania. Każde jest oferowane modelom oznaczonym <strong>%(custom)s</strong>, osobom z uprawnieniem i — jeśli jest ograniczone — tylko wybranym grupom. Model decyduje, <em>kiedy</em> je wywołać, na podstawie napisanego opisu, więc należy go pisać tak, jakby wyjaśniało się koledze, do czego służy narzędzie.",
        "No tools yet. <a href=\"/admin/tools/new\">Define one</a> — a name, a description, and a URL with <code>{{placeholders}}</code> in it.": "Brak narzędzi. <a href=\"/admin/tools/new\">Zdefiniuj jedno</a> — nazwa, opis i URL z <code>{{placeholders}}</code>.",
        "This host follows the <strong>stable</strong> channel — the newest release tag.": "Ten host śledzi kanał <strong>stable</strong> — najnowszy tag wydania.",
        "This host follows the <strong>edge</strong> channel — the tip of <code>%(branch)s</code>, which is whatever was pushed most recently and may be half finished.": "Ten host śledzi kanał <strong>edge</strong> — wierzchołek <code>%(branch)s</code>, czyli to, co wypchnięto ostatnio, być może w połowie gotowe.",
        "Checking reaches the remote; opening this page does not.": "Sprawdzanie łączy się ze zdalnym repozytorium; otwarcie tej strony nie.",
        "reports %(version)s": "zgłasza %(version)s",
        "This is tagged <strong>%(tag)s</strong> but reports version <strong>%(version)s</strong>. A tag cut before the version bump names a release nobody can identify afterwards.": "Ma tag <strong>%(tag)s</strong>, ale zgłasza wersję <strong>%(version)s</strong>. Tag utworzony przed podniesieniem wersji wskazuje wydanie, którego potem nikt nie zidentyfikuje.",
        "Check the remote": "Sprawdź zdalne repozytorium",
        "Available": "Dostępne",
        "1 commit behind": "1 commit do tyłu",
        "%(n)s commits behind": "Commity do tyłu: %(n)s",
        "Nothing on <code>%(branch)s</code> has been tagged as a release yet, so the stable channel has nothing to offer. Switch this host to <code>edge</code> in <code>lembas.env</code> to follow the branch instead.": "Nic na <code>%(branch)s</code> nie zostało jeszcze oznaczone tagiem jako wydanie, więc kanał stable nie ma nic do zaoferowania. Aby zamiast tego śledzić gałąź, należy przełączyć ten host na <code>edge</code> w <code>lembas.env</code>.",
        "<strong>%(label)s</strong> is what is running.": "Działa <strong>%(label)s</strong>.",
        "1 commit between": "1 commit pomiędzy",
        "%(n)s commits between": "Commity pomiędzy: %(n)s",
        "This page follows <strong>%(channel)s</strong> but the update helper on this host was installed for <strong>%(helper)s</strong> — so the button would deploy the second, not the first. They are set in two places (<code>lembas.env</code> and the systemd unit); re-run the installer with <code>INSTALL_UPDATE_HELPER=1</code> and the channel you want, which writes both.": "Ta strona śledzi <strong>%(channel)s</strong>, ale pomocnik aktualizacji na tym hoście został zainstalowany dla <strong>%(helper)s</strong> — więc przycisk wdrożyłby to drugie, nie pierwsze. Ustawia się je w dwóch miejscach (<code>lembas.env</code> i jednostka systemd); należy ponownie uruchomić instalator z <code>INSTALL_UPDATE_HELPER=1</code> i wybranym kanałem, co zapisze oba.",
        "This host has the update helper installed, so the button below asks it to update: a system service picks the request up and runs as root. It always installs the <strong>%(channel)s</strong> channel — the button cannot be made to install anything else.": "Ten host ma zainstalowany pomocnik aktualizacji, więc przycisk poniżej prosi go o aktualizację: żądanie odbiera usługa systemowa i działa jako root. Zawsze instaluje kanał <strong>%(channel)s</strong> — przyciskiem nie da się zainstalować niczego innego.",
        "The update helper is <strong>not installed on this host</strong>, so there is no button. That is the honest default: the service runs as an unprivileged account and cannot restart itself, and a web application that <em>can</em> is one whose worst day is much worse. Run this instead: <code>%(command)s</code>": "Pomocnik aktualizacji <strong>nie jest zainstalowany na tym hoście</strong>, więc nie ma przycisku. To uczciwe ustawienie domyślne: usługa działa na nieuprzywilejowanym koncie i nie może sama się zrestartować, a aplikacja internetowa, która <em>może</em>, ma znacznie gorszy najgorszy dzień. Zamiast tego należy uruchomić: <code>%(command)s</code>",
        "To install it, re-run the installer with <code>INSTALL_UPDATE_HELPER=1</code>. Doing so means anybody who can administer this web interface can deploy the <code>%(channel)s</code> channel — which is the point, and worth deciding on purpose rather than arriving at.": "Aby go zainstalować, należy ponownie uruchomić instalator z <code>INSTALL_UPDATE_HELPER=1</code>. Oznacza to, że każdy, kto może administrować tym interfejsem, może wdrożyć kanał <code>%(channel)s</code> — o to właśnie chodzi, i warto to postanowić świadomie, a nie do tego dojść.",
        "All users": "Wszyscy użytkownicy",
        "Nothing is changed on this page. Each permission is set in the <a href=\"/admin/groups\">baseline</a> or in a group; what this page adds is the <em>source</em>: where each one came from.": "Na tej stronie niczego się nie zmienia. Każde uprawnienie ustawia się w <a href=\"/admin/groups\">podstawie</a> lub w grupie; ta strona dodaje <em>źródło</em>: skąd pochodzi każde z nich.",
        "being an administrator": "bycie administratorem",
        "the baseline": "podstawa",
        "from %(sources)s": "z: %(sources)s",
        "%(prompt)s prompt, %(written)s written": "prompt: %(prompt)s, napisane: %(written)s",
        "%(month)s this month, %(today)s today": "w tym miesiącu %(month)s, dziś %(today)s",
        "limit %(n)s a day": "limit %(n)s dziennie",
        "Resolved across their groups by <strong>maximum</strong> — the union rule applied to numbers, so a second group can only ever grant more. Zero means no limit and wins outright, because a group saying “unlimited” must not count for less than one saying “a million”.": "Rozstrzygane spośród ich grup według <strong>maksimum</strong> — reguła sumy zastosowana do liczb, więc druga grupa może tylko przyznać więcej. Zero oznacza brak limitu i wygrywa bezwarunkowo, bo grupa mówiąca „bez limitu” nie może liczyć się mniej niż taka, która mówi „milion”.",
        "no limit": "bez limitu",
        "Delete this account": "Usuń to konto",
        "Every account on this instance. Open one to see what it can actually do and where each of those permissions came from. Group membership is changed on the <a href=\"/admin/groups\">group's</a> own page.": "Wszystkie konta w tej instancji. Po otwarciu widać, co konto faktycznie może i skąd pochodzi każde z tych uprawnień. Członkostwo w grupach zmienia się na stronie <a href=\"/admin/groups\">grupy</a>.",
        "Nobody matches that.": "Nic nie pasuje.",
        "No accounts yet.": "Brak kont.",
        "%(n)s accounts": "Konta: %(n)s",
        "Create account": "Utwórz konto",
        "New workflow": "Nowy workflow",
        "The only thing the model has to choose with, so say what this is <em>for</em> rather than what it contains. It never sees the graph.": "To jedyne, czym model może się kierować przy wyborze, więc należy napisać, <em>do czego</em> to służy, a nie co zawiera. Model nigdy nie widzi grafu.",
        "Export this from ComfyUI with <strong>Export (API)</strong>, not Save — the two formats are different and only the API one can be submitted.": "Należy to wyeksportować z ComfyUI przez <strong>Export (API)</strong>, nie Save — formaty się różnią i tylko format API można przesłać.",
        "Then put a placeholder where each value goes. A placeholder that is the <em>whole</em> value keeps its type, so <code>\"steps\": {{steps}}</code> sends the number 20 rather than the text “20”; one inside a longer string is substituted as text, so <code>\"{{prompt}}, masterpiece\"</code> works. Anything you leave out takes its default.": "Następnie w miejscu każdej wartości należy wstawić symbol zastępczy. Symbol, który stanowi <em>całą</em> wartość, zachowuje typ, więc <code>\"steps\": {{steps}}</code> wysyła liczbę 20, a nie tekst „20”; symbol wewnątrz dłuższego ciągu jest podstawiany jako tekst, więc <code>\"{{prompt}}, masterpiece\"</code> działa. Wszystko pominięte przyjmuje wartość domyślną.",
        "Every hole a template may carry, what it fills, and what it resolves to right now. <code>{{prompt}}</code> is required — without it every image would be the same one, whatever anybody typed.": "Każde miejsce, które może mieć szablon, co wypełnia i na co się teraz rozwiązuje. <code>{{prompt}}</code> jest wymagany — bez niego każdy obraz byłby taki sam, cokolwiek ktoś wpisze.",
        "Two of these are not spelled the way ComfyUI spells them, which is the mistake that costs an afternoon: <code>{{model}}</code> fills <code>ckpt_name</code> and <code>{{sampler}}</code> fills <code>sampler_name</code>.": "Dwa z nich nie są pisane tak, jak pisze je ComfyUI, i to błąd, który kosztuje całe popołudnie: <code>{{model}}</code> wypełnia <code>ckpt_name</code>, a <code>{{sampler}}</code> wypełnia <code>sampler_name</code>.",
        "The right-hand column is what an omitted placeholder resolves to today — the instance defaults from the image settings page, falling back to the built-in floor. A model may override any of them except <code>{{batch}}</code>, which is yours alone.": "Prawa kolumna to wartość, na którą dziś rozwiązuje się pominięty symbol zastępczy — domyślne ustawienia instancji ze strony ustawień obrazów, a w ich braku wbudowane minimum. Model może nadpisać każdy z nich oprócz <code>{{batch}}</code>, który należy wyłącznie do administratora.",
        "Add workflow": "Dodaj workflow",
        "Back": "Wstecz",
        "Delete the workflow “%(name)s”? Chats that used it fall back to the default.": "Usunąć workflow „%(name)s”? Czaty, które go używały, wrócą do domyślnego.",
        "Set up %(name)s": "Konfiguracja %(name)s",
        "Create administrator account": "Utwórz konto administratora",
        "%(name)s — a web UI for your language models.": "%(name)s — interfejs webowy dla modeli językowych.",
        "%(n)s page": "Strony: %(n)s",
        "%(n)s pages": "Strony: %(n)s",
        "truncated": "obcięte",
        "Remove %(name)s": "Usuń %(name)s",
        "On the device": "Na urządzeniu",
        "Send a message…": "Napisz wiadomość…",
        "Ask anything…": "Zapytaj o cokolwiek…",
        "Effort and subagents": "Poziom i podagenci",
        "Tools and skills": "Narzędzia i umiejętności",
        "Waiting for you to confirm it on your phone…": "Czekam na potwierdzenie w telefonie…",
        "Confirm it on your phone, in the app. It is not done until you do.": "Potwierdź to w telefonie, w aplikacji. Dopóki tego nie zrobisz, nic się nie stanie.",
        "Decline": "Odrzuć",
        "What to draw…": "Co narysować…",
        "The reply to the next message is a picture drawn from it.": "Odpowiedzią na następną wiadomość będzie obraz narysowany na jej podstawie.",
        "Enter to send, Shift+Enter for a new line. %(commands)s, @ for files.": "Enter wysyła, Shift+Enter to nowy wiersz. %(commands)s, @ — pliki.",
        "Drag files in, or paste an image.": "Przeciągnij pliki albo wklej obraz.",
        "<strong>%(model)s has no vision</strong>, so images will not be sent — documents still will.": "<strong>%(model)s nie ma vision</strong>, więc obrazy nie zostaną wysłane — dokumenty tak.",
        "Switched on the device; this chat sends no model while it runs on this one": "Przełączony na urządzeniu; ten czat nie wysyła modelu, dopóki działa na tamtym",
        "on the device: %(ref)s": "na urządzeniu: %(ref)s",
        "Rewind here? The %(n)s message after this one will be deleted.": "Cofnąć do tego miejsca? %(n)s wiadomość po tej zostanie usunięta.",
        "Rewind here? The %(n)s messages after this one will be deleted.": "Cofnąć do tego miejsca? Wiadomości po tej zostaną usunięte: %(n)s.",
        "Send again": "Wyślij ponownie",
        "%(n)s later message will be discarded.": "%(n)s późniejsza wiadomość zostanie odrzucona.",
        "%(n)s later messages will be discarded.": "Późniejsze wiadomości zostaną odrzucone: %(n)s.",
        "Inspector": "Inspektor",
        "Context": "Kontekst",
        "%(n)s tokens": "Tokeny: %(n)s",
        "not set — <a href=\"/admin/models/%(id)s/edit\">set it</a>": "nie ustawiono — <a href=\"/admin/models/%(id)s/edit\">ustaw</a>",
        "not set": "nie ustawiono",
        "Lifetime": "Czas życia",
        "temporary": "tymczasowy",
        "%(sent)s in, %(received)s out": "wejście %(sent)s, wyjście %(received)s",
        "not reported": "nie zgłoszono",
        "Elapsed": "Upłynęło",
        "Tool calls": "Wywołania narzędzi",
        "Rounds": "Rundy",
        "State": "Stan",
        "It says:": "Mówi:",
        "recommended": "zalecane",
        "Answer": "Odpowiedź",
        "Send answers": "Wyślij odpowiedzi",
        "All of them at once. Leave any blank to skip it.": "Wszystkie naraz. Puste pole oznacza pominięcie pytania.",
        "Leave any blank to skip it.": "Puste pole oznacza pominięcie pytania.",
        "The plan": "Plan",
        "How to carry it out": "Jak go wykonać",
        "Approve, and let it edit": "Zatwierdź i pozwól edytować",
        "Edit mode: it asks only before running commands.": "Tryb Edit: pyta tylko przed uruchomieniem poleceń.",
        "Approve, and ask me each time": "Zatwierdź i pytaj za każdym razem",
        "Manual mode: every change waits for you.": "Tryb Manual: każda zmiana czeka na zatwierdzenie.",
        "Revise": "Popraw",
        "What to change": "Co zmienić",
        "What to change in the plan…": "Co zmienić w planie…",
        "Send it back": "Odeślij",
        "It says: %(purpose)s": "Mówi: %(purpose)s",
        "Nothing matches “%(q)s”.": "Nic nie pasuje do „%(q)s”.",
        "Nothing to mention yet.": "Nie ma jeszcze czego wspomnieć.",
        "view extracted text": "pokaż wyodrębniony tekst",
        "Attached in the terminal; the file is on the device": "Załączony w terminalu; plik jest na urządzeniu",
        "%(kb)s KB": "%(kb)s KB",
        "on the device": "na urządzeniu",
        "Waiting to be sent": "Czeka na wysłanie",
        "A message that is still waiting cannot be edited. Send it or discard it.": "Wiadomości, która wciąż czeka, nie można edytować. Wyślij ją albo odrzuć.",
        "The computer has this message and takes it in with its next turn.": "Komputer ma tę wiadomość i uwzględni ją w swojej następnej turze.",
        "It is not known whether this reached the computer. Send it again, or discard it.": "Nie wiadomo, czy ta wiadomość dotarła do komputera. Wyślij ją ponownie albo odrzuć.",
        "Estimated.": "Szacunkowo.",
        "What the conversation now occupies: %(n)s of %(limit)s tokens (%(percent)s%%)": "Ile zajmuje teraz rozmowa: %(n)s z %(limit)s tokenów (%(percent)s%%)",
        "What the conversation now occupies: %(n)s tokens; the window's size is not known": "Ile zajmuje teraz rozmowa: %(n)s tokenów; rozmiar okna jest nieznany",
        "in context": "w kontekście",
        "Estimated: this endpoint reports no token counts.": "Szacunkowo: ten punkt końcowy nie podaje liczby tokenów.",
        "What this reply cost: %(sent)s in, %(received)s out, the prompt paid for once in each of %(n)s rounds of tool calls": "Koszt tej odpowiedzi: wejście %(sent)s, wyjście %(received)s; prompt opłacony raz w każdej z %(n)s rund wywołań narzędzi",
        "What this reply cost: %(sent)s in, %(received)s out": "Koszt tej odpowiedzi: wejście %(sent)s, wyjście %(received)s",
        "%(n)s processed": "przetworzono %(n)s",
        "The reply took %(total)s s, %(thinking)s s of it thinking": "Odpowiedź trwała %(total)s s, w tym %(thinking)s s rozumowania",
        "The reply took %(total)s s": "Odpowiedź trwała %(total)s s",
        "thought %(time)s": "rozumowanie: %(time)s",
        "%(n)s tokens in %(ms)s ms": "%(n)s tokenów w %(ms)s ms",
        "Switch this chat to Edit mode and carry out this plan? Every command will still be shown to you before it runs.": "Przełączyć ten czat w tryb Edit i wykonać ten plan? Każde polecenie i tak zostanie pokazane przed uruchomieniem.",
        "Carry out this plan": "Wykonaj ten plan",
        "Close chat settings": "Zamknij ustawienia czatu",
        "Switched off here only. What is on to begin with is your default for this model, in Settings → Models.": "Wyłączone tylko tutaj. To, co jest początkowo włączone, to ustawienie domyślne dla tego modelu w Ustawienia → Modele.",
        "Instructions that apply to every message in this chat.": "Instrukcje obowiązujące dla każdej wiadomości w tym czacie.",
        "Leave empty to use the folder prompt shown above.": "Puste pole oznacza użycie powyższego promptu folderu.",
        "Leave empty to use the model prompt shown above.": "Puste pole oznacza użycie powyższego promptu modelu.",
        "Leave empty to use the instance prompt shown above.": "Puste pole oznacza użycie powyższego promptu instancji.",
        "Overrides the model and instance prompts for this chat only.": "Zastępuje prompty modelu i instancji tylko w tym czacie.",
        "Your defaults per model": "Ustawienia domyślne dla modeli",
        "Thought %(label)s": "Rozumowanie: %(label)s",
        "Thought": "Rozumowanie",
        "Nothing has been run in this shell yet.": "W tej powłoce nic jeszcze nie uruchomiono.",
        "The previous command (Ctrl+Shift+↑)": "Poprzednie polecenie (Ctrl+Shift+↑)",
        "The previous command": "Poprzednie polecenie",
        "The next command (Ctrl+Shift+↓)": "Następne polecenie (Ctrl+Shift+↓)",
        "The next command": "Następne polecenie",
        "%(n)s earlier messages, summarised": "Wcześniejsze wiadomości w streszczeniu: %(n)s",
        "Web search failed": "Wyszukiwanie w sieci nie powiodło się",
        "Searched the web for “%(query)s”": "Wyszukano w sieci „%(query)s”",
        "Searched the web": "Wyszukano w sieci",
        "%(tool)s failed": "%(tool)s: błąd",
        "%(n)s result": "Wyniki: %(n)s",
        "%(n)s results": "Wyniki: %(n)s",
        "%(n)s tokens — %(percent)s%% of %(limit)s": "%(n)s tokenów — %(percent)s%% z %(limit)s",
        "Nothing yet.": "Jeszcze nic.",
        "Not recorded for %(model)s, so there is no percentage and this chat will never compact itself.": "Nie zapisano dla %(model)s, więc nie ma procentu, a ten czat nigdy sam się nie streści.",
        "Not recorded for this model, so there is no percentage and this chat will never compact itself.": "Nie zapisano dla tego modelu, więc nie ma procentu, a ten czat nigdy sam się nie streści.",
        "Set it under <a href=\"/admin/models\">Models</a>.": "Ustaw to w <a href=\"/admin/models\">Modelach</a>.",
        "%(n)s tokens across %(replies)s reply": "%(n)s tokenów w odpowiedziach: %(replies)s",
        "%(n)s tokens across %(replies)s replies": "%(n)s tokenów w odpowiedziach: %(replies)s",
        "%(n)s tokens/second": "%(n)s tokenów/s",
        "New chat": "Nowy czat",
        "What should this chat be called?": "Jak nazwać ten czat?",
        "Add an OpenAI-compatible connection and %(name)s will load its models.": "Wystarczy dodać połączenie zgodne z OpenAI, a %(name)s załaduje jego modele.",
        "No model connections have been set up yet. Ask an administrator.": "Nie skonfigurowano jeszcze żadnych połączeń z modelami. Należy poprosić administratora.",
        "Set up a connection": "Skonfiguruj połączenie",
        "Approve only a device you are signing in yourself, right now. It keeps access until you revoke it under Settings → Devices.": "Zatwierdzać należy tylko urządzenie, które samemu się właśnie loguje. Zachowuje dostęp do czasu unieważnienia w Ustawienia → Urządzenia.",
        "Back to your chats": "Wróć do czatów",
        "Nothing found": "Nic nie znaleziono",
        "Offline": "Offline",
        "%(name)s answers from your server, so there is nothing to read until it can be reached again.": "%(name)s odpowiada z serwera, więc nie ma nic do czytania, dopóki znów nie będzie osiągalny.",
        "Restore chat": "Przywróć czat",
        "Archive chat": "Archiwizuj czat",
        "Put this chat back in the list": "Przywróć ten czat na listę",
        "Hide this chat without deleting it": "Ukryj ten czat bez usuwania",
        "Delete “%(title)s”? This cannot be undone.": "Usunąć „%(title)s”? Tego nie da się cofnąć.",
        "What should this folder be called?": "Jak nazwać ten folder?",
        "Delete the folder “%(name)s”? Chats inside it are kept.": "Usunąć folder „%(name)s”? Czaty w nim zostaną zachowane.",
        "Pinned models": "Przypięte modele",
        "Agent chats run on a machine with the LLeMbas CLI, signed in to this instance and linked. None is linked now.": "Czaty agentów działają na maszynie z LLeMbas CLI, zalogowanym w tej instancji i połączonym. Teraz żaden nie jest połączony.",
        "Settings → Devices": "Ustawienia → Urządzenia",
        "offline": "offline",
        "New agent chat on %(device)s": "Nowy czat agenta na %(device)s",
        "No agent chats yet. Nothing is stirring out there.": "Brak czatów agentów. Nic się tam nie porusza.",
        "No chats yet. The road begins here.": "Brak czatów. Tu zaczyna się droga.",
        "Archived": "Zarchiwizowane",
        "Instance default — %(voice)s": "Domyślny instancji — %(voice)s",
        "%(voice)s (not currently offered)": "%(voice)s (obecnie niedostępny)",
        "Devices": "Urządzenia",
        "Leave the date empty for a repeating schedule and it begins now. Times are %(timezone)s.": "Pusta data oznacza harmonogram powtarzalny, który zaczyna się od teraz. Czas: %(timezone)s.",
        "next %(when)s": "następne %(when)s",
        "run %(n)s times": "uruchomień: %(n)s",
        "%a %-d %b, %H:%M": "%a %-d %b, %H:%M",
        "Paused.": "Wstrzymany.",
        "Next run %(when)s.": "Następne uruchomienie %(when)s.",
        "Nothing left to run.": "Nic więcej do uruchomienia.",
        "Run %(n)s times so far.": "Dotychczas uruchomień: %(n)s.",
        "Files a report each time.": "Za każdym razem składa raport.",
        "Run now": "Uruchom teraz",
        "Pause": "Wstrzymaj",
        "Resume": "Wznów",
        "Open its chat": "Otwórz jego czat",
        "Remove schedule": "Usuń harmonogram",
        "New scheduled task": "Nowe zaplanowane zadanie",
        "What do you want to schedule?": "Co zaplanować?",
        "Times are read as %(timezone)s. Say how often, and what should happen.": "Czas jest odczytywany jako %(timezone)s. Należy podać, jak często i co ma się stać.",
        "Work it out": "Rozpracuj",
        "This will run <strong>%(summary)s</strong>. Check it below and change anything that is not what you meant.": "To będzie uruchamiane <strong>%(summary)s</strong>. Warto sprawdzić poniżej i poprawić wszystko, co nie zgadza się z zamiarem.",
        "Schedule it": "Zaplanuj",
        "Appearance": "Wygląd",
        "Security": "Bezpieczeństwo",
        "Language saved.": "Język zapisany.",
        "Timezone saved.": "Strefa czasowa zapisana.",
        "That language is not offered here.": "Ten język nie jest tu dostępny.",
        "Switched off from the LLeMbas CLI: nothing is sent. Saving here switches it on again.": "Wyłączone z LLeMbas CLI: nic nie jest wysyłane. Zapisanie tutaj włączy to ponownie.",
        "Administrator": "Administrator",
        "Member": "Członek",
        "You are an administrator, so every permission applies.": "Konto ma uprawnienia administratora, więc obowiązują wszystkie uprawnienia.",
        "From the instance baseline plus whatever your groups add.": "Z podstawy instancji plus tego, co dodają grupy.",
        "allowed": "dozwolone",
        "not allowed": "niedozwolone",
        "Which tools a model may use with you, and how hard a reasoning model thinks when a chat starts. These apply to you only, can only narrow what this instance allows, and a chat's own settings still win.": "Których narzędzi model może używać w rozmowie i jak intensywnie model rozumujący myśli na początku czatu. Dotyczy to tylko tego konta, może jedynie zawęzić to, na co pozwala instancja, a własne ustawienia czatu nadal wygrywają.",
        "%(n)s tools off": "Wyłączone narzędzia: %(n)s",
        "effort %(level)s": "rozumowanie: %(level)s",
        "Unticked ones are not offered to this model when you chat with it. Only what this instance already offers you is listed.": "Niezaznaczone nie są oferowane temu modelowi w rozmowie z nim. Na liście jest tylko to, co ta instancja już udostępnia.",
        "This model is offered no tools here.": "Temu modelowi nie są tu oferowane żadne narzędzia.",
        "As the instance sets it (%(level)s)": "Jak ustawia instancja (%(level)s)",
        "Where a new chat with this model starts. Change it in the chat for that chat only.": "Od czego zaczyna nowy czat z tym modelem. Zmiana w czacie dotyczy tylko tego czatu.",
        "Follow the instance (%(language)s)": "Jak w instancji (%(language)s)",
        "dark": "ciemny",
        "light": "jasny",
        "Follow the server (%(zone)s)": "Jak na serwerze (%(zone)s)",
        "Saved. It is %(time)s where you are.": "Zapisano. Czas lokalny: %(time)s.",
        "It is currently %(time)s where you are.": "Obecny czas lokalny: %(time)s.",
        "Install": "Zainstaluj",
        "The voice list could not be read: %(error)s": "Nie udało się odczytać listy głosów: %(error)s",
        "%(n)s available.": "Dostępne: %(n)s.",
        "An ISO code such as <code>en</code> or <code>sk</code>. Empty lets the server work it out, which is usually best.": "Kod ISO, np. <code>en</code> lub <code>sk</code>. Puste pole pozwala serwerowi samemu to ustalić, co zwykle jest najlepsze.",
        "What models remember about you": "Co modele pamiętają o użytkowniku",
        "One fact per record, at most %(n)s characters. Never put a password or a key here — it is sent to the model with every message.": "Jeden fakt na rekord, najwyżej %(n)s znaków. Nigdy nie należy wpisywać tu hasła ani klucza — jest wysyłane do modelu z każdą wiadomością.",
        "That connection no longer exists.": "To połączenie już nie istnieje.",
        "The base URL must start with http:// or https://": "Bazowy URL musi zaczynać się od http:// lub https://",
        "%(name)s: found 1 model.": "%(name)s: znaleziono 1 model.",
        "%(name)s: found %(count)s models.": "%(name)s: znalezione modele: %(count)s.",
        "Spoke the test phrase: %(size)s bytes of audio.": "Wypowiedziano frazę testową: %(size)s bajtów dźwięku.",
        "Heard \"%(text)s\".": "Usłyszano „%(text)s”.",
        "Heard nothing, as expected.": "Nic nie usłyszano, zgodnie z oczekiwaniem.",
        "The endpoint answered. %(heard)s": "Punkt końcowy odpowiedział. %(heard)s",
        "No such data group.": "Nie ma takiej grupy danych.",
        "A data group needs a name.": "Grupa danych wymaga nazwy.",
        "Extraction saved.": "Ekstrakcja zapisana.",
        "Search saved.": "Wyszukiwanie zapisane.",
        "Search saved. Rebuild the index to use the new model.": "Wyszukiwanie zapisane. Aby użyć nowego modelu, należy przebudować indeks.",
        "Found 1 checkpoint, %(samplers)s samplers and %(schedulers)s schedulers.": "Znaleziono 1 checkpoint, samplery: %(samplers)s, schedulery: %(schedulers)s.",
        "Found %(checkpoints)s checkpoints, %(samplers)s samplers and %(schedulers)s schedulers.": "Znaleziono checkpointy: %(checkpoints)s, samplery: %(samplers)s, schedulery: %(schedulers)s.",
        "That workflow no longer exists.": "Ten workflow już nie istnieje.",
        "A workflow needs a name.": "Workflow wymaga nazwy.",
        "The name the model uses must be lowercase letters, digits, hyphens or underscores, and start with a letter or digit.": "Nazwa używana przez model może zawierać małe litery, cyfry, łączniki lub podkreślenia i musi zaczynać się od litery lub cyfry.",
        "There is already a workflow called “%(slug)s”.": "Workflow o nazwie „%(slug)s” już istnieje.",
        "Paste the workflow, in ComfyUI's API format.": "Należy wkleić workflow w formacie API ComfyUI.",
        "That is not valid JSON: %(error)s": "To nie jest poprawny JSON: %(error)s",
        "A ComfyUI API workflow is a JSON object keyed by node id. Use “Export (API)” in ComfyUI rather than “Save”.": "Workflow API ComfyUI to obiekt JSON z kluczami będącymi identyfikatorami węzłów. W ComfyUI należy użyć „Export (API)”, a nie „Save”.",
        "The workflow never uses %(placeholder)s, so every image would be the same. Put it where the text prompt goes.": "Workflow nigdzie nie używa %(placeholder)s, więc każdy obraz byłby taki sam. Należy go umieścić tam, gdzie trafia tekstowy prompt.",
        "Unknown placeholder %(placeholder)s.": "Nieznany symbol zastępczy %(placeholder)s.",
        "Added %(name)s.": "Dodano %(name)s.",
        "Deleted %(name)s.": "Usunięto %(name)s.",
        "Saved %(name)s.": "Zapisano %(name)s.",
        "Fetch a page": "Pobierz stronę",
        "Ask the reader": "Pytanie do użytkownika",
        "That model no longer exists.": "Ten model już nie istnieje.",
        "All": "Wszystkie",
        "Enabled": "Włączone",
        "Disabled": "Wyłączone",
        "Restricted": "Ograniczone",
        "%(n)s model(s) updated.": "Zaktualizowane modele: %(n)s.",
        "This model's template accepts: %(efforts)s.": "Szablon tego modelu akceptuje: %(efforts)s.",
        "The endpoint gave up its chat template, but nothing in it names a set of reasoning efforts. Either this model does not take one, or it accepts anything and never checks.": "Punkt końcowy udostępnił szablon czatu, ale nic w nim nie określa zestawu poziomów rozumowania. Albo ten model ich nie przyjmuje, albo przyjmuje wszystko i niczego nie sprawdza.",
        "This endpoint does not publish its chat template, so there is nothing to read. llama.cpp does; OpenAI and vLLM do not.": "Ten punkt końcowy nie udostępnia szablonu czatu, więc nie ma czego odczytać. llama.cpp go udostępnia; OpenAI i vLLM nie.",
        "Now the default model.": "To jest teraz model domyślny.",
        "Image updated.": "Obraz zaktualizowany.",
        "Image removed.": "Obraz usunięty.",
        "No such image.": "Nie ma takiego obrazu.",
        "An ordinary chat": "Zwykły czat",
        "A scheduled task, running unattended": "Zaplanowane zadanie działające bez nadzoru",
        'A subagent sent by another model': 'Podagent wysłany przez inny model',
        "%(provider)s returned 1 result.": "%(provider)s zwrócił 1 wynik.",
        "%(provider)s returned %(n)s results.": "%(provider)s zwrócił wyniki: %(n)s.",
        "That suggestion no longer exists.": "Ta sugestia już nie istnieje.",
        "A suggestion needs a name.": "Sugestia wymaga nazwy.",
        "That is already %(n)s, which is plenty.": "To już %(n)s, a to aż nadto.",
        "Text — HTML reduced to prose": "Tekst — HTML sprowadzony do prozy",
        "JSON — parsed, narrowed by the path below": "JSON — sparsowany, zawężony ścieżką poniżej",
        "Raw — exactly as it arrived": "Surowe — dokładnie tak, jak przyszło",
        "None — this endpoint needs no credential": "Brak — ten punkt końcowy nie wymaga poświadczeń",
        "Bearer token in a header": "Token Bearer w nagłówku",
        "The header named below, verbatim": "Nagłówek nazwany poniżej, dosłownie",
        "A query parameter named below": "Parametr zapytania nazwany poniżej",
        "That tool no longer exists.": "To narzędzie już nie istnieje.",
        "A tool needs a name.": "Narzędzie wymaga nazwy.",
        "The identifier must be lowercase letters, digits, hyphens or underscores, start with a letter or digit, and be at most 48 characters. It is the name the model calls.": "Identyfikator może zawierać małe litery, cyfry, łączniki lub podkreślenia, musi zaczynać się od litery lub cyfry i mieć najwyżej 48 znaków. To nazwa, którą wywołuje model.",
        "“%(slug)s” is the name of a built-in tool. Choose another.": "„%(slug)s” to nazwa wbudowanego narzędzia. Należy wybrać inną.",
        "There is already a tool called “%(slug)s”.": "Narzędzie o nazwie „%(slug)s” już istnieje.",
        "%(method)s is not a method this can send.": "%(method)s nie jest metodą, którą można tu wysłać.",
        "The parameters are not valid JSON: %(error)s": "Parametry nie są poprawnym JSON: %(error)s",
        "The parameters must be a JSON object whose \"type\" is \"object\".": "Parametry muszą być obiektem JSON, którego \"type\" to \"object\".",
        "Arguments must be a JSON object.": "Argumenty muszą być obiektem JSON.",
        "Those arguments are not a JSON object: %(error)s": "Te argumenty nie są obiektem JSON: %(error)s",
        "That server no longer exists.": "Ten serwer już nie istnieje.",
        "A server needs a name.": "Serwer wymaga nazwy.",
        "The identifier must be lowercase letters, digits, hyphens or underscores, and at most 24 characters. It prefixes every tool name this server offers.": "Identyfikator może zawierać małe litery, cyfry, łączniki lub podkreślenia i mieć najwyżej 24 znaki. Poprzedza nazwę każdego narzędzia oferowanego przez ten serwer.",
        "There is already a server called “%(slug)s”.": "Serwer o nazwie „%(slug)s” już istnieje.",
        "Added %(name)s, but it could not be reached: %(error)s": "Dodano %(name)s, ale nie udało się z nim połączyć: %(error)s",
        "Added %(name)s — %(count)s tool(s).": "Dodano %(name)s — narzędzia: %(count)s.",
        "%(name)s: found 1 tool.": "%(name)s: znaleziono 1 narzędzie.",
        "%(name)s: found %(count)s tools.": "%(name)s: znalezione narzędzia: %(count)s.",
        "The update helper is not installed on this host.": "Pomocnik aktualizacji nie jest zainstalowany na tym hoście.",
        "Request withdrawn.": "Żądanie wycofane.",
        "That user no longer exists.": "Ten użytkownik już nie istnieje.",
        "That group no longer exists.": "Ta grupa już nie istnieje.",
        "That email is already registered.": "Ten e-mail jest już zarejestrowany.",
        "Created %(email)s.": "Utworzono %(email)s.",
        "That is the only administrator. Promote someone else first.": "To jedyny administrator. Najpierw należy awansować kogoś innego.",
        "Saved %(email)s.": "Zapisano %(email)s.",
        "You cannot delete your own account.": "Nie można usunąć własnego konta.",
        "That is the only administrator.": "To jedyny administrator.",
        "Deleted %(email)s.": "Usunięto %(email)s.",
        "A group needs a name.": "Grupa wymaga nazwy.",
        "A group with that name already exists.": "Grupa o tej nazwie już istnieje.",
        "Created %(name)s.": "Utworzono %(name)s.",
        "Default permissions saved.": "Uprawnienia domyślne zapisane.",
        "Dictation is not enabled on this instance.": "Dyktowanie nie jest włączone w tej instancji.",
        "That recording is too long.": "To nagranie jest za długie.",
        "The recording was empty.": "Nagranie było puste.",
        "Read-aloud is not enabled on this instance.": "Czytanie na głos nie jest włączone w tej instancji.",
        "There is nothing to read out.": "Nie ma czego odczytać.",
        "That chat no longer exists.": "Ten czat już nie istnieje.",
        "That message no longer exists.": "Ta wiadomość już nie istnieje.",
        "Too many failed attempts. Try again in %(seconds)s seconds.": "Zbyt wiele nieudanych prób. Spróbuj ponownie za %(seconds)s s.",
        "That email and password do not match.": "E-mail i hasło nie pasują do siebie.",
        "This account has been deactivated. Ask an administrator.": "To konto zostało dezaktywowane. Należy zwrócić się do administratora.",
        "Registration is closed. Ask an administrator for an account.": "Rejestracja jest zamknięta. O konto należy poprosić administratora.",
        "Please enter a name.": "Podaj nazwę.",
        "Please enter a valid email address.": "Podaj poprawny adres e-mail.",
        "An account with that email already exists.": "Konto z tym adresem e-mail już istnieje.",
        "This chat runs on a device, which keeps its own history. Send a new message instead.": "Ten czat działa na urządzeniu, które prowadzi własną historię. Zamiast tego należy wysłać nową wiadomość.",
        "The inspector is restricted to administrators.": "Inspektor jest dostępny tylko dla administratorów.",
        "Wait for the current reply to finish, then compact.": "Należy poczekać na zakończenie bieżącej odpowiedzi, a potem streścić.",
        "There is nothing here to summarise yet.": "Nie ma tu jeszcze czego streszczać.",
        "Not compacted: %(error)s": "Nie streszczono: %(error)s",
        "The device returned no summary, so nothing changed.": "Urządzenie nie zwróciło streszczenia, więc nic się nie zmieniło.",
        "Compaction is turned off: its prompt is empty under Admin → Prompts.": "Streszczanie jest wyłączone: jego prompt jest pusty w Administracja → Prompty.",
        "This chat has no model that can summarise it -- pick one in the composer first.": "Ten czat nie ma modelu, który mógłby go streścić -- najpierw należy wybrać go w polu wiadomości.",
        "Could not compact: %(error)s": "Nie udało się streścić: %(error)s",
        "The model returned no summary, so nothing changed.": "Model nie zwrócił streszczenia, więc nic się nie zmieniło.",
        "Say what to turn on or off.": "Należy podać, co włączyć lub wyłączyć.",
        "Too many things switched off.": "Wyłączono zbyt wiele rzeczy.",
        "You already have 1 reply being written, which is this account's limit. Wait for one to finish.": "Pisana jest już 1 odpowiedź, co stanowi limit tego konta. Należy poczekać, aż się skończy.",
        "You already have %(n)s replies being written, which is this account's limit. Wait for one to finish.": "Pisane są już odpowiedzi w liczbie %(n)s, co stanowi limit tego konta. Należy poczekać, aż któraś się skończy.",
        "There are already %(n)s messages waiting to be sent.": "Na wysłanie czeka już wiadomości: %(n)s.",
        "A background job's message cannot be edited.": "Wiadomości zadania w tle nie można edytować.",
        "A message cannot be empty.": "Wiadomość nie może być pusta.",
        "Wait for the current reply to finish, or stop it.": "Należy poczekać na zakończenie bieżącej odpowiedzi albo ją zatrzymać.",
        "There is no plan on that message.": "Ta wiadomość nie zawiera planu.",
        "That message is not waiting to be sent.": "Ta wiadomość nie czeka na wysłanie.",
        "That question is no longer waiting for an answer.": "To pytanie nie czeka już na odpowiedź.",
        "This chat will not ask about 1 more action. Clear that from the menu beside the composer.": "Ten czat nie zapyta o jeszcze 1 działanie. Można to wyczyścić w menu obok pola wiadomości.",
        "This chat will not ask about %(n)s more actions. Clear that from the menu beside the composer.": "Ten czat nie zapyta o kolejne działania (%(n)s). Można to wyczyścić w menu obok pola wiadomości.",
        "Allowed once. A command line that runs more than one thing cannot be stored as a rule, so this chat will ask again.": "Zezwolono jednorazowo. Wiersza poleceń, który uruchamia więcej niż jedną rzecz, nie można zapisać jako reguły, więc ten czat zapyta ponownie.",
        "A chat's connection is fixed when it is created. Start a new chat to work somewhere else.": "Połączenie czatu jest ustalane przy jego utworzeniu. Aby pracować gdzie indziej, należy rozpocząć nowy czat.",
        "You may not change the model for a chat.": "Brak uprawnień do zmiany modelu czatu.",
        "That model is in another data group than this chat (%(group)s), so it cannot be given this chat's history. Start a new chat with it instead.": "Ten model jest w innej grupie danych niż ten czat (%(group)s), więc nie może otrzymać jego historii. Zamiast tego należy rozpocząć z nim nowy czat.",
        "That model is not available to you.": "Ten model nie jest dostępny dla tego konta.",
        "You may not set a system prompt.": "Brak uprawnień do ustawiania promptu systemowego.",
        "You may not change sampling parameters.": "Brak uprawnień do zmiany parametrów próbkowania.",
        "That reply no longer exists.": "Ta odpowiedź już nie istnieje.",
        "This area is restricted to administrators.": "Ta sekcja jest dostępna tylko dla administratorów.",
        "You do not have permission to do that.": "Brak uprawnień do tej czynności.",
        "No such device.": "Nie ma takiego urządzenia.",
        "That file no longer exists.": "Ten plik już nie istnieje.",
        "That file is part of a sent message.": "Ten plik jest częścią wysłanej wiadomości.",
        "That file is no longer on disk.": "Tego pliku nie ma już na dysku.",
        "That folder no longer exists.": "Ten folder już nie istnieje.",
        "Folders cannot be nested more than %(n)s deep.": "Foldery nie mogą być zagnieżdżone głębiej niż na %(n)s poziomów.",
        "A folder cannot be moved inside itself.": "Folderu nie można przenieść do niego samego.",
        "Memory added.": "Wspomnienie dodane.",
        "That memory no longer exists.": "To wspomnienie już nie istnieje.",
        "Memory updated.": "Wspomnienie zaktualizowane.",
        "Memory removed.": "Wspomnienie usunięte.",
        "You cannot manage folders.": "Brak uprawnień do zarządzania folderami.",
        "Default model updated.": "Model domyślny zaktualizowany.",
        "Saved for %(model)s.": "Zapisano dla %(model)s.",
        "Audio preferences updated.": "Preferencje dźwięku zaktualizowane.",
        "Your current password is not correct.": "Obecne hasło jest nieprawidłowe.",
        "The new passwords do not match.": "Nowe hasła nie są zgodne.",
        "That is already your password.": "To już jest obecne hasło.",
        "You may not manage your own data groups.": "Brak uprawnień do zarządzania własnymi grupami danych.",
        "Data groups updated.": "Grupy danych zaktualizowane.",
        "Data group created.": "Grupa danych utworzona.",
        "Personalisation is off here.": "Personalizacja jest tu wyłączona.",
        "Personalisation saved.": "Personalizacja zapisana.",
        "There is no model configured to work this out, so fill it in yourself.": "Nie skonfigurowano modelu, który mógłby to rozpracować, więc należy wypełnić to samemu.",
        "That schedule is not available.": "Ten harmonogram nie jest dostępny.",
        "The shell exited.": "Powłoka zakończyła działanie.",
        "This terminal was closed after sitting idle.": "Ten terminal został zamknięty po okresie bezczynności.",
        "LLeMbas restarted, so this shell was closed.": "LLeMbas uruchomił się ponownie, więc ta powłoka została zamknięta.",
        "The connection behind this terminal was closed.": "Połączenie obsługujące ten terminal zostało zamknięte.",
        "The connection to the machine was lost.": "Utracono połączenie z maszyną.",
        "You do not have permission to open a terminal.": "Brak uprawnień do otwarcia terminala.",
        "This is an ordinary chat, so it has no machine to open a shell on.": "To zwykły czat, więc nie ma maszyny, na której można by otworzyć powłokę.",
        "The terminal is switched off on this instance.": "Terminal jest wyłączony w tej instancji.",
        "That device is not yours.": "To urządzenie nie należy do tego konta.",
        "%(device)s is not linked right now.": "%(device)s nie jest teraz połączone.",
        "This chat is not on a linked device, so it has no shell to open.": "Ten czat nie jest na połączonym urządzeniu, więc nie ma powłoki do otwarcia.",
        "The shell could not be started.": "Nie udało się uruchomić powłoki.",
        "Reconnecting: output arrived faster than this window could draw it.": "Ponowne łączenie: dane wyjściowe napływały szybciej, niż to okno mogło je narysować.",
        "This terminal closed.": "Ten terminal został zamknięty.",
        "There is no such token.": "Nie ma takiego tokenu.",
        "Something went wrong.": "Coś poszło nie tak.",
        "Password must be at least %(n)s characters.": "Hasło musi mieć co najmniej %(n)s znaków.",
        "Start chats": "Rozpoczynaj czaty",
        "Create new conversations.": "Tworzenie nowych rozmów.",
        "Delete chats": "Usuwaj czaty",
        "Delete their own conversations.": "Usuwanie własnych rozmów.",
        "Set system prompts": "Ustawiaj prompty systemowe",
        "Give an individual chat its own system prompt.": "Nadawanie pojedynczemu czatowi własnego promptu systemowego.",
        "Adjust sampling": "Dostosowuj próbkowanie",
        "Change temperature, top-p and similar per chat.": "Zmiana temperatury, top-p i podobnych parametrów w danym czacie.",
        "Choose the model": "Wybieraj model",
        "Switch a chat to a different model. Without this, chats use the default.": "Przełączanie czatu na inny model. Bez tego czaty używają domyślnego.",
        "Manage folders": "Zarządzaj folderami",
        "Create, rename, nest and delete folders.": "Tworzenie, zmiana nazw, zagnieżdżanie i usuwanie folderów.",
        "Attach files": "Załączaj pliki",
        "Attach images, PDFs and text files to a message. Images only reach models marked as having vision.": "Załączanie obrazów, PDF-ów i plików tekstowych do wiadomości. Obrazy trafiają tylko do modeli oznaczonych jako mające vision.",
        "Search the web": "Szukaj w sieci",
        "Let a model look things up while it answers. Only offered to models marked as supporting tools, and only when web search is configured.": "Pozwala modelowi wyszukiwać informacje podczas odpowiadania. Oferowane tylko modelom oznaczonym jako obsługujące narzędzia i tylko wtedy, gdy wyszukiwanie w sieci jest skonfigurowane.",
        "Let a model retrieve one web page and read it, given its address. Addresses on this machine and this network are refused unless an administrator has allowed them.": "Pozwala modelowi pobrać i przeczytać jedną stronę internetową o podanym adresie. Adresy na tej maszynie i w tej sieci są odrzucane, chyba że administrator na nie zezwolił.",
        "Generate images": "Generuj obrazy",
        "Let a model draw a picture and show it in the conversation. Only offered when an image generator has been configured, and every generation spends time on whatever machine is running it.": "Pozwala modelowi narysować obraz i pokazać go w rozmowie. Oferowane tylko wtedy, gdy skonfigurowano generator obrazów, a każde generowanie zużywa czas maszyny, na której działa.",
        "Use custom tools": "Używaj własnych narzędzi",
        "Let a model call the HTTP tools an administrator has defined. Which ones depends on the groups each tool is restricted to.": "Pozwala modelowi wywoływać narzędzia HTTP zdefiniowane przez administratora. Które — zależy od grup, do których ograniczono każde narzędzie.",
        "Use MCP servers": "Używaj serwerów MCP",
        "Let a model call tools from the MCP servers an administrator has added. Which ones depends on the groups each server is restricted to.": "Pozwala modelowi wywoływać narzędzia z serwerów MCP dodanych przez administratora. Które — zależy od grup, do których ograniczono każdy serwer.",
        "Let them start agent chats on a LLeMbas CLI they have linked: its model reads files, writes files and runs commands on that machine, within the CLI's own limits and the chat's mode. Nothing runs on this server.": "Pozwala rozpoczynać czaty agentów na połączonym LLeMbas CLI: jego model czyta pliki, zapisuje pliki i uruchamia polecenia na tamtej maszynie, w ramach własnych ograniczeń CLI i trybu czatu. Na tym serwerze nic nie działa.",
        "Open an interactive shell on their linked device, from inside an agent chat, where the device allows it. What they type there is theirs: the chat's mode governs the model, not the person at the keyboard.": "Otwieranie interaktywnej powłoki na połączonym urządzeniu z poziomu czatu agenta, jeśli urządzenie na to pozwala. To, co się tam wpisuje, należy do wpisującego: tryb czatu dotyczy modelu, nie osoby przy klawiaturze.",
        'Let a model hand a self-contained piece of work to a second one that runs on its own and reports back — reading and searching in parallel rather than one thing at a time. A subagent cannot ask questions, cannot spawn subagents of its own, and can only do what this chat could already do without stopping to ask.': 'Pozwala modelowi przekazać samodzielny fragment pracy drugiemu, który działa sam i zdaje relację — czytanie i wyszukiwanie równolegle zamiast po kolei. Podagent nie może zadawać pytań, nie może uruchamiać własnych podagentów i może robić tylko to, co ten czat mógł już robić bez zatrzymywania się, by zapytać.',
        "Be asked questions": "Odpowiadaj na pytania",
        "Let a model stop mid-reply and ask you something, with answers to pick from or a box to write your own.": "Pozwala modelowi zatrzymać się w trakcie odpowiedzi i o coś zapytać, z odpowiedziami do wyboru lub polem na własną.",
        "Set things to run later, on their own — once, or on a repeating timetable. This spends model time with nobody at the keyboard, so it is a capability chosen on purpose rather than one everybody has.": "Ustawianie rzeczy do samodzielnego uruchomienia później — raz lub według powtarzalnego harmonogramu. To zużywa czas modelu, gdy nikt nie siedzi przy klawiaturze, więc jest to możliwość przyznawana świadomie, a nie dla wszystkich.",
        "Dictate messages": "Dyktuj wiadomości",
        "Speak a message instead of typing it. Needs a transcription endpoint.": "Wypowiadanie wiadomości zamiast pisania. Wymaga punktu końcowego transkrypcji.",
        "Play replies aloud": "Odtwarzaj odpowiedzi na głos",
        "Have a reply read out. Needs a speech endpoint.": "Odczytywanie odpowiedzi na głos. Wymaga punktu końcowego mowy.",
        "Use the library": "Korzystaj z biblioteki",
        "Remember things": "Zapamiętuj",
        "Let a model record short facts about this user, shown to it on every turn.": "Pozwala modelowi zapisywać krótkie fakty o tym użytkowniku, pokazywane mu w każdej turze.",
        "Use and write skills": "Używaj i pisz umiejętności",
        "Let a model follow saved instructions, and write new ones. Every change is recorded and can be rolled back.": "Pozwala modelowi stosować zapisane instrukcje i pisać nowe. Każda zmiana jest rejestrowana i można ją cofnąć.",
        "Record memories": "Zapisuj wspomnienia",
        "Let a model add and forget short facts about this person. Without it, the memories it already has are still shown to it every turn.": "Pozwala modelowi dodawać i zapominać krótkie fakty o tej osobie. Bez tego wspomnienia, które już ma, nadal są mu pokazywane w każdej turze.",
        "Write skills": "Pisz umiejętności",
        "Let a model write new skills and change existing ones. Without it, it follows the skills that are there and cannot add to them — which is the setting for an instance whose skills are curated by hand.": "Pozwala modelowi pisać nowe umiejętności i zmieniać istniejące. Bez tego stosuje istniejące umiejętności i nie może ich dodawać — to ustawienie dla instancji, której umiejętności są dobierane ręcznie.",
        "Manage their own data groups": "Zarządzaj własnymi grupami danych",
        "Make personal data groups, choose which of them each connection reads for this person, and move their own records between groups.": "Tworzenie osobistych grup danych, wybór, które z nich każde połączenie czyta dla tej osoby, i przenoszenie własnych rekordów między grupami.",
        "Use the API": "Korzystaj z API",
        "Make API tokens and sign devices in (the LLeMbas CLI's /login): their own models through /v1, as themselves, counted in their usage.": "Tworzenie tokenów API i logowanie urządzeń (/login w LLeMbas CLI): własne modele przez /v1, we własnym imieniu, wliczane do własnego zużycia.",
        "See who signed in, who changed what and which devices were signed in, across the instance.": "Kto się logował, kto co zmienił i jakie urządzenia zalogowano, w całej instancji.",
        "Workspace": "Obszar roboczy",
        "Agent": "Agent",
        "API": "API",
        "Tools a model may use": "Narzędzia, których może używać model",
        "Agents, devices and the API": "Agenci, urządzenia i API",
        "Scheduling and reports": "Harmonogramy i raporty",
        "Other people": "Inne osoby",
        "Start new chats.": "Rozpoczynanie nowych czatów.",
        "Delete your own chats.": "Usuwanie własnych czatów.",
        "Give a chat its own system prompt.": "Nadawanie czatowi własnego promptu systemowego.",
        "Change temperature, top-p and the like for a chat.": "Zmiana temperatury, top-p i podobnych w danym czacie.",
        "Switch a chat to another model.": "Przełączanie czatu na inny model.",
        "Attach images, PDFs and text files to a message.": "Załączanie obrazów, PDF-ów i plików tekstowych do wiadomości.",
        "Look things up on the web while answering.": "Wyszukiwanie w sieci podczas odpowiadania.",
        "Read a web page from its address.": "Czytanie strony internetowej z jej adresu.",
        "Draw pictures in the conversation.": "Rysowanie obrazów w rozmowie.",
        "Call the HTTP tools an administrator has defined.": "Wywoływanie narzędzi HTTP zdefiniowanych przez administratora.",
        "Use tools from the MCP servers an administrator has added.": "Używanie narzędzi z serwerów MCP dodanych przez administratora.",
        'Hand a self-contained task to a subagent.': 'Przekazywanie samodzielnego zadania modelowi pomocniczemu.',
        "Stop mid-reply and ask you a question.": "Zatrzymanie się w trakcie odpowiedzi, by zadać pytanie.",
        "Start agent chats on a LLeMbas CLI you have linked.": "Rozpoczynanie czatów agentów na połączonym LLeMbas CLI.",
        "Open a shell on your linked device from an agent chat.": "Otwieranie powłoki na połączonym urządzeniu z czatu agenta.",
        "Make API tokens and sign the LLeMbas CLI in as you.": "Tworzenie tokenów API i logowanie LLeMbas CLI na tym koncie.",
        "Set work to run later, once or on a timetable.": "Planowanie pracy na później, jednorazowo lub według harmonogramu.",
        "Speak a message instead of typing it.": "Wypowiadanie wiadomości zamiast pisania.",
        "Have replies read aloud.": "Odczytywanie odpowiedzi na głos.",
        "Let a model see what it remembers about you.": "Pozwala modelowi widzieć, co pamięta o użytkowniku.",
        "Let a model add and forget facts about you.": "Pozwala modelowi dodawać i zapominać fakty o użytkowniku.",
        "Let a model follow your saved skills.": "Pozwala modelowi stosować zapisane umiejętności.",
        "Let a model write and change skills.": "Pozwala modelowi pisać i zmieniać umiejętności.",
        "Make your own data groups and choose what each connection reads.": "Tworzenie własnych grup danych i wybór, co czyta każde połączenie.",
        "Read the instance's audit log.": "Odczyt dziennika audytu instancji.",
        "Everything is shown to you before it happens.": "Wszystko jest pokazywane, zanim się wydarzy.",
        "Files are read and written freely; commands are shown to you first.": "Pliki są swobodnie czytane i zapisywane; polecenia są najpierw pokazywane.",
        "Nothing is shown to you first. Only for work you would do yourself.": "Nic nie jest najpierw pokazywane. Tylko do pracy, którą wykonałoby się samemu.",
        "Reads freely, changes nothing, and finishes by proposing a plan.": "Swobodnie czyta, niczego nie zmienia i kończy propozycją planu.",
        "A terminal opens only on a linked LLeMbas CLI device.": "Terminal otwiera się tylko na połączonym urządzeniu z LLeMbas CLI.",
        "This instance already has as many terminals open as it allows. Close one, or ask an administrator to raise the limit.": "Ta instancja ma już otwartych tyle terminali, na ile pozwala. Należy zamknąć jeden albo poprosić administratora o podniesienie limitu.",
        "No audio endpoint has been configured.": "Nie skonfigurowano punktu końcowego audio.",
        "The transcription endpoint returned no text.": "Punkt końcowy transkrypcji nie zwrócił tekstu.",
        "The endpoint returned a response that was not JSON.": "Punkt końcowy zwrócił odpowiedź, która nie jest JSON.",
        "Waybread for the long road of thought.": "Chleb podróżny na długą drogę myśli.",
        "Speak friend and enter.": "Powiedz, przyjacielu, i wejdź.",
        "No road from here": "Stąd nie ma drogi",
        "The Road goes ever on and on — but not without a connection.": "Droga wiedzie w przód i w przód — ale nie bez połączenia.",
        "Speak friend and enter. This door is not yours to open.": "Powiedz, przyjacielu, i wejdź. Te drzwi nie są dla ciebie.",
        "Not all those who wander are lost. This page, however, is.": "Nie każdy, kto wędruje, błądzi. Ta strona jednak zabłądziła.",
        "The Road goes ever on, but this stretch of it has washed out.": "Droga wiedzie w przód i w przód, ale ten jej odcinek zmyła woda.",
        "This chat has no model selected.": "Ten czat nie ma wybranego modelu.",
        "No enabled connection currently offers the model '%(model)s'. Pick another model for this chat.": "Żadne włączone połączenie nie oferuje obecnie modelu '%(model)s'. Należy wybrać inny model dla tego czatu.",
        "This chat belongs to the data group %(chat_group)s, and its model is now in %(model_group)s, so it cannot be sent this chat's history. Pick a model in %(chat_group)s, or start a new chat.": "Ten czat należy do grupy danych %(chat_group)s, a jego model jest teraz w %(model_group)s, więc nie można mu wysłać historii tego czatu. Należy wybrać model w %(chat_group)s albo rozpocząć nowy czat.",
        "The default group cannot be deleted.": "Grupy domyślnej nie można usunąć.",
        "%(n)s %(label)s": "%(label)s: %(n)s",
        "The group still holds %(listed)s. Move them out first.": "Grupa nadal zawiera: %(listed)s. Najpierw należy je przenieść.",
        "This account cannot run agent chats.": "To konto nie może prowadzić czatów agentów.",
        "This instance serves the API only; agent chats are switched off.": "Ta instancja udostępnia tylko API; czaty agentów są wyłączone.",
        "Agent chats are switched off on this instance.": "Czaty agentów są wyłączone w tej instancji.",
        "You no longer have permission to run agent chats.": "To konto nie ma już uprawnień do prowadzenia czatów agentów.",
        "This chat's device is no longer signed in as you.": "Urządzenie tego czatu nie jest już zalogowane na tym koncie.",
        "Taking in what you just added…": "Wczytywanie tego, co właśnie dodano…",
        "The device reported an error.": "Urządzenie zgłosiło błąd.",
        "That image's dimensions are implausibly large.": "Wymiary tego obrazu są nieprawdopodobnie duże.",
        "That image could not be read. Is it corrupt?": "Nie udało się odczytać tego obrazu. Czy jest uszkodzony?",
        "That file is not text, and is not a format LLeMbas can read.": "Ten plik nie jest tekstem ani formatem, który LLeMbas potrafi odczytać.",
        "That is not an image.": "To nie jest obraz.",
        "That file is empty.": "Ten plik jest pusty.",
        "Files must be under %(mb)s MB.": "Pliki muszą mieć mniej niż %(mb)s MB.",
        "Something went wrong while generating this reply.": "Podczas generowania tej odpowiedzi coś poszło nie tak.",
        "Summarising earlier messages…": "Streszczanie wcześniejszych wiadomości…",
        "Your reply is ready.": "Odpowiedź jest gotowa.",
        "Waiting for your answer…": "Czeka na odpowiedź…",
        "Waiting for your answers…": "Czeka na odpowiedzi…",
        "Waiting for you to allow %(tool)s…": "Czeka na zezwolenie na %(tool)s…",
        "Waiting for you to allow %(n)s actions…": "Czeka na zezwolenie na działania: %(n)s…",
        "A memory cannot be empty.": "Wspomnienie nie może być puste.",
        "There are already %(n)s memories, which is the limit, so nothing was saved. Do not remove one to make room — you are not shown all of them and would be guessing. Say that the limit has been reached, and put this in a note instead.": "Wspomnień jest już %(n)s, co stanowi limit, więc nic nie zostało zapisane. Nie usuwaj żadnego, by zrobić miejsce — nie widzisz wszystkich i zgadywałbyś. Powiedz, że limit został osiągnięty, i zapisz to zamiast tego w notatce.",
        "A reply is still being written in one of your chats. Stop it, or wait for it to finish, and try again.": "W jednym z czatów wciąż pisana jest odpowiedź. Należy ją zatrzymać lub poczekać na jej zakończenie i spróbować ponownie.",
        "%(n)s replies are still being written in your chats. Stop them, or wait for them to finish, and try again.": "W czatach wciąż pisane są odpowiedzi (%(n)s). Należy je zatrzymać lub poczekać na ich zakończenie i spróbować ponownie.",
        "Your schedule “%(title)s” is running right now. Try again when it has finished.": "Harmonogram „%(title)s” właśnie działa. Należy spróbować ponownie, gdy się zakończy.",
        "That does not describe a time anything could run at. Say when it should happen — a date and time, or how often.": "To nie opisuje czasu, w którym cokolwiek mogłoby się uruchomić. Należy podać, kiedy ma się to stać — datę i godzinę albo jak często.",
        "That schedule has no next run — its time has already passed.": "Ten harmonogram nie ma następnego uruchomienia — jego czas już minął.",
        "You already have %(limit)s schedules, which is the most this instance allows. Remove one before adding another.": "Harmonogramów jest już %(limit)s, czyli najwięcej, ile pozwala ta instancja. Przed dodaniem kolejnego należy usunąć jeden.",
        "Start a session": "Rozpocznij sesję",
        "Open a fresh conversation with nothing assumed.": "Nowa rozmowa bez żadnych założeń.",
        "What can you do?": "Co potrafisz?",
        "Have the model say which tools, instructions and limits it has.": "Niech model powie, jakie ma narzędzia, instrukcje i ograniczenia.",
        "Show me some code": "Pokaż mi jakiś kod",
        "See how the model writes, in a language of its own choosing.": "Zobacz, jak model pisze, w języku przez siebie wybranym.",
        "Tell me something": "Powiedz mi coś",
        "A fact worth knowing, from a subject picked at random.": "Fakt, który warto znać, z losowo wybranej dziedziny.",
        "Fetching pages": "Pobieranie stron",
        "Asking you questions": "Zadawanie pytań",
        "Generating images": "Generowanie obrazów",
        "Scheduling work": "Planowanie pracy",
        'Sending subagents': 'Wysyłanie podagentów',
        "Running commands": "Uruchamianie poleceń",
        "Updating in a moment — try again shortly.": "Aktualizacja za chwilę — należy spróbować ponownie za moment.",
        "The backup before the update failed, so nothing was requested: %(error)s": "Kopia zapasowa przed aktualizacją nie powiodła się, więc nic nie zostało zlecone: %(error)s",
        "The file was empty.": "Plik był pusty.",
        "Images must be under %(mb)s MB.": "Obrazy muszą mieć mniej niż %(mb)s MB.",
        "That does not look like a PNG, JPEG, WEBP or GIF image.": "To nie wygląda na obraz PNG, JPEG, WEBP ani GIF.",
        "Switch to the light theme": "Przełącz na jasny motyw",
        "Switch to the dark theme": "Przełącz na ciemny motyw",
        "Copied": "Skopiowano",
        "Upload failed.": "Przesyłanie nie powiodło się.",
        "Attach a web page": "Załącz stronę internetową",
        "The page is fetched now and its text attached, so it will not change between writing this and sending it.": "Strona jest pobierana teraz, a jej tekst załączany, więc nie zmieni się między napisaniem a wysłaniem.",
        "Fetch": "Pobierz",
        "Close": "Zamknij",
        "Where this chat works on the device: its trusted places and anything in them. The device has the last word.": "Gdzie ten czat pracuje na urządzeniu: jego zaufane miejsca i wszystko w nich. Ostatnie słowo ma urządzenie.",
        "Where this chat starts, and what a relative path is measured from. You can walk anywhere the account can reach.": "Gdzie ten czat zaczyna i od czego liczona jest ścieżka względna. Można przejść wszędzie, dokąd konto ma dostęp.",
        "Path": "Ścieżka",
        "Use this directory": "Użyj tego katalogu",
        "Could not reach that machine.": "Nie udało się połączyć z tą maszyną.",
        "Already installed — you are using the installed app now.": "Już zainstalowana — teraz używana jest zainstalowana aplikacja.",
        "This page is not a secure context, so the browser will not install it. That means plain http, or https with a certificate this device does not trust — a private or self-signed certificate has to be installed on the device before any browser will treat the site as secure.": "Ta strona nie jest bezpiecznym kontekstem, więc przeglądarka jej nie zainstaluje. Oznacza to zwykłe http albo https z certyfikatem, któremu to urządzenie nie ufa — prywatny lub samopodpisany certyfikat trzeba zainstalować na urządzeniu, zanim jakakolwiek przeglądarka uzna witrynę za bezpieczną.",
        "The service worker could not be registered, so the browser will not offer an install. The usual cause is a certificate this device does not trust. The browser said: %(reason)s": "Nie udało się zarejestrować service workera, więc przeglądarka nie zaproponuje instalacji. Zwykle przyczyną jest certyfikat, któremu to urządzenie nie ufa. Przeglądarka zgłosiła: %(reason)s",
        "This browser does not support installing. On iOS, use Share → Add to Home Screen.": "Ta przeglądarka nie obsługuje instalacji. Na iOS: Udostępnij → Do ekranu początkowego.",
        "Everything this end is ready and your browser has not offered an install. Some never do — Firefox and desktop Safari — and Chrome will not offer one twice for the same app.": "Po tej stronie wszystko jest gotowe, a przeglądarka nie zaproponowała instalacji. Niektóre nigdy tego nie robią — Firefox i Safari na komputerze — a Chrome nie zaproponuje jej dwa razy dla tej samej aplikacji.",
        "A new version is ready. Reload to use it.": "Nowa wersja jest gotowa. Aby jej użyć, należy przeładować.",
        "Reload": "Przeładuj",
        "Stop recording": "Zatrzymaj nagrywanie",
        "Transcription failed.": "Transkrypcja nie powiodła się.",
        "Nothing was heard in that recording.": "W tym nagraniu nic nie było słychać.",
        "The microphone needs HTTPS or localhost. This page is served over plain HTTP, so the browser will not grant it.": "Mikrofon wymaga HTTPS lub localhost. Ta strona jest serwowana przez zwykłe HTTP, więc przeglądarka go nie udostępni.",
        "That reply could not be read out.": "Nie udało się odczytać tej odpowiedzi na głos.",
        "Open the command menu": "Otwórz menu poleceń",
        "Send, from anywhere on the page": "Wyślij, z dowolnego miejsca strony",
        "Dictate": "Dyktuj",
        "Read the last reply aloud": "Odczytaj ostatnią odpowiedź na głos",
        "Sidebar": "Pasek boczny",
        "↑ in an empty box": "↑ w pustym polu",
        "Edit your last message": "Edytuj ostatnią wiadomość",
        "Close what is open, or stop the reply": "Zamknij to, co otwarte, lub zatrzymaj odpowiedź",
        "Copy and paste inside the terminal": "Kopiowanie i wklejanie w terminalu",
        "Commands and keyboard shortcuts": "Polecenia i skróty klawiszowe",
        "Tokens and context used by this chat": "Tokeny i kontekst użyte przez ten czat",
        "Usage": "Zużycie",
        "Could not read this chat's usage.": "Nie udało się odczytać zużycia tego czatu.",
        "How hard a reasoning model should think": "Jak intensywnie ma myśleć model rozumujący",
        "Approval mode: manual, edit, auto or plan": "Tryb zatwierdzania: manual, edit, auto lub plan",
        "Modes: manual, edit, auto, plan.": "Tryby: manual, edit, auto, plan.",
        "“%(mode)s” is not a mode.": "„%(mode)s” to nie jest tryb.",
        "Mode set to %(mode)s.": "Ustawiono tryb %(mode)s.",
        "Rename this chat": "Zmień nazwę tego czatu",
        "the new title": "nowy tytuł",
        "Give it a title: /title Something.": "Podaj tytuł: /title Coś.",
        "Renamed.": "Zmieniono nazwę.",
        "Show or hide the terminal": "Pokaż lub ukryj terminal",
        "Show or hide the request inspector": "Pokaż lub ukryj inspektor żądań",
        "Show or hide the sidebar": "Pokaż lub ukryj pasek boczny",
        "Draw a picture": "Narysuj obraz",
        "what to draw": "co narysować",
        "Say what to draw: /image a red bicycle in the rain.": "Podaj, co narysować: /image czerwony rower w deszczu.",
        "Could not start the image.": "Nie udało się rozpocząć generowania obrazu.",
        "Start a new chat": "Rozpocznij nowy czat",
        "Start a temporary chat that saves nothing": "Rozpocznij czat tymczasowy, który niczego nie zapisuje",
        "Carry on from where the reply stopped": "Kontynuuj od miejsca, w którym odpowiedź się zatrzymała",
        "There is no reply to continue yet.": "Nie ma jeszcze odpowiedzi do kontynuowania.",
        "Stop the reply being written": "Zatrzymaj pisaną odpowiedź",
        "Nothing is being written.": "Nic nie jest pisane.",
        "Your devices: the LLeMbas CLI signed in as you": "Urządzenia: LLeMbas CLI zalogowane na tym koncie",
        "Your scheduled tasks": "Zaplanowane zadania",
        "Effort set to %(level)s.": "Ustawiono poziom rozumowania %(level)s.",
        "Already summarising.": "Streszczanie już trwa.",
        "Summarise everything before the last reply? The messages stay in the transcript; they just stop being sent to the model.": "Streścić wszystko przed ostatnią odpowiedzią? Wiadomości zostaną w zapisie; po prostu przestaną być wysyłane do modelu.",
        "Compact this chat": "Streść ten czat",
        "Summarising the earlier messages…": "Streszczanie wcześniejszych wiadomości…",
        "Could not compact.": "Nie udało się streścić.",
        "Could not compact this chat.": "Nie udało się streścić tego czatu.",
        "No command called “%(name)s”. It will be sent as a message.": "Nie ma polecenia „%(name)s”. Zostanie wysłane jako wiadomość.",
        "Commands": "Polecenia",
        "Commands and shortcuts": "Polecenia i skróty",
        "Keyboard": "Klawiatura",
        "A message that starts with a slash but is not a command is sent as written. Type <span class='mono'>//</span> to start one with a literal slash.": "Wiadomość zaczynająca się od ukośnika, która nie jest poleceniem, jest wysyłana tak, jak napisano. Aby zacząć wiadomość od dosłownego ukośnika, wpisz <span class='mono'>//</span>.",
        "↑↓ choose · Tab complete · Enter run · Esc dismiss": "↑↓ wybór · Tab uzupełnij · Enter uruchom · Esc zamknij",
        "↑↓ choose · Enter attach · Esc dismiss": "↑↓ wybór · Enter załącz · Esc zamknij",
        "Esc dismiss": "Esc zamknij",
        "Could not attach that.": "Nie udało się tego załączyć.",
        "Choose a connection above, and this panel will open a shell on it.": "Wybierz połączenie powyżej, a ten panel otworzy na nim powłokę.",
        "Could not connect. If this instance is behind a proxy, it may not be passing WebSocket upgrades through.": "Nie udało się połączyć. Jeśli ta instancja stoi za proxy, może ono nie przepuszczać upgrade'ów WebSocket.",
        "Connected. This shell is also open in another tab, and they share a size.": "Połączono. Ta powłoka jest otwarta też w innej karcie i dzielą one rozmiar.",
        "Connected.": "Połączono.",
        "Reconnecting…": "Ponowne łączenie…",
        "The terminal could not be loaded.": "Nie udało się wczytać terminala.",
        "This shell did not load the LLeMbas command markers, so there is no way to tell where the output of one command ends.": "Ta powłoka nie wczytała znaczników poleceń LLeMbas, więc nie da się ustalić, gdzie kończy się wynik jednego polecenia.",
        "Commands are no longer attached automatically.": "Polecenia nie są już załączane automatycznie.",
        "Every command you run will be put into the message box.": "Każde uruchomione polecenie trafi do pola wiadomości.",
        "Every command you run will be sent as a message on its own.": "Każde uruchomione polecenie zostanie wysłane jako osobna wiadomość.",
        "Nothing to send: select some output first.": "Nie ma czego wysłać: najpierw należy zaznaczyć jakiś wynik.",
        "Copied the last of the screen, as it appeared. This shell does not mark where commands begin.": "Skopiowano koniec ekranu tak, jak wyglądał. Ta powłoka nie oznacza, gdzie zaczynają się polecenia.",
        "Copied.": "Skopiowano.",
        "Value": "Wartość",
        "OK": "OK",
        "Model switched to %(model)s": "Model przełączony na %(model)s",
        "%(n)s new arrivals": "Nowe pozycje: %(n)s",
        "New message": "Nowa wiadomość",
        "Reply ready in “%(title)s”": "Odpowiedź gotowa w „%(title)s”",
        "This browser has no notifications to offer.": "Ta przeglądarka nie oferuje powiadomień.",
        "Notifications are blocked for this site in your browser's own settings, which is the only place that can be undone.": "Powiadomienia dla tej witryny są zablokowane we własnych ustawieniach przeglądarki i tylko tam można to cofnąć.",
        "Left off — nothing was changed.": "Pozostawiono wyłączone — nic nie zmieniono.",
        "Notifications on, including while LLeMbas is closed.": "Powiadomienia włączone, także gdy LLeMbas jest zamknięty.",
        "Notifications on while LLeMbas is open.": "Powiadomienia włączone, gdy LLeMbas jest otwarty.",
        "Let LLeMbas tell you when a reply, a report or a scheduled run arrives while you are looking at something else?": "Pozwolić LLeMbas powiadamiać, gdy nadejdzie odpowiedź, raport lub zaplanowany przebieg, a uwaga będzie skupiona na czymś innym?",
        "Turn on": "Włącz",
        "Not now": "Nie teraz",
        "Turn off notifications": "Wyłącz powiadomienia",
        "Blocked for this site in your browser's settings, which is the only place that can be undone.": "Zablokowane dla tej witryny w ustawieniach przeglądarki i tylko tam można to cofnąć.",
        "On in this browser. Nothing is shown while you are looking at the page.": "Włączone w tej przeglądarce. Nic nie jest pokazywane, gdy strona jest na wierzchu.",
        "Off in this browser.": "Wyłączone w tej przeglądarce.",
        "Stop generating": "Zatrzymaj generowanie",
        "Send — it waits for its turn": "Wyślij — poczeka na swoją kolej",
        "Sent now, taken in at the reply's next step or after it": "Wysłane teraz, przyjęte w następnym kroku odpowiedzi lub po niej",
        "the connection's own default": "własne ustawienie domyślne połączenia",
        "Choose a connection first — there is nothing to browse without one.": "Najpierw wybierz połączenie — bez niego nie ma czego przeglądać.",
    }
)

# --- 2.2.0: Anthropic connections and provider names -------------------------------------------
MESSAGES.update(
    {
        "Provider name": "Nazwa dostawcy",
        "Type": "Typ",
        "How clients such as the LLeMbas CLI name this connection's models: <code>provider/model</code>, for example <code>llama/bonsai</code>. Lowercase letters, digits and hyphens, unique among connections.": "Tak klienci, np. LLeMbas CLI, nazywają modele tego połączenia: <code>provider/model</code>, na przykład <code>llama/bonsai</code>. Małe litery, cyfry i łączniki, unikalna wśród połączeń.",
        "llama": "llama",
        "A provider name is 1 to 32 lowercase letters, digits and hyphens, and starts with a letter or a digit.": "Nazwa dostawcy to od 1 do 32 małych liter, cyfr i łączników, zaczynająca się literą lub cyfrą.",
        "The connection “%(name)s” already uses the provider name “%(provider)s”.": "Połączenie „%(name)s” już używa nazwy dostawcy „%(provider)s”.",
    }
)

# --- 2.3.0: sidebar and search -------------------------------------------
MESSAGES.update(
    {
        "Which sessions to show on %(device)s": "Które sesje pokazać na %(device)s",
        "All sessions": "Wszystkie sesje",
        "Active sessions": "Aktywne sesje",
        "Archived sessions": "Zarchiwizowane sesje",
        "No archived sessions.": "Brak zarchiwizowanych sesji.",
        "No active sessions.": "Brak aktywnych sesji.",
        "Search…": "Szukaj…",
        "What to search": "Czego szukać",
        "Chats & agent sessions": "Czaty i sesje agentów",
        "Type a word or a phrase to search everything you have here.": "Wpisz słowo lub frazę, aby przeszukać wszystko, co tu masz.",
        "Show all": "Pokaż wszystko",
        "archived": "w archiwum",
        "Nothing matches “%(q)s”.": "Nic nie pasuje do „%(q)s”.",
    }
)

# --- 2.3.0: settings window and composer ---------------------------------
MESSAGES.update(
    {
        "Open as a page": "Otwórz jako stronę",
    }
)

# --- 2.4.0: credits worth money, every AI service over the API, the phone folder menu ---
MESSAGES.update(
    {
        "More for the folder %(name)s": "Więcej dla folderu %(name)s",
        "Price": "Cena",
        "Chat models answer through the API's chat completions; embedding models only through its embeddings. A model saved before this existed answers both until it is set.": "Modele czatu odpowiadają przez chat completions w API, modele embeddingów tylko przez jego embeddings. Model zapisany przed wprowadzeniem tego ustawienia odpowiada na oba, dopóki nie zostanie ustawione.",
        "Cost": "Koszt",
    }
)

# --- 1.1: the agent's directory, picked from the ones already used ---------------
MESSAGES.update(
    {
        "Choose a directory": "Wybierz katalog",
        "Recent directories": "Ostatnie katalogi",
        "Browse…": "Przeglądaj…",
        "Choose the directory this agent works in before sending.": "Przed wysłaniem wybierz katalog, w którym pracuje ten agent.",
    }
)

MESSAGES.update(
    {
        "Local": "Lokalne",
        "This computer (%(host)s)": "Ten komputer (%(host)s)",
        "This computer allows no folders yet. Add one in LLeMbas Desktop, or run <code>%(command)s</code>.": "Ten komputer nie udostępnia jeszcze żadnego katalogu. Dodaj go w LLeMbas Desktop lub uruchom <code>%(command)s</code>.",
        "This device allows no folders yet. Add one there in LLeMbas Desktop, or run <code>%(command)s</code> on it.": "To urządzenie nie udostępnia jeszcze żadnego katalogu. Dodaj go tam w LLeMbas Desktop lub uruchom na nim <code>%(command)s</code>.",
    }
)

# --- 1.3: the plan in every chat, and Plan mode for a chat --------------------
MESSAGES.update(
    {
        "An older override, saved for <code>%(key)s</code> before it became part of this fragment — review it: it is no longer sent.": "Starsza zmiana, zapisana dla <code>%(key)s</code>, zanim stał się częścią tego fragmentu — przejrzyj ją: nie jest już wysyłana.",
        "Mode": "Tryb",
        "Answers and acts as usual.": "Odpowiada i działa jak zwykle.",
        "Normal": "Zwykły",
        "Approving ends Plan mode: the model carries the plan out in this reply, keeping it current above the message box.": "Zatwierdzenie kończy tryb Plan: model wykonuje plan w tej odpowiedzi i na bieżąco aktualizuje go nad polem wiadomości.",
        "Carry out this plan? The model works through it in order, and the plan stays above the message box while it does.": "Wykonać ten plan? Model przechodzi go po kolei, a plan pozostaje w tym czasie nad polem wiadomości.",
        "Show the whole plan": "Pokaż cały plan",
        "This chat has no plan.": "Ten czat nie ma planu.",
        "Waiting for you to look at the plan…": "Czekam, aż spojrzysz na plan…",
        "Ask it something back": "Zadaj pytanie zwrotne",
        "Your question for the model…": "Twoje pytanie do modelu…",
        "Keeping a plan": "Prowadzenie planu",
    }
)

# --- 1.6.0: background jobs, the helper panel, the subagent preamble ---
MESSAGES["A reply can hand a self-contained piece of work to a second model that runs on its own and reports back — several at once, which is what makes research fan out instead of queueing, and in the background, so the reply carries on and is told when the subagent is done. There are two kinds: explore, which reads and searches only, and general, which may also change things the chat itself may change. An agent chat's subagents run on its linked device instead, under the device's own limits."] = 'Odpowiedź może przekazać samodzielny kawałek pracy drugiemu modelowi, który pracuje sam i raportuje — kilku naraz, dlatego badanie rozgałęzia się, zamiast stać w kolejce; i w tle, więc odpowiedź trwa dalej i dowiaduje się, gdy podagent skończy. Są dwa rodzaje: explore, który tylko czyta i wyszukuje, oraz general, który może też zmieniać to, co może zmieniać sam czat. Podagenci czatu agenta działają zamiast tego na jego połączonym urządzeniu, w granicach tego urządzenia.'
MESSAGES['%(job)s asks:'] = '%(job)s pyta:'
MESSAGES['Subagent'] = 'Podagent'
MESSAGES['Close the subagent panel'] = 'Zamknąć panel podagenta'
MESSAGES['Open a subagent from the strip above the composer to follow it here.'] = 'Otwórz podagenta z paska nad polem wiadomości, aby śledzić go tutaj.'
MESSAGES['subagent'] = 'podagent'
MESSAGES['Stop'] = 'Zatrzymać'
MESSAGES['A message to the subagent'] = 'Wiadomość do podagenta'
MESSAGES['Message the subagent — it reads it at its next step; a finished one is started again with it'] = 'Napisz do podagenta — przeczyta to w następnym kroku; zakończony zostanie z tym uruchomiony ponownie'
MESSAGES['From the main agent'] = 'Od głównego agenta'
MESSAGES['The task'] = 'Zadanie'
MESSAGES['Working…'] = 'Pracuje…'
MESSAGES['Background jobs'] = 'Zadania w tle'
MESSAGES['Running for %(time)s'] = 'Działa od %(time)s'
MESSAGES['Follow this subagent'] = 'Śledzić tego podagenta'
MESSAGES['Follow this subagent and message it'] = 'Śledzić tego podagenta i pisać do niego'
MESSAGES['Stop %(job)s'] = 'Zatrzymać %(job)s'
MESSAGES['Stop this job'] = 'Zatrzymać to zadanie'
MESSAGES['Scheduled run'] = 'Zaplanowane uruchomienie'
MESSAGES['The device did not answer in time.'] = 'Urządzenie nie odpowiedziało na czas.'
MESSAGES['Not done: %(error)s'] = 'Nie wykonano: %(error)s'
MESSAGES['That job is not here any more.'] = 'Tego zadania już tu nie ma.'
MESSAGES['Write something to send.'] = 'Napisz coś do wysłania.'
MESSAGES["That subagent's conversation is gone, so it cannot be messaged."] = 'Rozmowa tego podagenta zniknęła, więc nie można do niego pisać.'
MESSAGES['running'] = 'działa'
MESSAGES['done'] = 'gotowe'
MESSAGES['lost'] = 'utracone'

# The app's door (/api/v2) and its notifications.
MESSAGES['Read and write your chats, as the web interface does'] = 'Czytać i pisać Twoje czaty, tak jak robi to interfejs webowy'
MESSAGES['A reply is waiting'] = 'Odpowiedź czeka'
MESSAGES['A reply is waiting for your answer.'] = 'Odpowiedź czeka na Twoją reakcję.'
MESSAGES['That push address cannot be used: it must be https and reachable from here.'] = 'Tego adresu powiadomień nie można użyć: musi być https i osiągalny stąd.'

# Stopping a reply, and why the microphone did not open.
MESSAGES['Stopping…'] = 'Zatrzymywanie…'
MESSAGES['The reply could not be stopped. Try again.'] = 'Nie udało się zatrzymać odpowiedzi. Spróbuj ponownie.'
MESSAGES["Microphone access was refused. Allow it for this site in the browser's address bar or site settings, then try again."] = 'Odmówiono dostępu do mikrofonu. Zezwól na niego dla tej witryny na pasku adresu lub w ustawieniach witryny w przeglądarce i spróbuj ponownie.'
MESSAGES['No microphone was found. Connect one, or check that the system can see it, then try again.'] = 'Nie znaleziono mikrofonu. Podłącz go lub sprawdź, czy system go widzi, i spróbuj ponownie.'
MESSAGES['The microphone is in use by another application, or the system would not let the browser open it.'] = 'Mikrofon jest używany przez inną aplikację albo system nie pozwolił przeglądarce go otworzyć.'
MESSAGES['The microphone could not be opened (%(error)s).'] = 'Nie udało się otworzyć mikrofonu (%(error)s).'
MESSAGES['Move to folder'] = 'Przenieś do folderu'
MESSAGES['Move'] = 'Przenieś'
MESSAGES['No folder'] = 'Bez folderu'
MESSAGES['Order saved.'] = 'Kolejność zapisana.'
MESSAGES['Move %(name)s: drag, or use the arrow keys'] = 'Przenieś %(name)s: przeciągnij lub użyj strzałek'
MESSAGES['Drag to put in order'] = 'Przeciągnij, aby ułożyć'
MESSAGES['That did not work.'] = 'To się nie udało.'
MESSAGES['That file is not here any more.'] = 'Tego pliku już tu nie ma.'
MESSAGES['That is not a path.'] = 'To nie jest ścieżka.'
MESSAGES['That did not work: %(reason)s'] = 'Nie udało się: %(reason)s'
MESSAGES['Uploaded.'] = 'Przesłano.'
MESSAGES['Nothing was uploaded.'] = 'Nic nie przesłano.'
MESSAGES['A folder needs a name without a slash.'] = 'Folder potrzebuje nazwy bez ukośnika.'
MESSAGES['Folder made.'] = 'Utworzono folder.'
MESSAGES['A name cannot be empty or hold a slash.'] = 'Nazwa nie może być pusta ani zawierać ukośnika.'
MESSAGES['Moved.'] = 'Przeniesiono.'
MESSAGES['Moved to the trash.'] = 'Przeniesiono do kosza.'
MESSAGES['Restored.'] = 'Przywrócono.'
MESSAGES['That version is the current one again.'] = 'Ta wersja znów jest bieżąca.'
MESSAGES['This file changed since you opened it. Reload it, or save anyway.'] = 'Plik zmienił się od otwarcia. Wczytaj go ponownie albo zapisz mimo to.'
MESSAGES['The files are back as they were.'] = 'Pliki są z powrotem takie, jakie były.'
MESSAGES['Nothing to put back.'] = 'Nie ma czego cofać.'
MESSAGES['No access'] = 'Brak dostępu'
MESSAGES['Read only'] = 'Tylko odczyt'
MESSAGES['Read and write'] = 'Odczyt i zapis'
MESSAGES['Read, write and commit'] = 'Odczyt, zapis i commit'
MESSAGES['That data group no longer exists.'] = 'Ta grupa danych już nie istnieje.'
MESSAGES['What this chat may reach'] = 'Do czego ma dostęp ten czat'
MESSAGES['Tick what the chat may use, and how. Everything below a ticked folder comes with it unless you tick it differently. The chat never gets more than you have yourself, or more than its data group allows.'] = 'Zaznacz, czego czat może używać i jak. Wszystko pod zaznaczonym folderem idzie razem z nim, chyba że zaznaczysz inaczej. Czat nigdy nie dostaje więcej, niż masz ty, ani więcej, niż pozwala jego grupa danych.'
MESSAGES["Back to the data group's preset."] = 'Z powrotem do ustawienia grupy danych.'
MESSAGES['What a new chat in %(name)s starts with'] = 'Z czym startuje nowy czat w %(name)s'
MESSAGES['A new chat in this data group may reach what is ticked here, until somebody changes it for their chat. Nothing ticked means everything its person has.'] = 'Nowy czat w tej grupie danych ma dostęp do tego, co tu zaznaczono, dopóki ktoś nie zmieni tego dla swojego czatu. Nic niezaznaczone oznacza wszystko, co ma jego właściciel.'
MESSAGES['The most any chat in %(name)s may reach'] = 'Najwięcej, do czego może mieć dostęp czat w %(name)s'
MESSAGES['A ceiling: no chat in this data group goes above what is ticked here, whatever it is granted. Nothing ticked means no ceiling.'] = 'Pułap: żaden czat w tej grupie danych nie przekroczy tego, co tu zaznaczono, cokolwiek mu przyznano. Nic niezaznaczone oznacza brak pułapu.'
MESSAGES['Where you are'] = 'Gdzie jesteś'
MESSAGES['All files'] = 'Wszystkie pliki'
MESSAGES['Files'] = 'Pliki'
MESSAGES['%(n)s B'] = '%(n)s B'
MESSAGES['%(n)s KB'] = '%(n)s KB'
MESSAGES['%(n)s MB'] = '%(n)s MB'
MESSAGES['This chat has not changed any file that is still as it left it.'] = 'Ten czat nie zmienił żadnego pliku, który nadal byłby taki, jak go zostawił.'
MESSAGES['Undoing puts these files back as they were before this chat changed them. Each is a new version, so this can be undone too.'] = 'Cofnięcie przywraca te pliki do stanu sprzed zmian tego czatu. Każdy staje się nową wersją, więc i to można cofnąć.'
MESSAGES['restored'] = 'przywrócony'
MESSAGES['moved to the trash'] = 'do kosza'
MESSAGES['changed since by someone else'] = 'zmieniony później przez kogoś innego'
MESSAGES['Undo these changes'] = 'Cofnij te zmiany'
MESSAGES['an older version'] = 'starsza wersja'
MESSAGES['Open in Files'] = 'Otwórz w Plikach'
MESSAGES['Download'] = 'Pobierz'
MESSAGES['The page in %(name)s, sealed off from this application'] = 'Strona z %(name)s, odcięta od tej aplikacji'
MESSAGES['This file is too large to show here.'] = 'Ten plik jest za duży, by go tu pokazać.'
MESSAGES['This is not a text file, so it is not shown here.'] = 'To nie jest plik tekstowy, więc nie jest tu pokazywany.'
MESSAGES['Contents of %(name)s'] = 'Zawartość %(name)s'
MESSAGES['Not here'] = 'Nie ma tu'
MESSAGES['Back to all files'] = 'Wróć do wszystkich plików'
MESSAGES['What should the folder be called?'] = 'Jak ma się nazywać folder?'
MESSAGES['Upload'] = 'Prześlij'
MESSAGES['Trash'] = 'Kosz'
MESSAGES['Folders'] = 'Foldery'
MESSAGES['Contents'] = 'Zawartość'
MESSAGES['Nothing here yet. Not even a hobbit hole.'] = 'Jeszcze nic tu nie ma. Nawet hobbiciej norki.'
MESSAGES['Size'] = 'Rozmiar'
MESSAGES['Changed'] = 'Zmieniono'
MESSAGES['Actions'] = 'Działania'
MESSAGES['read-only'] = 'tylko do odczytu'
MESSAGES['mount'] = 'montowanie'
MESSAGES['More for %(name)s'] = 'Więcej dla %(name)s'
MESSAGES['Open'] = 'Otwórz'
MESSAGES['New name'] = 'Nowa nazwa'
MESSAGES['Rename'] = 'Zmień nazwę'
MESSAGES['Move “%(name)s” to the trash? It can be restored from there.'] = 'Przenieść „%(name)s” do kosza? Można go stamtąd przywrócić.'
MESSAGES['Move to the trash'] = 'Przenieś do kosza'
MESSAGES['The trash is empty.'] = 'Kosz jest pusty.'
MESSAGES["Undo this chat's changes"] = 'Cofnij zmiany tego czatu'
MESSAGES['Versions'] = 'Wersje'
MESSAGES['by a chat'] = 'przez czat'
MESSAGES['Make this version the current one? The current one stays in the list.'] = 'Uczynić tę wersję bieżącą? Obecna zostanie na liście.'
MESSAGES['Restore this version'] = 'Przywróć tę wersję'
MESSAGES['current'] = 'bieżąca'
MESSAGES['Give %(path)s a level of its own'] = 'Nadaj %(path)s własny poziom'
MESSAGES['Show what is in %(path)s'] = 'Pokaż zawartość %(path)s'
MESSAGES['Passage: not listed or readable; what is ticked inside is reached by its full path.'] = 'Przejście: nie jest wyświetlane ani czytane; to, co zaznaczone w środku, osiąga się tylko pełną ścieżką.'
MESSAGES['As above: %(level)s'] = 'Jak wyżej: %(level)s'
MESSAGES['Level for %(path)s'] = 'Poziom dla %(path)s'
MESSAGES['Access'] = 'Dostęp'
MESSAGES['Which rules'] = 'Które reguły'
MESSAGES['Preset'] = 'Ustawienie wstępne'
MESSAGES['Ceiling'] = 'Pułap'
MESSAGES["These are this chat's own grants."] = 'To są własne uprawnienia tego czatu.'
MESSAGES["This chat uses its data group's preset. Saving here gives it grants of its own."] = 'Ten czat używa ustawienia swojej grupy danych. Zapisanie tutaj daje mu własne uprawnienia.'
MESSAGES['Another path'] = 'Inna ścieżka'
MESSAGES['For a path not in the tree above.'] = 'Dla ścieżki, której nie ma w drzewie powyżej.'
MESSAGES['Level'] = 'Poziom'
MESSAGES["Use the data group's preset"] = 'Użyj ustawienia grupy danych'
MESSAGES['Saving…'] = 'Zapisywanie…'
MESSAGES['Not saved: the server could not be reached.'] = 'Nie zapisano: serwer jest nieosiągalny.'
MESSAGES['Changed meanwhile'] = 'Zmieniono w międzyczasie'
MESSAGES['Save anyway'] = 'Zapisz mimo to'
MESSAGES['Not saved yet'] = 'Jeszcze nie zapisano'
MESSAGES['What it may reach'] = 'Do czego ma dostęp'
MESSAGES['Undo its file changes'] = 'Cofnij jego zmiany w plikach'
MESSAGES['Files a chat may reach'] = 'Pliki, do których czat ma dostęp'
MESSAGES['The preset is what a new chat in this group may reach until its person changes it; the ceiling is the most any chat in it ever may.'] = 'Ustawienie wstępne to to, do czego nowy czat w tej grupie ma dostęp, dopóki jego właściciel tego nie zmieni; pułap to najwięcej, do czego czat w niej może kiedykolwiek mieć dostęp.'
MESSAGES['%(failed)s did not answer (%(reason)s), so %(answered)s answered instead.'] = '%(failed)s nie odpowiedział (%(reason)s), więc zamiast niego odpowiedział %(answered)s.'
MESSAGES['%(ms)s ms'] = '%(ms)s ms'
MESSAGES['%(name)s: balance read.'] = '%(name)s: saldo odczytane.'
MESSAGES['Add a fallback model'] = 'Dodaj model zapasowy'
MESSAGES['Add a fallback model…'] = 'Dodaj model zapasowy…'
MESSAGES['An admin key from the provider, used only to read what the account has spent. Never used for a reply; a reply never fails on it.'] = 'Klucz administracyjny od dostawcy, używany tylko do odczytu, ile konto wydało. Nigdy nie jest używany do odpowiedzi; odpowiedź nigdy przez niego nie zawiedzie.'
MESSAGES['Answering'] = 'Odpowiada'
MESSAGES['Answering with an error'] = 'Odpowiada błędem'
MESSAGES['As detected'] = 'Jak wykryto'
MESSAGES['As the provider reported it at %(when)s UTC.'] = 'Tak, jak podał dostawca o %(when)s UTC.'
MESSAGES['Balance at the provider'] = 'Saldo u dostawcy'
MESSAGES['Billing key (optional)'] = 'Klucz rozliczeniowy (opcjonalny)'
MESSAGES['Check balance'] = 'Sprawdź saldo'
MESSAGES['Default currency'] = 'Domyślna waluta'
MESSAGES['Detect'] = 'Wykryj'
MESSAGES['Detected: no'] = 'Wykryto: nie'
MESSAGES['Detected: yes'] = 'Wykryto: tak'
MESSAGES['Fallback models'] = 'Modele zapasowe'
MESSAGES['Found:'] = 'Znaleziono:'
MESSAGES['Loading a model'] = 'Wczytuje model'
MESSAGES['No'] = 'Nie'
MESSAGES['Not checked yet'] = 'Jeszcze nie sprawdzono'
MESSAGES['Not detected'] = 'Nie wykryto'
MESSAGES['Not read yet.'] = 'Jeszcze nie odczytano.'
MESSAGES['Nothing at that address answered like a model server.'] = 'Nic pod tym adresem nie odpowiedziało jak serwer modeli.'
MESSAGES['Nothing reported.'] = 'Nic nie podano.'
MESSAGES['OpenAI-compatible (llama.cpp, llama-swap, vLLM, Ollama, LM Studio)'] = 'Zgodny z OpenAI (llama.cpp, llama-swap, vLLM, Ollama, LM Studio)'
MESSAGES["OpenRouter's answer had no credits in it."] = 'Odpowiedź OpenRoutera nie zawierała kredytów.'
MESSAGES['Spent at the provider, last 30 days'] = 'Wydano u dostawcy w ostatnich 30 dniach'
MESSAGES['The address could not be asked.'] = 'Nie udało się odpytać adresu.'
MESSAGES['The endpoint says %(n)s tokens (%(source)s). A number typed here wins over it; empty follows the endpoint.'] = 'Endpoint podaje %(n)s tokenów (%(source)s). Liczba wpisana tutaj ma pierwszeństwo; puste pole podąża za endpointem.'
MESSAGES['The key was refused for this.'] = 'Klucz został do tego odrzucony.'
MESSAGES['The provider did not answer with a balance.'] = 'Dostawca nie odpowiedział saldem.'
MESSAGES["The provider's own figure. A reply's cost here is this instance's estimate from the model's prices, or the provider's when it reports one."] = 'Własna wartość dostawcy. Koszt odpowiedzi to tutaj szacunek tej instancji na podstawie cen modelu albo koszt podany przez dostawcę, gdy go podaje.'
MESSAGES['This needs an admin key from the provider (the billing key).'] = 'Do tego potrzebny jest klucz administracyjny od dostawcy (klucz rozliczeniowy).'
MESSAGES['This provider has no balance to read.'] = 'Ten dostawca nie ma salda do odczytania.'
MESSAGES['Time to answer the last check'] = 'Czas odpowiedzi przy ostatnim sprawdzeniu'
MESSAGES["Tried in order when this model's connection cannot be reached, times out or answers with a server error, before anything of the reply was written — never on Stop or on a refused request. A reply from a fallback says which model answered, and keeps its cost. Only models in the same data group are tried. None listed: a failed reply fails, as it always has."] = 'Próbowane po kolei, gdy połączenie tego modelu jest nieosiągalne, przekracza czas lub odpowiada błędem serwera, zanim cokolwiek z odpowiedzi zostało zapisane — nigdy po Zatrzymaj ani przy odrzuconym żądaniu. Odpowiedź z modelu zapasowego mówi, który model odpowiedział, i zachowuje jego koszt. Próbowane są tylko modele z tej samej grupy danych. Brak na liście: nieudana odpowiedź zawodzi, jak dotąd.'
MESSAGES['Unreachable'] = 'Nieosiągalne'
MESSAGES["What a new connection starts in, and what speech and picture prices are typed in. Each connection has its own currency for its models' prices (Connections). A reply keeps the currency it was priced in."] = 'Waluta, od której zaczyna nowe połączenie i w której wpisuje się ceny mowy i obrazów. Każde połączenie ma własną walutę cen swoich modeli (Połączenia). Odpowiedź zachowuje walutę, w której ją wyceniono.'
MESSAGES["What this connection's model prices are typed in, and what a reply on one of them costs in."] = 'W czym wpisuje się ceny modeli tego połączenia i w czym kosztuje odpowiedź na jednym z nich.'
MESSAGES['What this model can do. <strong>reasoning</strong> shows the thinking block, <strong>vision</strong> lets images be sent, and <strong>tools</strong> is whether a tool list may be sent at all — turn it on for a model that does not support tool calling and every one of its replies fails. <strong>embeddings</strong> is the odd one out: it says this is not a chat model at all, but one that turns text into vectors, and it is what <a href="/admin/extraction">Extraction</a> picks from.'] = 'Co potrafi ten model. <strong>reasoning</strong> pokazuje blok rozumowania, <strong>vision</strong> pozwala wysyłać obrazy, a <strong>tools</strong> mówi, czy w ogóle wolno wysłać listę narzędzi — włącz to dla modelu bez obsługi wywołań narzędzi, a każda jego odpowiedź zawiedzie. <strong>embeddings</strong> to wyjątek: mówi, że to w ogóle nie model do czatu, lecz model zamieniający tekst na wektory, i właśnie z nich wybiera <a href="/admin/extraction">Ekstrakcja</a>.'
MESSAGES['Where the endpoint says (llama.cpp, Ollama, LM Studio, OpenRouter and others do), it is filled in on every refresh; what you choose here always wins.'] = 'Tam, gdzie endpoint to podaje (llama.cpp, Ollama, LM Studio, OpenRouter i inne), jest to uzupełniane przy każdym odświeżeniu; to, co wybierzesz tutaj, zawsze ma pierwszeństwo.'
MESSAGES["With or without the trailing <code>/v1</code> — both are accepted. Empty takes the type's own address."] = 'Z końcowym <code>/v1</code> lub bez — oba są akceptowane. Puste pole bierze własny adres typu.'
MESSAGES['Yes'] = 'Tak'
MESSAGES['loading %(model)s'] = 'wczytuje %(model)s'
MESSAGES['Invites'] = 'Zaproszenia'
MESSAGES['The search index'] = 'Indeks wyszukiwania'
MESSAGES['Files and chats are indexed as they change. A rebuild reads everything again — after changing the embedding model, or when a search misses something it should find.'] = 'Pliki i czaty są indeksowane, gdy się zmieniają. Przebudowa czyta wszystko od nowa — po zmianie modelu embeddingów albo gdy wyszukiwanie nie znajduje czegoś, co powinno.'
MESSAGES['Waiting'] = 'Oczekuje'
MESSAGES['Failed'] = 'Nieudane'
MESSAGES['Pieces'] = 'Fragmenty'
MESSAGES['With a vector'] = 'Z wektorem'
MESSAGES['The indexer is running.'] = 'Indeksator działa.'
MESSAGES['The indexer is not running.'] = 'Indeksator nie działa.'
MESSAGES['Search by meaning is not available on this server (sqlite-vec is not installed); keywords still work.'] = 'Wyszukiwanie po znaczeniu nie jest dostępne na tym serwerze (sqlite-vec nie jest zainstalowany); słowa kluczowe nadal działają.'
MESSAGES['Last error: %(error)s'] = 'Ostatni błąd: %(error)s'
MESSAGES['The index could not be read.'] = 'Nie udało się odczytać indeksu.'
MESSAGES['Rebuild the index'] = 'Przebuduj indeks'
MESSAGES['Logo'] = 'Logo'
MESSAGES["Shown where the instance's name is: the sidebar, the sign-in page, the empty pages. A PNG, JPEG or WebP of at most 512 KB, square looks best. The themes stay as they are."] = 'Pokazywane tam, gdzie nazwa instancji: w pasku bocznym, na stronie logowania, na pustych stronach. PNG, JPEG lub WebP do 512 KB, najlepiej kwadratowe. Motywy pozostają bez zmian.'
MESSAGES['The current logo'] = 'Obecne logo'
MESSAGES['Logo image'] = 'Obraz logo'
MESSAGES['Use the LLeMbas mark'] = 'Użyj znaku LLeMbas'
MESSAGES['Python in the browser'] = 'Python w przeglądarce'
MESSAGES['Offer the python tool in chats'] = 'Oferuj narzędzie python w czatach'
MESSAGES["Code runs in the person's own browser (Pyodide), never on this server, with only the files the chat hands it, and only while a page of that chat is open."] = 'Kod działa we własnej przeglądarce osoby (Pyodide), nigdy na tym serwerze, tylko z plikami, które przekaże mu czat, i tylko gdy strona tego czatu jest otwarta.'
MESSAGES['Notifications when LLeMbas is closed'] = 'Powiadomienia, gdy LLeMbas jest zamknięty'
MESSAGES['Allow Web Push'] = 'Zezwól na Web Push'
MESSAGES["A browser's push goes through its maker's relay — Google's, Mozilla's or Apple's — so they learn that this server sent something, and when. What is sent says only that something is waiting, never what. Off, people still get notified while a LLeMbas page is open, and the apps are not affected."] = 'Push przeglądarki idzie przez serwer pośredniczący jej producenta — Google, Mozilla lub Apple — który dowiaduje się, że ten serwer coś wysłał, i kiedy. Wysyłana treść mówi tylko, że coś czeka, nigdy co. Wyłączone: powiadomienia nadal działają, gdy strona LLeMbas jest otwarta, a aplikacji to nie dotyczy.'
MESSAGES['Nobody can sign up here on their own. Send a person an invite link: it works once, and stops working when it expires or is revoked.'] = 'Nikt nie może tu się zarejestrować sam. Wyślij osobie link z zaproszeniem: działa raz i przestaje działać, gdy wygaśnie lub zostanie cofnięty.'
MESSAGES['The invite link'] = 'Link z zaproszeniem'
MESSAGES['Copy it now: it is not shown again. Send it to the person it is for.'] = 'Skopiuj go teraz: nie zostanie pokazany ponownie. Wyślij go osobie, dla której jest.'
MESSAGES['Copy'] = 'Kopiuj'
MESSAGES['New invite'] = 'Nowe zaproszenie'
MESSAGES['For one address (optional)'] = 'Dla jednego adresu (opcjonalnie)'
MESSAGES['Then only that address can use it.'] = 'Wtedy tylko ten adres może go użyć.'
MESSAGES['Joins as'] = 'Dołącza jako'
MESSAGES['Organisation administrator'] = 'Administrator organizacji'
MESSAGES['An organisation administrator manages its folders and people, not the instance.'] = 'Administrator organizacji zarządza jej folderami i ludźmi, nie instancją.'
MESSAGES['Expires after'] = 'Wygasa po'
MESSAGES['1 day'] = '1 dzień'
MESSAGES['%(n)s days'] = '%(n)s dni'
MESSAGES['Make the link'] = 'Utwórz link'
MESSAGES['Waiting to be used'] = 'Czekają na użycie'
MESSAGES['Anyone with the link'] = 'Każdy z linkiem'
MESSAGES['Revoke this invite? Its link stops working at once.'] = 'Cofnąć to zaproszenie? Jego link od razu przestanie działać.'
MESSAGES['Join %(name)s'] = 'Dołącz do %(name)s'
MESSAGES['You are invited to %(org)s.'] = 'Zaproszono cię do %(org)s.'
MESSAGES['Create my account'] = 'Utwórz moje konto'
MESSAGES['Step 2 of 3: what this place is called. Next, a connection to your models.'] = 'Krok 2 z 3: jak nazywa się to miejsce. Dalej połączenie z twoimi modelami.'
MESSAGES['Organisation'] = 'Organizacja'
MESSAGES['Your team, your company, or your own name. People you invite join it.'] = 'Twój zespół, firma albo twoje imię. Osoby, które zaprosisz, dołączą do niej.'
MESSAGES['What a device asked to sign in here is told it is signing in to. Empty is LLeMbas.'] = 'To, co zobaczy urządzenie logujące się tutaj. Puste to LLeMbas.'
MESSAGES['Next: a connection'] = 'Dalej: połączenie'
MESSAGES['Skip for now'] = 'Pomiń na razie'
MESSAGES['Memory import'] = 'Import pamięci'
MESSAGES['Back to Memory'] = 'Wróć do Pamięci'
MESSAGES['Imported'] = 'Zaimportowano'
MESSAGES['Nothing.'] = 'Nic.'
MESSAGES['Left out'] = 'Pominięte'
MESSAGES['Export, import, forget'] = 'Eksport, import, zapomnienie'
MESSAGES['Export'] = 'Eksportuj'
MESSAGES['Every data group'] = 'Wszystkie grupy danych'
MESSAGES['A file you can import here or on another LLeMbas.'] = 'Plik, który zaimportujesz tutaj lub w innym LLeMbas.'
MESSAGES['Import'] = 'Importuj'
MESSAGES['Into which data group'] = 'Do której grupy danych'
MESSAGES['The group of the same name'] = 'Grupa o tej samej nazwie'
MESSAGES['A memory export from LLeMbas 1.7 or later. What cannot be taken is listed, with the reason.'] = 'Eksport pamięci z LLeMbas 1.7 lub nowszego. To, czego nie da się przejąć, jest wymienione z powodem.'
MESSAGES['Forget every memory in this data group? This cannot be undone; export first if you may want them.'] = 'Zapomnieć wszystkie wspomnienia w tej grupie danych? Nie da się tego cofnąć; jeśli mogą się przydać, najpierw je wyeksportuj.'
MESSAGES['Forget all'] = 'Zapomnij wszystko'
MESSAGES['Every memory in that data group, at once.'] = 'Wszystkie wspomnienia z tej grupy danych naraz.'
MESSAGES['The logo can be at most 512 KB.'] = 'Logo może mieć najwyżej 512 KB.'
MESSAGES['The logo must be a PNG, JPEG or WebP image.'] = 'Logo musi być obrazem PNG, JPEG lub WebP.'
MESSAGES['Logo saved.'] = 'Zapisano logo.'
MESSAGES['The LLeMbas mark is back.'] = 'Znak LLeMbas wrócił.'
MESSAGES['The index is being rebuilt.'] = 'Indeks jest przebudowywany.'
MESSAGES['This invite link is not valid.'] = 'Ten link z zaproszeniem jest nieprawidłowy.'
MESSAGES['This invite has already been used.'] = 'To zaproszenie zostało już użyte.'
MESSAGES['This invite has expired.'] = 'To zaproszenie wygasło.'
MESSAGES['This invite is for another email address.'] = 'To zaproszenie jest dla innego adresu e-mail.'
MESSAGES['Only an administrator can invite.'] = 'Zapraszać może tylko administrator.'
MESSAGES['That invite is not there any more.'] = 'Tego zaproszenia już nie ma.'
MESSAGES['Invite revoked.'] = 'Cofnięto zaproszenie.'
MESSAGES['That data group is not one of yours.'] = 'Ta grupa danych nie jest twoja.'
MESSAGES['Forgotten.'] = 'Zapomniano.'
MESSAGES['There was nothing to forget.'] = 'Nie było czego zapomnieć.'
MESSAGES['Settings'] = 'Ustawienia'
MESSAGES['Python is not switched on here.'] = 'Python nie jest tu włączony.'
MESSAGES['That file is too large to be a memory export.'] = 'Ten plik jest za duży jak na eksport pamięci.'
MESSAGES['That file is not an export: it is not JSON.'] = 'Ten plik nie jest eksportem: to nie JSON.'
MESSAGES['That file is not a LLeMbas export.'] = 'Ten plik nie jest eksportem LLeMbas.'
MESSAGES['That export is format version %(theirs)s; this server reads version %(ours)s.'] = 'Ten eksport ma wersję formatu %(theirs)s; ten serwer czyta wersję %(ours)s.'
MESSAGES["That is not a memory export; an administrator's export is imported elsewhere."] = 'To nie jest eksport pamięci; eksport administratora importuje się gdzie indziej.'
MESSAGES['That export has no items.'] = 'Ten eksport nie ma elementów.'
MESSAGES['not an item'] = 'nie jest elementem'
MESSAGES['not a memory (%(type)s)'] = 'nie jest wspomnieniem (%(type)s)'
MESSAGES['already remembered'] = 'już zapamiętane'
MESSAGES['Go to'] = 'Przejdź do'
MESSAGES['Go to a chat, a file, a model or a setting…'] = 'Przejdź do czatu, pliku, modelu lub ustawienia…'
MESSAGES['Commands…'] = 'Polecenia…'
MESSAGES['Something new is waiting for you.'] = 'Czeka na ciebie coś nowego.'

# --- Import from 1.x and backups (2.0) ---
MESSAGES['%(count)s memories were left in the 1.x database; they come across only when asked for, into the account with the same email address.'] = '%(count)s wspomnień zostało w bazie 1.x; przenoszą się tylko na życzenie, do konta z tym samym adresem e-mail.'
MESSAGES['%(count)s values'] = '%(count)s wartości'
MESSAGES['%(field)s did not open with the passphrase'] = '%(field)s nie otworzyło się tym hasłem'
MESSAGES['%(field)s was left out of the file (%(why)s)'] = '%(field)s nie ma w pliku (%(why)s)'
MESSAGES['%(n)s notes, reports, skills and documents'] = '%(n)s notatek, raportów, umiejętności i dokumentów'
MESSAGES['%(name)s in the backup does not match its manifest.'] = '%(name)s w kopii zapasowej nie zgadza się z jej manifestem.'
MESSAGES['%(name)s in the backup failed its integrity check.'] = '%(name)s w kopii zapasowej nie przeszedł kontroli integralności.'
MESSAGES['%(path)s belongs to someone else; the import cannot write there.'] = '%(path)s należy do kogoś innego; import nie może tam pisać.'
MESSAGES['%d %B %Y, %H:%M UTC'] = '%d %B %Y, %H:%M UTC'
MESSAGES['2.0 has no credits'] = '2.0 nie ma kredytów'
MESSAGES['A backup from the list'] = 'Kopia z listy'
MESSAGES["A backup is one file: both databases, the uploaded files, and a manifest with every file's size and checksum. Taken while the instance runs, without stopping anything."] = 'Kopia zapasowa to jeden plik: obie bazy danych, przesłane pliki i manifest z rozmiarem i sumą kontrolną każdego pliku. Robiona w trakcie działania, bez zatrzymywania czegokolwiek.'
MESSAGES['A restore is waiting: the backup of %(when)s (LLeMbas %(version)s). It is put in place when the service restarts; the data it replaces is kept in a pre-restore folder.'] = 'Czeka przywrócenie: kopia z %(when)s (LLeMbas %(version)s). Zostanie użyta przy ponownym uruchomieniu usługi; dane, które zastąpi, zostaną w folderze pre-restore.'
MESSAGES['Also bring memories across'] = 'Przenieś też wspomnienia'
MESSAGES["An administrator's export; a memory export is imported under Settings → Memory."] = 'Eksport administracji; eksport pamięci importuje się w Ustawienia → Pamięć.'
MESSAGES['And the newest of each of the last this many weeks. Both 0 keeps every backup.'] = 'I najnowszą z każdego z ostatnich tylu tygodni. Obie 0 zachowują każdą kopię.'
MESSAGES['Back to Import'] = 'Wróć do importu'
MESSAGES['Back up every day'] = 'Rób kopię codziennie'
MESSAGES['Back up now'] = 'Zrób kopię teraz'
MESSAGES['Backed up: %(name)s'] = 'Kopia zrobiona: %(name)s'
MESSAGES['Backups'] = 'Kopie zapasowe'
MESSAGES['Backups go to <code>%(dir)s</code> (set by <code>LEMBAS_BACKUP_DIR</code>).'] = 'Kopie trafiają do <code>%(dir)s</code> (ustawia <code>LEMBAS_BACKUP_DIR</code>).'
MESSAGES['Cancel the restore'] = 'Anuluj przywracanie'
MESSAGES["Chats, attachments, connections and models are not imported from the 1.x database. Connections and models come from an administrator's export file."] = 'Czaty, załączniki, połączenia i modele nie są importowane z bazy 1.x. Połączenia i modele przychodzą z pliku eksportu administracji.'
MESSAGES['Check and stage'] = 'Sprawdź i przygotuj'
MESSAGES['Choose a backup, or upload one.'] = 'Wybierz kopię albo prześlij ją.'
MESSAGES['Custom tool'] = 'Własne narzędzie'
MESSAGES['Days to keep'] = 'Ile dni zachować'
MESSAGES['Delete this backup? It cannot be brought back.'] = 'Usunąć tę kopię? Nie da się jej odzyskać.'
MESSAGES['Deleted.'] = 'Usunięto.'
MESSAGES['Document'] = 'Dokument'
MESSAGES['Every 1.x account, a folder each'] = 'Każde konto 1.x, każde we własnym folderze'
MESSAGES['Export file'] = 'Plik eksportu'
MESSAGES['From an export file'] = 'Z pliku eksportu'
MESSAGES['From the 1.x database'] = 'Z bazy 1.x'
MESSAGES['Image workflow'] = 'Przepływ obrazów'
MESSAGES['Import the file'] = 'Importuj plik'
MESSAGES['Import the library'] = 'Importuj bibliotekę'
MESSAGES['Imported skills are files, not live skills yet: move one into <code>/skills/</code> or your own <code>skills/</code> folder to use it.'] = 'Zaimportowane umiejętności to na razie pliki, nie aktywne umiejętności: przenieś jedną do <code>/skills/</code> albo do swojego folderu <code>skills/</code>, aby jej użyć.'
MESSAGES["In the server's time."] = 'W czasie serwera.'
MESSAGES['Into the 2.0 account with the same email address only, as memories rather than files.'] = 'Tylko do konta 2.0 z tym samym adresem e-mail, jako wspomnienia, a nie pliki.'
MESSAGES['It failed: %(error)s'] = 'Nie udało się: %(error)s'
MESSAGES['Its passphrase (optional)'] = 'Jej hasło (opcjonalnie)'
MESSAGES['Key'] = 'Klucz'
MESSAGES['Keys to enter again'] = 'Klucze do ponownego wpisania'
MESSAGES['LLeMbas 2.0 started on a new database. What you want to keep from 1.x comes across here, by hand: the library from the old database, and the connections, models and services from an export file made on 1.7.'] = 'LLeMbas 2.0 zaczął z nową bazą danych. To, co chcesz zachować z 1.x, przenosisz tutaj ręcznie: bibliotekę ze starej bazy oraz połączenia, modele i usługi z pliku eksportu zrobionego w 1.7.'
MESSAGES['Last run: %(day)s.'] = 'Ostatnio: %(day)s.'
MESSAGES['MCP server'] = 'Serwer MCP'
MESSAGES['None yet.'] = 'Jeszcze żadnych.'
MESSAGES['None: upload one instead'] = 'Żadna: prześlij jedną'
MESSAGES['Note'] = 'Notatka'
MESSAGES['Notes, reports, skills and knowledge from <code>lembas.db.old</code> become files in the home folder of the person you choose, under <code>Imported/</code>, private to them. The old file is only read. Running it again skips what is already there.'] = 'Notatki, raporty, umiejętności i wiedza z <code>lembas.db.old</code> stają się plikami w folderze domowym wybranej osoby, w <code>Imported/</code>, prywatnymi dla niej. Stary plik jest tylko czytany. Ponowne uruchomienie pomija to, co już jest.'
MESSAGES['Only the library of (optional)'] = 'Tylko biblioteka konta (opcjonalnie)'
MESSAGES['Or a backup file'] = 'Albo plik kopii'
MESSAGES['Passphrase'] = 'Hasło'
MESSAGES['Passphrase for the secret key'] = 'Hasło do tajnego klucza'
MESSAGES['Passphrase for the secret key (optional)'] = 'Hasło do tajnego klucza (opcjonalnie)'
MESSAGES['Report'] = 'Raport'
MESSAGES['Schedule'] = 'Harmonogram'
MESSAGES['Scheduled backups carry the secret key under this passphrase. Empty leaves it out. Keep the passphrase somewhere other than this server.'] = 'Zaplanowane kopie zawierają tajny klucz pod tym hasłem. Puste go pomija. Przechowuj hasło gdzie indziej niż na tym serwerze.'
MESSAGES['Skill'] = 'Umiejętność'
MESSAGES['Stage this backup? At the next restart it replaces everything here.'] = 'Przygotować tę kopię? Przy następnym uruchomieniu zastąpi wszystko tutaj.'
MESSAGES['That account is not here.'] = 'Tego konta tu nie ma.'
MESSAGES['That backup is format version %(theirs)s; this server reads version %(ours)s.'] = 'Ta kopia ma wersję formatu %(theirs)s; ten serwer czyta wersję %(ours)s.'
MESSAGES['That backup is from LLeMbas %(theirs)s; only a backup from %(major)s.x can be restored here.'] = 'Ta kopia pochodzi z LLeMbas %(theirs)s; przywrócić tu można tylko kopię z %(major)s.x.'
MESSAGES['That backup is not there any more.'] = 'Tej kopii już nie ma.'
MESSAGES['That file carries no encrypted keys.'] = 'Ten plik nie zawiera zaszyfrowanych kluczy.'
MESSAGES['That file is not a LLeMbas 1.x database.'] = 'Ten plik nie jest bazą danych LLeMbas 1.x.'
MESSAGES['That file is not a LLeMbas backup.'] = 'Ten plik nie jest kopią zapasową LLeMbas.'
MESSAGES["That file is too large to be an administrator's export."] = 'Ten plik jest za duży jak na eksport administracji.'
MESSAGES["That is not an administrator's export; memories are imported under Settings."] = 'To nie jest eksport administracji; wspomnienia importuje się w Ustawieniach.'
MESSAGES['The 1.x database could not be read: %(error)s'] = 'Nie udało się odczytać bazy 1.x: %(error)s'
MESSAGES['The 1.x database has no account %(email)s.'] = 'Baza 1.x nie ma konta %(email)s.'
MESSAGES["The backup carries its secret key, but no passphrase was given: stored keys will open only if this instance's secret key is the one the backup was taken under."] = 'Kopia zawiera swój tajny klucz, ale nie podano hasła: zapisane klucze otworzą się tylko wtedy, gdy ta instancja ma ten sam tajny klucz, pod którym zrobiono kopię.'
MESSAGES["The backup does not carry its secret key: stored keys will open only if this instance's secret key is the one the backup was taken under."] = 'Kopia nie zawiera swojego tajnego klucza: zapisane klucze otworzą się tylko wtedy, gdy ta instancja ma ten sam tajny klucz, pod którym zrobiono kopię.'
MESSAGES['The backup failed: %(error)s'] = 'Kopia się nie udała: %(error)s'
MESSAGES['The backup has no database in it.'] = 'W kopii nie ma bazy danych.'
MESSAGES['The backup holds a file its manifest does not name: %(name)s'] = 'Kopia zawiera plik, którego jej manifest nie wymienia: %(name)s'
MESSAGES['The backup is checked and staged. It is put in place when the service restarts.'] = 'Kopia jest sprawdzona i przygotowana. Zostanie użyta przy ponownym uruchomieniu usługi.'
MESSAGES["The backup is checked first: its manifest, every file's checksum, both databases' integrity, and that it is from this major version. Then it waits until the service restarts, and the data it replaces is moved aside, not deleted."] = 'Kopia jest najpierw sprawdzana: manifest, suma kontrolna każdego pliku, integralność obu baz i to, czy pochodzi z tej wersji głównej. Potem czeka na ponowne uruchomienie usługi, a dane, które zastępuje, są odkładane na bok, nie usuwane.'
MESSAGES['The backup is missing files its manifest names: %(names)s'] = 'W kopii brakuje plików, które wymienia jej manifest: %(names)s'
MESSAGES["The backup's manifest is damaged."] = 'Manifest kopii jest uszkodzony.'
MESSAGES['The database in the backup is not a 2.x database.'] = 'Baza danych w kopii nie jest bazą 2.x.'
MESSAGES['The file 1.7 writes under Admin → Updates → Export the configuration: connections and their models, data groups, speech, web search, image generation, custom tools and MCP servers. Anything 2.0 has no place for is listed, with the reason.'] = 'Plik, który 1.7 zapisuje w Administracja → Aktualizacje → Eksportuj konfigurację: połączenia i ich modele, grupy danych, mowa, wyszukiwanie w sieci, generowanie obrazów, własne narzędzia i serwery MCP. To, na co 2.0 nie ma miejsca, jest wymienione wraz z powodem.'
MESSAGES['The newest backup of each of the last this many days.'] = 'Najnowszą kopię z każdego z ostatnich tylu dni.'
MESSAGES["The one chosen at export, if the file's keys were encrypted. Without one, the keys were left out and are listed to be entered again."] = 'To wybrane przy eksporcie, jeśli klucze w pliku zostały zaszyfrowane. Bez niego klucze pominięto i są wymienione do ponownego wpisania.'
MESSAGES['The staged restore is cancelled.'] = 'Przygotowane przywracanie jest anulowane.'
MESSAGES['The time must be HH:MM, for example 03:00.'] = 'Czas musi mieć postać GG:MM, na przykład 03:00.'
MESSAGES['There is no 1.x database here (lembas.db.old) to import from.'] = 'Nie ma tu bazy 1.x (lembas.db.old), z której można by importować.'
MESSAGES['There is no <code>lembas.db.old</code> in the data directory. The update to 2.0 leaves the 1.x database there under that name; a new installation has none.'] = 'W katalogu danych nie ma <code>lembas.db.old</code>. Aktualizacja do 2.0 zostawia tam bazę 1.x pod tą nazwą; nowa instalacja jej nie ma.'
MESSAGES["They go into this person's organisation, and only this person can see them until they share them."] = 'Trafiają do organizacji tej osoby i widzi je tylko ona, dopóki ich nie udostępni.'
MESSAGES['This backup is zstd-compressed and the zstandard module is not installed here.'] = 'Ta kopia jest skompresowana zstd, a moduł zstandard nie jest tu zainstalowany.'
MESSAGES["This file's keys are encrypted: enter the passphrase it was exported with."] = 'Klucze w tym pliku są zaszyfrowane: wpisz hasło, z którym go wyeksportowano.'
MESSAGES['This instance runs on a temporary secret key, so no backup carries one.'] = 'Ta instancja działa na tymczasowym tajnym kluczu, więc żadna kopia go nie zawiera.'
MESSAGES['Weeks to keep'] = 'Ile tygodni zachować'
MESSAGES["When the backup carries its secret key, the stored keys are re-encrypted for this instance. Without it, they open only if this instance's secret key is the one the backup was taken under."] = 'Gdy kopia zawiera swój tajny klucz, zapisane klucze są ponownie szyfrowane dla tej instancji. Bez niego otworzą się tylko wtedy, gdy ta instancja ma ten sam tajny klucz, pod którym zrobiono kopię.'
MESSAGES['Whose files they become'] = 'Czyje będą te pliki'
MESSAGES["With more than one account, each one's files go into a folder named after it."] = 'Przy kilku kontach pliki każdego trafiają do folderu nazwanego jego imieniem.'
MESSAGES["With one, the secret key goes into the backup, encrypted, and a restore on another machine can read the stored keys. Empty uses the schedule's passphrase, if one is set."] = 'Z nim tajny klucz trafia zaszyfrowany do kopii, a przywrócenie na innej maszynie odczyta zapisane klucze. Puste używa hasła harmonogramu, jeśli jest ustawione.'
MESSAGES['Worth knowing'] = 'Warto wiedzieć'
MESSAGES['Wrong passphrase for the secret key in this backup.'] = 'Złe hasło do tajnego klucza w tej kopii.'
MESSAGES["Wrong passphrase, or the file's encryption is damaged."] = 'Złe hasło albo szyfrowanie pliku jest uszkodzone.'
MESSAGES['a connection with the provider name %(provider)s is already here'] = 'połączenie z nazwą dostawcy %(provider)s już tu jest'
MESSAGES['a data group of that name is already here'] = 'grupa danych o tej nazwie już tu jest'
MESSAGES['already here'] = 'już tu jest'
MESSAGES['already imported'] = 'już zaimportowano'
MESSAGES['as %(type)s'] = 'jako %(type)s'
MESSAGES['capabilities as set by hand'] = 'możliwości ustawione ręcznie'
MESSAGES['it could not be saved: %(error)s'] = 'nie udało się zapisać: %(error)s'
MESSAGES['it failed in 1.x'] = 'nie udało się w 1.x'
MESSAGES['it has no model id'] = 'nie ma ID modelu'
MESSAGES['it has no name'] = 'nie ma nazwy'
MESSAGES['it has no name or no http(s) address'] = 'nie ma nazwy ani adresu http(s)'
MESSAGES['its connection was not imported'] = 'jego połączenia nie zaimportowano'
MESSAGES["its name cannot be a skill's name"] = 'jej nazwa nie może być nazwą umiejętności'
MESSAGES['its prices were credits, which 2.0 does not have'] = 'jego ceny były w kredytach, których 2.0 nie ma'
MESSAGES['neither the original file nor any extracted text is left'] = 'nie został ani oryginalny plik, ani wyodrębniony tekst'
MESSAGES['no account with that email address here (%(count)s memories)'] = 'nie ma tu konta z tym adresem e-mail (%(count)s wspomnień)'
MESSAGES['no place here for: %(keys)s'] = 'nie ma tu miejsca na: %(keys)s'
MESSAGES['not a server this release can use'] = 'to nie serwer, którego ta wersja może użyć'
MESSAGES['not a tool this release can use'] = 'to nie narzędzie, którego ta wersja może użyć'
MESSAGES['not a workflow this release can use'] = 'to nie przepływ, którego ta wersja może użyć'
MESSAGES["the default group is this instance's own"] = 'grupa domyślna jest własną grupą tej instancji'
MESSAGES['this release does not know what that is'] = 'ta wersja nie wie, co to jest'
MESSAGES['this release has no such settings'] = 'ta wersja nie ma takich ustawień'
MESSAGES['unknown kind %(kind)s'] = 'nieznany rodzaj %(kind)s'
MESSAGES['user groups not here: %(names)s'] = 'grupy użytkowników, których tu nie ma: %(names)s'
MESSAGES['with %(count)s earlier versions'] = 'z %(count)s wcześniejszymi wersjami'
# --- 2.0: files, memory and money in place of the library and credits ---------
MESSAGES["Its models read only this group's memories, and a chat started on one of them stays in it. Moving a connection does not move any data: it starts reading the other group."] = 'Jego modele czytają tylko pamięć tej grupy, a czat rozpoczęty na jednym z nich w niej pozostaje. Przeniesienie połączenia nie przenosi żadnych danych: zaczyna ono czytać drugą grupę.'
MESSAGES["A subagent cannot ask anybody anything, so nothing in its chat can stop for approval. It therefore gets only what this chat could already do <em>without</em> asking: it reads and searches files and the web, and the general kind writes what the chat may write. It cannot send subagents of its own; it can message the main agent, and be messaged, while it works. <strong>%(mode)s</strong> is not inherited: a subagent's task text can have come from a page it read."] = 'Podagent nie może nikogo o nic pytać, więc nic w jego czacie nie może zatrzymać się na zgodę. Dostaje zatem tylko to, co ten czat już mógł <em>bez</em> pytania: czyta i wyszukuje w plikach i w sieci, a rodzaj general pisze to, co czat może pisać. Nie może wysyłać własnych podagentów; w trakcie pracy może pisać do głównego agenta i odbierać od niego wiadomości. Tryb <strong>%(mode)s</strong> nie jest dziedziczony: tekst zadania podagenta mógł pochodzić ze strony, którą przeczytał.'
MESSAGES["A data group keeps one provider's models away from the data another provider's models have been given. Every connection is in one group. Its models read only that group's memories and personalities, and a chat stays in the group it was started in."] = 'Grupa danych odgradza modele jednego dostawcy od danych, które otrzymały modele innego. Każde połączenie należy do jednej grupy. Jego modele czytają tylko pamięć i osobowości tej grupy, a czat pozostaje w grupie, w której został rozpoczęty.'
MESSAGES['Prices'] = 'Ceny'
MESSAGES['API only switches off chats, agent chats, scheduled tasks and the MCP server; the API, device sign-in, Settings and Admin keep working.'] = 'Tylko API wyłącza czaty, czaty agentów, zaplanowane zadania i serwer MCP; API, logowanie urządzeń, Ustawienia i Administracja działają dalej.'
MESSAGES['Several tools can be called in one round, so this is not a count of tools. Leave room for at least two: <code>search</code> finds a passage and <code>read</code> reads the file around it, so a ceiling of one leaves files searchable and not readable. <code>0</code> means no ceiling, which is how an agent chat already works — those are bounded under <a href="/admin/agents">Agents</a> by time and tokens instead.'] = 'W jednej rundzie można wywołać kilka narzędzi, więc to nie jest liczba narzędzi. Należy zostawić miejsce na co najmniej dwie: <code>search</code> znajduje fragment, a <code>read</code> czyta plik wokół niego, więc limit jeden pozwala pliki przeszukiwać, ale nie czytać. <code>0</code> oznacza brak limitu, tak jak już działa czat agenta — ten jest ograniczony w <a href="/admin/agents">Agentach</a> czasem i tokenami.'
MESSAGES['A temporary chat is not listed in the sidebar, may read files and memories but cannot change anything — no files, memories, skills or schedules — and is deleted when its time is up. Keep this chat turns one into an ordinary chat.'] = 'Czat tymczasowy nie jest wyświetlany na pasku bocznym, może czytać pliki i pamięć, ale niczego nie może zmienić — żadnych plików, pamięci, umiejętności ani harmonogramów — i jest usuwany, gdy minie jego czas. „Zachowaj ten czat” zamienia go w zwykły czat.'
MESSAGES['%d %B %Y'] = '%d %B %Y'
MESSAGES["What a reply on this model costs, in %(currency)s. Per million tokens, except per reply. Each reply's cost is worked out when it is written and kept with it, so a new price does not change old replies. Leave everything empty to make it free — a local model, say."] = 'Ile kosztuje odpowiedź tego modelu, w %(currency)s. Za milion tokenów, poza ceną za odpowiedź. Koszt każdej odpowiedzi jest liczony, gdy zostaje zapisana, i przechowywany razem z nią, więc nowa cena nie zmienia starych odpowiedzi. Zostaw wszystko puste, aby model był darmowy — na przykład lokalny.'
MESSAGES['Delete %(email)s? Their chats and folders go with them.'] = 'Usunąć %(email)s? Czaty i foldery tego konta zostaną usunięte razem z nim.'
MESSAGES['Their chats and folders go too.'] = 'Czaty i foldery tego konta też zostaną usunięte.'
MESSAGES['Tools, skills, prompt, sampling'] = 'Narzędzia, umiejętności, prompt, próbkowanie'
MESSAGES['Not listed in the sidebar. It may read your files but saves nothing, and is deleted %(after)s.'] = 'Nie jest wyświetlany na pasku bocznym. Może czytać pliki, ale niczego nie zapisuje i zostanie usunięty %(after)s.'
MESSAGES['This instance serves the API only; chats and scheduled tasks are switched off.'] = 'Ta instancja udostępnia tylko API; czaty i zaplanowane zadania są wyłączone.'
MESSAGES['Short facts, shown to every model you talk to on every turn — so they are few and short on purpose. Anything longer belongs in a file. Nothing here is shared with anyone else, ever.'] = 'Krótkie fakty pokazywane w każdej turze każdemu modelowi, z którym toczy się rozmowa — dlatego celowo jest ich mało i są krótkie. Wszystko dłuższe należy do pliku. Nic stąd nigdy nie jest nikomu udostępniane.'
MESSAGES['The LLeMbas CLI on your machines, signed in as you. Each uses your models, your memory and your usage, and an agent chat here runs on one of them — under its own limits — while it is linked.'] = 'LLeMbas CLI na komputerach zalogowanych na to konto. Każdy korzysta z dostępnych modeli, pamięci i limitu zużycia tego konta, a czat agenta tutaj działa na jednym z nich — w jego własnych granicach — dopóki jest połączony.'
MESSAGES["A model reads only the memories of the data group its connection is in, and a chat stays in the group it was started in. Two providers in different groups never see each other's."] = 'Model czyta tylko pamięć grupy danych, w której jest jego połączenie, a czat pozostaje w grupie, w której został rozpoczęty. Dwaj dostawcy w różnych grupach nigdy nie widzą wzajemnie swoich danych.'
MESSAGES['Both of the above, and your schedules. Kept: your account, password, settings, groups, usage, and your files, which you delete from the file tree.'] = 'Oba powyższe, a także harmonogramy. Pozostają: konto, hasło, ustawienia, grupy, zużycie i pliki, które usuwa się w drzewie plików.'
MESSAGES['Read and write your memory'] = 'Czytaj i pisz pamięć'
MESSAGES['Keep memories and skills of their own.'] = 'Prowadzenie własnych wspomnień i umiejętności.'
MESSAGES['Keep memories and skills of your own.'] = 'Prowadzenie własnych wspomnień i umiejętności.'
MESSAGES['Working with files'] = 'Praca z plikami'
MESSAGES['Running Python'] = 'Uruchamianie Pythona'
MESSAGES['Recalling earlier results'] = 'Przywoływanie wcześniejszych wyników'
# --- Pyodide by download, apps beside devices (2.0) ---
MESSAGES['Pyodide %(version)s'] = 'Pyodide %(version)s'
MESSAGES['Downloading Pyodide'] = 'Pobieranie Pyodide'
MESSAGES['Downloading: %(done)s of %(total)s'] = 'Pobieranie: %(done)s z %(total)s'
MESSAGES['On this server: %(count)s files, %(size)s, each checked against its pinned SHA-256.'] = 'Na tym serwerze: %(count)s plików, %(size)s, każdy sprawdzony według przypiętego SHA-256.'
MESSAGES["Not on this server. Downloading fetches %(count)s files (%(size)s) once, from the Pyodide release's own address, and refuses them unless each matches the SHA-256 pinned in this version of LLeMbas. Nothing is loaded from anywhere else afterwards."] = 'Nie ma go na tym serwerze. Pobranie jednorazowo ściąga %(count)s plików (%(size)s) z własnego adresu wydania Pyodide i odrzuca je, jeśli którykolwiek nie zgadza się z SHA-256 przypiętym w tej wersji LLeMbas. Potem nic nie jest wczytywane skądinąd.'
MESSAGES['The last download was refused: %(why)s'] = 'Ostatnie pobieranie zostało odrzucone: %(why)s'
MESSAGES['Remove Pyodide?'] = 'Usunąć Pyodide?'
MESSAGES['The python tool is switched off, and its files are deleted from this server. It can be downloaded again.'] = 'Narzędzie python zostanie wyłączone, a jego pliki usunięte z tego serwera. Można je pobrać ponownie.'
MESSAGES['Download Pyodide'] = 'Pobierz Pyodide'
MESSAGES['Pyodide is not on this server yet, so there is nothing to switch on.'] = 'Pyodide nie ma jeszcze na tym serwerze, więc nie ma czego włączyć.'
MESSAGES['app'] = 'aplikacja'
MESSAGES['Its agent may'] = 'Jego agent może'
MESSAGES['Apps'] = 'Aplikacje'
MESSAGES['Sign this app out?'] = 'Wylogować tę aplikację?'
MESSAGES['Pyodide is already on this server.'] = 'Pyodide jest już na tym serwerze.'
MESSAGES['Downloading Pyodide.'] = 'Trwa pobieranie Pyodide.'
MESSAGES['There is no Pyodide on this server to remove.'] = 'Na tym serwerze nie ma Pyodide do usunięcia.'
MESSAGES['Pyodide removed, and the python tool switched off.'] = 'Pyodide usunięte, a narzędzie python wyłączone.'
MESSAGES['The download was answered with %(status)s.'] = 'Pobieranie otrzymało odpowiedź %(status)s.'
MESSAGES['%(name)s is larger than its pinned size.'] = 'Plik %(name)s jest większy niż jego przypięty rozmiar.'
MESSAGES['%(name)s is not its pinned size.'] = 'Plik %(name)s nie ma swojego przypiętego rozmiaru.'
MESSAGES['%(name)s does not match its pinned SHA-256.'] = 'Plik %(name)s nie zgadza się ze swoim przypiętym SHA-256.'
MESSAGES['The download failed: %(why)s'] = 'Pobieranie nie powiodło się: %(why)s'
MESSAGES['LLeMbas %(label)s, a new major version, is out. It is not offered here: moving to a new major version is done by hand.'] = 'Ukazał się LLeMbas %(label)s, nowa wersja główna. Nie jest tu oferowana: przejście na nową wersję główną odbywa się ręcznie.'
MESSAGES['The update helper on this host was installed by an older release and does not keep to one major version: it would install a new major version as soon as one is out. Re-run the installer with <code>INSTALL_UPDATE_HELPER=1</code> to replace it.'] = 'Pomocnik aktualizacji na tym hoście został zainstalowany przez starsze wydanie i nie trzyma się jednej wersji głównej: zainstalowałby nową wersję główną, gdy tylko się ukaże. Uruchom ponownie instalator z <code>INSTALL_UPDATE_HELPER=1</code>, aby go zastąpić.'
MESSAGES['The update helper on this host would install %(label)s, a new major version. Re-run the installer with INSTALL_UPDATE_HELPER=1 to replace it; nothing was requested.'] = 'Pomocnik aktualizacji na tym hoście zainstalowałby %(label)s, nową wersję główną. Uruchom ponownie instalator z INSTALL_UPDATE_HELPER=1, aby go zastąpić; o nic nie poproszono.'

# The explorer in the whole window, new files, and Run (2.0.0-beta.2).
MESSAGES['A file needs a name without a slash.'] = 'Plik potrzebuje nazwy bez ukośnika.'
MESSAGES['Back to the current one'] = 'Wróć do bieżącej'
MESSAGES['Back to your files'] = 'Wróć do swoich plików'
MESSAGES['Failed after %(s)s s'] = 'Niepowodzenie po %(s)s s'
MESSAGES['Finished in %(s)s s'] = 'Gotowe w %(s)s s'
MESSAGES['Home'] = 'Start'
MESSAGES['Make a file or a folder above, or drop files here to upload them.'] = 'Utwórz plik lub folder powyżej albo upuść tu pliki, aby je przesłać.'
MESSAGES['New file'] = 'Nowy plik'
MESSAGES['Run'] = 'Uruchom'
MESSAGES['Run %(name)s with Python in this browser'] = 'Uruchom %(name)s w Pythonie w tej przeglądarce'
MESSAGES['Run with Python (Pyodide), in this browser'] = 'Uruchom w Pythonie (Pyodide), w tej przeglądarce'
MESSAGES['Running…'] = 'Działa…'
MESSAGES['Starting Python… (the first run downloads it)'] = 'Uruchamianie Pythona… (pierwsze uruchomienie go pobiera)'
MESSAGES['Stopped'] = 'Zatrzymano'
MESSAGES['There is already something called %(name)s here.'] = 'Coś o nazwie %(name)s już tu jest.'
MESSAGES['What should the file be called? With its extension, such as notes.md.'] = 'Jak ma się nazywać plik? Z rozszerzeniem, na przykład notes.md.'
MESSAGES['folder'] = 'folder'

# One way to say what an action did, and confirmations (2.0.0-beta.3).
MESSAGES['Not saved'] = 'Nie zapisano'
MESSAGES['Remove the uploaded logo and show the LLeMbas mark again?'] = 'Usunąć przesłane logo i znów pokazywać znak LLeMbas?'
MESSAGES['Remove this model’s image? It gets its generated badge again.'] = 'Usunąć obraz tego modelu? Wróci do wygenerowanej odznaki.'

# Teams: subagents that work together (2.0.0-beta.5, harness spec 3.2.0).
MESSAGES['Stop %(name)s'] = 'Zatrzymaj %(name)s'
MESSAGES['Stop %(name)s and the members under it? They leave the team.'] = 'Zatrzymać %(name)s i członków pod nim? Opuszczą zespół.'
MESSAGES['Room'] = 'Pokój'
MESSAGES['report'] = 'raport'
MESSAGES['Nothing has been said in the room yet.'] = 'W pokoju nikt jeszcze nic nie powiedział.'
MESSAGES['That member is not on the team.'] = 'Tego członka nie ma w zespole.'
MESSAGES["You may not change the team's size."] = 'Brak uprawnień do zmiany wielkości zespołu.'
MESSAGES['Team size for new chats saved.'] = 'Wielkość zespołu dla nowych czatów zapisana.'
MESSAGES['working'] = 'pracuje'
# The activity panel: context, outputs, background tasks and the team's room.
MESSAGES['Outputs'] = 'Wyniki'
MESSAGES['No files written in this chat yet.'] = 'W tym czacie nie zapisano jeszcze żadnego pliku.'
MESSAGES['Background tasks'] = 'Zadania w tle'
MESSAGES['Not measured.'] = 'Nie zmierzono.'
MESSAGES['%(percent)s%% used'] = 'Użyto: %(percent)s%%'
MESSAGES['%(tokens)s tokens'] = 'Tokeny: %(tokens)s'
MESSAGES['window unknown'] = 'okno nieznane'
MESSAGES['%(percent)s%% of the context window used'] = 'Użyto %(percent)s%% okna kontekstu'
MESSAGES['Counted by the model at the last reply; the categories are estimated.'] = 'Policzone przez model przy ostatniej odpowiedzi; kategorie są szacunkowe.'
MESSAGES['Estimated: no reply has been counted yet.'] = 'Szacunek: żadna odpowiedź nie została jeszcze policzona.'
MESSAGES['%(n)s tools offered.'] = 'Oferowane narzędzia: %(n)s.'
MESSAGES['Activity'] = 'Aktywność'
MESSAGES['Close the activity panel'] = 'Zamknij panel aktywności'
MESSAGES['Loading…'] = 'Wczytywanie…'
MESSAGES['%(steps)s steps, %(tools)s tools'] = 'Kroki: %(steps)s, narzędzia: %(tools)s'
MESSAGES['Open its conversation'] = 'Otwórz jego rozmowę'
MESSAGES["Nothing runs in the background. Subagents, commands and a team's members show here while they work."] = 'W tle nic nie działa. Podagenci, polecenia i członkowie zespołu pojawiają się tu, gdy pracują.'
MESSAGES['Nothing running.'] = 'Nic nie działa.'
MESSAGES['Team: %(size)s of %(max)s agents'] = 'Zespół: %(size)s z %(max)s agentów'
MESSAGES['Show %(n)s more'] = 'Pokaż jeszcze %(n)s'
MESSAGES['%(n)s finished'] = 'Zakończone: %(n)s'
MESSAGES['team member'] = 'członek zespołu'
MESSAGES['Open the activity panel'] = 'Otwórz panel aktywności'
MESSAGES['Context, outputs, background tasks and the plan'] = 'Kontekst, wyniki, zadania w tle i plan'
MESSAGES['That agent is not here.'] = 'Tego agenta tu nie ma.'
MESSAGES['That agent is not running.'] = 'Ten agent nie działa.'
MESSAGES['queued'] = 'w kolejce'
MESSAGES['waiting'] = 'czeka'
MESSAGES['%(n)s queued'] = 'W kolejce: %(n)s'
MESSAGES['%(n)s waiting'] = 'Czeka: %(n)s'
MESSAGES['Messages'] = 'Wiadomości'
MESSAGES['Memory and personal'] = 'Pamięć i dane osobiste'
MESSAGES['Instruction files'] = 'Pliki z instrukcjami'
MESSAGES['MCP tools'] = 'Narzędzia MCP'
MESSAGES['Since the last reply'] = 'Od ostatniej odpowiedzi'
MESSAGES['Compaction buffer'] = 'Rezerwa na kompakcję'
MESSAGES['Free space'] = 'Wolne miejsce'

# Effort levels and the thinking switch, requests at once (2.0.0-beta.5, harness spec 3.2.0).
MESSAGES['Can switch thinking off'] = 'Potrafi wyłączyć rozumowanie'
MESSAGES['Tick this when the model\'s server turns thinking off for a request that sends <span class="mono">chat_template_kwargs.enable_thinking: false</span> — Qwen3 and Nemotron 3 models on llama.cpp, vLLM or SGLang. A chat then offers <em>off</em>, which sends exactly that and no effort. Without it there is no off: sending no effort leaves such a model thinking at its server\'s default.'] = 'Zaznacz, gdy serwer modelu wyłącza rozumowanie dla żądania, które wysyła <span class="mono">chat_template_kwargs.enable_thinking: false</span> — modele Qwen3 i Nemotron 3 na llama.cpp, vLLM lub SGLang. Czat oferuje wtedy <em>wył.</em>, które wysyła dokładnie to i żadnego poziomu. Bez tego nie ma wyłączenia: bez wysłanego poziomu taki model rozumuje według domyślnego ustawienia swojego serwera.'
MESSAGES['Not set — medium where offered, else the first effort'] = 'Nieustawione — medium, gdzie jest dostępny, w przeciwnym razie pierwszy poziom'
MESSAGES['off — thinking switched off'] = 'wył. — rozumowanie wyłączone'
MESSAGES["default — the model's own"] = 'domyślna — własne ustawienie modelu'
MESSAGES['Sent two ways at once, because there is no one field that works: OpenAI and vLLM read <span class="mono">reasoning_effort</span>, while llama.cpp drops it silently and reads only <span class="mono">chat_template_kwargs</span> — which is the route by which it reaches gpt-oss. Both go out on every chat with a model marked <strong>Reasoning</strong>: not set here, a chat starts at medium where the model takes it, else at its first effort. <em>Off</em> sends only <span class="mono">enable_thinking: false</span>, and a model not marked <strong>Reasoning</strong> is sent no effort at all.'] = 'Wysyłane na dwa sposoby naraz, bo nie ma jednego pola, które działa: OpenAI i vLLM czytają <span class="mono">reasoning_effort</span>, a llama.cpp po cichu je pomija i czyta tylko <span class="mono">chat_template_kwargs</span> — tą drogą dociera to do gpt-oss. Oba są wysyłane w każdym czacie z modelem oznaczonym jako <strong>Reasoning</strong>: jeśli nic tu nie ustawiono, czat zaczyna od medium, gdzie model go przyjmuje, a w przeciwnym razie od jego pierwszego poziomu. <em>Wył.</em> wysyła tylko <span class="mono">enable_thinking: false</span>, a model bez oznaczenia <strong>Reasoning</strong> nie dostaje żadnego poziomu.'
MESSAGES['Requests at once'] = 'Żądania naraz'
MESSAGES["How many requests the model's server answers at the same time — llama.cpp's slots, a vLLM batch. Empty is no limit, right for a hosted API. At 1 the model cannot be its own subagent, because the subagent would take the only slot and push out the conversation the server has cached, so the waiting reply would have to read it all again. Other models can still be its subagents."] = 'Ile żądań serwer modelu obsługuje jednocześnie — sloty llama.cpp, partia vLLM. Puste oznacza brak limitu, właściwy dla hostowanego API. Przy 1 model nie może być własnym podagentem, bo podagent zająłby jedyny slot i wypchnął z niego rozmowę zapisaną w pamięci podręcznej serwera, więc czekająca odpowiedź musiałaby wczytać ją całą od nowa. Inne modele nadal mogą być jego podagentami.'
MESSAGES['Think before answering'] = 'Rozumuj przed odpowiedzią'
MESSAGES['thinking off'] = 'rozumowanie wyłączone'
MESSAGES["This model offers no choice of effort. An administrator sets what it takes on the model's page."] = 'Ten model nie oferuje wyboru poziomu rozumowania. To, co przyjmuje, ustawia administrator na stronie modelu.'
MESSAGES['Effort is %(level)s. /effort %(levels)s.'] = 'Poziom rozumowania: %(level)s. /effort %(levels)s.'
MESSAGES['“%(level)s” is not a level this model offers. Try %(levels)s.'] = '„%(level)s” to nie poziom, który ten model oferuje. Spróbuj %(levels)s.'
MESSAGES['Thinking switched off.'] = 'Rozumowanie wyłączone.'
MESSAGES['Models for scheduled work'] = 'Modele do zaplanowanej pracy'
MESSAGES["A run takes its schedule's own model when it is free, else the first free one of these, in this order. A model is free when it is hosted, when it has a slot nobody is using, or — on a server that holds one model at a time — when nothing is being answered there. When none is free, the run waits and tries again. People can untick any of these for their own runs."] = 'Przebieg używa własnego modelu swojego harmonogramu, gdy jest wolny, a w przeciwnym razie pierwszego wolnego z tych, w tej kolejności. Model jest wolny, gdy jest hostowany, gdy ma slot, którego nikt nie używa, albo — na serwerze trzymającym jeden model naraz — gdy nic tam akurat nie odpowiada. Gdy żaden nie jest wolny, przebieg czeka i próbuje ponownie. Każdy może odznaczyć dowolne z nich dla własnych przebiegów.'
MESSAGES['one model at a time'] = 'jeden model naraz'
MESSAGES['%(n)s at once'] = '%(n)s naraz'
MESSAGES['no stated limit'] = 'bez podanego limitu'
MESSAGES['Order'] = 'Kolejność'
MESSAGES['Tick the models scheduled work may use and number them in the order they are tried. With none ticked, a run uses its own model only.'] = 'Zaznacz modele, których może używać zaplanowana praca, i ponumeruj je w kolejności, w jakiej są próbowane. Gdy żaden nie jest zaznaczony, przebieg używa tylko własnego modelu.'
MESSAGES['There are no chat models yet.'] = 'Nie ma jeszcze modeli czatu.'
MESSAGES['History'] = 'Historia'
MESSAGES["Keep each run's record for"] = 'Przechowuj zapis każdego przebiegu przez'
MESSAGES["Days. Older runs are forgotten, and the chats of fresh runs with them; a schedule's current chat is kept."] = 'Dni. Starsze przebiegi są zapominane, a wraz z nimi czaty osobnych przebiegów; bieżący czat harmonogramu zostaje.'
MESSAGES['Or by its place in the month'] = 'Albo według miejsca w miesiącu'
MESSAGES['Not used'] = 'Nieużywane'
MESSAGES['First'] = 'Pierwszy'
MESSAGES['Second'] = 'Drugi'
MESSAGES['Third'] = 'Trzeci'
MESSAGES['Fourth'] = 'Czwarty'
MESSAGES['Fifth'] = 'Piąty'
MESSAGES['Last'] = 'Ostatni'
MESSAGES['Day'] = 'Dzień'
MESSAGES['day of the month'] = 'dzień miesiąca'
MESSAGES['The second Monday, the last Friday, the last day of the month. When set, it replaces the days and dates above.'] = 'Drugi poniedziałek, ostatni piątek, ostatni dzień miesiąca. Gdy ustawione, zastępuje dni i daty powyżej.'
MESSAGES['Show the next runs'] = 'Pokaż następne przebiegi'
MESSAGES['How it runs'] = 'Jak przebiega'
MESSAGES['The first free one of your scheduling models'] = 'Pierwszy wolny z modeli do harmonogramów'
MESSAGES['Tried first. When it is busy answering someone, the next free model runs it instead.'] = 'Próbowany jako pierwszy. Gdy akurat komuś odpowiada, przebieg wykona zamiast niego następny wolny model.'
MESSAGES['Each run'] = 'Każdy przebieg'
MESSAGES['A fresh chat is told what the previous run found.'] = 'Nowy czat dostaje to, co znalazł poprzedni przebieg.'
MESSAGES["The model's own"] = 'Domyślne modelu'
MESSAGES['Used when the model that runs it offers it.'] = 'Używane, gdy model wykonujący przebieg je oferuje.'
MESSAGES['When a run was missed'] = 'Gdy przebieg został pominięty'
MESSAGES['A run up to half its period late still runs; past that, this decides.'] = 'Przebieg spóźniony najwyżej o połowę okresu nadal się wykona; powyżej tego decyduje to ustawienie.'
MESSAGES['Still run when late by up to'] = 'Uruchom jeszcze przy opóźnieniu do'
MESSAGES['automatic'] = 'automatycznie'
MESSAGES['Minutes. Empty: half the time between runs, from 2 minutes to 2 hours.'] = 'Minuty. Puste: połowa czasu między przebiegami, od 2 minut do 2 godzin.'
MESSAGES['Tools a run may use'] = 'Narzędzia, których może używać przebieg'
MESSAGES['Nobody is there to answer a question during a run, and a run never sets up schedules of its own.'] = 'W trakcie przebiegu nikt nie odpowie na pytanie, a przebieg nigdy nie tworzy własnych harmonogramów.'
MESSAGES['Last run'] = 'Ostatni przebieg'
MESSAGES['Paused'] = 'Wstrzymany'
MESSAGES['This does not describe a time anything could run at yet.'] = 'To jeszcze nie opisuje czasu, w którym cokolwiek mogłoby się uruchomić.'
MESSAGES['%a %-d %b %Y, %H:%M'] = '%A, %-d %B %Y, %H:%M'
MESSAGES['Times are %(timezone)s.'] = 'Godziny w strefie %(timezone)s.'
MESSAGES['It has not run yet.'] = 'Jeszcze się nie uruchomił.'
MESSAGES['missed ×%(n)s'] = 'pominięte ×%(n)s'
MESSAGES['%(name)s was busy'] = '%(name)s był zajęty'
MESSAGES['tries again at %(when)s'] = 'ponowi próbę o %(when)s'
MESSAGES['Open the report'] = 'Otwórz raport'
MESSAGES['Older runs'] = 'Starsze przebiegi'
MESSAGES['%H:%M'] = '%H:%M'
MESSAGES['A run takes its own model when it is free, else the first free one of these, in this order. Untick the ones your runs should not use.'] = 'Przebieg używa własnego modelu, gdy jest wolny, a w przeciwnym razie pierwszego wolnego z tych, w tej kolejności. Odznacz te, których przebiegi tego konta nie mają używać.'
MESSAGES['Every run'] = 'Przy każdym przebiegu'
MESSAGES['A fresh chat each time'] = 'Za każdym razem nowy czat'
MESSAGES['One chat that keeps growing'] = 'Jeden czat, który rośnie'
MESSAGES['Run once when it can'] = 'Uruchom raz, gdy będzie można'
MESSAGES['Skip it'] = 'Pomiń'
MESSAGES['Earlier results'] = 'Wcześniejsze wyniki'
MESSAGES['Reading web pages'] = 'Czytanie stron internetowych'
MESSAGES['Pictures'] = 'Obrazy'
MESSAGES['Monday'] = 'poniedziałek'
MESSAGES['Tuesday'] = 'wtorek'
MESSAGES['Wednesday'] = 'środa'
MESSAGES['Thursday'] = 'czwartek'
MESSAGES['Friday'] = 'piątek'
MESSAGES['Saturday'] = 'sobota'
MESSAGES['Sunday'] = 'niedziela'
MESSAGES['Nothing new'] = 'Nic nowego'
MESSAGES['Skipped'] = 'Pominięty'
MESSAGES['Missed'] = 'Przegapiony'
MESSAGES['on time'] = 'na czas'
MESSAGES['late'] = 'z opóźnieniem'
MESSAGES['caught up'] = 'nadrobiony'
MESSAGES['run by hand'] = 'uruchomiony ręcznie'
MESSAGES['Say what you want to happen.'] = 'Napisz, co ma się wydarzyć.'
MESSAGES['That run is not available.'] = 'Ten przebieg nie jest dostępny.'
MESSAGES['A scheduled task failed 3 times in a row. Pause it?'] = 'Zaplanowane zadanie nie powiodło się 3 razy z rzędu. Wstrzymać je?'
MESSAGES['A scheduled task failed.'] = 'Zaplanowane zadanie nie powiodło się.'
MESSAGES['A scheduled task has finished.'] = 'Zaplanowane zadanie zakończyło się.'
MESSAGES['That model is not one you can use.'] = 'Tego modelu nie można używać na tym koncie.'
MESSAGES['Planning'] = 'Planowanie'

# --- 2.0.0-beta.7: Subagents (harness spec 3.3.0), the activity panel's compaction and tasks ---
MESSAGES.update(
    {
        'This model serves one request at a time: subagents need another model, on another server, named in the chat.': 'Ten model obsługuje jedno żądanie naraz: podagenci potrzebują innego modelu, na innym serwerze, nazwanego w czacie.',
        '%(tokens)s until auto-compact': '%(tokens)s do automatycznego streszczenia',
        'Automatic compaction is off.': 'Automatyczne streszczanie jest wyłączone.',
        'Tasks: %(n)s': 'Zadania: %(n)s',
        'Finished': 'Zakończone',
        '%(n)s running': 'Działa: %(n)s',
    }
)

# --- 2.0.0 Unreleased: the Subagents setting as one Min/Max range; 1 is the agent alone ---
MESSAGES.update(
    {
        'Min': 'Min',
        'Max': 'Max',
        "Counted with this chat's own agent: 1 is the agent alone, no subagents; Max 4 is the agent and up to 3 subagents, which do the work while it leads them.": 'Liczy się też własny agent czatu: 1 to sam agent, bez podagentów; Max 4 to agent i do 3 podagentów, którzy wykonują pracę, gdy on nimi kieruje.',
        "How many agents a new chat may have, counted with its own: 1 is the agent alone, no subagents; Max 4 is the agent and up to 3 subagents, working beside it while it leads them. With Min 2 or more it leads from the start. A subagent runs on the chat's own model, or on another only when you name it in the chat. Existing chats keep their own.": 'Ilu agentów może mieć nowy czat, wliczając jego własnego: 1 to sam agent, bez podagentów; Max 4 to agent i do 3 podagentów, którzy pracują obok niego, gdy on nimi kieruje. Przy Min 2 lub więcej kieruje od początku. Podagent działa na własnym modelu czatu, na innym tylko wtedy, gdy nazwiesz go w czacie. Istniejące czaty zachowują swoje ustawienie.',
        "Max agents on a run, counted with its own: 1 is the agent alone, no subagents; 4 is the agent and up to 3 subagents. Only where its model can serve more than one request at once: a run's subagents run on its model, since nobody names another.": 'Max agentów w uruchomieniu, wliczając jego własnego: 1 to sam agent, bez podagentów; 4 to agent i do 3 podagentów. Tylko gdy jego model obsługuje więcej niż jedno żądanie naraz: podagenci uruchomienia działają na jego modelu, bo nikt nie nazywa innego.',
        'Max agents in a chat': 'Max agentów w czacie',
        "Each subagent is a whole generation of its own. People choose Min and Max for a chat, counted with its own agent (1 is the agent alone, no subagents), up to this. Offered where some model can serve as a subagent: the chat's own, serving two requests at once, or another off its one-model server, named by the person in the chat. Nobody sets a subagent's model.": 'Każdy podagent to całe osobne generowanie. Ludzie wybierają Min i Max dla czatu, wliczając jego własnego agenta (1 to sam agent, bez podagentów), do tej wartości. Oferowane tam, gdzie jakiś model może służyć jako podagent: własny model czatu, jeśli obsługuje dwa żądania naraz, albo inny spoza jego jednomodelowego serwera, nazwany przez osobę w czacie. Nikt nie ustawia modelu podagenta.',
        "Min and Max are 1 to %(cap)s, counted with the chat's own agent, and Min cannot be more than Max.": 'Min i Max to od 1 do %(cap)s, wliczając własnego agenta czatu, a Min nie może być większe niż Max.',
    }
)

# Progress (harness spec 3.4.0, progress.md): the shared texts every client
# draws a reply's phase with, keyed by the spec's English with its {{fields}}.
MESSAGES.update(
    {
        'Queued': 'W kolejce',
        'Queued: {{ahead}} ahead': 'W kolejce: przed nim {{ahead}}',
        'Waiting for {{model}}: {{reason}}': 'Czekam na {{model}}: {{reason}}',
        'Loading {{model}}': 'Wczytywanie {{model}}',
        'Reading the prompt: {{done}} / {{total}} tokens ({{percent}}%)': 'Czytanie promptu: {{done}} / {{total}} tokenów ({{percent}}%)',
        'Reading the prompt': 'Czytanie promptu',
        'Writing: {{rate}} tok/s': 'Pisanie: {{rate}} tok/s',
        'Writing': 'Pisanie',
        'Running {{tool}}: {{what}}': 'Uruchamianie {{tool}}: {{what}}',
        'Running {{tool}}': 'Uruchamianie {{tool}}',
        'Waiting for you: {{what}}': 'Czeka na ciebie: {{what}}',
        'Waiting for subagents: {{running}} running': 'Czeka na podagentów: pracuje {{running}}',
        'Compacting the conversation': 'Kompaktowanie rozmowy',
        'Retrying in {{in}} s: {{reason}}': 'Ponowna próba za {{in}} s: {{reason}}',
        'Stopped: {{reason}}': 'Zatrzymano: {{reason}}',
        'Failed: {{reason}}': 'Niepowodzenie: {{reason}}',
        'it serves one request at a time and is answering another': 'obsługuje jedno żądanie naraz i właśnie obsługuje inne',
        'all its slots are in use': 'wszystkie jego miejsca są zajęte',
        'its server holds another model now': 'jego serwer ma teraz wczytany inny model',
        'allow {{tool}}?': 'zezwolić na {{tool}}?',
        'an approval': 'zgoda',
        'a question': 'pytanie',
        'the plan': 'plan',
        'by you': 'przez ciebie',
        'step limit': 'limit kroków',
        'budget': 'budżet',
    }
)

# Subagents in agent chats (harness spec 3.4.0).
MESSAGES.update(
    {
        'Subagent %(name)s (%(id)s), %(position)s, asks:': 'Podagent %(name)s (%(id)s), %(position)s, pyta:',
        'The computer this chat runs on does not run subagents: update its LLeMbas CLI.': 'Komputer, na którym działa ta rozmowa, nie uruchamia podagentów: zaktualizuj na nim LLeMbas CLI.',
    }
)

# The subagent tree in the activity panel (harness spec 3.4.0).
MESSAGES.update(
    {
        'the main agent': 'główny agent',
        'Context used': 'Użyty kontekst',
        'Stop %(name)s and the subagents under it?': 'Zatrzymać %(name)s i podagentów pod nim?',
        'messages: %(n)s': 'wiadomości: %(n)s',
        'findings: %(n)s': 'ustalenia: %(n)s',
        'Findings': 'Ustalenia',
        '%(size)s of %(max)s': '%(size)s z %(max)s',
        'Open slots: %(n)s': 'Wolne miejsca: %(n)s',
        'They run on the computer this chat runs on.': 'Działają na komputerze, na którym działa ta rozmowa.',
        'Ended': 'Zakończone',
        'No findings yet.': 'Jeszcze brak ustaleń.',
        'No subagent with that id in this chat.': 'W tej rozmowie nie ma podagenta o tym id.',
        'That is kept on the computer this chat runs on, which is not linked right now.': 'To jest przechowywane na komputerze, na którym działa ta rozmowa, a on nie jest teraz połączony.',
        'Choose a directory, and the terminal opens there.': 'Wybierz folder, a terminal otworzy się w nim.',
        'waiting for a slot': 'czeka na wolne miejsce',
        'finished': 'zakończony',
        'idle': 'bezczynny',
        'paused: context full': 'wstrzymany: pełny kontekst',
        'out of context': 'bez kontekstu',
    }
)

# Scheduled-run notifications: the full and the lock screen's version.
MESSAGES.update(
    {
        'Scheduled task': 'Zaplanowane zadanie',
        'Failed 3 times in a row. Pause it?': 'Nie powiodło się 3 razy z rzędu. Wstrzymać?',
        'Run again': 'Uruchom ponownie',
    }
)

# Monitor mode: a schedule that watches a web address.
MESSAGES.update(
    {
        'Only when this page changes': 'Tylko gdy ta strona się zmieni',
        'Optional. Each run first looks at this address; when nothing changed since the last look, the run stops there and you are not told.': 'Opcjonalne. Każde uruchomienie najpierw sprawdza ten adres; jeśli od ostatniego razu nic się nie zmieniło, uruchomienie kończy się tam i nie dostajesz powiadomienia.',
        'Unchanged': 'Bez zmian',
        'Say which address to watch.': 'Podaj, który adres obserwować.',
        'That address is too long.': 'Ten adres jest za długi.',
        'Only http and https addresses can be watched.': 'Można obserwować tylko adresy http i https.',
    }
)

# Pinned chats.
MESSAGES.update(
    {
        'Pinned chats': 'Przypięte czaty',
        'Pin chat': 'Przypnij czat',
        'Unpin chat': 'Odepnij czat',
    }
)

# /api/v2 parity: folders, language and theme.
MESSAGES.update(
    {
        'A folder needs a name.': 'Folder musi mieć nazwę.',
        'That language is not offered.': 'Ten język nie jest dostępny.',
        'That theme is not offered.': 'Ten motyw nie jest dostępny.',
    }
)

# Scheduled work on a linked computer (harness spec 3.5.0).
MESSAGES.update(
    {
        'Only a web address or a command can be watched.': 'Obserwować można tylko adres internetowy lub polecenie.',
        'Say which command to watch.': 'Podaj, które polecenie obserwować.',
        'That command is too long.': 'To polecenie jest za długie.',
        'A command is watched on a linked computer: choose the computer it runs on.': 'Polecenie obserwuje się na połączonym komputerze: wybierz komputer, na którym działa.',
        'Say which computer to run it on.': 'Podaj, na którym komputerze ma działać.',
        'Only a linked computer can say "this" computer.': 'Tylko połączony komputer może powiedzieć „ten” komputer.',
        'That computer is not one of your linked computers.': 'Ten komputer nie jest jednym z Twoich połączonych komputerów.',
        'Say which folder on the computer, as a full path.': 'Podaj folder na komputerze jako pełną ścieżkę.',
        'A scheduled run cannot use plan mode: nobody is there to approve a plan.': 'Zaplanowane uruchomienie nie może używać trybu planu: nikogo nie ma, by zatwierdzić plan.',
        'Choose Manual, Edit or Auto.': 'Wybierz Manual, Edit lub Auto.',
        "That computer's LLeMbas CLI is too old to run scheduled work. Update it.": 'LLeMbas CLI na tym komputerze jest zbyt stare na zaplanowaną pracę. Zaktualizuj je.',
        'Where it runs': 'Gdzie działa',
        'Computer': 'Komputer',
        'not linked now': 'teraz niepołączony',
        'does not accept scheduled work': 'nie przyjmuje zaplanowanej pracy',
        'Folder on the computer': 'Folder na komputerze',
        'A full path, inside a folder the computer allows remote work in.': 'Pełna ścieżka, w folderze, w którym komputer pozwala na pracę zdalną.',
        'Edit unless you choose otherwise; Auto runs commands without asking. The computer may lower it.': 'Edit, chyba że wybierzesz inaczej; Auto uruchamia polecenia bez pytania. Komputer może go obniżyć.',
        'An approval waits (minutes)': 'Zatwierdzenie czeka (minuty)',
        'A command the run needs approved comes to your phone as a card. Unanswered by then, it counts as denied.': 'Polecenie, które uruchomienie musi zatwierdzić, trafia na Twój telefon jako karta. Bez odpowiedzi do tego czasu liczy się jako odrzucone.',
        "Only when this command's output changes": 'Tylko gdy zmieni się wynik tego polecenia',
        'Optional, on the computer. Run in the folder before each run; when its output is the same as last time, the run stops there. A command the mode would ask about is refused.': 'Opcjonalne, na komputerze. Uruchamiane w folderze przed każdym uruchomieniem; gdy jego wynik jest taki sam jak ostatnio, uruchomienie kończy się w tym miejscu. Polecenie, o które tryb by zapytał, jest odrzucane.',
        'The command may take (seconds)': 'Polecenie może trwać (sekundy)',
        'Stopped after this; the run then fails.': 'Potem jest zatrzymywane, a uruchomienie kończy się błędem.',
        'a computer no longer signed in': 'komputer, który nie jest już zalogowany',
        'Earlier messages': 'Wcześniejsze wiadomości',
        'Name one thing to attach: an attachment, a path or a URL.': 'Podaj jedną rzecz do załączenia: załącznik, ścieżkę lub adres URL.',
        'That is not available to attach here.': 'Tego nie można tutaj załączyć.',
        'That file is too large to attach.': 'Ten plik jest za duży, aby go załączyć.',
        'End this shell': 'Zakończ tę powłokę',
        'Your open shells': 'Twoje otwarte powłoki',
        'Reconnect': 'Połącz ponownie',
        'This shell was ended.': 'Ta powłoka została zakończona.',
        "%(device)s does not open terminals. Switch it on there: in LLeMbas Desktop's settings, or with the LLeMbas CLI's remote.terminal setting.": '%(device)s nie otwiera terminali. Włącz to tam: w ustawieniach LLeMbas Desktop albo ustawieniem remote.terminal w LLeMbas CLI.',
        'That shell is no longer open.': 'Ta powłoka nie jest już otwarta.',
        'You already have as many terminals open as you may (%(n)s). End one first.': 'Masz już otwartych tyle terminali, ile możesz (%(n)s). Najpierw zakończ jeden.',
        'Disconnected.': 'Rozłączono.',
        'Reconnected. This is a new shell: the one before ended with the connection.': 'Połączono ponownie. To nowa powłoka: poprzednia zakończyła się wraz z połączeniem.',
        '%(why)s Press Reconnect to try again.': '%(why)s Naciśnij Połącz ponownie, aby spróbować jeszcze raz.',
        '%(why)s Trying again in %(n)s s…': '%(why)s Kolejna próba za %(n)s s…',
        'just now': 'przed chwilą',
        '%(n)s min': '%(n)s min',
        '%(n)s h': '%(n)s godz.',
        'End': 'Zakończ',
        'End the shell on %(device)s in %(dir)s': 'Zakończ powłokę na %(device)s w %(dir)s',
        'End this shell?': 'Zakończyć tę powłokę?',
        'Whatever is running in it stops, and what it showed is gone.': 'To, co w niej działa, zatrzyma się, a to, co pokazała, zniknie.',
        'End shell': 'Zakończ powłokę',
        'The browser did not allow reading the clipboard. Use its own paste (the menu, or Shift+Insert).': 'Przeglądarka nie pozwoliła odczytać schowka. Użyj jej własnego wklejania (menu albo Shift+Insert).',
        'running': 'działa',
        'not run': 'nie uruchomiono',
        'Still running.': 'Nadal działa.',
        'Where this chat runs': 'Gdzie działa ten czat',
        'Folder': 'Folder',
        'Allow once': 'Zezwól raz',
        'Always allow': 'Zawsze zezwalaj',
        'Deny, and say why': 'Odmów i powiedz dlaczego',
        'Details': 'Szczegóły',
        'Back to the report': 'Wróć do raportu',
        'Reports': 'Raporty',
        'All schedules': 'Wszystkie harmonogramy',
        'Unread only': 'Tylko nieprzeczytane',
        'No reports match.': 'Żaden raport nie pasuje.',
        'No reports yet. A scheduled task files one when it has something to tell you.': 'Nie ma jeszcze raportów. Zaplanowane zadanie tworzy raport, gdy ma coś do przekazania.',
        'Unread': 'Nieprzeczytane',
        'Important': 'Ważne',
        'Continue this report as a conversation. It stays under Reports.': 'Kontynuuj ten raport jako rozmowę. Pozostaje w Raportach.',
        'Reply': 'Odpowiedz',
        'Delete this report? The conversation that continued it goes with it.': 'Usunąć ten raport? Rozmowa, która go kontynuowała, zostanie usunięta razem z nim.',
        'Open the conversation': 'Otwórz rozmowę',
        'Also save each report as a file': 'Zapisuj każdy raport także jako plik',
        'In your reports folder, as Markdown, beside the report under Reports.': 'W folderze raportów, jako Markdown, obok raportu w Raportach.',
        'Notify when': 'Powiadamiaj, gdy',
        'A report every time, also when nothing was found.': 'Raport za każdym razem, także gdy nic nie znaleziono.',
        'When…': 'Gdy…',
        'A report only when this holds; otherwise the run leaves one line in the history.': 'Raport tylko wtedy, gdy to zachodzi; w przeciwnym razie przebieg zostawia jeden wiersz w historii.',
        'When to write a report': 'Kiedy napisać raport',
        'No report and no notification: each run is only a line in the history.': 'Bez raportu i bez powiadomienia: każdy przebieg to tylko wiersz w historii.',
        'Also saved as a file in your reports folder': 'Zapisywane także jako plik w folderze raportów',
        'Open the run': 'Otwórz przebieg',
        'Open the file': 'Otwórz plik',
        'That report no longer exists.': 'Ten raport już nie istnieje.',
        'New report': 'Nowy raport',
        'Stops it running and removes the chats its runs worked in. Its reports stay under Reports.': 'Zatrzymuje go i usuwa czaty, w których pracowały jego przebiegi. Jego raporty pozostają w Raportach.',
        'Remove this schedule? It will stop running, and the chats of its runs are removed. Its reports stay.': 'Usunąć ten harmonogram? Przestanie działać, a czaty jego przebiegów zostaną usunięte. Jego raporty pozostaną.',
        'HTML pages in answers (experimental)': 'Strony HTML w odpowiedziach (eksperymentalne)',
        'Let models add pages to their answers': 'Pozwól modelom dodawać strony do odpowiedzi',
        'Can write HTML pages': 'Potrafi pisać strony HTML',
        'Pages in answers': 'Strony w odpowiedziach',
        'Experimental. The model may add a small page — a chart, a diagram — to an answer, shown here in a sealed frame without scripts or network access.': 'Eksperymentalne. Model może dodać do odpowiedzi małą stronę — wykres, diagram — pokazaną tutaj w zamkniętej ramce, bez skryptów i dostępu do sieci.',
        'Pages in answers are switched off here.': 'Strony w odpowiedziach są tutaj wyłączone.',
        'Writing the page…': 'Pisanie strony…',
        'The page “%(title)s”, sealed off from this application': 'Strona „%(title)s”, odizolowana od tej aplikacji',
        'This answer has a page: %(title)s': 'Ta odpowiedź ma stronę: %(title)s',
        'Open larger': 'Otwórz większe',
        'View source': 'Pokaż źródło',
        'Pages in answers are not offered in this chat.': 'Strony w odpowiedziach nie są oferowane w tym czacie.',
        'New report: %(title)s': 'Nowy raport: %(title)s',
        "A report's conversation stays with its report: it cannot be archived, pinned or moved.": 'Rozmowa do raportu pozostaje przy swoim raporcie: nie można jej zarchiwizować, przypiąć ani przenieść.',
        "A model may then put a small page — a chart, a diagram, a table laid out with colour — into its answer, shown in a sealed frame at that place. This switch is all it takes: pages are then on in every chat, and a person can switch them off in a chat's settings. The page is shown without scripts and without any network access: HTML, CSS and drawings only. On a phone and in a terminal there is a one-line note in its place. Experimental: off by default, and it may change.": 'Model może wtedy umieścić w odpowiedzi małą stronę — wykres, diagram, tabelę ułożoną kolorem — pokazaną w tym miejscu w zamkniętej ramce. Ten przełącznik wystarczy: strony są wtedy włączone w każdym czacie, a użytkownik może je wyłączyć w ustawieniach czatu. Strona jest pokazywana bez skryptów i bez dostępu do sieci: tylko HTML, CSS i rysunki. Na telefonie i w terminalu w jej miejscu jest jednowierszowa notatka. Eksperymentalne: domyślnie wyłączone i może się zmienić.',
        'Tick this for a model that writes a working, self-contained page when asked — the larger models do, the small ones mostly do not. It matters where pages in answers are offered on chosen models only (<a href="/admin/general">General</a>): there an unticked model is simply not asked to. Where they are offered on all models, every model has them.': 'Zaznacz dla modelu, który na prośbę pisze działającą, samodzielną stronę — większe modele to potrafią, małe przeważnie nie. Ma to znaczenie tam, gdzie strony w odpowiedziach są oferowane tylko wybranym modelom (<a href="/admin/general">Ogólne</a>): tam niezaznaczony model po prostu nie jest o to proszony. Gdzie są oferowane wszystkim modelom, ma je każdy model.',
        'Which models may write pages': 'Które modele mogą pisać strony',
        'Only the models marked “Can write HTML pages”': 'Tylko modele oznaczone „Potrafi pisać strony HTML”',
        'Pages are off: no model is offered them.': 'Strony są wyłączone: nie są oferowane żadnemu modelowi.',
        '%(able)s of %(all)s chat models are offered pages now.': 'Strony są teraz oferowane %(able)s z %(all)s modeli czatu.',
        'A model is marked on its own page, under <a href="/admin/models">Models</a>.': 'Model oznacza się na jego własnej stronie, w sekcji <a href="/admin/models">Modele</a>.',
        "Not available with this model: pages are offered only on models an administrator chose (Admin → General).": "Niedostępne z tym modelem: strony są oferowane tylko modelom wybranym przez administratora (Administracja → Ogólne).",
        'Not available in an agent chat.': 'Niedostępne w czacie z agentem.',
        'Not available in this chat.': 'Niedostępne w tym czacie.',
        'Open in viewer': 'Otwórz w przeglądarce plików',
        'Run page': 'Uruchom stronę',
        'This page has scripts or other parts that only work when it runs, so it is not shown until you run it. It runs sealed off from LLeMbas.': 'Ta strona ma skrypty lub inne części, które działają tylko po uruchomieniu, więc nie jest pokazywana, dopóki jej nie uruchomisz. Działa odizolowana od LLeMbas.',
    }
)

MESSAGES.update(
    {
        "The provider has no balance to read with a model key and does not say what a reply cost: a cost here is this instance's estimate from the model's prices.": 'Dostawca nie ma salda, które dałoby się odczytać kluczem do modeli, i nie podaje, ile kosztowała odpowiedź: koszt tutaj to szacunek tej instancji na podstawie cen modelu.',
        'Region': 'Region',
        'As typed above': 'Jak wpisano powyżej',
        "Fills the base URL, which stays editable. A key works only with the address of its own product and region; for a workspace's own host, change the host and keep the path.": 'Wypełnia bazowy URL, który można dalej edytować. Klucz działa tylko z adresem własnego produktu i regionu; dla własnego hosta przestrzeni roboczej zmień hosta i zostaw ścieżkę.',
        "This key does not look like one for this type: a plan's key starts with sk-sp-, a pay-as-you-go key does not. A key works only with its own product's address.": 'Ten klucz nie wygląda na klucz tego typu: klucz planu zaczyna się od sk-sp-, a klucz rozliczany za zużycie nie. Klucz działa tylko z adresem własnego produktu.',
        "This model's connection is a subscription. Its replies are counted — tokens, cached tokens, time — and never priced: a figure per token would be made up. What the plan has left is in the provider's console.": 'Połączenie tego modelu to subskrypcja. Jego odpowiedzi są liczone — tokeny, tokeny z pamięci podręcznej, czas — i nigdy nie są wyceniane: kwota za token byłaby zmyślona. Ile zostało w planie, widać w konsoli dostawcy.',
        "Replace {WorkspaceId} in the base URL with your workspace's id: the provider's console shows the whole host.": 'Zastąp {WorkspaceId} w bazowym URL identyfikatorem swojej przestrzeni roboczej: konsola dostawcy pokazuje cały host.',
        "%(model)s is on a connection for interactive use only: its provider's terms do not allow scheduled or background work. Choose a model on a pay-as-you-go connection.": '%(model)s jest na połączeniu tylko do użytku interaktywnego: warunki jego dostawcy nie pozwalają na pracę zaplanowaną ani w tle. Wybierz model na połączeniu rozliczanym za zużycie.',
        "This chat's model is on a connection for interactive use only, and compacting is background work its provider's terms do not allow. It needs the same model on a pay-as-you-go connection, or a default model that is not interactive-only.": 'Model tego czatu jest na połączeniu tylko do użytku interaktywnego, a streszczanie to praca w tle, na którą warunki jego dostawcy nie pozwalają. Potrzebny jest ten sam model na połączeniu rozliczanym za zużycie albo model domyślny, który nie jest tylko interaktywny.',
        'Singapore (international)': 'Singapur (międzynarodowy)',
        'China (Beijing)': 'Chiny (Pekin)',
        'US (Virginia)': 'USA (Wirginia)',
        'China (Hong Kong)': 'Chiny (Hongkong)',
        "Germany (Frankfurt), your workspace's host": 'Niemcy (Frankfurt), host twojej przestrzeni roboczej',
        "Japan (Tokyo), your workspace's host": 'Japonia (Tokio), host twojej przestrzeni roboczej',
        'Token Plan, Singapore': 'Token Plan, Singapur',
        'Token Plan, China (Beijing)': 'Token Plan, Chiny (Pekin)',
        'Coding Plan (international)': 'Coding Plan (międzynarodowy)',
        'Alibaba Cloud Model Studio (pay-as-you-go)': 'Alibaba Cloud Model Studio (rozliczenie za zużycie)',
        'Alibaba Cloud Model Studio (Token Plan, Coding Plan)': 'Alibaba Cloud Model Studio (Token Plan, Coding Plan)',
        "The plan's quota is used up. The provider does not fall back to pay-as-you-go: wait for the plan's next month, add to the plan, or choose a model on another connection.": 'Limit planu został wyczerpany. Dostawca nie przechodzi na rozliczenie za zużycie: poczekaj na kolejny miesiąc planu, rozszerz plan albo wybierz model na innym połączeniu.',
        "That model is on a connection for interactive use only: its provider's terms do not allow scheduled work. Choose a model on a pay-as-you-go connection.": 'Ten model jest na połączeniu tylko do użytku interaktywnego: warunki jego dostawcy nie pozwalają na pracę zaplanowaną. Wybierz model na połączeniu rozliczanym za zużycie.',
    }
)

MESSAGES.update(
    {
        'Last used here: %(model)s. A new chat in this directory starts on it unless you choose another.': 'Ostatnio używany tutaj: %(model)s. Nowy czat w tym folderze zaczyna się od niego, chyba że wybierzesz inny.',
        "Runs on this server, like a chat: with the server's tools (search, your files here, memory) and on a scheduling model.": 'Działa na tym serwerze, jak czat: z narzędziami serwera (wyszukiwanie, twoje pliki tutaj, pamięć) i na modelu do planowania.',
        'Agentic': 'Agentowy',
        "Runs on one of your computers, in one folder there, as an agent: with the agent's tools on that computer — its files and its shell — under the computer's own limits. It belongs to that computer and folder.": 'Działa na jednym z twoich komputerów, w jednym folderze na nim, jako agent: z narzędziami agenta na tym komputerze — jego plikami i jego powłoką — w ramach własnych ograniczeń komputera. Należy do tego komputera i folderu.',
        'None of your computers accepts scheduled work now. Link one and switch on “Accept scheduled work” in its LLeMbas CLI (lembas service scheduled on).': 'Żaden z twoich komputerów nie przyjmuje teraz zaplanowanej pracy. Połącz któryś i włącz „Accept scheduled work” w jego LLeMbas CLI (lembas service scheduled on).',
        "The computer must allow it: “Accept scheduled work” in its LLeMbas CLI (lembas service scheduled on). When it is not linked at the time of a run, the run waits for it; if it has not come back before the run's time has passed, the run is recorded as missed and you are told.": 'Komputer musi na to pozwolić: „Accept scheduled work” w jego LLeMbas CLI (lembas service scheduled on). Gdy w czasie uruchomienia nie jest połączony, uruchomienie na niego czeka; jeśli nie wróci, zanim minie czas uruchomienia, zostaje ono zapisane jako pominięte i dostajesz o tym informację.',
        'Browse': 'Przeglądaj',
        "The folder's usual model": 'Zwykły model folderu',
        "The folder's usual model is the one you last used in that folder on that computer — the computer remembers it, and each run asks it — or your default model where there is none. A model chosen here is the run's, whatever the folder's is. A run never changes the folder's model.": 'Zwykły model folderu to ten, którego ostatnio użyłeś w tym folderze na tym komputerze — komputer go pamięta, a każde uruchomienie go o niego pyta — albo twój model domyślny, gdy takiego nie ma. Model wybrany tutaj jest modelem uruchomienia, niezależnie od modelu folderu. Uruchomienie nigdy nie zmienia modelu folderu.',
        "the folder's usual model": 'zwykły model folderu',
    }
)

MESSAGES.update(
    {
        "Interactive use only: the provider's terms forbid automated services, batch scripts and scheduled background jobs on a plan, and a key used for them can be suspended. So this server sends no scheduled or background work of its own to this connection — it goes to a pay-as-you-go one, or is not done — and refuses its models to personal API keys. A linked LLeMbas CLI may use them and is trusted to keep its own scheduled and background calls off them. A plan is sold for its subscriber's own use in coding and agent tools; whether this instance's use fits is yours to judge.": 'Tylko do użytku interaktywnego: warunki dostawcy zabraniają w planie zautomatyzowanych usług, skryptów wsadowych i zaplanowanych zadań w tle, a klucz użyty do nich może zostać zawieszony. Dlatego ten serwer nie wysyła do tego połączenia żadnej własnej pracy zaplanowanej ani pracy w tle — trafia ona do połączenia rozliczanego za zużycie albo nie jest wykonywana — i odmawia jego modeli osobistym kluczom API. Połączone LLeMbas CLI może ich używać i ufa się mu, że nie kieruje do nich własnych wywołań zaplanowanych ani w tle. Plan jest sprzedawany do własnego użytku subskrybenta w narzędziach do programowania i agentach; czy użycie w tej instancji się w tym mieści, musisz ocenić sam.',
        'The earlier turns of this chat were not summarised: its model is on a connection for interactive use only, and there is no other model to ask for the summary. Switch model or start a new chat before the conversation outgrows this one.': 'Wcześniejsze tury tego czatu nie zostały streszczone: jego model jest na połączeniu tylko do użytku interaktywnego i nie ma innego modelu, który można by poprosić o streszczenie. Zmień model albo zacznij nowy czat, zanim rozmowa przerośnie ten model.',
    }
)

# Media from connections: speech and pictures a connection carries itself.
MESSAGES.update(
    {
        "Use this connection's own speech models for its chats": 'Używaj własnych modeli mowy tego połączenia w jego czatach',
        "Use this connection's own image model for its chats": 'Używaj własnego modelu obrazów tego połączenia w jego czatach',
        'On': 'Wł.',
        'Speech to text': 'Mowa na tekst',
        'Text to speech': 'Tekst na mowę',
        'model id': 'id modelu',
        'voice': 'głos',
        'per minute': 'za minutę',
        'per 1M characters': 'za 1 mln znaków',
        'per picture': 'za obraz',
        "On a plan this is for a person's own turns only — dictation, a reply they asked to hear, a picture inside their own reply — never for scheduled work or a personal API key, and it is counted, not priced.": 'W planie abonamentowym służy to tylko własnym turom osoby — dyktowaniu, odpowiedzi, którą chciała usłyszeć, obrazowi w jej własnej odpowiedzi — nigdy zaplanowanej pracy ani osobistemu kluczowi API, i jest liczone, nie wyceniane.',
        'QwenCloud, Singapore': 'QwenCloud, Singapur',
        'QwenCloud, US (Virginia)': 'QwenCloud, USA (Wirginia)',
        'QwenCloud, Germany (Frankfurt)': 'QwenCloud, Niemcy (Frankfurt)',
        'QwenCloud, Japan (Tokyo)': 'QwenCloud, Japonia (Tokio)',
        'QwenCloud, China (Hong Kong)': 'QwenCloud, Chiny (Hongkong)',
        'QwenCloud, China (Beijing)': 'QwenCloud, Chiny (Pekin)',
        'Token Plan, QwenCloud': 'Token Plan, QwenCloud',
        "This connection's base URL is not an address.": 'Bazowy adres URL tego połączenia nie jest adresem.',
        '%(name)s answered %(status)s: %(said)s': '%(name)s odpowiedział %(status)s: %(said)s',
        "The provider's answer named no result.": 'Odpowiedź dostawcy nie wskazała żadnego wyniku.',
        "The provider's result could not be fetched: %(why)s": 'Nie udało się pobrać wyniku od dostawcy: %(why)s',
        "The provider's result is larger than this server keeps.": 'Wynik od dostawcy jest większy, niż ten serwer przechowuje.',
        'Nothing is configured to do that on this instance.': 'Na tej instancji nic nie jest do tego skonfigurowane.',
        'The image endpoint returned a picture that could not be read.': 'Punkt końcowy obrazów zwrócił obraz, którego nie udało się odczytać.',
        'The image endpoint returned no picture.': 'Punkt końcowy obrazów nie zwrócił żadnego obrazu.',
        'That recording is longer than this provider transcribes at once.': 'To nagranie jest dłuższe, niż ten dostawca transkrybuje za jednym razem.',
        'The speech endpoint returned audio that could not be read.': 'Punkt końcowy mowy zwrócił dźwięk, którego nie udało się odczytać.',
        'The speech endpoint returned no audio.': 'Punkt końcowy mowy nie zwrócił żadnego dźwięku.',
        "Transcribed by %(source)s: this chat's own speech model did not answer.": 'Transkrybował %(source)s: własny model mowy tego czatu nie odpowiedział.',
        "Read by %(source)s: this chat's own speech model did not answer.": 'Przeczytał %(source)s: własny model mowy tego czatu nie odpowiedział.',
    }
)
MESSAGES["The endpoint's answer is larger than this server reads."] = 'Odpowiedź punktu końcowego jest większa, niż ten serwer odczytuje.'
MESSAGES['The image endpoint returned something that is not a picture.'] = 'Punkt końcowy obrazów zwrócił coś, co nie jest obrazem.'
MESSAGES['The picture is larger than this instance stores.'] = 'Obraz jest większy, niż ta instancja przechowuje.'

# Files: copy, the folder picker, selecting several, the trash for good, limits.
MESSAGES['The limits of the file tree itself, apart from what a chat may be handed above.'] = 'Limity samego drzewa plików, niezależnie od tego, co można przekazać czatowi powyżej.'
MESSAGES['Largest file uploaded to Files'] = 'Największy plik przesyłany do Plików'
MESSAGES['Megabytes. A larger file is refused, with a message that says so.'] = 'Megabajty. Większy plik jest odrzucany z komunikatem, który to mówi.'
MESSAGES['Largest download as a zip'] = 'Największe pobranie jako zip'
MESSAGES['Megabytes of files, before they are packed. A larger selection is refused before anything is sent.'] = 'Megabajty plików przed spakowaniem. Większy wybór jest odrzucany, zanim cokolwiek zostanie wysłane.'
MESSAGES['Selected'] = 'Zaznaczone'
MESSAGES['Copy to…'] = 'Kopiuj do…'
MESSAGES['Download as a zip'] = 'Pobierz jako zip'
MESSAGES['Clear the selection'] = 'Wyczyść zaznaczenie'
MESSAGES['Select everything here'] = 'Zaznacz wszystko tutaj'
MESSAGES['Remove everything in the trash for good? This cannot be undone.'] = 'Usunąć na stałe wszystko z kosza? Tego nie da się cofnąć.'
MESSAGES['Empty the trash'] = 'Opróżnij kosz'
MESSAGES['Remove “%(name)s” for good? This cannot be undone.'] = 'Usunąć „%(name)s” na stałe? Tego nie da się cofnąć.'
MESSAGES['Remove for good'] = 'Usuń na stałe'
MESSAGES['Remove %(name)s for good'] = 'Usuń %(name)s na stałe'
MESSAGES['%(name)s is larger than %(n)s MB, the most that can be uploaded here.'] = '%(name)s ma więcej niż %(n)s MB, czyli najwięcej, ile można tu przesłać.'
MESSAGES['Copied as %(name)s.'] = 'Skopiowano jako %(name)s.'
MESSAGES['Choose at least one file or folder.'] = 'Wybierz co najmniej jeden plik lub folder.'
MESSAGES['Done: %(done)s. Not done: %(failed)s. %(reason)s'] = 'Zrobiono: %(done)s. Nie zrobiono: %(failed)s. %(reason)s'
MESSAGES['Moved: %(n)s.'] = 'Przeniesiono: %(n)s.'
MESSAGES['Copied: %(n)s.'] = 'Skopiowano: %(n)s.'
MESSAGES['Moved to the trash: %(n)s.'] = 'Przeniesiono do kosza: %(n)s.'
MESSAGES['That is more than %(n)s MB, the most a zip may hold. Choose less.'] = 'To więcej niż %(n)s MB, czyli najwięcej, ile może zawierać zip. Wybierz mniej.'
MESSAGES['Removed for good.'] = 'Usunięto na stałe.'
MESSAGES['There is no text to save.'] = 'Nie ma tekstu do zapisania.'
MESSAGES['At most %(n)s files or folders at once.'] = 'Najwyżej %(n)s plików lub folderów naraz.'
MESSAGES['That is not something to do.'] = 'Tego nie da się zrobić.'
MESSAGES['Choose a folder.'] = 'Wybierz folder.'
MESSAGES['No folder chosen yet.'] = 'Nie wybrano jeszcze folderu.'
MESSAGES['Move to which folder?'] = 'Do którego folderu przenieść?'
MESSAGES['Move here'] = 'Przenieś tutaj'
MESSAGES['Copy to which folder?'] = 'Do którego folderu skopiować?'
MESSAGES['Copy here'] = 'Kopiuj tutaj'
MESSAGES['%(n)s selected'] = 'Zaznaczone: %(n)s'
MESSAGES['Move the %(n)s selected to the trash? They can be restored from there.'] = 'Przenieść zaznaczone (%(n)s) do kosza? Stamtąd można je przywrócić.'
MESSAGES['shared sign-in'] = 'wspólne logowanie'
MESSAGES['each person signs in'] = 'każdy loguje się sam'
MESSAGES['%(count)s signed in'] = 'zalogowanych: %(count)s'
MESSAGES['How it is signed in to'] = 'Jak się do niego loguje'
MESSAGES['Nothing — the server is open'] = 'Wcale — serwer jest otwarty'
MESSAGES['A secret this instance sends'] = 'Sekret wysyłany przez tę instancję'
MESSAGES["OAuth — people sign in at the server's provider"] = 'OAuth — ludzie logują się u dostawcy serwera'
MESSAGES['Where to sign in is read from the server itself. Most servers also register this instance by themselves, and the three fields below stay empty.'] = 'Miejsce logowania jest odczytywane z samego serwera. Większość serwerów sama też rejestruje tę instancję, a trzy pola poniżej pozostają puste.'
MESSAGES['Client ID'] = 'ID klienta'
MESSAGES['Only for a provider where applications are registered by hand. The redirect address to register there is <code>%(address)s</code>.'] = 'Tylko dla dostawcy, u którego aplikacje rejestruje się ręcznie. Adres przekierowania, który trzeba tam zarejestrować, to <code>%(address)s</code>.'
MESSAGES['Client secret'] = 'Sekret klienta'
MESSAGES['Separated by spaces. Empty asks for what the server itself names.'] = 'Oddzielone spacjami. Puste pole prosi o to, co wskazuje sam serwer.'
MESSAGES['One shared sign-in for everyone allowed to use this server'] = 'Jedno wspólne logowanie dla wszystkich, którzy mogą używać tego serwera'
MESSAGES["Off, each person signs in with an account of their own, and a person who has not is not offered this server's tools. On, an administrator signs in once and everyone acts as that account: whatever it may read or change there, every one of them may, through a model."] = 'Gdy wyłączone, każdy loguje się własnym kontem, a temu, kto tego nie zrobił, narzędzia tego serwera nie są oferowane. Gdy włączone, administrator loguje się raz i wszyscy działają jako to konto: cokolwiek może ono tam czytać lub zmieniać, może przez model każdy z nich.'
MESSAGES['Signed in now: %(count)s. Changing the address or the client signs everyone out.'] = 'Zalogowanych teraz: %(count)s. Zmiana adresu lub klienta wylogowuje wszystkich.'
MESSAGES['Sign in to an MCP server'] = 'Logowanie do serwera MCP'
MESSAGES["Signed in. The server's tools are offered in your chats from now on. You can close this tab."] = 'Zalogowano. Narzędzia serwera są od teraz oferowane w Twoich czatach. Możesz zamknąć tę kartę.'
MESSAGES['Server'] = 'Serwer'
MESSAGES['Address'] = 'Adres'
MESSAGES['This server has one shared sign-in. Everyone allowed to use it acts as the account you sign in with.'] = 'Ten serwer ma jedno wspólne logowanie. Każdy, kto może go używać, działa jako konto, którym się zalogujesz.'
MESSAGES['You reached this instance over plain HTTP. Most providers only send a sign-in back to an https address, and may refuse this one.'] = 'Ta instancja została otwarta przez nieszyfrowane HTTP. Większość dostawców odsyła logowanie tylko na adres https i może ten odrzucić.'
MESSAGES["The provider's page is ready."] = 'Strona dostawcy jest gotowa.'
MESSAGES['Continue to the provider'] = 'Przejdź do dostawcy'
MESSAGES["You are sent to the server's own sign-in page and come back here. This instance keeps the sign-in encrypted and never shows it."] = 'Zostaniesz przekierowany na własną stronę logowania serwera i wrócisz tutaj. Ta instancja przechowuje logowanie zaszyfrowane i nigdy go nie pokazuje.'
MESSAGES['This server has one shared sign-in, which an administrator makes.'] = 'Ten serwer ma jedno wspólne logowanie, które wykonuje administrator.'
MESSAGES['Back to settings'] = 'Wróć do ustawień'
MESSAGES['signed in'] = 'zalogowano'
MESSAGES['as %(account)s'] = 'jako %(account)s'
MESSAGES['by %(who)s'] = 'przez %(who)s'
MESSAGES['renewed by itself'] = 'odnawia się samo'
MESSAGES['until %(when)s'] = 'do %(when)s'
MESSAGES['needs sign-in'] = 'wymaga logowania'
MESSAGES['not signed in'] = 'nie zalogowano'
MESSAGES['%Y-%m-%d %H:%M'] = '%Y-%m-%d %H:%M'
MESSAGES['Sign-ins to MCP servers'] = 'Logowania do serwerów MCP'
MESSAGES["These servers are used with an account of your own there. A server's tools are offered in your chats while you are signed in to it."] = 'Tych serwerów używa się z własnym kontem u nich. Narzędzia serwera są oferowane w Twoich czatach, dopóki jesteś do niego zalogowany.'
MESSAGES['Added %(name)s. Sign in to it to discover its tools.'] = 'Dodano %(name)s. Zaloguj się do niego, aby poznać jego narzędzia.'
MESSAGES['Signed out of %(name)s, and its provider withdrew the sign-in.'] = 'Wylogowano z %(name)s, a dostawca wycofał logowanie.'
MESSAGES['Signed out of %(name)s.'] = 'Wylogowano z %(name)s.'
MESSAGES['This cell is longer than is shown here.'] = 'Ta komórka jest dłuższa, niż tu pokazano.'
MESSAGES['A picture the notebook made'] = 'Obraz utworzony przez notatnik'
MESSAGES['An output of the type %(type)s is not shown here.'] = 'Wynik typu %(type)s nie jest tu pokazywany.'
MESSAGES['This notebook has no cells.'] = 'Ten notatnik nie ma komórek.'
MESSAGES['%(n)s more cells are not shown.'] = 'Kolejnych %(n)s komórek nie pokazano.'
MESSAGES['Show as text'] = 'Pokaż jako tekst'
MESSAGES['%(name)s, drawn sealed off from this application'] = '%(name)s, narysowane w odizolowaniu od tej aplikacji'
MESSAGES['What is inside this kind of archive cannot be listed here.'] = 'Zawartości tego rodzaju archiwum nie można tu wypisać.'
MESSAGES['This archive could not be read.'] = 'Nie udało się odczytać tego archiwum.'
MESSAGES['Only the first %(n)s entries are listed.'] = 'Wypisano tylko pierwszych %(n)s pozycji.'
MESSAGES['%(n)s entries. Nothing is unpacked here.'] = 'Pozycji: %(n)s. Nic nie jest tu rozpakowywane.'
MESSAGES['There is no viewer for this kind of file.'] = 'Nie ma przeglądarki dla tego rodzaju pliku.'
MESSAGES['Only the first rows and columns are laid out. The text has all of it.'] = 'W tabeli ułożono tylko pierwsze wiersze i kolumny. Tekst zawiera wszystko.'
MESSAGES['Show as a table'] = 'Pokaż jako tabelę'
MESSAGES['This file could not be shown here. It can still be downloaded.'] = 'Nie udało się tu pokazać tego pliku. Nadal można go pobrać.'
MESSAGES['More pages'] = 'Kolejne strony'
MESSAGES['This model is stored in a way this viewer cannot read. It can still be downloaded.'] = 'Ten model jest zapisany w sposób, którego ta przeglądarka nie potrafi odczytać. Nadal można go pobrać.'
MESSAGES['This model keeps its data in other files, which cannot be read here. It can still be downloaded.'] = 'Ten model trzyma dane w innych plikach, których nie można tu odczytać. Nadal można go pobrać.'
MESSAGES['This browser cannot draw 3D here.'] = 'Ta przeglądarka nie potrafi tu rysować 3D.'
MESSAGES['Drag to turn it, scroll to zoom.'] = 'Przeciągnij, aby obrócić, przewiń, aby przybliżyć.'
MESSAGES['Only part of this model is drawn.'] = 'Narysowano tylko część tego modelu.'

# --- The unified Connections, Models and Media pages (2.x): 171 strings ---
MESSAGES['Test'] = 'Testuj'
MESSAGES['Media'] = 'Media'
MESSAGES['%(name)s is on. Switch it off — applies at once.'] = 'Model %(name)s jest włączony. Wyłącz — działa od razu.'
MESSAGES['%(name)s is off. Switch it on — applies at once.'] = 'Model %(name)s jest wyłączony. Włącz — działa od razu.'
MESSAGES['Applies at once'] = 'Działa od razu'
MESSAGES['Off'] = 'Wył.'
MESSAGES['Sections'] = 'Sekcje'
MESSAGES['Where it is'] = 'Gdzie jest'
MESSAGES['Enabled — its models are offered'] = 'Włączone — jego modele są dostępne'
MESSAGES['Options'] = 'Opcje'
MESSAGES['Longest generation, in seconds'] = 'Najdłuższe generowanie, w sekundach'
MESSAGES['A generation is tens of seconds, and a queue in front of it can be minutes. After this long the reply stops waiting.'] = 'Generowanie trwa dziesiątki sekund, a kolejka przed nim może trwać minuty. Po tym czasie odpowiedź przestaje czekać.'
MESSAGES["Preserve VRAM: unload the chat's model while this ComfyUI draws"] = 'Oszczędzaj VRAM: zwalniaj model czatu, gdy ten ComfyUI rysuje'
MESSAGES["For a machine that cannot hold a chat model and a checkpoint at once. The chat's connection is asked to unload (its Unload URL), and the ComfyUI is freed afterwards. It makes every picture slower; leave it off where there is memory for both."] = 'Dla maszyny, która nie pomieści naraz modelu czatu i checkpointu. Połączenie czatu jest proszone o zwolnienie modelu (jego URL zwalniania), a potem zwalniany jest ComfyUI. Spowalnia to każdy obraz; warto zostawić wyłączone tam, gdzie pamięci starcza na oba.'
MESSAGES['What it was found to have'] = 'Co w nim znaleziono'
MESSAGES['%(samplers)s samplers and %(schedulers)s schedulers. Its checkpoints are under Models. Test asks again.'] = 'Samplery: %(samplers)s, schedulery: %(schedulers)s. Jego checkpointy są w sekcji Modele. Testuj pyta ponownie.'
MESSAGES["Everything this connection offers: the chat models it lists, and the speech and picture models added to it. A line opens the model's own page."] = 'Wszystko, co oferuje to połączenie: modele czatu, które wymienia, oraz dodane do niego modele mowy i obrazów. Wiersz otwiera własną stronę modelu.'
MESSAGES["A ComfyUI's models are its checkpoints. Refresh asks it which it has; a new one arrives switched off, so a list you narrowed stays narrow."] = 'Modele ComfyUI to jego checkpointy. Odśwież pyta go, które ma; nowy pojawia się wyłączony, więc zawężona lista pozostaje wąska.'
MESSAGES["A speech server's models are the ids it is asked with: one that transcribes, one that reads aloud. They are typed, not found."] = 'Modele serwera mowy to identyfikatory, którymi jest odpytywany: jeden transkrybuje, drugi czyta na głos. Wpisuje się je ręcznie, nie są wykrywane.'
MESSAGES['Refresh from the provider'] = 'Odśwież od dostawcy'
MESSAGES['No models here yet.'] = 'Nie ma tu jeszcze modeli.'
MESSAGES['Add a model'] = 'Dodaj model'
MESSAGES['Capability'] = 'Możliwość'
MESSAGES['Model id'] = 'Id modelu'
MESSAGES['As the provider spells it: the name sent with every request.'] = 'Tak, jak zapisuje je dostawca: nazwa wysyłana z każdym żądaniem.'
MESSAGES['This provider documents: %(models)s.'] = 'Ten dostawca dokumentuje: %(models)s.'
MESSAGES['Add model'] = 'Dodaj model'
MESSAGES['Speech and pictures for its own chats'] = 'Mowa i obrazy dla jego własnych czatów'
MESSAGES["A chat whose model is on this connection uses these when the switch is on and a model of that kind is ticked — the first ticked one. Otherwise, and once when this connection's own does not answer, the instance's default under Media is used; the result says which answered. A chat on another connection is never sent here unless you make one of these the default there."] = 'Czat, którego model jest na tym połączeniu, używa ich, gdy przełącznik jest włączony i zaznaczono model tego rodzaju — pierwszy zaznaczony. W przeciwnym razie, oraz jednorazowo, gdy własny model tego połączenia nie odpowiada, używany jest domyślny model instancji z sekcji Media; wynik mówi, który odpowiedział. Czat na innym połączeniu nigdy nie jest tu kierowany, chyba że któryś z tych modeli zostanie tam ustawiony jako domyślny.'
MESSAGES['Its media models'] = 'Jego modele mediów'
MESSAGES["Ticked is on. A model's voice, options and price are on its own page; new ones are added under Models."] = 'Zaznaczony znaczy włączony. Głos, opcje i cena modelu są na jego własnej stronie; nowe dodaje się w sekcji Modele.'
MESSAGES['None yet. Add a speech or picture model under Models.'] = 'Jeszcze żadnego. Model mowy lub obrazów dodaje się w sekcji Modele.'
MESSAGES['A workflow is a ComfyUI graph with holes where the prompt, the checkpoint and the numbers go. A model picks one by the name and description you give it.'] = 'Workflow to graf ComfyUI z lukami w miejscach na prompt, checkpoint i liczby. Model wybiera jeden na podstawie nadanej mu nazwy i opisu.'
MESSAGES['every ComfyUI'] = 'każdy ComfyUI'
MESSAGES['The first in the list'] = 'Pierwszy na liście'
MESSAGES['Used when neither the model nor the chat names one.'] = 'Używany, gdy ani model, ani czat żadnego nie wskaże.'
MESSAGES['No workflow yet. Without one this ComfyUI has nothing to draw with.'] = 'Brak workflow. Bez niego ten ComfyUI nie ma czym rysować.'
MESSAGES['Remove this connection'] = 'Usuń to połączenie'
MESSAGES['Its models go with it: %(chat)s listed and %(media)s added. Existing chats keep their history, and a chat on one of its models has to be moved to another model to go on.'] = 'Jego modele znikają razem z nim: wymienione: %(chat)s, dodane: %(media)s. Istniejące czaty zachowują historię, a czat na jednym z jego modeli trzeba przenieść na inny model, by go kontynuować.'
MESSAGES['Its workflows stay, for every ComfyUI.'] = 'Jego workflowy zostają, dla każdego ComfyUI.'
MESSAGES['One of its models is a default under Media. Removing it leaves that default pointing at nothing until you choose another there: nothing is quietly served in its place.'] = 'Jeden z jego modeli jest domyślny w sekcji Media. Po usunięciu ten wybór domyślny nie wskazuje na nic, dopóki nie zostanie tam wybrany inny: nic nie jest po cichu podstawiane w jego miejsce.'
MESSAGES['Add connection'] = 'Dodaj połączenie'
MESSAGES['What kind of connection'] = 'Jaki rodzaj połączenia'
MESSAGES['What is at the address? The kind decides which questions the form asks, and what the connection can offer.'] = 'Co znajduje się pod tym adresem? Rodzaj decyduje, o co pyta formularz i co połączenie może oferować.'
MESSAGES['http://workstation:8188'] = 'http://workstation:8188'
MESSAGES['http://workstation:8000/v1'] = 'http://workstation:8000/v1'
MESSAGES['Where the ComfyUI answers, without a path. Its checkpoints, samplers and schedulers are asked for as soon as it is added.'] = 'Gdzie odpowiada ComfyUI, bez ścieżki. Jego checkpointy, samplery i schedulery są odczytywane zaraz po dodaniu.'
MESSAGES['The address whose <code>/audio/transcriptions</code> and <code>/audio/speech</code> are asked, usually ending in <code>/v1</code>. One server may do both, or only one.'] = 'Adres, którego <code>/audio/transcriptions</code> i <code>/audio/speech</code> są odpytywane, zwykle kończący się na <code>/v1</code>. Jeden serwer może obsługiwać oba albo tylko jeden.'
MESSAGES['Speech'] = 'Mowa'
MESSAGES["A connection is anything this instance reaches at an address: a provider of chat models, a ComfyUI that draws, a server that transcribes and reads aloud. What each one offers are models, listed under Models; a line here opens the connection's own page."] = 'Połączenie to wszystko, do czego ta instancja sięga pod jakimś adresem: dostawca modeli czatu, ComfyUI, który rysuje, serwer, który transkrybuje i czyta na głos. To, co każde z nich oferuje, to modele, wymienione w sekcji Modele; wiersz tutaj otwiera własną stronę połączenia.'
MESSAGES['No roads lead anywhere yet. Add a connection and its models appear under Models.'] = 'Żadne drogi jeszcze dokądkolwiek nie prowadzą. Po dodaniu połączenia jego modele pojawią się w sekcji Modele.'
MESSAGES['no models'] = 'brak modeli'
MESSAGES['Speech and pictures, for the whole instance: whether each is on, which model is the default, and what is not any one model\'s. Where it comes from is a <a href="/admin/connections">connection</a>, and how a model is asked is on the <a href="/admin/models">model\'s</a> own page.'] = 'Mowa i obrazy dla całej instancji: czy każde z nich jest włączone, który model jest domyślny i to, co nie należy do żadnego pojedynczego modelu. Skąd pochodzi, określa <a href="/admin/connections">połączenie</a>, a sposób odpytywania modelu jest na własnej stronie <a href="/admin/models">modelu</a>.'
MESSAGES['Dictation is on'] = 'Dyktowanie jest włączone'
MESSAGES['Read-aloud is on'] = 'Czytanie na głos jest włączone'
MESSAGES['Image generation is on'] = 'Generowanie obrazów jest włączone'
MESSAGES["Off is off for every source, a connection's own included."] = 'Wyłączone znaczy wyłączone dla każdego źródła, także własnego źródła połączenia.'
MESSAGES['An address from an older release (it becomes a connection at the next start)'] = 'Adres ze starszego wydania (przy następnym uruchomieniu stanie się połączeniem)'
MESSAGES['Not chosen yet'] = 'Jeszcze nie wybrano'
MESSAGES['(no longer available)'] = '(już niedostępny)'
MESSAGES['Chosen from the models that are added and switched on. It serves every chat whose own connection has none of its own.'] = 'Wybierany spośród modeli dodanych i włączonych. Obsługuje każdy czat, którego własne połączenie nie ma własnego.'
MESSAGES["Open the default model's page"] = 'Otwórz stronę domyślnego modelu'
MESSAGES['The model chosen as the default can no longer serve: it was removed, switched off, or its connection was. Until you choose again nothing is served by default.'] = 'Model wybrany jako domyślny nie może już obsługiwać: został usunięty lub wyłączony albo stało się to z jego połączeniem. Do czasu ponownego wyboru domyślnie nic nie jest obsługiwane.'
MESSAGES['No model of this kind is added yet. Add one on a <a href="/admin/connections">connection</a>\'s Models tab.'] = 'Nie dodano jeszcze żadnego modelu tego rodzaju. Można go dodać na karcie Modele wybranego <a href="/admin/connections">połączenia</a>.'
MESSAGES['The order sources are tried in'] = 'Kolejność, w jakiej próbowane są źródła'
MESSAGES["The chat's own connection, where that connection is set to use its own:"] = 'Własne połączenie czatu, jeśli ustawiono w nim używanie własnych:'
MESSAGES['none is, at present.'] = 'obecnie żadne.'
MESSAGES['The default above:'] = 'Domyślny model powyżej:'
MESSAGES['nothing.'] = 'nic.'
MESSAGES["One step, in this direction only, and the answer says which source gave it. A chat on a local model is never sent to a provider unless that provider's model is the default here."] = 'Jeden krok, tylko w tym kierunku, a odpowiedź mówi, które źródło jej udzieliło. Czat na modelu lokalnym nigdy nie trafia do dostawcy, chyba że model tego dostawcy jest tu domyślny.'
MESSAGES['Read replies aloud by default'] = 'Domyślnie czytaj odpowiedzi na głos'
MESSAGES["Where each person's own setting starts. It forces nothing on anyone."] = 'Od tego zaczyna się własne ustawienie każdej osoby. Niczego nikomu nie narzuca.'
MESSAGES['Review of generated pictures'] = 'Ocena wygenerowanych obrazów'
MESSAGES["A vision model looks at what a ComfyUI drew and says whether to keep it. A provider's model is never reviewed: every retry would be a picture somebody pays for."] = 'Model widzący obrazy ogląda to, co narysował ComfyUI, i mówi, czy to zachować. Model dostawcy nigdy nie jest oceniany: każda ponowna próba byłaby obrazem, za który ktoś płaci.'
MESSAGES['Review each picture before it is kept'] = 'Oceniaj każdy obraz, zanim zostanie zachowany'
MESSAGES["The chat's own, when it has vision"] = 'Własny model czatu, jeśli widzi obrazy'
MESSAGES['Only models marked as having vision can review.'] = 'Oceniać mogą tylko modele oznaczone jako widzące obrazy.'
MESSAGES['Tries'] = 'Próby'
MESSAGES['How many pictures may be drawn for one request before the last is kept.'] = 'Ile obrazów można narysować dla jednego żądania, zanim zachowany zostanie ostatni.'
MESSAGES['Limits and price'] = 'Limity i cena'
MESSAGES['Pictures per API request'] = 'Obrazów na żądanie API'
MESSAGES['The most one <code>/v1/images/generations</code> may ask for.'] = 'Najwięcej, o ile może poprosić jedno <code>/v1/images/generations</code>.'
MESSAGES['Price per picture'] = 'Cena za obraz'
MESSAGES['For a picture a ComfyUI draws, unless its checkpoint has a price of its own.'] = 'Za obraz narysowany przez ComfyUI, chyba że jego checkpoint ma własną cenę.'
MESSAGES['Instructions to the model'] = 'Instrukcje dla modelu'
MESSAGES["Given to every model that can draw, beside the tool's own guidance. Where “always add these words to the negative prompt” lives."] = 'Otrzymuje je każdy model, który potrafi rysować, obok własnych wskazówek narzędzia. Tu jest miejsce na „zawsze dodawaj te słowa do promptu negatywnego”.'
MESSAGES['Drawing defaults for a ComfyUI'] = 'Domyślne ustawienia rysowania dla ComfyUI'
MESSAGES["What a generation uses when neither the request nor the checkpoint's own page says. Empty is no opinion: the built-in floor applies."] = 'Czego używa generowanie, gdy ani żądanie, ani własna strona checkpointu tego nie określa. Puste oznacza brak zdania: obowiązuje wbudowane minimum.'
MESSAGES['CFG'] = 'CFG'
MESSAGES['Pictures per run'] = 'Obrazów na przebieg'
MESSAGES['What to keep out of every picture, unless the request says its own.'] = 'Czego ma nie być na żadnym obrazie, chyba że żądanie poda własne.'
MESSAGES['Kept and listed. Nothing on this instance asks a model of this capability for anything yet.'] = 'Zachowany i wymieniony. Nic w tej instancji nie prosi jeszcze o nic modelu o tej możliwości.'
MESSAGES["There is no Test for a provider's picture model: the only test would be a picture somebody pays for."] = 'Dla modelu obrazów dostawcy nie ma Testuj: jedynym testem byłby obraz, za który ktoś płaci.'
MESSAGES['For whoever administers this instance next: what it is, and why it is here.'] = 'Dla osoby, która będzie administrować tą instancją w przyszłości: co to jest i dlaczego tu jest.'
MESSAGES['On — may be used'] = 'Wł. — można używać'
MESSAGES['Off, it cannot be the default and is not offered to a chat.'] = 'Wyłączony nie może być domyślny i nie jest oferowany czatom.'
MESSAGES["Off, it serves neither its connection's own chats nor as the default."] = 'Wyłączony nie obsługuje ani własnych czatów swojego połączenia, ani nie służy jako domyślny.'
MESSAGES["This model's connection is a subscription. What it does is counted and never priced: a figure would be made up."] = 'Połączenie tego modelu to subskrypcja. To, co robi, jest liczone i nigdy nie jest wyceniane: kwota byłaby zmyślona.'
MESSAGES["What one picture from this checkpoint costs. Empty takes the instance's price per picture, under Media."] = 'Ile kosztuje jeden obraz z tego checkpointu. Puste oznacza cenę instancji za obraz z sekcji Media.'
MESSAGES["In the connection's currency, in the unit the provider bills in. Empty is free, which is what a server of your own is."] = 'W walucie połączenia, w jednostce, w której rozlicza dostawca. Puste oznacza za darmo, a taki właśnie jest własny serwer.'
MESSAGES['How this model is asked'] = 'Jak odpytywany jest ten model'
MESSAGES["Each of these is this model's own. An empty box is no opinion: the instance's setting, or the provider's own default, applies."] = 'Każde z tych ustawień należy tylko do tego modelu. Puste pole oznacza brak zdania: obowiązuje ustawienie instancji albo własna wartość domyślna dostawcy.'
MESSAGES["The server's own"] = 'Własny głos serwera'
MESSAGES['Read in when a person has chosen none of their own.'] = 'Nim czytane są odpowiedzi, gdy osoba nie wybrała własnego.'
MESSAGES["0.25 to 4. A person's own speed wins."] = 'Od 0,25 do 4. Własna szybkość osoby ma pierwszeństwo.'
MESSAGES['Audio format'] = 'Format dźwięku'
MESSAGES['What the model is asked to answer in.'] = 'W czym model ma odpowiadać.'
MESSAGES['Language hint'] = 'Wskazówka językowa'
MESSAGES['A code such as en or sk. Empty lets the model detect it, which it usually does best.'] = 'Kod, na przykład en lub sk. Puste pozwala modelowi wykryć język, co zwykle wychodzi mu najlepiej.'
MESSAGES['More is slower, not always better.'] = 'Więcej znaczy wolniej, nie zawsze lepiej.'
MESSAGES['How closely to follow the prompt.'] = 'Jak ściśle trzymać się promptu.'
MESSAGES['Voices'] = 'Głosy'
MESSAGES['one voice per line'] = 'jeden głos w wierszu'
MESSAGES['The voices this model has, one per line: what a person chooses from where this model is the default. Empty asks the server each time.'] = 'Głosy tego modelu, po jednym w wierszu: z nich wybiera osoba tam, gdzie ten model jest domyślny. Puste oznacza pytanie serwera za każdym razem.'
MESSAGES['Ask the server for its voices'] = 'Zapytaj serwer o jego głosy'
MESSAGES['Sizes'] = 'Rozmiary'
MESSAGES['Width x height, one per line; the first is what a picture is drawn at when nothing asks for a size.'] = 'Szerokość x wysokość, po jednym w wierszu; w pierwszym obraz jest rysowany, gdy nic nie prosi o rozmiar.'
MESSAGES['Remove this model'] = 'Usuń ten model'
MESSAGES['It is taken off its connection, with its options and its price. Nothing is deleted at the provider.'] = 'Jest zdejmowany ze swojego połączenia razem z opcjami i ceną. U dostawcy nic nie jest usuwane.'
MESSAGES['A checkpoint the ComfyUI still has comes back, switched off, at the next refresh.'] = 'Checkpoint, który ComfyUI nadal ma, wróci wyłączony przy następnym odświeżeniu.'
MESSAGES['This is a default under Media. Removing it leaves that default pointing at nothing until you choose another there: nothing is quietly served in its place.'] = 'Ten model jest domyślny w sekcji Media. Po usunięciu ten wybór domyślny nie wskazuje na nic, dopóki nie zostanie tam wybrany inny: nic nie jest po cichu podstawiane w jego miejsce.'
MESSAGES['Remove the model “%(name)s” from %(connection)s?'] = 'Usunąć model „%(name)s” z połączenia %(connection)s?'
MESSAGES['Icon'] = 'Ikona'
MESSAGES['Limits'] = 'Limity'
MESSAGES['Longest reply'] = 'Najdłuższa odpowiedź'
MESSAGES['The endpoint says this model writes at most %(n)s tokens in one reply. A ceiling only: no request asks for all of it by default.'] = 'Punkt końcowy podaje, że ten model pisze najwyżej %(n)s tokenów w jednej odpowiedzi. To tylko pułap: domyślnie żadne żądanie nie prosi o całość.'
MESSAGES['The endpoint does not say how much this model can write in one reply.'] = 'Punkt końcowy nie podaje, ile ten model może napisać w jednej odpowiedzi.'
MESSAGES['Pages and plans'] = 'Strony i plany'
MESSAGES['Interactive use only'] = 'Tylko użycie interaktywne'
MESSAGES['Yes — from its connection, <a href="/admin/connections/%(id)s">%(name)s</a>, a provider\'s plan: a person\'s own turns only, never scheduled or background work.'] = 'Tak — z powodu jego połączenia, <a href="/admin/connections/%(id)s">%(name)s</a>, które jest planem dostawcy: tylko własne tury osoby, nigdy praca zaplanowana ani w tle.'
MESSAGES['No. Its connection allows scheduled and background work.'] = 'Nie. Jego połączenie pozwala na pracę zaplanowaną i w tle.'
MESSAGES["Every model of every connection, whatever it is for: chat, embedding, speech, pictures. A line opens the model's own page; the switch at its end turns it on or off at once."] = 'Każdy model każdego połączenia, do czegokolwiek służy: czat, embeddingi, mowa, obrazy. Wiersz otwiera własną stronę modelu; przełącznik na jego końcu od razu go włącza lub wyłącza.'
MESSAGES['The order of the chat models here is the order people see in the picker, and the <strong>default</strong> is what a new chat starts with.'] = 'Kolejność modeli czatu tutaj to kolejność widoczna w wyborze modelu, a <strong>domyślny</strong> to ten, od którego zaczyna się nowy czat.'
MESSAGES['Every capability'] = 'Każda możliwość'
MESSAGES['On or off'] = 'Włączone lub wyłączone'
MESSAGES['On and off'] = 'Włączone i wyłączone'
MESSAGES['Select every chat model on this page'] = 'Zaznacz każdy model czatu na tej stronie'
MESSAGES["Drag a chat model's handle to put the picker in order."] = 'Przeciągnij uchwyt modelu czatu, aby ustawić kolejność w wyborze modelu.'
MESSAGES['Every ComfyUI'] = 'Każdy ComfyUI'
MESSAGES["The ComfyUI this graph was written for: it needs that one's nodes and models. Offered only where that ComfyUI draws."] = 'ComfyUI, dla którego napisano ten graf: potrzebuje jego węzłów i modeli. Oferowany tylko tam, gdzie rysuje ten ComfyUI.'
MESSAGES['%(name)s was a default under Media. Choose another there: until then nothing is served by default.'] = '%(name)s: był to wybór domyślny w sekcji Media. Należy wybrać tam inny: do tego czasu domyślnie nic nie jest obsługiwane.'
MESSAGES['Overview'] = 'Przegląd'
MESSAGES['That page does not exist.'] = 'Ta strona nie istnieje.'
MESSAGES["A server of your own, or any cloud that speaks OpenAI's API. Chat and embedding models; speech and pictures too where it has them."] = 'Własny serwer albo dowolna chmura mówiąca API OpenAI. Modele czatu i embeddingów; także mowa i obrazy, jeśli je ma.'
MESSAGES['Chat models, and its speech and picture models.'] = 'Modele czatu oraz jego modele mowy i obrazów.'
MESSAGES['Chat models.'] = 'Modele czatu.'
MESSAGES['Chat models, with a balance to read.'] = 'Modele czatu, z saldem do odczytania.'
MESSAGES["Many providers' chat models behind one key."] = 'Modele czatu wielu dostawców za jednym kluczem.'
MESSAGES['Qwen and more, paid as used: chat, speech and picture models.'] = 'Qwen i inne, płatne za zużycie: modele czatu, mowy i obrazów.'
MESSAGES["A subscription, for a person's own turns only."] = 'Subskrypcja, tylko dla własnych tur osoby.'
MESSAGES['A server that transcribes and reads aloud, such as whisper.cpp or Kokoro. No chat models.'] = 'Serwer, który transkrybuje i czyta na głos, na przykład whisper.cpp lub Kokoro. Bez modeli czatu.'
MESSAGES['Pictures drawn with your own workflows and checkpoints. No chat models.'] = 'Obrazy rysowane własnymi workflowami i checkpointami. Bez modeli czatu.'
MESSAGES['This connection cannot have a model of that kind.'] = 'To połączenie nie może mieć modelu tego rodzaju.'
MESSAGES["Type the model's id."] = 'Wpisz id modelu.'
MESSAGES['That model is already here.'] = 'Ten model już tu jest.'
MESSAGES['This connection has as many models as it can keep.'] = 'To połączenie ma już tyle modeli, ile może przechowywać.'
MESSAGES["%(name)s · the chat's checkpoint, or its first"] = '%(name)s · checkpoint czatu albo jego pierwszy'
MESSAGES['The server listed no voices. Type them below.'] = 'Serwer nie wymienił żadnych głosów. Wpisz je poniżej.'
MESSAGES['Found %(count)s voices.'] = 'Znalezione głosy: %(count)s.'
MESSAGES['Only a model that is switched on, on a connection that is on, can be the default.'] = 'Domyślny może być tylko włączony model na włączonym połączeniu.'
MESSAGES['Removed.'] = 'Usunięto.'
MESSAGES['Limits and reasoning'] = 'Limity i rozumowanie'
MESSAGES['Speech server (OpenAI-compatible transcriptions and speech)'] = 'Serwer mowy (transkrypcja i mowa zgodne z OpenAI)'
MESSAGES['Picture editing'] = 'Edycja obrazów'
MESSAGES['Video'] = 'Wideo'
MESSAGES['Music'] = 'Muzyka'
MESSAGES['3D models'] = 'Modele 3D'
MESSAGES['The ComfyUI has this checkpoint.'] = 'ComfyUI ma ten checkpoint.'
MESSAGES['The ComfyUI answered, and does not list this checkpoint.'] = 'ComfyUI odpowiedział i nie wymienia tego checkpointu.'
MESSAGES['There is nothing to try for this model without generating something.'] = 'Dla tego modelu nie ma czego wypróbować bez generowania czegoś.'
MESSAGES['%(name)s has no model switched on yet. Add one under Models, then test again.'] = '%(name)s nie ma jeszcze włączonego modelu. Dodaj go w sekcji Modele, a potem przetestuj ponownie.'
MESSAGES['Import a workflow'] = 'Importuj workflow'
MESSAGES['Starters for the other kinds'] = 'Szablony startowe dla pozostałych rodzajów'
MESSAGES["One way to make each kind of thing, built on ComfyUI's own nodes. Each names model files you must have, and none has been run against your ComfyUI: add one, press Test on its page, and switch it on once Test passes."] = 'Po jednym sposobie na utworzenie każdego rodzaju rzeczy, zbudowanym na własnych węzłach ComfyUI. Każdy wymienia pliki modeli, które musisz mieć, i żaden nie został uruchomiony na Twoim ComfyUI: dodaj jeden, naciśnij Testuj na jego stronie i włącz go, gdy Testuj się powiedzie.'
MESSAGES['For pictures. Which workflow makes an edit, a video, music or a 3D model is chosen under Media.'] = 'Dla obrazów. To, który workflow tworzy edycję, wideo, muzykę lub model 3D, wybiera się w sekcji Media.'
MESSAGES['This is on'] = 'To jest włączone'
MESSAGES['On a ComfyUI, add a workflow of this kind on its Workflows tab: a starter is offered there.'] = 'W przypadku ComfyUI dodaj workflow tego rodzaju na jego karcie Workflowy: znajdziesz tam szablon startowy.'
MESSAGES['This takes minutes, so it runs as a job: the chat is answered at once and told when it is ready.'] = 'To trwa minuty, więc działa jako zadanie: czat dostaje odpowiedź od razu i dowiaduje się, gdy wynik jest gotowy.'
MESSAGES["A ComfyUI makes these with a workflow of this kind; a provider with a model of this kind. A provider's model has its own price on its page."] = 'ComfyUI tworzy je workflowem tego rodzaju; dostawca modelem tego rodzaju. Model dostawcy ma własną cenę na swojej stronie.'
MESSAGES['Price on a ComfyUI'] = 'Cena na ComfyUI'
MESSAGES['Longest, in seconds'] = 'Najdłuższy czas, w sekundach'
MESSAGES['Largest file kept, in MB'] = 'Największy przechowywany plik, w MB'
MESSAGES['Jobs one person may have at once'] = 'Zadania, które jedna osoba może mieć jednocześnie'
MESSAGES['For video, music and 3D models together.'] = 'Łącznie dla wideo, muzyki i modeli 3D.'
MESSAGES['Give up after, in minutes'] = 'Zrezygnuj po, w minutach'
MESSAGES["A starter: it was written from ComfyUI's stock nodes and has not been run against your ComfyUI. It is added switched off."] = 'Szablon startowy: został napisany ze standardowych węzłów ComfyUI i nie był uruchamiany na Twoim ComfyUI. Zostanie dodany jako wyłączony.'
MESSAGES['Imported and not saved yet: look the placeholders over, give it a name, and add it. It is added switched off.'] = 'Zaimportowany i jeszcze niezapisany: przejrzyj symbole zastępcze, nadaj mu nazwę i dodaj go. Zostanie dodany jako wyłączony.'
MESSAGES['After adding it, press Test on its page; switch it on once Test passes.'] = 'Po dodaniu naciśnij Testuj na jego stronie; włącz go, gdy Testuj się powiedzie.'
MESSAGES['What it makes'] = 'Co tworzy'
MESSAGES['A picture, an edited picture, a video, music or a 3D model. It decides which tool uses it and which file is taken from what the run saves.'] = 'Obraz, edytowany obraz, wideo, muzykę lub model 3D. Od tego zależy, które narzędzie go używa i który plik jest brany z tego, co zapisze uruchomienie.'
MESSAGES['What this workflow uses'] = 'Czego używa ten workflow'
MESSAGES['Placeholders it uses'] = 'Symbole zastępcze, których używa'
MESSAGES['Its kind requires'] = 'Jego rodzaj wymaga'
MESSAGES['(missing)'] = '(brak)'
MESSAGES['Model files it expects'] = 'Pliki modeli, których oczekuje'
MESSAGES['None named outright.'] = 'Żaden nie jest wymieniony wprost.'
MESSAGES["The files must be in the ComfyUI's model folders under exactly these names. Nothing here checks that: Test does."] = 'Pliki muszą znajdować się w folderach modeli ComfyUI dokładnie pod tymi nazwami. Tutaj nic tego nie sprawdza: robi to Testuj.'
MESSAGES['Last test failed: %(why)s'] = 'Ostatni test nie powiódł się: %(why)s'
MESSAGES['Last test passed.'] = 'Ostatni test się powiódł.'
MESSAGES['Not tested against a ComfyUI yet.'] = 'Jeszcze nie testowano na ComfyUI.'
MESSAGES['Runs the saved workflow once against its ComfyUI. It can take minutes.'] = 'Uruchamia zapisany workflow raz na jego ComfyUI. Może to potrwać minuty.'
MESSAGES['Test this workflow'] = 'Testuj ten workflow'
MESSAGES['Paste or choose a workflow exported from ComfyUI with <strong>Export (API)</strong>. You are shown where placeholders would go before anything is changed, and nothing is saved until you add it.'] = 'Wklej lub wybierz workflow wyeksportowany z ComfyUI przez <strong>Export (API)</strong>. Zanim cokolwiek się zmieni, zobaczysz, gdzie trafiłyby symbole zastępcze, i nic nie zostanie zapisane, dopóki go nie dodasz.'
MESSAGES['A file'] = 'Plik'
MESSAGES['Or pasted'] = 'Lub wklejony'
MESSAGES['Read it'] = 'Odczytaj'
MESSAGES['%(n)s nodes were read. Below is each place a placeholder is proposed, from what kind of node it is. Untick what you do not want; nothing else in the workflow is touched.'] = 'Odczytano węzły: %(n)s. Poniżej jest każde miejsce, w którym proponowany jest symbol zastępczy, zależnie od rodzaju węzła. Odznacz to, czego nie chcesz; nic innego w workflow nie zostanie ruszone.'
MESSAGES['Read from its save nodes. Change it if that is wrong.'] = 'Odczytane z jego węzłów zapisu. Zmień to, jeśli jest błędne.'
MESSAGES['in node %(node)s (%(cls)s), input %(input)s'] = 'w węźle %(node)s (%(cls)s), wejście %(input)s'
MESSAGES['now: %(value)s'] = 'teraz: %(value)s'
MESSAGES['Nothing was proposed.'] = 'Niczego nie zaproponowano.'
MESSAGES['Use these and continue'] = 'Użyj tych i kontynuuj'
MESSAGES['Waiting to start'] = 'Czeka na start'
MESSAGES['Being made'] = 'W trakcie tworzenia'
MESSAGES['Cancelled'] = 'Anulowane'
MESSAGES['Given up on'] = 'Porzucone'
MESSAGES['A workflow of this kind needs %(placeholder)s, and this one never uses it.'] = 'Workflow tego rodzaju wymaga %(placeholder)s, a ten nigdzie go nie używa.'
MESSAGES['There is no ComfyUI connection to test it on.'] = 'Nie ma połączenia ComfyUI, na którym można by go przetestować.'
MESSAGES['It did not pass: %(why)s'] = 'Test się nie powiódł: %(why)s'
MESSAGES['It ran on %(name)s and made: %(what)s'] = 'Uruchomiono na %(name)s i utworzono: %(what)s'
MESSAGES['That job no longer exists.'] = 'To zadanie już nie istnieje.'
MESSAGES['per second'] = 'za sekundę'
MESSAGES['per track'] = 'za utwór'
MESSAGES['per model'] = 'za model'
MESSAGES['What came back is not a picture.'] = 'To, co wróciło, nie jest obrazem.'
MESSAGES['What came back is not a video.'] = 'To, co wróciło, nie jest wideo.'
MESSAGES['What came back is not sound.'] = 'To, co wróciło, nie jest dźwiękiem.'
MESSAGES['What came back is not a 3D model this instance knows.'] = 'To, co wróciło, nie jest modelem 3D, który ta instancja zna.'
MESSAGES['The file could not be given a name.'] = 'Nie udało się nadać plikowi nazwy.'
MESSAGES['That is not a picture this instance can send.'] = 'To nie jest obraz, który ta instancja może wysłać.'
MESSAGES['That picture is larger than the provider takes for editing.'] = 'Ten obraz jest większy, niż dostawca przyjmuje do edycji.'
MESSAGES['The provider accepted the request but named no task.'] = 'Dostawca przyjął żądanie, ale nie podał żadnego zadania.'
MESSAGES['The provider could not make it.'] = 'Dostawca nie zdołał tego utworzyć.'
MESSAGES['The provider no longer knows this task.'] = 'Dostawca nie zna już tego zadania.'
MESSAGES['Resolutions'] = 'Rozdzielczości'
MESSAGES['Of 480P, 720P and 1080P, the ones this model takes, separated by commas. The first is the one asked for.'] = 'Spośród 480P, 720P i 1080P te, które ten model przyjmuje, oddzielone przecinkami. Pierwsza jest tą, o którą się prosi.'
MESSAGES['Sign-in provider'] = 'Dostawca logowania'
MESSAGES['This client ID is pinned to <code>%(issuer)s</code>, the provider this server named when the client was first used. A sign-in is refused, and the secret sent nowhere, if the server later names another.'] = 'Ten identyfikator klienta jest przypięty do <code>%(issuer)s</code>, dostawcy wskazanego przez ten serwer przy pierwszym użyciu klienta. Jeśli serwer wskaże później innego, logowanie zostanie odrzucone, a sekret nie zostanie nigdzie wysłany.'
MESSAGES['Re-pin at the next sign-in'] = 'Przypnij ponownie przy następnym logowaniu'
MESSAGES['Re-pinning signs everyone out of this server.'] = 'Ponowne przypięcie wylogowuje wszystkich z tego serwera.'
MESSAGES['Too many archives are being read at the moment. Open it again shortly.'] = 'W tej chwili odczytywanych jest zbyt wiele archiwów. Otwórz je ponownie za chwilę.'
MESSAGES['%(name)s takes the provider it names at the next sign-in.'] = '%(name)s przyjmie dostawcę, którego wskaże przy następnym logowaniu.'
MESSAGES['The reply to this was not recorded.'] = 'Odpowiedź na to nie została zapisana.'

# --- An editor's models: autocomplete and main ---
MESSAGES['Autocomplete'] = 'Autouzupełnianie'
MESSAGES['autocomplete default'] = 'domyślny dla autouzupełniania'
MESSAGES['What an editor asks for while a person types: the text to insert at the cursor. A small, fast model suits it best.'] = 'To, o co edytor prosi podczas pisania: tekst do wstawienia w miejscu kursora. Najlepiej sprawdza się mały, szybki model.'
MESSAGES['Allowed for autocomplete'] = 'Dozwolony do autouzupełniania'
MESSAGES['While no model is ticked, people may choose any of their chat models for autocomplete. Once one is ticked, only the ticked models can be chosen.'] = 'Dopóki żaden model nie jest zaznaczony, każdy może wybrać do autouzupełniania dowolny ze swoich modeli czatu. Gdy choć jeden jest zaznaczony, można wybrać tylko zaznaczone modele.'
MESSAGES["The instance's autocomplete model"] = 'Model autouzupełniania instancji'
MESSAGES['Stop using this model as the default'] = 'Przestań używać tego modelu jako domyślnego'
MESSAGES['Make this the autocomplete default'] = 'Ustaw jako domyślny dla autouzupełniania'
MESSAGES['This model is what a person completes with until they choose their own in their settings.'] = 'Tym modelem uzupełnia się tekst, dopóki ktoś nie wybierze własnego w swoich ustawieniach.'
MESSAGES['The default is %(model)s: what a person completes with until they choose their own in their settings.'] = 'Domyślny to %(model)s: nim uzupełnia się tekst, dopóki ktoś nie wybierze własnego w swoich ustawieniach.'
MESSAGES["No default is set: autocomplete waits for each person's own choice in their settings."] = 'Nie ustawiono modelu domyślnego: autouzupełnianie czeka na własny wybór każdej osoby w jej ustawieniach.'
MESSAGES['Models in an editor'] = 'Modele w edytorze'
MESSAGES['What LLeMbas uses in an editor signed in as you: Neovim, VS Code and the workspace of LLeMbas Desktop. Two separate choices, which may be the same model.'] = 'To, czego LLeMbas używa w edytorze zalogowanym na to konto: Neovim, VS Code i obszar roboczy LLeMbas Desktop. Dwa osobne wybory, które mogą wskazywać ten sam model.'
MESSAGES['Autocomplete model'] = 'Model autouzupełniania'
MESSAGES['Use the instance default (%(model)s)'] = 'Użyj domyślnego ustawienia instancji (%(model)s)'
MESSAGES['Use the instance default (none is set)'] = 'Użyj domyślnego ustawienia instancji (nie ustawiono)'
MESSAGES['Writes the text an editor offers while you type. A small, fast model suits it best.'] = 'Pisze tekst, który edytor podpowiada podczas pisania. Najlepiej sprawdza się mały, szybki model.'
MESSAGES['An administrator chose which models can be used for it.'] = 'Administrator wybrał, których modeli można do tego używać.'
MESSAGES['Main model'] = 'Model główny'
MESSAGES['No choice: start as a new session does'] = 'Bez wyboru: zaczynaj jak nowa sesja'
MESSAGES['Answers a question about your code, rewrites a selection and starts a chat in an editor.'] = 'Odpowiada na pytanie o kod, przepisuje zaznaczenie i rozpoczyna czat w edytorze.'
MESSAGES['The instance has no autocomplete model now.'] = 'Instancja nie ma teraz modelu autouzupełniania.'
MESSAGES['An embedding model cannot write text.'] = 'Model osadzeń nie potrafi pisać tekstu.'
MESSAGES["Now the instance's autocomplete model."] = 'To jest teraz model autouzupełniania instancji.'
MESSAGES['Editor models updated.'] = 'Modele edytora zaktualizowane.'
MESSAGES['That is an embedding model: it cannot write text.'] = 'To model osadzeń: nie potrafi pisać tekstu.'
MESSAGES['That model is not allowed for autocomplete here.'] = 'Ten model nie jest tu dozwolony do autouzupełniania.'
MESSAGES['A model is named by its id, or null for none.'] = 'Model podaje się przez jego id albo null dla żadnego.'

# --- A linked computer's files ---
MESSAGES['Nothing here.'] = 'Nic tu nie ma.'
MESSAGES['This computer shares no folder. Its LLeMbas CLI decides which it shares.'] = 'Ten komputer nie udostępnia żadnego folderu. O tym, które udostępnia, decyduje jego LLeMbas CLI.'
MESSAGES['protected'] = 'chronione'
MESSAGES['outside the shared folders'] = 'poza udostępnionymi folderami'
MESSAGES['Download %(name)s'] = 'Pobierz %(name)s'
MESSAGES['Only the first entries of this folder are listed.'] = 'Wymieniono tylko pierwsze pozycje tego folderu.'
MESSAGES['Back to this computer'] = 'Wróć do tego komputera'
MESSAGES['Linked computers'] = 'Połączone komputery'
MESSAGES['linked computer'] = 'połączony komputer'
MESSAGES['A linked computer'] = 'Połączony komputer'
MESSAGES['No file was named.'] = 'Nie podano żadnego pliku.'
MESSAGES['That text is over 1 MB: too large to save from an editor here.'] = 'Ten tekst ma ponad 1 MB: jest za duży, by zapisać go tutaj z edytora.'
MESSAGES['This save does not say what it is based on.'] = 'Ten zapis nie podaje, na czym się opiera.'
MESSAGES['This file changed on the computer since you opened it. Reload it, or save anyway.'] = 'Ten plik zmienił się na komputerze od chwili otwarcia. Wczytaj go ponownie albo zapisz mimo to.'
MESSAGES['No folder was named.'] = 'Nie podano żadnego folderu.'
MESSAGES['%(n)s file(s) uploaded.'] = 'Przesłano plików: %(n)s.'
MESSAGES['`%(name)s` is required: a path on the computer.'] = '`%(name)s` jest wymagane: ścieżka na komputerze.'
MESSAGES['`base` is a hash, or null for a new file.'] = '`base` to hash albo null dla nowego pliku.'
MESSAGES["`text` is required: the file's text."] = '`text` jest wymagane: tekst pliku.'
MESSAGES['An uploaded file has no name.'] = 'Przesłany plik nie ma nazwy.'
MESSAGES['%(name)s is larger than this instance takes in one upload (%(mb)s MB).'] = '%(name)s jest większy, niż ta instancja przyjmuje w jednym przesłaniu (%(mb)s MB).'
MESSAGES['That computer is not one of yours, or is not linked to this account.'] = 'Ten komputer nie należy do tego konta albo nie jest z nim połączony.'
MESSAGES['This computer is not linked right now.'] = 'Ten komputer nie jest teraz połączony.'
MESSAGES["This computer's LLeMbas CLI is too old to show its files here. Update it there."] = 'LLeMbas CLI tego komputera jest za stare, by pokazać tutaj jego pliki. Zaktualizuj je tam.'
MESSAGES['The computer did not answer.'] = 'Komputer nie odpowiedział.'
MESSAGES['The computer answered with something this server cannot read.'] = 'Komputer odpowiedział czymś, czego ten serwer nie potrafi odczytać.'
MESSAGES['That file is larger than can be sent through this server.'] = 'Ten plik jest większy, niż można przesłać przez ten serwer.'
MESSAGES['The file changed on the computer while it was read.'] = 'Plik zmienił się na komputerze podczas odczytu.'

# --- A linked computer's files: names, batches, files that run code ---
MESSAGES['A name is one name: no slash in it.'] = 'Nazwa to jedna nazwa: bez ukośnika.'
MESSAGES['`paths` is required: a list of paths.'] = '`paths` jest wymagane: lista ścieżek.'
MESSAGES['Too many paths in one request.'] = 'Za dużo ścieżek w jednym żądaniu.'
MESSAGES['this computer does not let files that run code be changed from here'] = 'ten komputer nie pozwala stąd zmieniać plików, które uruchamiają kod'
MESSAGES['This computer does not let files that run code be changed from here.'] = 'Ten komputer nie pozwala stąd zmieniać plików, które uruchamiają kod.'

# --- The editor's context with a message ---
MESSAGES['`editor` is an object: what is open in the editor.'] = '`editor` to obiekt: to, co jest otwarte w edytorze.'

# --- Skills and Notes: the central store, its queue and its settings ---
MESSAGES['Skills and notes'] = 'Umiejętności i notatki'
MESSAGES['As for all notes'] = 'Jak dla wszystkich notatek'
MESSAGES['Manual: only a person edits'] = 'Ręcznie: edytuje tylko człowiek'
MESSAGES["Approve: an agent's change waits"] = 'Zatwierdzanie: zmiana agenta czeka'
MESSAGES['Auto: applied at once'] = 'Automatycznie: stosowana od razu'
MESSAGES['One collection of skills and notes for every agent connected to this instance, kept as files in a git repository in the data folder. Every change is a commit that says who made it.'] = 'Jeden zbiór umiejętności i notatek dla każdego agenta połączonego z tą instancją, przechowywany jako pliki w repozytorium git w folderze danych. Każda zmiana to commit, który mówi, kto ją wprowadził.'
MESSAGES['Who may change what'] = 'Kto może co zmieniać'
MESSAGES["The level alone decides, on every route: the MCP tools, a chat's skill tools and these pages. A skill is an instruction agents follow, so who changes one matters."] = 'Decyduje wyłącznie poziom, na każdej drodze: narzędzia MCP, narzędzia umiejętności w czacie i te strony. Umiejętność to instrukcja, którą kierują się agenci, więc ma znaczenie, kto ją zmienia.'
MESSAGES['Changing skills'] = 'Zmienianie umiejętności'
MESSAGES["Adding, editing and removing a skill, and the main skill's prose."] = 'Dodawanie, edycja i usuwanie umiejętności oraz tekst umiejętności głównej.'
MESSAGES['Adding notes'] = 'Dodawanie notatek'
MESSAGES['A new note, adding to one, and confirming one.'] = 'Nowa notatka, dopisanie do notatki i jej potwierdzenie.'
MESSAGES["Changing somebody else's note"] = 'Zmiana cudzej notatki'
MESSAGES['Changing, archiving or removing what another account or another agent wrote.'] = 'Zmiana, archiwizacja lub usunięcie tego, co napisało inne konto lub inny agent.'
MESSAGES['Who approves skills'] = 'Kto zatwierdza umiejętności'
MESSAGES['Instance administrators'] = 'Administratorzy instancji'
MESSAGES["Administrators, and each organisation's owners and admins"] = 'Administratorzy oraz właściciele i administratorzy każdej organizacji'
MESSAGES["They also edit skills by hand; anybody else's edit waits."] = 'Oni także edytują umiejętności ręcznie; edycja każdego innego czeka.'
MESSAGES['Who approves changes to notes'] = 'Kto zatwierdza zmiany w notatkach'
MESSAGES["The note's author, the account that asked, or an administrator"] = 'Autor notatki, konto, które poprosiło, lub administrator'
MESSAGES['Only somebody who can see the note: a data group stays closed to everybody outside it.'] = 'Tylko ktoś, kto widzi notatkę: grupa danych pozostaje zamknięta dla wszystkich spoza niej.'
MESSAGES['By kind of note'] = 'Według rodzaju notatki'
MESSAGES['Seen in every data group'] = 'Widoczne w każdej grupie danych'
MESSAGES['Remote repository'] = 'Zdalne repozytorium'
MESSAGES["Optional. A git repository of yours that keeps a second copy of the store, reached over https or ssh — on a hosting service or on a server of your own. LLeMbas sends every change there, and takes in the changes made there when they continue from its own. When both sides have changed it stops and says so here; it never merges."] = "Opcjonalne. Własne repozytorium git, które przechowuje drugą kopię magazynu, dostępne przez https lub ssh — w serwisie hostingowym albo na własnym serwerze. LLeMbas wysyła tam każdą zmianę i przyjmuje zmiany wprowadzone tam, gdy następują po jego własnych. Gdy zmieniły się obie strony, zatrzymuje się i mówi o tym tutaj; nigdy nie scala."
MESSAGES['Whoever can read the remote repository reads every skill and every note in it, whatever data group a note belongs to. Data groups are kept by LLeMbas, not by git.'] = 'Kto może czytać zdalne repozytorium, czyta każdą umiejętność i każdą notatkę w nim, niezależnie od grupy danych notatki. Grup danych pilnuje LLeMbas, nie git.'
MESSAGES['In sync'] = 'Zsynchronizowane'
MESSAGES['Diverged: syncing has stopped'] = 'Rozbieżność: synchronizacja zatrzymana'
MESSAGES['Refused what the remote sent'] = 'Odrzucono to, co przysłało zdalne repozytorium'
MESSAGES['Could not reach the remote'] = 'Nie udało się połączyć ze zdalnym repozytorium'
MESSAGES['Not synced yet'] = 'Jeszcze nie zsynchronizowano'
MESSAGES['%(when)s UTC'] = '%(when)s UTC'
MESSAGES['Sync now'] = 'Synchronizuj teraz'
MESSAGES["Take the remote's side? What this instance has is first kept as a branch in the remote, then the store follows the remote."] = 'Przyjąć stronę zdalnego repozytorium? To, co ma ta instancja, zostanie najpierw zachowane jako gałąź w zdalnym repozytorium, potem magazyn podąży za zdalnym.'
MESSAGES["Take the remote's side"] = 'Przyjmij stronę zdalnego repozytorium'
MESSAGES['https://… or ssh://… (or user@host:path). Empty: no remote.'] = 'https://… lub ssh://… (albo user@host:path). Puste: brak zdalnego repozytorium.'
MESSAGES['Branch'] = 'Gałąź'
MESSAGES['User name (https)'] = 'Nazwa użytkownika (https)'
MESSAGES['Many hosts take any name with a token.'] = 'Wiele serwerów przyjmuje z tokenem dowolną nazwę.'
MESSAGES['Token (https)'] = 'Token (https)'
MESSAGES['Set. Leave empty to keep it.'] = 'Ustawiony. Zostaw puste, aby go zachować.'
MESSAGES['Stored encrypted and never shown again.'] = 'Przechowywany zaszyfrowany i nigdy więcej niepokazywany.'
MESSAGES['Private key (ssh)'] = 'Klucz prywatny (ssh)'
MESSAGES["A key without a passphrase, made for this purpose only. Stored encrypted and never shown again. The first connection remembers the host's key; if the host later shows another, the connection is refused until you forget the remembered keys below."] = 'Klucz bez hasła, utworzony tylko w tym celu. Przechowywany zaszyfrowany i nigdy więcej niepokazywany. Pierwsze połączenie zapamiętuje klucz serwera; jeśli serwer później pokaże inny, połączenie jest odrzucane, dopóki nie zapomnisz zapamiętanych kluczy poniżej.'
MESSAGES['Save and sync'] = 'Zapisz i synchronizuj'
MESSAGES['Upkeep'] = 'Utrzymanie'
MESSAGES['%(skills)s skills in the store; %(waiting)s changes waiting. The files are the truth: the index used for lookups can be made again from them at any time.'] = 'Umiejętności w magazynie: %(skills)s; oczekujące zmiany: %(waiting)s. Prawdą są pliki: indeks używany do wyszukiwania można w każdej chwili odtworzyć z nich.'
MESSAGES['Forget remembered host keys'] = 'Zapomnij zapamiętane klucze serwerów'
MESSAGES['Notes'] = 'Notatki'
MESSAGES['What agents and people found out and wrote down: plans, findings, incidents. A note belongs to the data group it was written under and is seen there, unless it is shared.'] = 'To, czego agenci i ludzie się dowiedzieli i co zapisali: plany, ustalenia, incydenty. Notatka należy do grupy danych, w której ją napisano, i tam jest widoczna, chyba że jest udostępniona.'
MESSAGES['Subject'] = 'Temat'
MESSAGES['All kinds'] = 'Wszystkie rodzaje'
MESSAGES['Status'] = 'Stan'
MESSAGES['Current'] = 'Bieżące'
MESSAGES['No notes match.'] = 'Żadna notatka nie pasuje.'
MESSAGES['No notes yet.'] = 'Nie ma jeszcze notatek.'
MESSAGES['Shared'] = 'Udostępniona'
MESSAGES['confirmed %(date)s'] = 'potwierdzono %(date)s'
MESSAGES['New note'] = 'Nowa notatka'
MESSAGES['Title'] = 'Tytuł'
MESSAGES['Subjects'] = 'Tematy'
MESSAGES['The words it is looked up by, with commas between.'] = 'Słowa, po których się jej szuka, rozdzielone przecinkami.'
MESSAGES['Summary'] = 'Podsumowanie'
MESSAGES['One line: what a lookup shows.'] = 'Jeden wiersz: to, co pokazuje wyszukiwanie.'
MESSAGES['Text'] = 'Tekst'
MESSAGES['Markdown. Never a password, a key or a token.'] = 'Markdown. Nigdy hasło, klucz ani token.'
MESSAGES['Add the note'] = 'Dodaj notatkę'
MESSAGES['Say you checked this note and it is still true.'] = 'Potwierdź, że sprawdzono tę notatkę i nadal jest prawdziwa.'
MESSAGES['Confirm'] = 'Potwierdź'
MESSAGES['said by the caller'] = 'według wywołującego'
MESSAGES['Created'] = 'Utworzono'
MESSAGES['Updated'] = 'Zaktualizowano'
MESSAGES['Last confirmed'] = 'Ostatnio potwierdzono'
MESSAGES['Add to this note'] = 'Dopisz do tej notatki'
MESSAGES['Goes at the end, dated and signed. Nothing already there changes.'] = 'Trafia na koniec, z datą i podpisem. Nic z tego, co już tam jest, się nie zmienia.'
MESSAGES['Keeping'] = 'Przechowywanie'
MESSAGES['Bring back'] = 'Przywróć'
MESSAGES['Archive'] = 'Archiwizuj'
MESSAGES['A shared note is seen in every data group, by every provider.'] = 'Udostępnioną notatkę widzi każda grupa danych i każdy dostawca.'
MESSAGES['Stop sharing'] = 'Przestań udostępniać'
MESSAGES['Share with every data group'] = 'Udostępnij każdej grupie danych'
MESSAGES['Remove this note? It stays in the history.'] = 'Usunąć tę notatkę? Pozostanie w historii.'
MESSAGES['Remove the note'] = 'Usuń notatkę'
MESSAGES['from the remote'] = 'ze zdalnego repozytorium'
MESSAGES['brought in'] = 'przeniesione'
MESSAGES['approved by %(name)s'] = 'zatwierdził(a) %(name)s'
MESSAGES['Change %(sha)s'] = 'Zmiana %(sha)s'
MESSAGES['Nothing to show for this change.'] = 'Nie ma nic do pokazania dla tej zmiany.'
MESSAGES['Main skill'] = 'Umiejętność główna'
MESSAGES["How things are done here, written down once for every agent connected to this instance. Agents read them over the instance's MCP endpoint, and change them as the policy allows."] = 'Jak się tu robi różne rzeczy, zapisane raz dla każdego agenta połączonego z tą instancją. Agenci czytają je przez punkt końcowy MCP tej instancji i zmieniają tak, jak pozwalają zasady.'
MESSAGES['Category'] = 'Kategoria'
MESSAGES['All categories'] = 'Wszystkie kategorie'
MESSAGES['No skills match.'] = 'Żadna umiejętność nie pasuje.'
MESSAGES['No skills yet. Write the first one below, or let an agent add one.'] = 'Nie ma jeszcze umiejętności. Napisz pierwszą poniżej albo pozwól agentowi ją dodać.'
MESSAGES['Pinned'] = 'Przypięta'
MESSAGES['%(count)s reads in 30 days'] = 'Odczyty w ciągu 30 dni: %(count)s'
MESSAGES['New skill'] = 'Nowa umiejętność'
MESSAGES['Lowercase letters, digits and dashes.'] = 'Małe litery, cyfry i łączniki.'
MESSAGES['Group in the category'] = 'Grupa w kategorii'
MESSAGES['When to use it'] = 'Kiedy jej używać'
MESSAGES['One line. It is what an agent reads to decide whether to open the skill.'] = 'Jeden wiersz. To on decyduje, czy agent otworzy umiejętność.'
MESSAGES['Instructions'] = 'Instrukcje'
MESSAGES['Markdown. Headings make the sections an agent reads one at a time.'] = 'Markdown. Nagłówki tworzą sekcje, które agent czyta pojedynczo.'
MESSAGES['Add the skill'] = 'Dodaj umiejętność'
MESSAGES["A skill is shared by everyone here, so what you write waits for an administrator's approval."] = 'Umiejętność jest tu wspólna dla wszystkich, więc to, co napiszesz, czeka na zatwierdzenie przez administratora.'
MESSAGES['Waiting for approval'] = 'Czeka na zatwierdzenie'
MESSAGES['Changes agents asked for that the policy holds until a person says yes. Nothing here is applied yet.'] = 'Zmiany, o które poprosili agenci i które zasady wstrzymują, dopóki człowiek nie powie tak. Nic z tego nie jest jeszcze zastosowane.'
MESSAGES['Nothing is waiting.'] = 'Nic nie czeka.'
MESSAGES['skill'] = 'umiejętność'
MESSAGES['note'] = 'notatka'
MESSAGES['Reason'] = 'Powód'
MESSAGES['Through'] = 'Przez'
MESSAGES['The text changed since this was proposed, so it can no longer be applied as it is.'] = 'Tekst zmienił się od czasu propozycji, więc nie można jej już zastosować w tej postaci.'
MESSAGES['This would remove it.'] = 'To by ją usunęło.'
MESSAGES['A word back (optional)'] = 'Słowo w odpowiedzi (opcjonalnie)'
MESSAGES['The agent that asked can read it.'] = 'Agent, który prosił, może je przeczytać.'
MESSAGES['Reject'] = 'Odrzuć'
MESSAGES['Decided lately'] = 'Ostatnio rozstrzygnięte'
MESSAGES['Approved'] = 'Zatwierdzono'
MESSAGES['Rejected'] = 'Odrzucono'
MESSAGES['Set aside'] = 'Odłożono'
MESSAGES['decided by %(name)s'] = 'rozstrzygnął(-ęła) %(name)s'
MESSAGES['%-d %b %Y, %H:%M'] = '%-d %b %Y, %H:%M'
MESSAGES['A pinned skill is listed first among the main skills.'] = 'Przypięta umiejętność jest wymieniana jako pierwsza wśród umiejętności głównych.'
MESSAGES['Unpin'] = 'Odepnij'
MESSAGES['Pin'] = 'Przypnij'
MESSAGES['Last changed by %(name)s'] = 'Ostatnio zmienił(a) %(name)s'
MESSAGES['The main skill is what every agent reads first: your conventions for how skills and notes are used here. Only this prose is edited; the list of skills below it is made by LLeMbas.'] = 'Umiejętność główną każdy agent czyta jako pierwszą: twoje zwyczaje dotyczące tego, jak korzysta się tu z umiejętności i notatek. Edytuje się tylko ten tekst; listę umiejętności pod nim tworzy LLeMbas.'
MESSAGES['Why (optional)'] = 'Dlaczego (opcjonalnie)'
MESSAGES['Kept with the change in the history.'] = 'Zachowywane wraz ze zmianą w historii.'
MESSAGES['The list agents are given'] = 'Lista, którą otrzymują agenci'
MESSAGES['No skills yet.'] = 'Nie ma jeszcze umiejętności.'
MESSAGES['Remove this skill? It stays in the history.'] = 'Usunąć tę umiejętność? Pozostanie w historii.'
MESSAGES['Remove the skill'] = 'Usuń umiejętność'
MESSAGES['The store has no remote now.'] = 'Magazyn nie ma teraz zdalnego repozytorium.'
MESSAGES['The store and its remote agree.'] = 'Magazyn i jego zdalne repozytorium są zgodne.'
MESSAGES['The remote could not be reached.'] = 'Nie udało się połączyć ze zdalnym repozytorium.'
MESSAGES['The remembered host keys were forgotten.'] = 'Zapamiętane klucze serwerów zostały zapomniane.'
MESSAGES['The index was rebuilt from the files.'] = 'Indeks został odtworzony z plików.'
MESSAGES['Not applied yet: the change waits in the queue for approval.'] = 'Jeszcze nie zastosowano: zmiana czeka w kolejce na zatwierdzenie.'
MESSAGES['Nothing changed.'] = 'Nic się nie zmieniło.'
MESSAGES['That change is no longer waiting.'] = 'Ta zmiana już nie czeka.'
MESSAGES['Approved and applied.'] = 'Zatwierdzono i zastosowano.'
MESSAGES['Rejected.'] = 'Odrzucono.'
MESSAGES['That skill no longer exists.'] = 'Ta umiejętność już nie istnieje.'
MESSAGES['That note no longer exists.'] = 'Ta notatka już nie istnieje.'
MESSAGES["This file's header names a field more than once (%(fields)s). The first is the one that is read."] = 'Nagłówek tego pliku wymienia pole więcej niż raz (%(fields)s). Czytane jest pierwsze.'
MESSAGES['This request is larger than %(size)s, the most this address takes.'] = 'To żądanie jest większe niż %(size)s, najwięcej, ile przyjmuje ten adres.'
MESSAGES['Changing your password signs out your other browser sessions; you stay signed in here. Apps and linked computers stay signed in unless you tick the box below.'] = 'Zmiana hasła wylogowuje pozostałe sesje w przeglądarkach; tutaj pozostajesz zalogowany. Aplikacje i połączone komputery pozostają zalogowane, chyba że zaznaczysz pole poniżej.'
MESSAGES['Also sign out every app and linked computer'] = 'Wyloguj też wszystkie aplikacje i połączone komputery'
MESSAGES['Every API token is revoked, linked computers have to be linked again, and open terminals close.'] = 'Wszystkie tokeny API zostają unieważnione, połączone komputery trzeba połączyć ponownie, a otwarte terminale się zamykają.'
MESSAGES['Signs them out everywhere: every browser session, every app and linked computer (their API tokens are revoked), and open terminals close. An administrator resetting a password usually means the account is compromised or the person has gone.'] = 'Wylogowuje tę osobę wszędzie: z każdej sesji przeglądarki, aplikacji i połączonego komputera (jej tokeny API zostają unieważnione), a otwarte terminale się zamykają. Reset hasła przez administratora zwykle oznacza, że konto zostało przejęte albo osoba odeszła.'
MESSAGES['Password reset. Every browser session, app and linked computer of this account is signed out, and its open terminals are closed.'] = 'Hasło zresetowane. Wszystkie sesje przeglądarek, aplikacje i połączone komputery tego konta są wylogowane, a jego otwarte terminale zamknięte.'
MESSAGES['Password changed. Your other browser sessions are signed out; apps and linked computers stay signed in.'] = 'Hasło zmienione. Pozostałe sesje w przeglądarkach są wylogowane; aplikacje i połączone komputery pozostają zalogowane.'
MESSAGES['Password changed. Your other browser sessions, every app and every linked computer are signed out, and open terminals are closed.'] = 'Hasło zmienione. Pozostałe sesje w przeglądarkach, wszystkie aplikacje i wszystkie połączone komputery są wylogowane, a otwarte terminale zamknięte.'
