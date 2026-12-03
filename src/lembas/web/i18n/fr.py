"""Français (French).

Keyed by the English source text, as `web/i18n/__init__.py` explains: a missing
entry renders the English. Made in 2.1.0 from the Slovak catalogue's set of
strings; `tests/test_translations.py` keeps it honest (no orphans, placeholders
kept, nothing empty).
"""

from __future__ import annotations

# What this language calls itself, as the language menus show it.
NAME = "Français"

# Dates: the month in the form a date with a day number wants, and the days, Monday first.
MONTHS = ("janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre")
DAYS = ("lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche")

MESSAGES: dict[str, str] = {
    "Currency": "Devise",
    "Chat models": "Modèles de conversation",
    "Embedding": "Embeddings",
    "Image review": "Examen d'images",
    "connections": "connexions",
    "Added to every reply, whatever its length.": "Ajouté à chaque réponse, quelle que soit sa longueur.",
    "Cached input": "Entrée en cache",
    "Input": "Entrée",
    "Output": "Sortie",
    "Per million prompt tokens.": "Par million de jetons de prompt.",
    "Per million the server had cached; the input price when empty.": "Par million de jetons que le serveur avait en cache ; vide = prix de l'entrée.",
    "Per million tokens of thinking; the output price when empty.": "Par million de jetons de réflexion ; vide = prix de la sortie.",
    "Per million tokens written.": "Par million de jetons écrits.",
    "Per reply": "Par réponse",
    "Backed up and requested. The service will restart in a moment.": "Sauvegarde faite et demande envoyée. Le service va redémarrer dans un instant.",
    "It will be installed as soon as nothing is running and nobody is active.": "Elle sera installée dès que plus rien ne tournera et que personne ne sera actif.",
    "Approved. The device is signing in now; you can close this page.": "Approuvé. L'appareil se connecte maintenant ; vous pouvez fermer cette page.",
    "Denied. The device was not signed in.": "Refusé. L'appareil n'a pas été connecté.",
    "The device did not answer.": "L'appareil n'a pas répondu.",
    "This device is not linked right now.": "Cet appareil n'est pas relié pour le moment.",
    "You may not sign devices in to this instance.": "Vous n'avez pas le droit de connecter des appareils à cette instance.",
    "%H:%M on %A %-d %B": "%H:%M, le %A %-d %B",
    "Everything models remembered about you has been forgotten.": "Tout ce que les modèles avaient retenu sur vous a été oublié.",
    "Nothing was deleted.": "Rien n'a été supprimé.",
    "There is no such reset.": "Cette réinitialisation n'existe pas.",
    "There was nothing to delete.": "Il n'y avait rien à supprimer.",
    "Type %(word)s to confirm a full reset. Nothing was deleted.": "Tapez %(word)s pour confirmer une réinitialisation complète. Rien n'a été supprimé.",
    "You have started over. Your account and settings are as they were.": "Vous avez tout recommencé. Votre compte et vos paramètres sont restés tels quels.",
    "Your chats and folders have been deleted.": "Vos conversations et vos dossiers ont été supprimés.",
    "Your password is not correct, so nothing was deleted.": "Votre mot de passe n'est pas correct, donc rien n'a été supprimé.",
    "Choose at least one thing the token may do.": "Choisissez au moins une chose que le jeton peut faire.",
    "Revoked.": "Révoqué.",
    "Revoked. Anything using it is signed out now.": "Révoqué. Tout ce qui l'utilisait est maintenant déconnecté.",
    "You may not make API tokens.": "Vous n'avez pas le droit de créer des jetons d'API.",
    "You may not read the audit log.": "Vous n'avez pas le droit de lire le journal d'audit.",
    "Accept work from this instance as a linked device": "Accepter du travail de cette instance en tant qu'appareil relié",
    "Read every account and its usage": "Lire tous les comptes et leur consommation",
    "Read the audit log": "Lire le journal d'audit",
    "Use your models, and spend your usage": "Utiliser vos modèles et consommer votre quota",
    "%(n)s hours after the last message": "%(n)s heures après le dernier message",
    "%(n)s minutes after the last message": "%(n)s minutes après le dernier message",
    "1 hour after the last message": "1 heure après le dernier message",
    "when you leave it": "quand vous la quittez",
    "API key": "Clé d'API",
    "Base URL": "URL de base",
    "Data group": "Groupe de données",
    "Extra headers": "En-têtes supplémentaires",
    "GET": "GET",
    "HTTP-Referer: https://example.org": "HTTP-Referer: https://example.org",
    "Holds one model at a time": "Ne garde qu'un modèle à la fois",
    "How to ask it to unload": "Comment lui demander de décharger",
    "Name": "Nom",
    "No key set": "Aucune clé définie",
    "No unload call": "Aucun appel de déchargement",
    "POST": "POST",
    "Save": "Enregistrer",
    'Tick this for llama-swap in front of one GPU, or anything else that unloads one model to serve another. A model here may then be its own subagent, but never send a subagent to another model on this connection: loading it would unload the model whose reply is waiting.': "Cochez ceci pour llama-swap devant un seul GPU, ou tout autre serveur qui décharge un modèle pour en servir un autre. Un modèle d'ici peut alors être son propre sous-agent, mais n'envoyez jamais un sous-agent vers un autre modèle de cette connexion : le charger déchargerait le modèle dont la réponse est en attente.",
    "Unload URL": "URL de déchargement",
    "disabled": "désactivée",
    "Administration": "Administration",
    "Agents": "Agents",
    "Audio": "Audio",
    "Audit log": "Journal d'audit",
    "Back to chats": "Retour aux conversations",
    "Connections": "Connexions",
    "Data groups": "Groupes de données",
    "Extraction": "Extraction",
    "General": "Général",
    "Image generation": "Génération d'images",
    "MCP servers": "Serveurs MCP",
    "Models": "Modèles",
    "Prompts": "Prompts",
    "Scheduling": "Planification",
    "Suggestions": "Suggestions",
    "Switch theme": "Changer de thème",
    "Tools": "Outils",
    "Updated to %(version)s.": "Mis à jour vers %(version)s.",
    "Updates": "Mises à jour",
    "Users": "Utilisateurs",
    "Web search": "Recherche web",
    "What changed": "Nouveautés",
    "private network": "réseau privé",
    "restricted": "restreint",
    "Use default": "Utiliser la valeur par défaut",
    "edited": "modifié",
    "with tools": "avec outils",
    "Chat title request": "Demande de titre de conversation",
    "Empty, so no model is asked to name a chat. Chats are named from the first thing said in them.": "Vide : aucun modèle n'est donc invité à nommer une conversation. Les conversations sont nommées d'après la première chose qui y est dite.",
    "Sent on its own after the first reply, not as part of any conversation.": "Envoyée à part après la première réponse, pas dans le cadre d'une conversation.",
    "This is what the model would read back:": "Voici ce que le modèle relirait :",
    "A backstop, as it is above. The clock and the token ceiling are what normally end one.": "Un garde-fou, comme plus haut. Ce sont l'horloge et le plafond de jetons qui mettent normalement fin à une exécution.",
    "Allow agent chats": "Autoriser les conversations d'agent",
    "Allow the terminal panel": "Autoriser le panneau de terminal",
    "Ask another model": "Demander à un autre modèle",
    "Asking you things": "Vous poser des questions",
    "Auto": "Automatique",
    "Close a shell after": "Fermer un shell après",
    'Delegate to a subagent': 'Déléguer à un sous-agent',
    "Each is a whole generation against the same endpoint the reply that asked for it is waiting on. Past this a model is told to do the work itself rather than made to wait.": "Chacun est une génération complète sur le même point d'accès que celui dont attend la réponse qui l'a demandé. Au-delà, le modèle est invité à faire le travail lui-même plutôt qu'à attendre.",
    "Fanning out across a handful of independent questions is what this is for. A reply that wants twenty has misread the tool. Questions put to other models count against this same number, so one reply cannot spend the allowance twice.": "Se déployer sur une poignée de questions indépendantes, c'est à cela qu'il sert. Une réponse qui en veut vingt a mal compris l'outil. Les questions posées à d'autres modèles comptent dans ce même nombre, si bien qu'une réponse ne peut pas dépenser le quota deux fois.",
    'Subagents': 'Sous-agents',
    "How long a question waits": "Durée d'attente d'une question",
    'In tokens, across every round. A subagent answers one question, so this should run out well before the reply that asked does. Zero means no ceiling.': "En jetons, sur l'ensemble des tours. Un sous-agent répond à une seule question, il devrait donc s'épuiser bien avant la réponse qui l'a sollicité. Zéro signifie aucun plafond.",
    "Keep a subagent's own chat afterwards": "Conserver ensuite la conversation propre d'un sous-agent",
    "Let a model delegate": "Permettre à un modèle de déléguer",
    "Let people write their own answer": "Laisser les gens écrire leur propre réponse",
    'Longest a subagent may take': "Durée maximale d'un sous-agent",
    'Most a subagent may write': "Maximum qu'un sous-agent peut écrire",
    'Most subagents one reply may send': 'Nombre maximal de sous-agents par réponse',
    "Most rounds of tool calls": "Nombre maximal de tours d'appels d'outils",
    "Most shells at once": "Nombre maximal de shells simultanés",
    "Most shells per person": "Nombre maximal de shells par personne",
    "Off means it is deleted once its answer has been handed over, which is what keeps this cheap to use. Turn it on to work out why one came back with something odd. Kept chats are temporary either way and are swept a day later, and neither appears in anybody's sidebar.": "Désactivé, elle est supprimée dès que sa réponse a été transmise, ce qui rend l'usage peu coûteux. Activez-le pour comprendre pourquoi l'un d'eux a rapporté quelque chose d'étrange. Les conversations conservées sont de toute façon temporaires et sont nettoyées un jour plus tard, et aucune n'apparaît dans la barre latérale de qui que ce soit.",
    "Off, nobody can start one, whatever permissions they hold.": "Désactivé, personne ne peut en démarrer, quelles que soient ses autorisations.",
    "One per chat. Each keeps a shell open on the linked device, fed over its link.": "Un par conversation. Chacun garde un shell ouvert sur l'appareil lié, relayé par sa liaison.",
    "Open a terminal": "Ouvrir un terminal",
    "Run commands": "Exécuter des commandes",
    "Running at once, instance-wide": "En cours simultanément, sur toute l'instance",
    "Save changes": "Enregistrer les modifications",
    "Saved.": "Enregistré.",
    "Seconds. After this the reply carries on without an answer and says so. At least a minute, whatever is typed here.": "Secondes. Passé ce délai, la réponse continue sans réponse et le signale. Au moins une minute, quoi qu'on tape ici.",
    "Set per chat and switchable at any time. This is what each one means; the two lists below adjust them.": "Défini par conversation et modifiable à tout moment. Voici ce que signifie chacun ; les deux listes ci-dessous les ajustent.",
    "Switch": "Activation",
    "The modes": "Les modes",
    "The terminal": "Le terminal",
    "When a model asks a question it can offer answers to pick from, and by default a box to write something else. Turn this off if you would rather nobody typed free text into a prompt a model composed.": "Quand un modèle pose une question, il peut proposer des réponses à choisir et, par défaut, un champ pour écrire autre chose. Désactivez ceci si vous préférez que personne ne tape de texte libre dans une invite composée par un modèle.",
    "and": "et",
    "stopped": "arrêté",
    "Default voice": "Voix par défaut",
    "Encrypted at rest. Clear the field to remove it.": "Chiffrée au repos. Videz le champ pour la supprimer.",
    "Language": "Langue",
    "Model": "Modèle",
    "Save settings": "Enregistrer les paramètres",
    "Speed": "Vitesse",
    "detect": "détecter",
    "off": "désactivé",
    "on": "activé",
    "%(total)s events · page %(page)s of %(pages)s": "%(total)s événements · page %(page)s sur %(pages)s",
    "A prefix: auth finds every sign-in.": "Un préfixe : auth trouve toutes les connexions.",
    "Action": "Action",
    "Before": "Avant",
    "Download CSV": "Télécharger le CSV",
    "Filter": "Filtrer",
    "From": "Depuis",
    "Kept for %(days)s days.": "Conservé %(days)s jours.",
    "Kept for ever.": "Conservé pour toujours.",
    "Newer": "Plus récents",
    "Nothing matches.": "Aucun résultat.",
    "Older": "Plus anciens",
    "Pages": "Pages",
    "Part of an email, or an account id.": "Une partie d'une adresse e-mail, ou un identifiant de compte.",
    "Per page": "Par page",
    "Show": "Afficher",
    "What": "Quoi",
    "When": "Quand",
    "Who": "Qui",
    "Who did what, when and from where: sign-ins and failed ones, tokens and devices, every change an administrator makes, people starting over, updates. It names things and never quotes them — no chat, note or password is ever in it.": "Qui a fait quoi, quand et d'où : connexions réussies et échouées, jetons et appareils, chaque modification faite par un administrateur, les personnes qui recommencent à zéro, les mises à jour. Il nomme les choses sans jamais les citer — aucune conversation, note ou mot de passe n'y figure jamais.",
    "token": "jeton",
    "Encrypted before it is stored, and never sent back to the browser. Leave empty for endpoints that need no key.": "Chiffrée avant d'être stockée, et jamais renvoyée au navigateur. Laissez vide pour les points d'accès qui ne demandent pas de clé.",
    "Local LM Studio": "LM Studio local",
    "http://localhost:1234/v1": "http://localhost:1234/v1",
    "sk-…": "sk-…",
    "Account": "Compte",
    "Delete": "Supprimer",
    "None": "Aucun",
    "Plan": "Forfait",
    "A connection leaves the default group by being put into another one.": "Une connexion quitte le groupe par défaut en étant placée dans un autre.",
    "A personal group of %(who)s.": "Un groupe personnel de %(who)s.",
    "All data groups": "Tous les groupes de données",
    "Changing it leaves this group's search keyword-only until the index is rebuilt on the Extraction page.": "Le modifier réduit la recherche de ce groupe aux mots-clés jusqu'à ce que l'index soit reconstruit sur la page Extraction.",
    "Connections in this group": "Connexions de ce groupe",
    "Delete the data group “%(name)s”?": "Supprimer le groupe de données « %(name)s » ?",
    "Embedding model": "Modèle d'embedding",
    "Every provider this group's data is sent to, as the instance has it set. A person holding “Manage their own data groups” may have arranged their own differently. Speech to text and text to speech are not grouped: audio is sent and not kept.": "Chaque fournisseur auquel les données de ce groupe sont envoyées, tel que l'instance l'a configuré. Une personne disposant de l'autorisation « Gérer ses propres groupes de données » peut avoir organisé les siens autrement. La transcription de la parole et la synthèse vocale ne sont pas groupées : l'audio est envoyé et non conservé.",
    "Holds": "Contient",
    "Image reviewer": "Examinateur d'images",
    "Nothing: no connection is in this group, and no service reads it.": "Nulle part : aucune connexion n'est dans ce groupe, et aucun service ne le lit.",
    "Only models that can see images are listed.": "Seuls les modèles capables de voir des images sont listés.",
    "Services that read this group": "Services qui lisent ce groupe",
    "Settings saved.": "Paramètres enregistrés.",
    "The embedding model is sent the full text of every document, note, skill and report it indexes, and the reviewer is sent every generated picture with its prompt. A group can name its own, so its data does not have to go to the instance's.": "Le modèle d'embedding reçoit le texte intégral de chaque document, note, compétence et rapport qu'il indexe, et l'examinateur reçoit chaque image générée avec son prompt. Un groupe peut désigner les siens, pour que ses données n'aient pas à partir vers ceux de l'instance.",
    "The instance's choice": "Le choix de l'instance",
    "Their models read this group's data and nothing else. A connection taken out of a group goes back to the default one. Moving a connection moves no data: it starts reading the other group's.": "Leurs modèles lisent les données de ce groupe et rien d'autre. Une connexion retirée d'un groupe retourne dans le groupe par défaut. Déplacer une connexion ne déplace aucune donnée : elle se met à lire celles de l'autre groupe.",
    "There are no connections yet.": "Il n'y a pas encore de connexions.",
    "What it is for": "À quoi il sert",
    "Where this group's data goes": "Où vont les données de ce groupe",
    "its connection is in %(group)s": "sa connexion est dans %(group)s",
    "%(n)s chats": "%(n)s conversations",
    "%(n)s connections": "%(n)s connexions",
    "A new group holds nothing and reads nothing until a connection is put into it. Nothing moves on its own.": "Un nouveau groupe ne contient rien et ne lit rien tant qu'aucune connexion n'y est placée. Rien ne se déplace tout seul.",
    "Create data group": "Créer un groupe de données",
    "Data group deleted.": "Groupe de données supprimé.",
    "Instance groups": "Groupes de l'instance",
    "New data group name": "Nom du nouveau groupe de données",
    "Personal groups": "Groupes personnels",
    "default": "par défaut",
    "own embedding model": "modèle d'embedding propre",
    "own reviewer": "examinateur propre",
    "Also treat as text": "Traiter aussi comme du texte",
    "Characters. Roughly four to a token, so 120,000 is about 30,000 tokens — already most of a small context window. The rest is cut and the model is told so.": "Caractères. Environ quatre par jeton, donc 120 000 font à peu près 30 000 jetons — déjà l'essentiel d'une petite fenêtre de contexte. Le reste est coupé et le modèle en est informé.",
    "Every number here is a trade, and a large one usually breaks a request rather than being slow — the text of a whole book does not fit in a context window, and a model handed it fails the request outright rather than reading the first half.": "Chaque nombre ici est un compromis, et une valeur élevée fait généralement échouer une requête plutôt que de la ralentir — le texte d'un livre entier ne tient pas dans une fenêtre de contexte, et un modèle à qui on le donne fait échouer la requête d'emblée plutôt que d'en lire la première moitié.",
    "Extraction is slow and happens once, at upload. Beyond this the file is still stored; only its text stops.": "L'extraction est lente et n'a lieu qu'une fois, au téléversement. Au-delà, le fichier est tout de même stocké ; seul son texte s'arrête.",
    "Hours. A file chosen in the composer and never sent is deleted once it is this old, the next time the server starts.": "Heures. Un fichier choisi dans la zone de saisie et jamais envoyé est supprimé, passé ce délai, au prochain démarrage du serveur.",
    "JPEG quality": "Qualité JPEG",
    "Keep abandoned uploads for": "Conserver les téléversements abandonnés pendant",
    "Largest upload": "Plus gros téléversement",
    "Longest image edge": "Plus grand côté d'image",
    "Lower this if the endpoint refuses large requests; raise it if a rebuild is slow and the far side has room.": "Baissez ceci si le point d'accès refuse les grosses requêtes ; augmentez-le si une reconstruction est lente et que l'autre côté a de la marge.",
    "Megabytes, before anything is done to it.": "Mégaoctets, avant tout traitement.",
    "None — keyword search only": "Aucun — recherche par mots-clés uniquement",
    "Off, a scanned PDF is stored with an explanation saying why it contributes nothing — there is no OCR here. That is usually what somebody wants: the file is still attached and still downloadable.": "Désactivé, un PDF numérisé est stocké avec une explication disant pourquoi il n'apporte rien — il n'y a pas d'OCR ici. C'est généralement ce que l'on veut : le fichier reste joint et téléchargeable.",
    "Pages read from a PDF": "Pages lues dans un PDF",
    "Pieces per request": "Morceaux par requête",
    "Pixels. Images are made smaller before they are sent, because a photo from a phone is several megabytes.": "Pixels. Les images sont réduites avant d'être envoyées, car une photo de téléphone pèse plusieurs mégaoctets.",
    "Refuse a PDF whose text cannot be read": "Refuser un PDF dont le texte ne peut pas être lu",
    "Save extraction": "Enregistrer l'extraction",
    "Save search": "Enregistrer la recherche",
    "Searching by meaning": "Recherche par le sens",
    "Text kept per file": "Texte conservé par fichier",
    "What a file may cost": "Ce qu'un fichier peut coûter",
    "What happens to a file between the upload and the model, and how anything is found again afterwards. The two are the same pipeline: what is extracted decides what there is to search.": "Ce qui arrive à un fichier entre le téléversement et le modèle, et comment quoi que ce soit est retrouvé ensuite. Les deux forment un même pipeline : ce qui est extrait décide de ce qu'il y a à chercher.",
    "embeddings": "embeddings",
    "A long conversation eventually fills the model's context. When it gets close, the earlier turns are summarised and the summary is sent in their place. The messages themselves are kept and stay readable in the transcript — they simply stop being sent.": "Une longue conversation finit par remplir le contexte du modèle. Quand elle s'en approche, les tours précédents sont résumés et le résumé est envoyé à leur place. Les messages eux-mêmes sont conservés et restent lisibles dans la transcription — ils cessent simplement d'être envoyés.",
    "A model ends its own turn the moment it stops asking for tools — that is it saying it has what it needs, and nothing here overrides it. This is a ceiling for the case where it never says so.": "Un modèle termine son tour dès qu'il cesse de demander des outils — c'est sa façon de dire qu'il a ce qu'il lui faut, et rien ici ne passe outre. Ceci est un plafond pour le cas où il ne le dit jamais.",
    "Applied to every chat that does not have a prompt of its own. A model's prompt overrides this, and a chat's prompt overrides both — most specific wins outright rather than the three being stacked together.": "S'applique à chaque conversation qui n'a pas de prompt propre. Le prompt d'un modèle remplace celui-ci, et le prompt d'une conversation remplace les deux — le plus spécifique l'emporte entièrement plutôt que les trois ne s'empilent.",
    "Compact at": "Compacter à",
    "Compaction": "Compactage",
    "Default system prompt": "Prompt système par défaut",
    "Delete a temporary chat after": "Supprimer une conversation temporaire après",
    "Each person then chooses for themselves, under Settings → Account: how they want to be helped, and a personality (concise, pragmatic, optimistic, funny, formal, Socratic, or their own words). It applies to every model, after the system prompt. Nothing is sent for anybody who has not chosen.": "Chaque personne choisit alors elle-même, sous Paramètres → Compte : comment elle veut être aidée, et une personnalité (concise, pragmatique, optimiste, drôle, formelle, socratique, ou avec ses propres mots). Cela s'applique à chaque modèle, après le prompt système. Rien n'est envoyé pour quiconque n'a rien choisi.",
    "Instance name": "Nom de l'instance",
    "Instance-wide settings. These are stored in the database and take effect immediately — no restart, and they survive one.": "Paramètres de toute l'instance. Ils sont stockés dans la base de données et prennent effet immédiatement — sans redémarrage, et ils y survivent.",
    "Interface language": "Langue de l'interface",
    "Leave empty to send no system prompt at all.": "Laissez vide pour n'envoyer aucun prompt système.",
    "Let people set custom instructions and a personality": "Permettre de définir des instructions personnalisées et une personnalité",
    "Minutes after its last message, up to 1440 (a day). 0 deletes it a minute after the person leaves it; one left open in a tab that was closed without saying so goes ten minutes after its last message.": "Minutes après son dernier message, jusqu'à 1440 (un jour). 0 la supprime une minute après que la personne l'a quittée ; une conversation restée ouverte dans un onglet fermé sans prévenir disparaît dix minutes après son dernier message.",
    "Personalisation": "Personnalisation",
    "System prompt": "Prompt système",
    "Temporary chats": "Conversations temporaires",
    "Tool calls in an ordinary chat": "Appels d'outils dans une conversation ordinaire",
    "What a device asked to sign in here is told it is signing in to, and what the LLeMbas CLI names this connection after. Empty is LLeMbas.": "Ce qu'on annonce à un appareil invité à se connecter ici comme destination, et le nom que la LLeMbas CLI donne à cette connexion. Vide signifie LLeMbas.",
    "What the interface is in for anybody who has not chosen for themselves. Everyone can pick their own under Appearance in their settings, and that choice wins here.": "La langue de l'interface pour quiconque n'a pas choisi lui-même. Chacun peut choisir la sienne sous Apparence dans ses paramètres, et ce choix l'emporte ici.",
    "You are a helpful assistant.": "Tu es un assistant serviable.",
    "A model marked public is available to everyone; one that is not is available to the groups named here. Model access is separate from permissions — one says what somebody may do, the other what with.": "Un modèle marqué public est disponible pour tout le monde ; un modèle qui ne l'est pas est disponible pour les groupes nommés ici. L'accès aux modèles est distinct des autorisations — l'un dit ce que quelqu'un peut faire, l'autre avec quoi.",
    "Members": "Membres",
    "Members keep their accounts and lose whatever this group granted them.": "Les membres gardent leur compte et perdent ce que ce groupe leur accordait.",
    "Models this group unlocks": "Modèles que ce groupe débloque",
    "Permissions this group adds": "Autorisations que ce groupe ajoute",
    "Quotas": "Quotas",
    "Remove": "Retirer",
    "Save group": "Enregistrer le groupe",
    "Membership is changed here, and nowhere else.": "L'appartenance se modifie ici, et nulle part ailleurs.",
    "already in the baseline": "déjà dans la base",
    "no opinion": "sans avis",
    "Baseline permissions": "Autorisations de base",
    "New group name": "Nom du nouveau groupe",
    "No groups yet. Everybody gets the baseline above and nothing more.": "Pas encore de groupes. Chacun reçoit la base ci-dessus et rien de plus.",
    "Save baseline": "Enregistrer la base",
    "What every signed-in user can do before any group is considered. Turn something off here and grant it through a group to make it opt-in.": "Ce que tout utilisateur connecté peut faire avant qu'un groupe soit pris en compte. Désactivez quelque chose ici et accordez-le via un groupe pour le rendre facultatif.",
    "quotas": "quotas",
    "ComfyUI": "ComfyUI",
    "Default workflow": "Workflow par défaut",
    "Denoise": "Débruitage",
    "Height": "Hauteur",
    "Memory": "Mémoire",
    "Model that reviews": "Modèle examinateur",
    "Negative prompt": "Prompt négatif",
    "Sampler": "Sampler",
    "Scheduler": "Scheduler",
    "Steps": "Étapes",
    "Timeout (seconds)": "Délai (secondes)",
    "Width": "Largeur",
    "Workflows": "Workflows",
    "A server's tool names and descriptions are sent to the model as instructions, and what it returns is read back as fact. Add servers you trust, the way you would a dependency.": "Les noms et descriptions des outils d'un serveur sont envoyés au modèle comme des instructions, et ce qu'il renvoie est lu comme un fait. Ajoutez des serveurs auxquels vous faites confiance, comme vous le feriez pour une dépendance.",
    "No servers yet. You will need the URL of an MCP endpoint that speaks streamable HTTP — local ones launched as a subprocess are not supported.": "Pas encore de serveurs. Il vous faudra l'URL d'un point d'accès MCP qui parle le HTTP streamable — les serveurs locaux lancés comme sous-processus ne sont pas pris en charge.",
    "- Use the GitHub tools for anything about our repositories.": "- Utilise les outils GitHub pour tout ce qui concerne nos dépôts.",
    "All servers": "Tous les serveurs",
    "Availability": "Disponibilité",
    "Available to everyone": "Disponible pour tout le monde",
    "Credential": "Identifiants",
    "Discovered at the last refresh. Untick one to withhold it — a tool this server adds later is offered by default.": "Découverts lors de la dernière actualisation. Décochez-en un pour le retenir — un outil que ce serveur ajoute plus tard est proposé par défaut.",
    "Enabled — offered in chats": "Activé — proposé dans les conversations",
    "Endpoint URL": "URL du point d'accès",
    "GitHub": "GitHub",
    "Groups with access": "Groupes ayant accès",
    "Guidance": "Consignes",
    "Header or parameter name": "Nom de l'en-tête ou du paramètre",
    "How it is sent": "Comment il est envoyé",
    "Identifier": "Identifiant",
    "Ignored while the server is available to everyone.": "Ignoré tant que le serveur est disponible pour tout le monde.",
    "May reach private and loopback addresses": "Peut atteindre les adresses privées et de bouclage",
    "Most characters to keep per call": "Nombre maximal de caractères conservés par appel",
    "No secret set": "Aucun secret défini",
    "Position": "Position",
    "Secret": "Secret",
    "The server": "Le serveur",
    "The streamable-HTTP endpoint itself, the one that accepts a POST. A server that answers with a redirect to somewhere else will be refused.": "Le point d'accès HTTP streamable lui-même, celui qui accepte un POST. Un serveur qui répond par une redirection vers ailleurs sera refusé.",
    "Tools it offers": "Outils proposés",
    "github": "github",
    "https://mcp.example.com/mcp": "https://mcp.example.com/mcp",
    "All models": "Tous les modèles",
    "Capabilities": "Capacités",
    "Context length": "Longueur du contexte",
    "Default reasoning effort": "Effort de raisonnement par défaut",
    "Description": "Description",
    "Display name": "Nom affiché",
    "Facts for other models": "Informations pour les autres modèles",
    "How many tokens this model can hold, filled in from the endpoint where it says. Leave it empty if you do not know: the context percentage and automatic compaction both stay off rather than working from a guess.": "Combien de jetons ce modèle peut contenir, rempli depuis le point d'accès quand il l'indique. Laissez vide si vous ne savez pas : le pourcentage de contexte et le compactage automatique restent alors désactivés plutôt que de partir d'une supposition.",
    "Ignored while the model is available to everyone.": "Ignoré tant que le modèle est disponible pour tout le monde.",
    "Model image": "Image du modèle",
    "Never shown to a person. It goes into the list of the other models that a model sees when it is allowed to ask one of them a question, so write what would help it choose: size, what this one is good and bad at, a score you trust. Leave it empty and the description above carries that on its own.": "Jamais montré à une personne. Cela va dans la liste des autres modèles qu'un modèle voit quand il a le droit de poser une question à l'un d'eux, alors écrivez ce qui l'aiderait à choisir : la taille, ce en quoi celui-ci est bon ou mauvais, un score auquel vous vous fiez. Laissez vide et la description ci-dessus s'en charge seule.",
    "PNG, JPEG, WEBP or GIF, under 2 MB. Without one, the model gets a generated badge whose colour is derived from its id.": "PNG, JPEG, WEBP ou GIF, moins de 2 Mo. Sans image, le modèle reçoit un badge généré dont la couleur est dérivée de son identifiant.",
    "Parameters, quantisation, a benchmark figure, what it is bad at": "Paramètres, quantification, un résultat de benchmark, ce en quoi il est mauvais",
    "Pinned — shortcut in the chat sidebar": "Épinglé — raccourci dans la barre latérale des conversations",
    "Presentation": "Présentation",
    "Reasoning": "Raisonnement",
    "Reasoning efforts this model accepts": "Efforts de raisonnement acceptés par ce modèle",
    "Remove image": "Supprimer l'image",
    "Shown instead of the raw id. Empty uses the id.": "Affiché à la place de l'identifiant brut. Vide utilise l'identifiant.",
    "Uncheck to restrict this model to chosen groups. Administrators always have access.": "Décochez pour réserver ce modèle aux groupes choisis. Les administrateurs y ont toujours accès.",
    "Used by chats on this model that have no prompt of their own. A chat's own prompt overrides this; this overrides the instance prompt.": "Utilisé par les conversations sur ce modèle qui n'ont pas de prompt propre. Le prompt propre d'une conversation remplace celui-ci ; celui-ci remplace le prompt de l'instance.",
    "What is this model good at?": "En quoi ce modèle est-il bon ?",
    "needs tools": "nécessite des outils",
    "unknown": "inconnu",
    "All connections": "Toutes les connexions",
    "Connection": "Connexion",
    "Disable": "Désactiver",
    "Enable": "Activer",
    "Make public": "Rendre public",
    "Next": "Suivant",
    "Nothing matches that filter.": "Rien ne correspond à ce filtre.",
    "Previous": "Précédent",
    "Restrict": "Restreindre",
    "Search models": "Rechercher des modèles",
    "Search models…": "Rechercher des modèles…",
    "Select all": "Tout sélectionner",
    "With selected:": "Avec la sélection :",
    "pinned": "épinglé",
    "Agent mode": "Mode agent",
    "Answering model": "Modèle qui répond",
    "Attached files": "Fichiers joints",
    "Built in, and not edited here: each one states what its tool does, so it changes only when the tool does. A custom tool's description is edited on the tool's own page.": "Intégrées, et non modifiables ici : chacune dit ce que fait son outil, elle ne change donc que lorsque l’outil change. La description d’un outil personnalisé se modifie sur la page de cet outil.",
    "Length": "Longueur",
    "No models configured": "Aucun modèle configuré",
    "Preamble character cap": "Plafond de caractères du préambule",
    "Preview": "Aperçu",
    "Prompt groups": "Groupes de prompts",
    "Prompts saved.": "Prompts enregistrés.",
    "Put every prompt back to its built-in wording? Everything you have edited here is lost.": "Remettre chaque prompt à sa formulation intégrée ? Tout ce que vous avez modifié ici sera perdu.",
    "Restore": "Restaurer",
    "Restore all defaults": "Restaurer toutes les valeurs par défaut",
    "Restore defaults": "Restaurer les valeurs par défaut",
    "The whole system message, assembled from what is in the boxes below — including changes you have not saved yet. Your own memories and skills are used, because a preview against invented ones cannot tell you whether it reads well against what is actually there.": "Le message système complet, assemblé à partir du contenu des champs ci-dessous — y compris les modifications que vous n'avez pas encore enregistrées. Vos propres souvenirs et compétences sont utilisés, car un aperçu fondé sur des exemples inventés ne peut pas vous dire s'il se lit bien face à ce qui existe réellement.",
    "This chat is": "Cette conversation est",
    "Tool descriptions": "Descriptions des outils",
    "Tools offered": "Outils proposés",
    "Variables": "Variables",
    "empty": "vide",
    "only in the title request": "seulement dans la demande de titre",
    "A schedule that comes round faster than its chat can answer would build a backlog for ever. Past this, a run is skipped and says so on the schedule rather than joining the queue.": "Une planification qui revient plus vite que sa conversation ne peut répondre accumulerait un retard sans fin. Au-delà, une exécution est sautée et le signale sur la planification plutôt que de rejoindre la file.",
    "Check for due work every": "Vérifier le travail à faire toutes les",
    "Fifty schedules due at nine o'clock must not open fifty replies against one endpoint. The rest wait their turn rather than being dropped.": "Cinquante planifications prévues à neuf heures ne doivent pas ouvrir cinquante réponses sur un même point d'accès. Les autres attendent leur tour au lieu d'être abandonnées.",
    "How often it looks": "Fréquence de vérification",
    "Let scheduled work run": "Laisser tourner le travail planifié",
    "Nothing may repeat faster than": "Rien ne peut se répéter plus souvent que",
    "Refused at the point of creation, with the reason. Existing schedules over a lowered limit keep running; only new ones are refused.": "Refusée au moment de la création, avec la raison. Les planifications existantes au-delà d'une limite abaissée continuent de tourner ; seules les nouvelles sont refusées.",
    "Runs at once": "Exécutions simultanées",
    "Schedule work": "Planifier du travail",
    "Scheduled": "Planifié",
    "Schedules per person": "Planifications par personne",
    "Seconds. A floor on how often one schedule may come round. Raise it if people are setting things to run more often than the work takes.": "Secondes. Un plancher sur la fréquence à laquelle une planification peut revenir. Augmentez-le si des gens règlent des choses pour tourner plus souvent que le travail ne dure.",
    "Seconds. This is how late a run can be, not how often anything happens: the finest a schedule can be set to is one minute, so anything under that buys nothing.": "Secondes. C'est le retard possible d'une exécution, pas la fréquence de quoi que ce soit : le réglage le plus fin d'une planification est d'une minute, donc tout ce qui est en dessous n'apporte rien.",
    "Turns that may pile up in one chat": "Tours qui peuvent s'accumuler dans une conversation",
    "What it may spend": "Ce qu'elle peut dépenser",
    "A ceiling — a model asking for more gets this.": "Un plafond — un modèle qui en demande plus obtient cette valeur.",
    "API URL": "URL de l'API",
    "Allow fetching addresses on this machine and this network": "Autoriser la récupération d'adresses sur cette machine et ce réseau",
    "Change only for a self-hosted Firecrawl.": "À modifier uniquement pour un Firecrawl auto-hébergé.",
    "DuckDuckGo region": "Région DuckDuckGo",
    "Firecrawl": "Firecrawl",
    "Instance URL": "URL de l'instance",
    "Let a model fetch a page itself": "Laisser un modèle récupérer une page lui-même",
    "Lets a model look things up while it answers. It is offered as a tool the model chooses to call, so nothing changes for a question that does not need it — and it is only offered to models marked as supporting tools, because sending a tool list to one that does not fails the whole request.": "Permet à un modèle de chercher des informations pendant qu'il répond. C'est proposé comme un outil que le modèle choisit d'appeler, donc rien ne change pour une question qui n'en a pas besoin — et ce n'est proposé qu'aux modèles marqués comme prenant en charge les outils, car envoyer une liste d'outils à un modèle qui ne les gère pas fait échouer toute la requête.",
    "Link": "Lien",
    "Offer web search to models that support tools": "Proposer la recherche web aux modèles qui prennent en charge les outils",
    "Only used when SearXNG is the chosen provider. Your own instance, so no third party sees the queries.": "Utilisé uniquement quand SearXNG est le fournisseur choisi. Votre propre instance, donc aucun tiers ne voit les requêtes.",
    "Provider": "Fournisseur",
    "Results per search": "Résultats par recherche",
    "Safe search": "Recherche sécurisée",
    "Saving links": "Enregistrement des liens",
    "SearXNG": "SearXNG",
    "Search settings saved.": "Paramètres de recherche enregistrés.",
    "Try it": "Essayer",
    "http://127.0.0.1:8888": "http://127.0.0.1:8888",
    "https://api.firecrawl.dev": "https://api.firecrawl.dev",
    "mallorn tree": "mallorn",
    "no setup": "aucune configuration",
    "wt-wt": "wt-wt",
    "Add": "Ajouter",
    "Add a suggestion": "Ajouter une suggestion",
    "Delete suggestion": "Supprimer la suggestion",
    "No suggestions": "Aucune suggestion",
    "One line under the name, saying what it is for.": "Une ligne sous le nom, qui dit à quoi elle sert.",
    "Order on the screen, lowest first.": "Ordre à l'écran, le plus petit en premier.",
    "Prompt": "Prompt",
    "Sent as the first message when the card is clicked.": "Envoyé comme premier message quand on clique sur la carte.",
    "Sent as the first message. Nothing is added to it, so a prompt that needs material should ask for it.": "Envoyé comme premier message. Rien n'y est ajouté, donc un prompt qui a besoin de matière doit la demander.",
    "Show this one": "Afficher celle-ci",
    "Summarise a document": "Résumer un document",
    "The heading on the card.": "Le titre de la carte.",
    "The new-chat screen shows its empty state instead.": "L'écran de nouvelle conversation affiche son état vide à la place.",
    "What it is for, in one line.": "À quoi elle sert, en une ligne.",
    "below the cut": "sous la limite",
    "hidden": "masquée",
    "- Check the weather rather than guessing at it.": "- Vérifie la météo plutôt que de la deviner.",
    "Accept: application/json": "Accept: application/json",
    "All tools": "Tous les outils",
    "Arguments": "Arguments",
    "Body": "Corps",
    "Dotted; a number indexes a list. Leave empty for the whole document. A path that leads nowhere gives the whole document rather than nothing.": "Séparé par des points ; un nombre indexe une liste. Laissez vide pour le document entier. Un chemin qui ne mène nulle part donne le document entier plutôt que rien.",
    "Headers": "En-têtes",
    "Ignored for GET. Placeholders are escaped for JSON, so a value cannot end the string it sits in and add a field.": "Ignoré pour GET. Les variables sont échappées pour JSON, si bien qu'une valeur ne peut pas terminer la chaîne où elle se trouve pour ajouter un champ.",
    "Ignored while the tool is available to everyone.": "Ignoré tant que l'outil est disponible pour tout le monde.",
    "Leave the second unticked unless this tool points at something on your own network. It is what stops a tool being aimed at this server, a router, or a cloud metadata endpoint.": "Laissez la seconde case décochée, sauf si cet outil vise quelque chose sur votre propre réseau. C'est ce qui empêche de diriger un outil vers ce serveur, un routeur ou un point d'accès de métadonnées cloud.",
    "Look up the current weather for a city.": "Consulte la météo actuelle d'une ville.",
    "Method": "Méthode",
    "Most characters to keep": "Nombre maximal de caractères conservés",
    "Parameters": "Paramètres",
    "Path into the JSON": "Chemin dans le JSON",
    "Placeholders are filled from the arguments and escaped, so a value cannot add a path segment or a query of its own. The scheme and host must be written out — they cannot come from an argument.": "Les variables sont remplies à partir des arguments et échappées, si bien qu'une valeur ne peut pas ajouter son propre segment de chemin ni sa propre requête. Le schéma et l'hôte doivent être écrits en toutes lettres — ils ne peuvent pas provenir d'un argument.",
    "Read the response as": "Lire la réponse comme",
    "Sent to the model verbatim. This is the whole basis on which it decides whether to call this tool, so say what it does and when it is the right thing to use.": "Envoyé tel quel au modèle. C'est la seule base sur laquelle il décide d'appeler ou non cet outil, alors dites ce qu'il fait et quand il est le bon choix.",
    "Shown in the transcript when the model uses it.": "Affiché dans la transcription quand le modèle l'utilise.",
    "Spent out of the context window on every call. The rest is cut off, and the model is told so.": "Prélevé sur la fenêtre de contexte à chaque appel. Le reste est coupé, et le modèle en est informé.",
    "The answer": "La réponse",
    "The call": "L'appel",
    "URL": "URL",
    "Uncheck to restrict this tool to chosen groups. Administrators always have access.": "Décochez pour réserver cet outil aux groupes choisis. Les administrateurs y ont toujours accès.",
    "Weather": "Météo",
    "What it is": "Ce que c'est",
    "data.items.0.title": "data.items.0.title",
    "weather": "weather",
    "Custom tools": "Outils personnalisés",
    "Search tools": "Rechercher des outils",
    "Search tools…": "Rechercher des outils…",
    "last call failed": "dernier appel échoué",
    "%(want)s in %(label)s": "%(want)s dans %(label)s",
    "An update has been requested and is waiting for the helper to pick it up. The service restarts when it does.": "Une mise à jour a été demandée et attend que l'assistant de mise à jour la prenne en charge. Le service redémarre à ce moment-là.",
    "Applying an update": "Application d'une mise à jour",
    "Automatic updates": "Mises à jour automatiques",
    "Check every (hours)": "Vérifier toutes les (heures)",
    "Check for releases on a schedule and install the ones the policy allows — only when nothing is running and nobody has been active for a while, and always after a backup. Off by default.": "Rechercher régulièrement les versions publiées et installer celles que la politique autorise — seulement quand rien ne tourne et que personne n'a été actif depuis un moment, et toujours après une sauvegarde. Désactivé par défaut.",
    "Checkout": "Checkout",
    "Commit": "Commit",
    "Every release": "Toutes les versions",
    "Every restart ends every open terminal session — a command still running on the far side is cut off. A reply being written is saved with whatever it has.": "Chaque redémarrage met fin à toutes les sessions de terminal ouvertes — une commande encore en cours de l'autre côté est interrompue. Une réponse en cours d'écriture est enregistrée avec ce qu'elle contient.",
    "Fixes and features": "Corrections et fonctionnalités",
    "Fixes only": "Corrections uniquement",
    "Agent specification shared with the LLeMbas CLI: %(have)s here": "Spécification de l'agent partagée avec la CLI LLeMbas : %(have)s ici",
    "Hold new replies after (minutes)": "Retenir les nouvelles réponses après (minutes)",
    "Idle for (minutes)": "Inactif depuis (minutes)",
    "If it is never idle, new replies wait so the running ones can finish. 0: never hold.": "S'il n'est jamais inactif, les nouvelles réponses attendent pour que celles en cours puissent finir. 0 : ne jamais retenir.",
    "Install automatically": "Installer automatiquement",
    "Judged on the newest release, because that is the one installed. A new major version is never installed automatically.": "Évalué sur la version la plus récente, puisque c'est celle qui est installée. Une nouvelle version majeure n'est jamais installée automatiquement.",
    "Last checked %(when)s UTC.": "Dernière vérification %(when)s UTC.",
    "Never": "Jamais",
    "New replies are held until it is done.": "Les nouvelles réponses sont retenues jusqu'à ce que ce soit terminé.",
    "Nobody opened a page or sent anything for this long.": "Personne n'a ouvert de page ni rien envoyé pendant ce temps.",
    "Nothing known about the remote yet. Check it above.": "Rien n'est encore connu du dépôt distant. Vérifiez-le ci-dessus.",
    "Nothing released": "Rien de publié",
    "Nothing to apply": "Rien à appliquer",
    "Now": "Maintenant",
    "Only between": "Seulement entre",
    "Replies being written are saved with what they have; open terminals are cut off. A backup is taken first.": "Les réponses en cours d'écriture sont enregistrées avec ce qu'elles contiennent ; les terminaux ouverts sont interrompus. Une sauvegarde est faite d'abord.",
    "Running": "En cours",
    "Server time. Empty: any time.": "Heure du serveur. Vide : à toute heure.",
    "Still: %(what)s.": "Encore : %(what)s.",
    "Files of this installation were changed by hand, and updating discards those changes. Nothing here is meant to be edited in place, so this usually means somebody was trying something out on the server.": "Des fichiers de cette installation ont été modifiés à la main, et la mise à jour supprime ces modifications. Rien ici n'est censé être modifié sur place, donc cela signifie généralement que quelqu'un essayait quelque chose sur le serveur.",
    "This was not installed from a git checkout — a container image, or a wheel — so there is nothing here to compare or update. Pull a new image instead.": "Ceci n'a pas été installé depuis un checkout git — mais depuis une image de conteneur ou un wheel — il n'y a donc rien ici à comparer ni à mettre à jour. Récupérez plutôt une nouvelle image.",
    "Update now": "Mettre à jour maintenant",
    "Update now?": "Mettre à jour maintenant ?",
    "Update to %(label)s when idle": "Mettre à jour vers %(label)s en période d'inactivité",
    "Version": "Version",
    "Waiting to install %(label)s.": "En attente d'installation de %(label)s.",
    "Withdraw the request": "Retirer la demande",
    "nothing released yet": "rien n'a encore été publié",
    "uncommitted changes": "modifications non commitées",
    "up to date": "à jour",
    "Active": "Actif",
    "An administrator bypasses every permission and every quota below.": "Un administrateur passe outre toutes les autorisations et tous les quotas ci-dessous.",
    "Counted from the first of the month, UTC. Recorded for every reply including one that was stopped or failed — an endpoint charges for tokens it generated whether or not anybody wanted them.": "Compté depuis le premier du mois, UTC. Enregistré pour chaque réponse, y compris celles arrêtées ou échouées — un point d'accès facture les jetons qu'il a générés, que quelqu'un les ait voulus ou non.",
    "Changed on the group's own page.": "Se modifie sur la page du groupe.",
    "Groups": "Groupes",
    "Images": "Images",
    "In no group. They get the baseline and nothing more.": "Dans aucun groupe. Cette personne reçoit la base et rien de plus.",
    "Kind": "Type",
    "Last used": "Dernière utilisation",
    "Limits in force": "Limites en vigueur",
    "Model access is separate from permissions: a permission says what somebody may do, this says what they may do it with.": "L'accès aux modèles est distinct des autorisations : une autorisation dit ce que quelqu'un peut faire, ceci dit avec quoi.",
    "Models they can use": "Modèles utilisables",
    "New password": "Nouveau mot de passe",
    "None.": "Aucun.",
    "None. They cannot start a chat at all.": "Aucun. Cette personne ne peut pas du tout démarrer de conversation.",
    "Password and removal": "Mot de passe et suppression",
    "Replies": "Réponses",
    "Reset password": "Réinitialiser le mot de passe",
    "Revoke": "Révoquer",
    "Revoke this token?": "Révoquer ce jeton ?",
    "Role": "Rôle",
    "Scopes": "Portées",
    "The API tokens this account made and the LLeMbas CLIs it signed in. Each acts as this account, with only its scopes. Revoking one deletes it and signs out whatever holds it at once.": "Les jetons d'API créés par ce compte et les LLeMbas CLI qu'il a connectées. Chacun agit en tant que ce compte, avec seulement ses portées. Révoquer l'un d'eux le supprime et déconnecte immédiatement ce qui le détient.",
    "This month": "Ce mois-ci",
    "Tokens": "Jetons",
    "Tokens and devices": "Jetons et appareils",
    "Turning this off signs them out everywhere at once, rather than waiting for a cookie to expire.": "Désactiver ceci déconnecte la personne partout à la fois, au lieu d'attendre l'expiration d'un cookie.",
    "What this account can do": "Ce que ce compte peut faire",
    "Whatever holds %(name)s is signed out at once.": "Tout ce qui détient %(name)s est déconnecté immédiatement.",
    "device": "appareil",
    "linked now": "relié en ce moment",
    "never": "jamais",
    "not granted": "non accordé",
    "personal": "personnel",
    "Add an account": "Ajouter un compte",
    "Email": "E-mail",
    "Password": "Mot de passe",
    "Search by name or email…": "Rechercher par nom ou e-mail…",
    "Search users": "Rechercher des utilisateurs",
    "Tokens this month": "Jetons ce mois-ci",
    "Without going through registration — useful when sign-up is closed.": "Sans passer par l'inscription — utile quand les inscriptions sont fermées.",
    "admin": "administrateur",
    "pending": "en attente",
    "ComfyUI API format": "Format API de ComfyUI",
    "Lowercase letters, digits, hyphens and underscores. This is what the model writes when it picks this workflow.": "Lettres minuscules, chiffres, traits d'union et tirets bas. C'est ce que le modèle écrit quand il choisit ce workflow.",
    "Name the model uses": "Nom utilisé par le modèle",
    "Offer this workflow": "Proposer ce workflow",
    "Photographic and slow. Best for people, interiors and product shots at 1024px.": "Photographique et lent. Idéal pour les personnes, les intérieurs et les photos de produits en 1024 px.",
    "Required.": "Obligatoire.",
    "SDXL, photographic": "SDXL, photographique",
    "Shown to you, in the list.": "Affiché pour vous, dans la liste.",
    "The placeholders": "Les variables",
    "The workflow": "Le workflow",
    "sdxl-photo": "sdxl-photo",
    "All places": "Tous les emplacements",
    "No directories here.": "Aucun dossier ici.",
    "Not trusted on the device": "Non approuvé sur l'appareil",
    "Places on this device": "Emplacements sur cet appareil",
    "The device will not open a session here.": "L'appareil n'ouvrira pas de session ici.",
    "This device offers no directories: its remote roots are empty or missing.": "Cet appareil ne propose aucun dossier : ses racines distantes sont vides ou absentes.",
    "Up a level": "Remonter d'un niveau",
    "Sign in": "Se connecter",
    "At least 8 characters.": "Au moins 8 caractères.",
    "Nobody has claimed this instance yet. The first account becomes its administrator.": "Personne n'a encore pris possession de cette instance. Le premier compte en devient l'administrateur.",
    "Copy code": "Copier le code",
    "Dismiss": "Fermer",
    "Canvas": "Canevas",
    "Opening…": "Ouverture…",
    "Cancel": "Annuler",
    "/ for commands": "/ pour les commandes",
    "A temporary chat reads and changes nothing. Keep it to choose another mode.": "Une conversation temporaire ne lit et ne modifie rien. Conservez-la pour choisir un autre mode.",
    "Always allowed here": "Toujours autorisé ici",
    "Approval mode": "Mode d'approbation",
    "Ask me about these again": "Me redemander pour ceux-ci",
    "Attach": "Joindre",
    "Choose the directory this chat works in": "Choisir le répertoire dans lequel travaille cette conversation",
    "Dictate a message": "Dicter un message",
    "Drop to attach": "Déposer pour joindre",
    "Fetch a page and attach its text": "Récupérer une page et joindre son texte",
    "File": "Fichier",
    "Image": "Image",
    "Message": "Message",
    "PDF, text, code": "PDF, texte, code",
    "Project directory": "Répertoire du projet",
    "Reasoning effort": "Effort de raisonnement",
    "Send": "Envoyer",
    "Sent only to vision models": "Envoyé uniquement aux modèles dotés de la vision",
    "Skills": "Compétences",
    "Edit message": "Modifier le message",
    "Rewind and send": "Revenir en arrière et envoyer",
    "Rewind the conversation": "Revenir en arrière dans la conversation",
    "editing": "modification",
    "Close inspector": "Fermer l'inspecteur",
    "Request inspector": "Inspecteur de requête",
    "Last reply": "Dernière réponse",
    "None is being sent.": "Aucun n'est envoyé.",
    "None. A model has to be marked as supporting tools, the user needs the permission, and the tool itself has to be turned on.": "Aucun. Un modèle doit être marqué comme prenant en charge les outils, l'utilisateur doit en avoir l'autorisation, et l'outil lui-même doit être activé.",
    "Nothing has been answered in this chat yet.": "Rien n'a encore reçu de réponse dans cette conversation.",
    "Rebuilt now against the current configuration. This is not a recording of the request that produced the last reply — if a prompt or a setting has changed since, this shows what would be sent today.": "Reconstruit maintenant d'après la configuration actuelle. Ce n'est pas un enregistrement de la requête qui a produit la dernière réponse — si un prompt ou un paramètre a changé depuis, ceci montre ce qui serait envoyé aujourd'hui.",
    "Request body": "Corps de la requête",
    "System message": "Message système",
    "This chat": "Cette conversation",
    "complete": "terminé",
    "error": "erreur",
    "estimated": "estimé",
    "writing": "en cours d'écriture",
    "Allow runs what is in the box. It is not checked against this chat's rules again — you typed it.": "Autoriser exécute ce qui se trouve dans le champ. Ce n'est pas revérifié par rapport aux règles de cette conversation — c'est vous qui l'avez saisi.",
    "Change this before it runs": "Modifier ceci avant l'exécution",
    "Something else": "Autre chose",
    "The model is asking you": "Le modèle vous demande",
    "Why not, and what to do instead": "Pourquoi pas, et quoi faire à la place",
    "Why not, and what to do instead…": "Pourquoi pas, et quoi faire à la place…",
    "Your own answer…": "Votre propre réponse…",
    "A page to read": "Une page à lire",
    "Already in this chat": "Déjà dans cette conversation",
    "Fetch this page": "Récupérer cette page",
    "Background job": "Tâche d'arrière-plan",
    "Continue": "Continuer",
    "Continue from where it stopped": "Reprendre là où elle s'est arrêtée",
    "Copy message": "Copier le message",
    "Discard": "Abandonner",
    "Discard this message?": "Abandonner ce message ?",
    "Edit and retry from here": "Modifier et réessayer à partir d'ici",
    "Files the device changed are not undone": "Les fichiers modifiés par l'appareil ne sont pas annulés",
    "Read this reply aloud": "Lire cette réponse à voix haute",
    "Regenerate reply": "Régénérer la réponse",
    "Send now": "Envoyer maintenant",
    "Thinking": "Réflexion",
    "Typed in the terminal on the device; this chat shows the same session": "Saisi dans le terminal de l'appareil ; cette conversation affiche la même session",
    "Written by": "Écrit par",
    "in the terminal": "dans le terminal",
    "Choose a model": "Choisir un modèle",
    "Context window": "Fenêtre de contexte",
    "Filter models": "Filtrer les modèles",
    "Filter models…": "Filtrer les modèles…",
    "In another data group than this chat (%(group)s). Start a new chat to use them:": "Dans un autre groupe de données que cette conversation (%(group)s). Démarrez une nouvelle conversation pour les utiliser :",
    "Loaded": "Chargé",
    "Loading": "Chargement",
    "No model matches that.": "Aucun modèle ne correspond.",
    "Sees images": "Voit les images",
    "Carry it out": "Exécuter",
    "Switches to Edit — commands still ask.": "Passe en mode Edit — les commandes demandent toujours.",
    "What was found": "Ce qui a été trouvé",
    "Auto: copy": "Automatique : copier",
    "Auto: off": "Automatique : rien",
    "Auto: send": "Automatique : envoyer",
    "Close terminal": "Fermer le terminal",
    "Connecting…": "Connexion…",
    "Copy the last command and its output": "Copier la dernière commande et sa sortie",
    "Put the last command and its output into the message box": "Mettre la dernière commande et sa sortie dans la zone de message",
    "Resize the terminal": "Redimensionner le terminal",
    "Send to chat": "Envoyer à la conversation",
    "Terminal": "Terminal",
    "What to do when a command finishes": "Que faire quand une commande se termine",
    "What to do with each command you run": "Que faire de chaque commande que vous exécutez",
    "the device": "l'appareil",
    "Carried on after the instance restarted": "Reprise après le redémarrage de l'instance",
    "These are no longer sent to the model; a summary of them goes instead. They are kept here so nothing is lost.": "Ceux-ci ne sont plus envoyés au modèle ; un résumé est envoyé à leur place. Ils sont conservés ici pour que rien ne soit perdu.",
    "No output.": "Aucune sortie.",
    "Nothing was found.": "Rien n'a été trouvé.",
    "Show the whole change": "Afficher la modification entière",
    "The generated image": "L'image générée",
    "edited by you": "modifié par vous",
    "failed": "échoué",
    "Compacted": "Compacté",
    "Earlier turns are summarised. They are still in the transcript; they just stop being sent.": "Les tours précédents sont résumés. Ils sont toujours dans la transcription ; ils cessent simplement d'être envoyés.",
    "In the window now": "Dans la fenêtre maintenant",
    "Of which sent": "Dont envoyés",
    "Of which written": "Dont écrits",
    "Spent in total": "Dépensé au total",
    "Window size": "Taille de la fenêtre",
    "Chat": "Conversation",
    "Chat settings": "Paramètres de la conversation",
    "Compact": "Compacter",
    "Inspect this chat": "Inspecter cette conversation",
    "Keep this chat": "Garder cette conversation",
    "Leave a field empty to let the provider decide. Values outside the allowed range are ignored rather than clamped.": "Laissez un champ vide pour laisser le fournisseur décider. Les valeurs hors de la plage autorisée sont ignorées plutôt que ramenées dans la plage.",
    "Makes it an ordinary chat that can save. Otherwise it is deleted %(after)s.": "En fait une conversation ordinaire qui peut enregistrer. Sinon, elle est supprimée %(after)s.",
    "Max tokens": "Jetons max.",
    "No models available": "Aucun modèle disponible",
    "Open a shell on %(device)s": "Ouvrir un shell sur %(device)s",
    "Rename chat": "Renommer la conversation",
    "Start a temporary chat: not listed, saves nothing, and deleted %(after)s.": "Démarrer une conversation temporaire : non listée, n'enregistre rien, et supprimée %(after)s.",
    "Starting a temporary chat. Click to go back to a normal one.": "Démarrage d'une conversation temporaire. Cliquez pour revenir à une conversation normale.",
    "Summarise the earlier turns so they stop costing context": "Résumer les tours précédents pour qu'ils cessent de coûter du contexte",
    "Temperature": "Température",
    "Temporary chat": "Conversation temporaire",
    "Temporary · read-only": "Temporaire · lecture seule",
    "Top-p": "Top-p",
    "What would you ask?": "Que voulez-vous demander ?",
    "Windows": "Fenêtres",
    "device missing": "appareil absent",
    "A program on another machine is asking to use this instance as you.": "Un programme sur une autre machine demande à utiliser cette instance en votre nom.",
    "Approve": "Approuver",
    "Asked from": "Demandé depuis",
    "Back to your settings": "Retour à vos paramètres",
    "Deny": "Refuser",
    "Device": "Appareil",
    "It may": "Il peut",
    "Machine": "Machine",
    "Program": "Programme",
    "Sign in a device": "Connecter un appareil",
    "That code is not waiting for anybody. It may have expired — codes last ten minutes — or been used already.": "Ce code n'est attendu par personne. Il a peut-être expiré — les codes durent dix minutes — ou a déjà été utilisé.",
    "The code the device shows": "Le code affiché par l'appareil",
    "Your account may not sign devices in. Ask an administrator for the “Use the API” permission.": "Votre compte n'a pas le droit de connecter des appareils. Demandez à un administrateur l'autorisation « Utiliser l'API ».",
    "A folder inside another inherits its system prompt where it has none of its own.": "Un dossier placé dans un autre hérite de son prompt système quand il n'en a pas lui-même.",
    "A folder set to one kind shows on only that side of the sidebar's switch, and opens the new-chat screen already on that fork.": "Un dossier réglé sur un type n'apparaît que de ce côté de l'interrupteur de la barre latérale, et ouvre l'écran de nouvelle conversation déjà sur cette branche.",
    "Agent chat": "Conversation d'agent",
    "Folder name": "Nom du dossier",
    "For you, not for any model. It is never sent anywhere.": "Pour vous, pas pour un modèle. Ce n'est jamais envoyé nulle part.",
    "Inside": "Dans",
    "Leave empty to fall through to the model's prompt, then the instance's.": "Laissez vide pour se rabattre sur le prompt du modèle, puis sur celui de l'instance.",
    "No opinion": "Sans avis",
    "Nothing — a folder at the top": "Rien — un dossier au premier niveau",
    "Precedence, not concatenation: chat, then folder, then model, then instance. The most specific one wins outright.": "Priorité, pas concaténation : conversation, puis dossier, puis modèle, puis instance. Le plus spécifique l'emporte entièrement.",
    "Starting values: copied onto a chat when it is created, and the chat's own from then on. Anything chosen on the new-chat screen wins over these.": "Valeurs initiales, copiées dans une conversation à sa création et qui lui appartiennent ensuite. Tout ce qui est choisi sur l'écran de nouvelle conversation l'emporte sur elles.",
    "Used by every chat in this folder, and by folders nested inside it, unless the chat has a prompt of its own. Read each time a reply is built rather than copied when a chat is made, so editing this reaches the chats already here.": "Utilisé par chaque conversation de ce dossier, et par les dossiers imbriqués dedans, sauf si la conversation a son propre prompt. Lu à chaque construction d'une réponse plutôt que copié à la création d'une conversation, donc le modifier atteint les conversations déjà présentes.",
    "What a new chat starts as": "Ce qu'une nouvelle conversation est au départ",
    "What this folder is for.": "À quoi sert ce dossier.",
    "Library": "Bibliothèque",
    "Try again": "Réessayer",
    "Delete chat": "Supprimer la conversation",
    "New reply": "Nouvelle réponse",
    "Delete folder": "Supprimer le dossier",
    "Empty": "Vide",
    "Folder settings": "Paramètres du dossier",
    "New chat here": "Nouvelle conversation ici",
    "New chat in this folder": "Nouvelle conversation dans ce dossier",
    "Rename folder": "Renommer le dossier",
    "New folder": "Nouveau dossier",
    "Close sidebar": "Fermer la barre latérale",
    "Toggle sidebar": "Afficher ou masquer la barre latérale",
    "Which chats to show": "Quelles conversations afficher",
    "Endpoint default": "Valeur par défaut du point d'accès",
    "Admin settings": "Paramètres d'administration",
    "Chats": "Conversations",
    "Install as an app": "Installer comme application",
    "Sign out": "Se déconnecter",
    "At": "À",
    "Check whether the build is passing and summarise anything that broke since last week.": "Vérifie si le build passe et résume tout ce qui a cassé depuis la semaine dernière.",
    "Days of the month, if you want it narrower. Optional.": "Jours du mois, si vous voulez restreindre davantage. Facultatif.",
    "Every so often": "À intervalles",
    "Leave all of them unticked for every day.": "Laissez-les tous décochés pour tous les jours.",
    "Monday build check": "Vérification du build du lundi",
    "Number of runs. Leave it at 0 to keep going until you stop it.": "Nombre d'exécutions. Laissez 0 pour continuer jusqu'à ce que vous l'arrêtiez.",
    "On particular days": "Certains jours",
    "On these days": "Ces jours-là",
    "Once": "Une fois",
    "One or more times, separated by commas. These are wall-clock times: 09:00 stays 09:00 when the clocks change.": "Une ou plusieurs heures, séparées par des virgules. Ce sont des heures locales : 09:00 reste 09:00 lors des changements d'heure.",
    "Only on these dates": "Seulement à ces dates",
    "Optional. Nothing runs after this date.": "Facultatif. Rien ne s'exécute après cette date.",
    "Or stop on": "Ou s'arrêter le",
    "Repeat every": "Répéter toutes les",
    "Starting": "À partir du",
    "Stop after": "Arrêter après",
    "What should happen": "Ce qui doit se passer",
    "What this appears as in the list.": "Comment elle apparaît dans la liste.",
    "Written for a model that will read it with no conversation around it, so say the whole thing. Nobody will be there to answer a question about it.": "Écrit pour un modèle qui le lira sans aucune conversation autour, alors dites tout. Personne ne sera là pour répondre à une question à ce sujet.",
    "Run it now without using up the next scheduled run": "L'exécuter maintenant sans consommer la prochaine exécution planifiée",
    "This chat belonged to a schedule that has been removed. It is kept as a record of what was done.": "Cette conversation appartenait à une planification qui a été supprimée. Elle est conservée comme trace de ce qui a été fait.",
    "Nothing scheduled": "Rien de planifié",
    "Set something to run later — a daily summary, a check every Monday morning, a reminder in an hour.": "Programmez quelque chose pour plus tard — un résumé quotidien, une vérification chaque lundi matin, un rappel dans une heure.",
    "Work that runs on its own, whether or not you are here. Each one has its own chat, and replies into it every time it comes round.": "Du travail qui s'exécute tout seul, que vous soyez là ou non. Chaque planification a sa propre conversation, et y répond à chaque fois qu'elle revient.",
    "files a report": "dépose un rapport",
    "set up for you": "configurée pour vous",
    "Every Monday morning, check whether the build is passing and write me a report.": "Chaque lundi matin, vérifie si le build passe et écris-moi un rapport.",
    "Say it in your own words": "Dites-le avec vos propres mots",
    "%(name)s loses access at once, and has to log in again.": "%(name)s perd l'accès immédiatement et doit se reconnecter.",
    "A group of your own, for keeping one provider away from the rest of your data. Nobody else can see it.": "Un groupe à vous, pour tenir un fournisseur à l'écart du reste de vos données. Personne d'autre ne peut le voir.",
    "A register, not a character: how answers sound, never what they say.": "Un registre, pas un personnage : la façon dont les réponses sonnent, jamais ce qu'elles disent.",
    "A reply, a filed report or a scheduled run arriving while you are looking at something else. In the page always; from the browser as well if you allow it here.": "Une réponse, un rapport déposé ou une exécution planifiée qui arrive pendant que vous regardez autre chose. Toujours dans la page ; aussi par le navigateur si vous l'autorisez ici.",
    "API tokens": "Jetons d'API",
    "Add one": "En ajouter un",
    "Available to you": "Disponibles pour vous",
    "Change password": "Changer le mot de passe",
    "Checking what this browser allows…": "Vérification de ce que ce navigateur autorise…",
    "Confirm new password": "Confirmer le nouveau mot de passe",
    "Connect a machine": "Connecter une machine",
    "Create": "Créer",
    "Current password": "Mot de passe actuel",
    "Custom instructions": "Instructions personnalisées",
    "Data": "Données",
    "Default": "Par défaut",
    "Default model": "Modèle par défaut",
    "Delete all chats": "Supprimer toutes les conversations",
    "Delete all chats?": "Supprimer toutes les conversations ?",
    "Delete this": "Supprimer ceci",
    "Delete your own data and begin again. None of this can be undone, and nothing here touches anybody else's data. Your account, password and settings stay as they are.": "Supprimez vos propres données et recommencez. Rien de tout cela ne peut être annulé, et rien ici ne touche aux données de qui que ce soit d'autre. Votre compte, votre mot de passe et vos paramètres restent tels quels.",
    "Dictation": "Dictée",
    "Every chat you own — archived, temporary and scheduled ones too — with its files, and your folders. A schedule that posts into a chat stops, since its chat is gone.": "Chaque conversation qui vous appartient — y compris archivées, temporaires et planifiées — avec ses fichiers, et vos dossiers. Une planification qui publie dans une conversation s'arrête, puisque sa conversation n'existe plus.",
    "Expires": "Expire",
    "Follow the instance (%(group)s)": "Suivre l'instance (%(group)s)",
    "For a script or a program of your own: send one as Authorization: Bearer to /v1 on this instance, an OpenAI-compatible API over your models. The value is shown once, when it is made.": "Pour un script ou un programme à vous : envoyez-en un comme Authorization: Bearer à /v1 sur cette instance, une API compatible OpenAI devant vos modèles. La valeur n'est affichée qu'une fois, à sa création.",
    "Forget": "Oublier",
    "Forget everything models remember": "Oublier tout ce que les modèles ont retenu",
    "Forget everything?": "Tout oublier ?",
    "Forget this": "Oublier ceci",
    "Forget this?": "Oublier ceci ?",
    "Full reset": "Réinitialisation complète",
    "How you want to be helped, and in what voice. It goes to every model after the system prompt, here and in the LLeMbas CLI signed in as you. Leave both empty to send nothing.": "Comment vous voulez être aidé, et sur quel ton. Cela va à chaque modèle après le prompt système, ici et dans la LLeMbas CLI connectée à votre nom. Laissez les deux vides pour ne rien envoyer.",
    "In 30 days": "Dans 30 jours",
    "In 90 days": "Dans 90 jours",
    "In a year": "Dans un an",
    "In my own words": "Avec mes propres mots",
    "In the order an administrator arranged them.": "Dans l'ordre choisi par un administrateur.",
    "Install the LLeMbas CLI on it:": "Installez-y la LLeMbas CLI :",
    "Installing needs a secure connection — HTTPS with a certificate this device trusts, or localhost — and some browsers never offer it. On iOS, use Share → Add to Home Screen.": "L'installation nécessite une connexion sécurisée — HTTPS avec un certificat auquel cet appareil fait confiance, ou localhost — et certains navigateurs ne la proposent jamais. Sur iOS, utilisez Partager → Sur l'écran d'accueil.",
    "It dials out to this instance; nothing on your machine listens. It decides which directories and modes remote work may use, whatever is asked here.": "Elle se connecte d'elle-même à cette instance ; rien n'écoute sur votre machine. C'est elle qui décide quels répertoires et quels modes le travail à distance peut utiliser, quoi qu'on demande ici.",
    "Kept per browser, because the permission is. Nothing is shown while you are looking at the page — the toast is there for that.": "Conservé par navigateur, parce que l'autorisation l'est aussi. Rien n'est affiché pendant que vous regardez la page — la notification dans la page est là pour ça.",
    "Leave empty to use the instance default.": "Laissez vide pour utiliser la valeur par défaut de l'instance.",
    "Make a token": "Créer un jeton",
    "No models are available to you yet.": "Aucun modèle ne vous est encore disponible.",
    "Nothing to delete.": "Rien à supprimer.",
    "Nothing yet. A model with the memory tool adds to this when you tell it something worth keeping.": "Rien pour l'instant. Un modèle disposant de l'outil de mémoire ajoute ici ce que vous lui dites qui vaut la peine d'être retenu.",
    "Notifications": "Notifications",
    "Only replies that arrive while you are looking at the chat.": "Seulement les réponses qui arrivent pendant que vous regardez la conversation.",
    "Overrides what the administrator chose, for you only.": "Remplace le choix de l'administrateur, pour vous seulement.",
    "Personality": "Personnalité",
    "Prefers metric units and a 24-hour clock.": "Préfère les unités métriques et l'horloge de 24 heures.",
    "RESET": "SUPPRIMER",
    "Read each reply aloud as it finishes": "Lire chaque réponse à voix haute dès qu'elle est terminée",
    "Reading replies aloud": "Lecture des réponses à voix haute",
    "Reads: %(group)s": "Lit : %(group)s",
    "Remember": "Retenir",
    "Runs in its own window, without browser chrome. Everything still comes from your server — there is no offline mode beyond a page saying so.": "S'exécute dans sa propre fenêtre, sans l'interface du navigateur. Tout vient toujours de votre serveur — il n'y a pas de mode hors ligne, hormis une page qui le signale.",
    "Save audio preferences": "Enregistrer les préférences audio",
    "Saved to this browser and to your account, so it follows you.": "Enregistré dans ce navigateur et dans votre compte, pour vous suivre.",
    "Session": "Session",
    "Set by the administrator. Changing it for yourself needs the permission to manage your own data groups.": "Défini par l'administrateur. Le modifier pour vous-même nécessite l'autorisation de gérer vos propres groupes de données.",
    "Settings sections": "Sections des paramètres",
    "Sign a device in": "Connecter un appareil",
    "Sign it in to this instance, and approve the code it shows here:": "Connectez-le à cette instance, et approuvez ici le code qu'il affiche :",
    "Sign this device out?": "Déconnecter cet appareil ?",
    "Something worth remembering": "Quelque chose qui vaut la peine d'être retenu",
    "Start over": "Tout recommencer",
    "Start over completely?": "Tout recommencer de zéro ?",
    "That is not a timezone this server knows about.": "Ce fuseau horaire n'est pas connu de ce serveur.",
    "The code the device shows. You see what it asks for before anything is approved.": "Le code affiché par l'appareil. Vous voyez ce qu'il demande avant que quoi que ce soit soit approuvé.",
    "The interface only. Models answer in the language you write to them in, whatever this says.": "L'interface uniquement. Les modèles répondent dans la langue dans laquelle vous leur écrivez, quoi qu'indique ce réglage.",
    "The microphone needs HTTPS or localhost — browsers do not grant it over plain HTTP.": "Le microphone nécessite HTTPS ou localhost — les navigateurs ne l'accordent pas en HTTP simple.",
    "Theme": "Thème",
    "This deletes %(what)s. It cannot be undone.": "Ceci supprime %(what)s. C'est irréversible.",
    "Timezone": "Fuseau horaire",
    "To run agent chats on it from here, allow it in its config (~/.config/lembas/config.yaml) and start the service:": "Pour y exécuter des conversations d'agent depuis ici, autorisez-le dans sa configuration (~/.config/lembas/config.yaml) et démarrez le service :",
    "Turn on notifications": "Activer les notifications",
    "Type %(word)s to confirm": "Tapez %(word)s pour confirmer",
    "Use the instance default": "Utiliser la valeur par défaut de l'instance",
    "Used when the personality is “In my own words”.": "Utilisé quand la personnalité est « Avec mes propres mots ».",
    "Voice": "Voix",
    "What a new chat starts with. Existing chats keep their model.": "Ce avec quoi commence une nouvelle conversation. Les conversations existantes gardent leur modèle.",
    "What should a model know about you, and how should it answer?": "Que doit savoir un modèle sur vous, et comment doit-il répondre ?",
    "What this memory says": "Ce que dit ce souvenir",
    "What time a model is told it is, and the zone anything you schedule runs in. Leave it unset to follow the server.": "L'heure qu'on annonce à un modèle, et le fuseau dans lequel s'exécute tout ce que vous planifiez. Laissez non défini pour suivre le serveur.",
    "What you can do": "Ce que vous pouvez faire",
    "What you see the interface in. Saved to your account rather than to this browser, so it follows you — and it overrides whatever the instance is set to.": "La langue dans laquelle vous voyez l'interface. Enregistrée dans votre compte plutôt que dans ce navigateur, pour vous suivre — et elle l'emporte sur le réglage de l'instance.",
    "Which group each connection reads": "Quel groupe lit chaque connexion",
    "Your choice applies to you alone. Following the instance keeps up with whatever the administrator sets. Moving a connection moves no data: from then on it reads the other group, and your chats on it that were started in the old group can no longer use it.": "Votre choix ne s'applique qu'à vous. Suivre l'instance suit ce que l'administrateur définit. Déplacer une connexion ne déplace aucune donnée : dès lors, elle lit l'autre groupe, et vos conversations sur elle commencées dans l'ancien groupe ne peuvent plus l'utiliser.",
    "Your data groups": "Vos groupes de données",
    "Your memories, and what each model has made of you — the two lists on the Memory tab.": "Vos souvenirs, et ce que chaque modèle a retenu de vous — les deux listes de l'onglet Mémoire.",
    "Your own words": "Vos propres mots",
    "Your password": "Votre mot de passe",
    "Your settings": "Vos paramètres",
    "Your timezone": "Votre fuseau horaire",
    "chats": "conversations",
    "expired": "expiré",
    "expires %(when)s": "expire le %(when)s",
    "folders": "dossiers",
    "last used %(when)s": "dernière utilisation le %(when)s",
    "memories": "souvenirs",
    "messages": "messages",
    "never used": "jamais utilisé",
    "nothing": "rien",
    "remembered": "retenu",
    "revoked": "révoqué",
    "schedules": "planifications",
    "yours": "à vous",
    "Copy it now. It is shown this once and cannot be shown again; if it is lost, revoke it and make another.": "Copiez-le maintenant. Il n'est affiché que cette fois et ne pourra plus l'être ; s'il est perdu, révoquez-le et créez-en un autre.",
    "Done": "Terminé",
    "Send it as Authorization: Bearer … to /v1 on this instance.": "Envoyez-le comme Authorization: Bearer … à /v1 sur cette instance.",
    "Token": "Jeton",
    "Your new token": "Votre nouveau jeton",
    "No expiry": "Sans expiration",
    "A panel beside an agent chat holding an interactive shell on the linked device, when the device allows it (remote.terminal: true). What somebody types there is theirs: the modes govern the model, not the person at the keyboard. The model cannot see the panel; sending it something is a button they press.": "Un panneau à côté d'une conversation d'agent, avec un shell interactif sur l'appareil lié, si l'appareil le permet (remote.terminal: true). Ce qu'on y tape appartient à la personne : les modes régissent le modèle, pas la personne au clavier. Le modèle ne voit pas le panneau ; lui envoyer quelque chose est un bouton sur lequel on appuie.",
    "An agent chat runs on a linked LLeMbas CLI: the CLI on somebody's machine does the work, under its own limits (its remote: roots and modes), and this instance shows it and passes on what is typed here. Nothing runs on this server. What you decide here is whether the feature exists, how long an approval waits, and the terminal panel.": "Une conversation d'agent s'exécute sur un LLeMbas CLI lié : c'est le CLI, sur la machine de quelqu'un, qui fait le travail, dans ses propres limites (ses racines remote: et ses modes), et cette instance l'affiche et lui transmet ce qui est saisi ici. Rien ne s'exécute sur ce serveur. Vous décidez ici si la fonction existe, combien de temps une approbation attend, et du panneau de terminal.",
    "People also need the permission “%(permission)s”.": "Il faut aussi l'autorisation « %(permission)s ».",
    "Shells open right now: %(n)s": "Shells ouverts en ce moment : %(n)s",
    "This device's LLeMbas CLI is too old to list its directories. Type the path below.": "Le LLeMbas CLI de cet appareil est trop ancien pour lister ses dossiers. Saisissez le chemin ci-dessous.",
}

# --- 2.2.0: the strings added in 2.2.0 ---------------------------------------------------------
MESSAGES.update(
    {
        "1 model": "1 modèle",
        "%(n)s models": "%(n)s modèles",
        "Test & refresh": "Tester et actualiser",
        "Currently <code>%(masked)s</code>. Leave the dots alone to keep it, or clear the field to remove the key entirely.": "Actuellement <code>%(masked)s</code>. Laissez les points tels quels pour la conserver, ou videz le champ pour supprimer la clé.",
        "No key is stored for this endpoint.": "Aucune clé n'est stockée pour ce point d'accès.",
        "Only used by image generation's Preserve VRAM, to free this endpoint's memory while ComfyUI works. llama-swap answers <code>GET /unload</code>. Leave it empty for anything on another machine — its memory is not the memory being freed, and it would be an unexplained request.": "Utilisée uniquement par l'option Préserver la VRAM de la génération d'images, pour libérer la mémoire de ce point d'accès pendant que ComfyUI travaille. llama-swap répond à <code>GET /unload</code>. Laissez vide pour tout ce qui tourne sur une autre machine — sa mémoire n'est pas celle qu'on libère, et ce serait une requête inexpliquée.",
        "One <code>Name: value</code> per line, sent with every request to this endpoint. OpenRouter reads <code>HTTP-Referer</code> and <code>X-Title</code> and attributes your usage with them. Leave it empty unless an endpoint has asked for something.": "Un <code>Name: value</code> par ligne, envoyé avec chaque requête vers ce point d'accès. OpenRouter lit <code>HTTP-Referer</code> et <code>X-Title</code> et s'en sert pour attribuer votre consommation. Laissez vide sauf si un point d'accès demande quelque chose.",
        "Last checked %(when)s UTC": "Dernière vérification %(when)s UTC",
        "Never checked": "Jamais vérifiée",
        "Delete the connection “%(name)s”? Existing chats keep their history.": "Supprimer la connexion « %(name)s » ? Les conversations existantes gardent leur historique.",
        "Groups & permissions": "Groupes et autorisations",
        "1 tool": "1 outil",
        "%(n)s tools": "%(n)s outils",
        "Edit": "Modifier",
        "Put the built-in wording back in this box? Your edit is lost, but nothing is saved until you press Save settings.": "Remettre la formulation intégrée dans ce champ ? Votre modification est perdue, mais rien n'est enregistré tant que vous n'avez pas cliqué sur Enregistrer les paramètres.",
        "— only appears when %(names)s has something in it.": "— n'apparaît que quand %(names)s contient quelque chose.",
        "Leave the box empty to leave this out of the prompt entirely.": "Laissez le champ vide pour retirer entièrement ceci du prompt.",
        "The preamble is %(chars)s characters and the cap is %(limit)s. Everything past the cap is cut off before it reaches the model.": "Le préambule fait %(chars)s caractères et le plafond est de %(limit)s. Tout ce qui dépasse le plafond est coupé avant d'atteindre le modèle.",
        "%(chars)s of %(limit)s characters before the authored prompt.": "%(chars)s caractères sur %(limit)s avant le prompt rédigé.",
        "The instance prompt is shown below the line; a model or chat prompt would replace it, never stack with it.": "Le prompt de l'instance est affiché sous la ligne ; un prompt de modèle ou de conversation le remplacerait, sans jamais s'y ajouter.",
        "No instance prompt is set, so nothing follows the preamble.": "Aucun prompt d'instance n'est défini, donc rien ne suit le préambule.",
        "%(name)s answered.": "%(name)s a répondu.",
        "People also need the permission “%(permission)s” and a linked LLeMbas CLI (Settings → Devices).": "Il faut aussi l'autorisation « %(permission)s » et une LLeMbas CLI reliée (Paramètres → Appareils).",
        "Seconds with nobody watching <em>and</em> nothing typed. Closing the panel does not end the session — a build carries on and is still there on the way back — so this is what eventually ends one.": "Secondes sans personne qui regarde <em>et</em> sans rien de tapé. Fermer le panneau ne met pas fin à la session — un build continue et est toujours là au retour — c'est donc ce délai qui finit par en clore une.",
        "<strong>Asking another model a question uses the same switch and the same allowance below</strong>, because it costs the same thing: one reply setting another reply going. Which people may do it is a separate permission — <strong>%(permission)s</strong> — and which models may is a switch on each model's own page.": "<strong>Poser une question à un autre modèle utilise le même interrupteur et le même quota ci-dessous</strong>, parce que cela coûte la même chose : une réponse qui en lance une autre. Qui peut le faire est une autorisation distincte — <strong>%(permission)s</strong> — et quels modèles le peuvent est un interrupteur sur la page de chaque modèle.",
        'People also need the <strong>%(permission)s</strong> permission, and the model needs the <strong>%(capability)s</strong> capability. Off by default: a reply that spawns subagents spends model time multiplicatively, and on one local endpoint four at once is four times the queue rather than four times the speed.': "Il faut aussi l'autorisation <strong>%(permission)s</strong>, et le modèle doit avoir la capacité <strong>%(capability)s</strong>. Désactivé par défaut : une réponse qui lance des sous-agents multiplie le temps de modèle consommé, et sur un seul point d'accès local, quatre à la fois, c'est quatre fois la file d'attente plutôt que quatre fois la vitesse.",
        'Seconds. Past it the subagent is <em>stopped</em>, not abandoned: what it had written is kept and handed back with a note saying it is partial.': "Secondes. Au-delà, le sous-agent est <em>arrêté</em>, pas abandonné : ce qu'il avait écrit est conservé et rendu avec une note indiquant que c'est partiel.",
        "Add and load models": "Ajouter et charger les modèles",
        "Extraction and search": "Extraction et recherche",
        "One extension per line, <code>.env</code> or <code>env</code>. Only needed to pick a media type — whether the bytes decode as text is what actually decides, so an unlisted extension already works.": "Une extension par ligne, <code>.env</code> ou <code>env</code>. Utile seulement pour choisir un type de média — ce qui décide vraiment, c'est si les octets se décodent en texte, donc une extension non listée fonctionne déjà.",
        "Keyword search finds a document that uses your words. This finds one that means the same thing — <em>\"how do I get in\"</em> reaching a note about passwords. Both run and the two rankings are fused, so nothing that keyword search found is lost.": "La recherche par mots-clés trouve un document qui emploie vos mots. Celle-ci en trouve un qui veut dire la même chose — <em>« comment j'entre »</em> qui atteint une note sur les mots de passe. Les deux tournent et les deux classements sont fusionnés, donc rien de ce que la recherche par mots-clés a trouvé n'est perdu.",
        "No model is marked as producing embeddings. Tick <strong>%(capability)s</strong> on one under <a href=\"/admin/models\">Models</a> — usually a small dedicated model such as <code>nomic-embed-text</code> or <code>bge-m3</code>, not a chat model.": "Aucun modèle n'est marqué comme produisant des embeddings. Cochez <strong>%(capability)s</strong> sur l'un d'eux sous <a href=\"/admin/models\">Modèles</a> — généralement un petit modèle dédié comme <code>nomic-embed-text</code> ou <code>bge-m3</code>, pas un modèle de conversation.",
        "<code>%(model)s</code> is selected but is not available — its model or its connection has gone, or it is no longer marked for embeddings. Search has fallen back to keywords.": "<code>%(model)s</code> est sélectionné mais n'est pas disponible — son modèle ou sa connexion a disparu, ou il n'est plus marqué pour les embeddings. La recherche s'est rabattue sur les mots-clés.",
        "<strong>%(none)s</strong> is not a degraded mode: it is the keyword search this has always had, with nothing stored and nothing sent anywhere. Changing the model changes what a vector means, so anything already indexed is ignored until it is rebuilt.": "<strong>%(none)s</strong> n'est pas un mode dégradé : c'est la recherche par mots-clés qui a toujours existé ici, sans rien de stocké ni rien d'envoyé nulle part. Changer de modèle change ce que signifie un vecteur, donc tout ce qui est déjà indexé est ignoré jusqu'à la reconstruction.",
        "Instance mode": "Mode de l'instance",
        "What this instance is": "Ce qu'est cette instance",
        "Full": "Complet",
        "API only": "API seule",
        "This is the interface only. Models answer in whatever language you write to them in, which is a line you can edit under <a href=\"/admin/prompts\">Prompts</a>.": "Ceci ne concerne que l'interface. Les modèles répondent dans la langue dans laquelle vous leur écrivez, une ligne que vous pouvez modifier sous <a href=\"/admin/prompts\">Prompts</a>.",
        "Percent of the model's context length. <code>0</code> turns automatic compaction off; the button in each chat still works. Nothing happens for a model whose context length is unset under <a href=\"/admin/models\">Models</a> — that is \"unknown\", not \"small\", and this will not act on a number nobody supplied. The wording of the summary is under <a href=\"/admin/prompts\">Prompts</a>.": "Pourcentage de la longueur du contexte du modèle. <code>0</code> désactive le compactage automatique ; le bouton de chaque conversation fonctionne toujours. Rien ne se passe pour un modèle dont la longueur du contexte n'est pas définie sous <a href=\"/admin/models\">Modèles</a> — c'est « inconnu », pas « petit », et ceci n'agira pas sur un nombre que personne n'a fourni. La formulation du résumé se trouve sous <a href=\"/admin/prompts\">Prompts</a>.",
        "All groups": "Tous les groupes",
        "A group only ever <em>adds</em>. Anything already in the baseline is shown below as such, so a tick here that changes nothing looks like one.": "Un groupe ne fait jamais qu'<em>ajouter</em>. Tout ce qui est déjà dans la base est indiqué comme tel ci-dessous, pour qu'une case cochée ici qui ne change rien en ait l'air.",
        "Resolved across a person's groups by <strong>maximum</strong> — the union rule applied to numbers, so a second group can only grant more.": "Résolu sur l'ensemble des groupes d'une personne par le <strong>maximum</strong> — la règle de l'union appliquée aux nombres, si bien qu'un second groupe ne peut qu'accorder davantage.",
        "<strong>Leave a box empty</strong> for “no opinion”, and use <strong>0</strong> for “no limit”, which beats any number another group sets. Administrators are unlimited whatever is here.": "<strong>Laissez un champ vide</strong> pour « sans avis », et utilisez <strong>0</strong> pour « aucune limite », qui l'emporte sur tout nombre défini par un autre groupe. Les administrateurs sont illimités quoi qu'il y ait ici.",
        "Delete %(name)s? Its members keep their accounts.": "Supprimer %(name)s ? Ses membres gardent leur compte.",
        "Delete this group": "Supprimer ce groupe",
        "Permissions are a <strong>union</strong>: everyone starts with the baseline below, and each group they belong to can add more. A group never takes something away, so being in a second group can only widen what someone can do — which is what keeps “why can this person not do X?” answerable without simulating every group they are in. Administrators bypass all of it.": "Les autorisations sont une <strong>union</strong> : chacun part de la base ci-dessous, et chaque groupe dont il fait partie peut en ajouter. Un groupe ne retire jamais rien, donc appartenir à un second groupe ne peut qu'élargir ce que quelqu'un peut faire — c'est ce qui permet de répondre à « pourquoi cette personne ne peut-elle pas faire X ? » sans simuler chacun de ses groupes. Les administrateurs passent outre tout cela.",
        "1 member": "1 membre",
        "%(n)s members": "%(n)s membres",
        "+1 permission": "+1 autorisation",
        "+%(n)s permissions": "+%(n)s autorisations",
        "Create group": "Créer le groupe",
        "Currently <code>%(masked)s</code>. Leave the dots alone to keep it, or clear the field to remove it.": "Actuellement <code>%(masked)s</code>. Laissez les points tels quels pour le conserver, ou videz le champ pour le supprimer.",
        "Remote servers speaking the Model Context Protocol over HTTP. Their tools are offered beside the built-in ones to models marked <strong>%(mcp)s</strong>. The list of tools is discovered and cached — press <strong>%(button)s</strong> after adding one, and again whenever the server changes.": "Des serveurs distants qui parlent le Model Context Protocol via HTTP. Leurs outils sont proposés à côté des outils intégrés aux modèles marqués <strong>%(mcp)s</strong>. La liste des outils est découverte et mise en cache — cliquez sur <strong>%(button)s</strong> après en avoir ajouté un, et à nouveau chaque fois que le serveur change.",
        "Add a server": "Ajouter un serveur",
        "New server": "Nouveau serveur",
        "New MCP server": "Nouveau serveur MCP",
        "Last contacted unsuccessfully: %(error)s": "Dernier contact échoué : %(error)s",
        "Prefixed onto every tool name this server offers, so that two servers both exposing <code>search</code> do not collide.": "Ajouté en préfixe à chaque nom d'outil proposé par ce serveur, pour que deux serveurs exposant tous deux <code>search</code> n'entrent pas en collision.",
        "One <code>Name: value</code> per line.": "Un <code>Name: value</code> par ligne.",
        "Encrypted at rest and never shown again.": "Chiffré au repos et jamais réaffiché.",
        "%(name)s on the server": "%(name)s sur le serveur",
        "Nothing discovered yet. Save, then press <strong>%(button)s</strong> on the <a href=\"/admin/mcp\">list</a>.": "Rien n'a encore été découvert. Enregistrez, puis cliquez sur <strong>%(button)s</strong> dans la <a href=\"/admin/mcp\">liste</a>.",
        "Added to the system message whenever any tool from this server is offered. One piece of guidance for the server, not one per tool — the tools carry their own descriptions.": "Ajouté au message système chaque fois qu'un outil de ce serveur est proposé. Une seule consigne pour le serveur, pas une par outil — les outils portent leurs propres descriptions.",
        "<strong>Someone has overridden this wording under <a href=\"/admin/prompts\">Prompts</a></strong> — that is what the model sees, not this.": "<strong>Quelqu'un a remplacé cette formulation sous <a href=\"/admin/prompts\">Prompts</a></strong> — c'est ce que voit le modèle, pas ceci.",
        "Tick the second only for a server on your own network. It is what stops this being aimed at %(brand)s itself, a router, or a metadata endpoint.": "Ne cochez la seconde que pour un serveur sur votre propre réseau. C'est ce qui empêche de diriger ceci vers %(brand)s lui-même, un routeur ou un point d'accès de métadonnées.",
        "No groups yet — <a href=\"/admin/groups\">create one</a> to restrict access.": "Pas encore de groupes — <a href=\"/admin/groups\">créez-en un</a> pour restreindre l'accès.",
        "Add server": "Ajouter le serveur",
        "Back to all servers": "Retour à tous les serveurs",
        "Delete the server “%(name)s”? Chats that used its tools keep their transcripts.": "Supprimer le serveur « %(name)s » ? Les conversations qui ont utilisé ses outils gardent leurs transcriptions.",
        "%(n)s of %(total)s": "%(n)s sur %(total)s",
        "via %(connection)s": "via %(connection)s",
        "default model": "modèle par défaut",
        "Make default": "Définir par défaut",
        "Upload image": "Téléverser une image",
        "Place in the picker, 1–%(total)s. Typing a number is the workable way to move a model a long distance.": "Position dans le sélecteur, 1–%(total)s. Saisir un nombre est le moyen pratique de déplacer un modèle loin.",
        "Detect from the endpoint": "Détecter depuis le point d'accès",
        "The vocabulary is <strong>not the same for every model</strong>, and sending one a model does not know is not ignored — it is rendered into the model's chat template, which raises and fails the whole reply. gpt-oss takes <span class=\"mono\">low/medium/high</span>; Bonsai takes <span class=\"mono\">low/medium/xhigh</span> and refuses <span class=\"mono\">high</span>; OpenAI has added <span class=\"mono\">minimal</span>, <span class=\"mono\">xhigh</span> and <span class=\"mono\">max</span> at various points.": "Le vocabulaire n'est <strong>pas le même pour tous les modèles</strong>, et une valeur qu'un modèle ne connaît pas n'est pas ignorée — elle est insérée dans le gabarit de conversation du modèle, qui lève une erreur et fait échouer toute la réponse. gpt-oss accepte <span class=\"mono\">low/medium/high</span> ; Bonsai accepte <span class=\"mono\">low/medium/xhigh</span> et refuse <span class=\"mono\">high</span> ; OpenAI a ajouté <span class=\"mono\">minimal</span>, <span class=\"mono\">xhigh</span> et <span class=\"mono\">max</span> à différents moments.",
        "Tick none and the common three are offered, which is right for almost everything. If an endpoint ever refuses one anyway, that reply is retried without it and this list corrects itself — so this is worth setting by hand only to save that one round trip.": "Ne cochez rien et les trois courants sont proposés, ce qui convient à presque tout. Si un point d'accès en refuse quand même un, la réponse est relancée sans lui et cette liste se corrige d'elle-même — la définir à la main ne sert donc qu'à économiser cet aller-retour.",
        "A <em>starting value</em>, not a per-request setting: it is copied onto a chat when the chat is created and when somebody switches to this model, and from then on the chat's own value is what is sent. Changing it here therefore does nothing to chats that already exist. The composer's picker shows whichever level is actually in force, so what somebody sees there is what goes out. Anyone can change it per chat with <span class=\"mono\">/effort</span>, and the control only appears on a model marked <strong>Reasoning</strong> above.": "Une <em>valeur initiale</em>, pas un réglage par requête : elle est copiée dans une conversation à sa création et quand quelqu'un passe à ce modèle, et dès lors c'est la valeur propre à la conversation qui est envoyée. La modifier ici ne change donc rien aux conversations existantes. Le sélecteur de la zone de saisie affiche le niveau réellement en vigueur, donc ce qu'on y voit est ce qui part. Chacun peut le changer par conversation avec <span class=\"mono\">/effort</span>, et la commande n'apparaît que sur un modèle marqué <strong>Raisonnement</strong> ci-dessus.",
        "Shown in the chat settings panel and your users' settings — and, if any model here may ask another one a question, read by those models too.": "Affiché dans le panneau des paramètres de la conversation et dans les paramètres de vos utilisateurs — et, si un modèle d'ici peut poser une question à un autre, lu aussi par ces modèles.",
        "No instance prompt is set.": "Aucun prompt d'instance n'est défini.",
        "Leave empty to fall back to the instance prompt shown above.": "Laissez vide pour se rabattre sur le prompt de l'instance affiché ci-dessus.",
        "Leave empty to send no system prompt.": "Laissez vide pour n'envoyer aucun prompt système.",
        "Built-in tools": "Outils intégrés",
        "What this model is given, as opposed to what it is capable of. None of it applies unless <strong>tools</strong> is ticked above. Each one is also subject to the instance being configured for it and to the reader's own permissions — this only decides whether it is offered to <em>this</em> model.": "Ce qui est donné à ce modèle, par opposition à ce dont il est capable. Rien de cela ne s'applique si <strong>tools</strong> n'est pas coché ci-dessus. Chacun dépend aussi de la configuration de l'instance et des autorisations du lecteur — ceci décide seulement s'il est proposé à <em>ce</em> modèle.",
        "Back to all models": "Retour à tous les modèles",
        "No models yet. <a href=\"/admin/connections\">Add a connection</a> and run “%(button)s”.": "Pas encore de modèles. <a href=\"/admin/connections\">Ajoutez une connexion</a> et lancez « %(button)s ».",
        "Clear": "Effacer",
        "Select %(name)s": "Sélectionner %(name)s",
        "Showing %(first)s–%(last)s of %(matched)s": "Affichage %(first)s–%(last)s sur %(matched)s",
        "(filtered from %(total)s)": "(filtré parmi %(total)s)",
        "Page %(page)s of %(pages)s": "Page %(page)s sur %(pages)s",
        "Everything %(brand)s puts in front of a model on its own: what day it is, how to use each tool, what it has been asked to remember. These sit above whichever system prompt was authored for the instance, the model or the chat — that prompt still wins where the two disagree. Clear a box to leave that piece out altogether; press <strong>%(use_default)s</strong> to put the built-in wording back.": "Tout ce que %(brand)s place de lui-même devant un modèle : le jour qu'il est, comment utiliser chaque outil, ce qu'on lui a demandé de retenir. Ces textes se placent au-dessus du prompt système rédigé pour l'instance, le modèle ou la conversation — ce prompt l'emporte toujours en cas de désaccord. Videz un champ pour retirer complètement cette partie ; cliquez sur <strong>%(use_default)s</strong> pour remettre la formulation intégrée.",
        "Everything above is cut off past this. <code>0</code> means the built-in %(default)s. It is a backstop against a large skill index or memory list quietly eating the context window, not a budget to tune.": "Tout ce qui précède est coupé au-delà. <code>0</code> signifie la valeur intégrée, %(default)s. C'est un garde-fou contre un gros index de compétences ou une longue liste de souvenirs qui mangerait discrètement la fenêtre de contexte, pas un budget à régler.",
        "Write these in double braces. Anything in double braces that is not on this list is left exactly as you typed it — variable names are lowercase letters, digits and underscores, so <code>{\"total\": 1}</code> and <code>${PATH}</code> are never mistaken for one. A variable with nothing in it takes its whole line with it, so a section never appears empty.": "Écrivez-les entre doubles accolades. Tout ce qui est entre doubles accolades sans figurer dans cette liste est laissé exactement tel que vous l'avez tapé — les noms de variables sont en lettres minuscules, chiffres et tirets bas, donc <code>{\"total\": 1}</code> et <code>${PATH}</code> ne sont jamais pris pour une variable. Une variable vide emporte toute sa ligne avec elle, si bien qu'une section n'apparaît jamais vide.",
        "Only reaches the prompt with <code>agent</code> ticked below. The machine, directory and plan shown there are samples.": "N'atteint le prompt que si <code>agent</code> est coché ci-dessous. La machine, le répertoire et le plan affichés là sont des exemples.",
        "Refresh": "Actualiser",
        "A <strong>schedule</strong> runs a piece of work because time has passed rather than because somebody asked just now — a daily summary, a check every Monday, a reminder in an hour. Each one has its own chat and replies into it, or files a report. People make their own under <strong>%(scheduled)s</strong>; what you decide here is whether the feature exists and what it may spend.": "Une <strong>planification</strong> exécute un travail parce que du temps a passé, et non parce que quelqu'un vient de le demander — un résumé quotidien, une vérification chaque lundi, un rappel dans une heure. Chacune a sa propre conversation et y répond, ou dépose un rapport. Chacun crée les siennes sous <strong>%(scheduled)s</strong> ; vous décidez ici si la fonction existe et ce qu'elle peut dépenser.",
        "This is the one thing here that spends model time with nobody watching. A schedule pointed at a chat that can run commands would run them unattended, so a scheduled task is never an agent chat — but everything else a model can reach, it can reach on a timer. Give <strong>%(permission)s</strong> under %(groups)s to the people who should have it; it is off for everybody by default.": "C'est la seule chose ici qui dépense du temps de modèle sans que personne ne regarde. Une planification dirigée vers une conversation capable d'exécuter des commandes les exécuterait sans surveillance, donc une tâche planifiée n'est jamais une conversation d'agent — mais tout ce qu'un modèle peut atteindre par ailleurs, il peut l'atteindre avec une minuterie. Accordez <strong>%(permission)s</strong> sous %(groups)s aux personnes qui doivent l'avoir ; c'est désactivé pour tout le monde par défaut.",
        "Off by default. Turning this off stops everything firing and deletes nothing — schedules keep their place and resume when it is turned back on.": "Désactivé par défaut. Désactiver ceci arrête tous les déclenchements et ne supprime rien — les planifications gardent leur place et reprennent quand on le réactive.",
        "There is 1 schedule on this instance, %(active)s of them not paused.": "Il y a 1 planification sur cette instance, dont %(active)s hors pause.",
        "There are %(total)s schedules on this instance, %(active)s of them not paused.": "Il y a %(total)s planifications sur cette instance, dont %(active)s hors pause.",
        "Who may use it is the permission <strong>%(permission)s</strong>, under %(groups)s.": "Qui peut l'utiliser dépend de l'autorisation <strong>%(permission)s</strong>, sous %(groups)s.",
        "<code>wt-wt</code> is no region at all. <code>uk-en</code>, <code>de-de</code> and so on bias results to a country.": "<code>wt-wt</code> ne correspond à aucune région. <code>uk-en</code>, <code>de-de</code> et ainsi de suite orientent les résultats vers un pays.",
        "A stock SearXNG refuses JSON. Add <code>- json</code> under <code>search.formats</code> in its <code>settings.yml</code> and restart it, or every search will fail with that message.": "Un SearXNG standard refuse le JSON. Ajoutez <code>- json</code> sous <code>search.formats</code> dans son <code>settings.yml</code> et redémarrez-le, sinon chaque recherche échouera avec ce message.",
        "Applies to the composer's <strong>%(link)s</strong> option and to anything the model fetches: %(brand)s retrieves the page and keeps its text.": "S'applique à l'option <strong>%(link)s</strong> de la zone de saisie et à tout ce que le modèle récupère : %(brand)s récupère la page et garde son texte.",
        "Offers the <code>web_fetch</code> tool, so a model can read an address it found in a search result or was given. Turning this off leaves the composer's Link option working: that one is somebody's instruction, while this is the model choosing an address — possibly one it read in a page it had just fetched.": "Propose l'outil <code>web_fetch</code>, pour qu'un modèle puisse lire une adresse trouvée dans un résultat de recherche ou qu'on lui a donnée. Désactiver ceci laisse fonctionner l'option Lien de la zone de saisie : celle-là est l'instruction de quelqu'un, alors qu'ici c'est le modèle qui choisit une adresse — peut-être lue dans une page qu'il venait de récupérer.",
        "Off by default, and worth leaving off. This server can reach your router, your other services and %(brand)s itself; the address to fetch can come from a model, which can be talked into things by a web page it just read. Turn this on only if you actually want to archive pages from your own network.": "Désactivé par défaut, et mieux vaut le laisser ainsi. Ce serveur peut joindre votre routeur, vos autres services et %(brand)s lui-même ; l'adresse à récupérer peut venir d'un modèle, qu'une page web qu'il vient de lire peut convaincre de bien des choses. N'activez ceci que si vous voulez réellement archiver des pages de votre propre réseau.",
        "Runs a real search against the <em>saved</em> settings, which is what a chat would do. Save first if you have just changed something.": "Lance une vraie recherche avec les paramètres <em>enregistrés</em>, comme le ferait une conversation. Enregistrez d'abord si vous venez de modifier quelque chose.",
        "Search": "Rechercher",
        "Cards on the new-chat screen. Clicking one sends its prompt straight away, so each has to work on its own — write one that asks for whatever it needs, and the first reply becomes the right question rather than a guess. The first %(n)s enabled ones are shown, in this order.": "Des cartes sur l'écran de nouvelle conversation. Cliquer sur l'une envoie aussitôt son prompt, donc chacune doit fonctionner seule — écrivez-en une qui demande ce dont elle a besoin, et la première réponse devient la bonne question plutôt qu'une supposition. Les %(n)s premières activées sont affichées, dans cet ordre.",
        "Only the first %(n)s are shown": "Seules les %(n)s premières sont affichées",
        "Delete the suggestion “%(name)s”?": "Supprimer la suggestion « %(name)s » ?",
        "%(n)s is the limit. Delete one to add another.": "La limite est de %(n)s. Supprimez-en une pour en ajouter une autre.",
        "New tool": "Nouvel outil",
        "The name the model calls, and the key its guidance is stored under. Lowercase letters, digits, hyphens and underscores.": "Le nom que le modèle appelle, et la clé sous laquelle ses consignes sont stockées. Lettres minuscules, chiffres, traits d'union et tirets bas.",
        "Changing it starts its guidance afresh.": "Le modifier fait repartir ses consignes de zéro.",
        "A JSON Schema object. Each property becomes a <code>{{name}}</code> you can use below, and a <code>description</code> on each one is worth writing — the model reads those too.": "Un objet JSON Schema. Chaque propriété devient un <code>{{name}}</code> utilisable ci-dessous, et une <code>description</code> sur chacune vaut la peine d'être écrite — le modèle les lit aussi.",
        "One <code>Name: value</code> per line. Placeholders work here too.": "Un <code>Name: value</code> par ligne. Les variables fonctionnent ici aussi.",
        "Encrypted at rest and never shown again. It is dropped if the endpoint redirects to another host.": "Chiffré au repos et jamais réaffiché. Il est abandonné si le point d'accès redirige vers un autre hôte.",
        "Added to the system message whenever this tool is offered, and nowhere else. Start a line with <code>- </code> and it joins the list of tool instructions. Optional: the description above is what makes the tool usable, this is for habits.": "Ajouté au message système chaque fois que cet outil est proposé, et nulle part ailleurs. Commencez une ligne par <code>- </code> et elle rejoint la liste des instructions d'outils. Facultatif : c'est la description ci-dessus qui rend l'outil utilisable, ceci est pour les habitudes.",
        "Create tool": "Créer l'outil",
        "Back to all tools": "Retour à tous les outils",
        "Delete the tool “%(name)s”? Chats that used it keep their transcripts.": "Supprimer l'outil « %(name)s » ? Les conversations qui l'ont utilisé gardent leurs transcriptions.",
        "Calls the <em>saved</em> tool once, so what you see here is what a chat would get. Nothing is sent to a model.": "Appelle l'outil <em>enregistré</em> une fois, donc ce que vous voyez ici est ce qu'obtiendrait une conversation. Rien n'est envoyé à un modèle.",
        "Run once": "Exécuter une fois",
        "HTTP calls a model can make while it answers. Each one is offered to models marked <strong>%(custom)s</strong>, to people who have the permission, and — if it is restricted — only to the groups you choose. The model decides <em>when</em> to call it from the description you write, so write that as if explaining to a colleague what the tool is for.": "Des appels HTTP qu'un modèle peut faire pendant qu'il répond. Chacun est proposé aux modèles marqués <strong>%(custom)s</strong>, aux personnes qui ont l'autorisation et — s'il est restreint — seulement aux groupes que vous choisissez. Le modèle décide <em>quand</em> l'appeler d'après la description que vous écrivez, alors écrivez-la comme si vous expliquiez à un collègue à quoi sert l'outil.",
        "No tools yet. <a href=\"/admin/tools/new\">Define one</a> — a name, a description, and a URL with <code>{{placeholders}}</code> in it.": "Pas encore d'outils. <a href=\"/admin/tools/new\">Définissez-en un</a> — un nom, une description et une URL contenant des <code>{{placeholders}}</code>.",
        "This host follows the <strong>stable</strong> channel — the newest release tag.": "Cet hôte suit le canal <strong>stable</strong> — la plus récente étiquette de version.",
        "This host follows the <strong>edge</strong> channel — the tip of <code>%(branch)s</code>, which is whatever was pushed most recently and may be half finished.": "Cet hôte suit le canal <strong>edge</strong> — la pointe de <code>%(branch)s</code>, c'est-à-dire ce qui a été poussé en dernier, peut-être à moitié fini.",
        "Checking reaches the remote; opening this page does not.": "La vérification contacte le dépôt distant ; ouvrir cette page, non.",
        "reports %(version)s": "indique %(version)s",
        "This is tagged <strong>%(tag)s</strong> but reports version <strong>%(version)s</strong>. A tag cut before the version bump names a release nobody can identify afterwards.": "Ceci porte l'étiquette <strong>%(tag)s</strong> mais indique la version <strong>%(version)s</strong>. Une étiquette posée avant le changement de version désigne une version que personne ne peut identifier ensuite.",
        "Check the remote": "Vérifier le dépôt distant",
        "Available": "Disponible",
        "1 commit behind": "1 commit de retard",
        "%(n)s commits behind": "%(n)s commits de retard",
        "Nothing on <code>%(branch)s</code> has been tagged as a release yet, so the stable channel has nothing to offer. Switch this host to <code>edge</code> in <code>lembas.env</code> to follow the branch instead.": "Rien sur <code>%(branch)s</code> n'a encore reçu d'étiquette de version, donc le canal stable n'a rien à proposer. Passez cet hôte sur <code>edge</code> dans <code>lembas.env</code> pour suivre plutôt la branche.",
        "<strong>%(label)s</strong> is what is running.": "<strong>%(label)s</strong> est ce qui tourne.",
        "1 commit between": "1 commit d'écart",
        "%(n)s commits between": "%(n)s commits d'écart",
        "This page follows <strong>%(channel)s</strong> but the update helper on this host was installed for <strong>%(helper)s</strong> — so the button would deploy the second, not the first. They are set in two places (<code>lembas.env</code> and the systemd unit); re-run the installer with <code>INSTALL_UPDATE_HELPER=1</code> and the channel you want, which writes both.": "Cette page suit <strong>%(channel)s</strong> mais l'assistant de mise à jour de cet hôte a été installé pour <strong>%(helper)s</strong> — le bouton déploierait donc le second, pas le premier. Ils sont définis à deux endroits (<code>lembas.env</code> et l'unité systemd) ; relancez l'installateur avec <code>INSTALL_UPDATE_HELPER=1</code> et le canal voulu, ce qui écrit les deux.",
        "This host has the update helper installed, so the button below asks it to update: a system service picks the request up and runs as root. It always installs the <strong>%(channel)s</strong> channel — the button cannot be made to install anything else.": "L'assistant de mise à jour est installé sur cet hôte, donc le bouton ci-dessous lui demande de mettre à jour : un service système prend la demande en charge et s'exécute en root. Il installe toujours le canal <strong>%(channel)s</strong> — le bouton ne peut rien faire installer d'autre.",
        "The update helper is <strong>not installed on this host</strong>, so there is no button. That is the honest default: the service runs as an unprivileged account and cannot restart itself, and a web application that <em>can</em> is one whose worst day is much worse. Run this instead: <code>%(command)s</code>": "L'assistant de mise à jour <strong>n'est pas installé sur cet hôte</strong>, donc il n'y a pas de bouton. C'est le réglage par défaut honnête : le service tourne sous un compte non privilégié et ne peut pas se redémarrer lui-même, et une application web qui <em>le peut</em> en est une dont le pire jour est bien pire. Exécutez plutôt ceci : <code>%(command)s</code>",
        "To install it, re-run the installer with <code>INSTALL_UPDATE_HELPER=1</code>. Doing so means anybody who can administer this web interface can deploy the <code>%(channel)s</code> channel — which is the point, and worth deciding on purpose rather than arriving at.": "Pour l'installer, relancez l'installateur avec <code>INSTALL_UPDATE_HELPER=1</code>. Cela signifie que quiconque peut administrer cette interface web peut déployer le canal <code>%(channel)s</code> — c'est le but, et cela mérite d'être décidé exprès plutôt que d'y arriver par hasard.",
        "All users": "Tous les utilisateurs",
        "Nothing is changed on this page. Each permission is set in the <a href=\"/admin/groups\">baseline</a> or in a group; what this page adds is the <em>source</em>: where each one came from.": "Rien ne se modifie sur cette page. Chaque autorisation est définie dans la <a href=\"/admin/groups\">base</a> ou dans un groupe ; ce que cette page ajoute, c'est la <em>source</em> : d'où vient chacune.",
        "being an administrator": "le statut d'administrateur",
        "the baseline": "la base",
        "from %(sources)s": "via %(sources)s",
        "%(prompt)s prompt, %(written)s written": "prompt : %(prompt)s, écrits : %(written)s",
        "%(month)s this month, %(today)s today": "ce mois-ci : %(month)s, aujourd'hui : %(today)s",
        "limit %(n)s a day": "limite : %(n)s par jour",
        "Resolved across their groups by <strong>maximum</strong> — the union rule applied to numbers, so a second group can only ever grant more. Zero means no limit and wins outright, because a group saying “unlimited” must not count for less than one saying “a million”.": "Résolu sur l'ensemble de ses groupes par le <strong>maximum</strong> — la règle de l'union appliquée aux nombres, si bien qu'un second groupe ne peut qu'accorder davantage. Zéro signifie aucune limite et l'emporte d'office, car un groupe qui dit « illimité » ne doit pas compter moins qu'un groupe qui dit « un million ».",
        "no limit": "aucune limite",
        "Delete this account": "Supprimer ce compte",
        "Every account on this instance. Open one to see what it can actually do and where each of those permissions came from. Group membership is changed on the <a href=\"/admin/groups\">group's</a> own page.": "Tous les comptes de cette instance. Ouvrez-en un pour voir ce qu'il peut réellement faire et d'où vient chacune de ces autorisations. L'appartenance aux groupes se modifie sur la page du <a href=\"/admin/groups\">groupe</a>.",
        "Nobody matches that.": "Personne ne correspond.",
        "No accounts yet.": "Pas encore de comptes.",
        "%(n)s accounts": "%(n)s comptes",
        "Create account": "Créer le compte",
        "New workflow": "Nouveau workflow",
        "The only thing the model has to choose with, so say what this is <em>for</em> rather than what it contains. It never sees the graph.": "La seule chose dont le modèle dispose pour choisir, alors dites à quoi il <em>sert</em> plutôt que ce qu'il contient. Il ne voit jamais le graphe.",
        "Export this from ComfyUI with <strong>Export (API)</strong>, not Save — the two formats are different and only the API one can be submitted.": "Exportez-le depuis ComfyUI avec <strong>Export (API)</strong>, pas Save — les deux formats diffèrent et seul celui de l'API peut être soumis.",
        "Then put a placeholder where each value goes. A placeholder that is the <em>whole</em> value keeps its type, so <code>\"steps\": {{steps}}</code> sends the number 20 rather than the text “20”; one inside a longer string is substituted as text, so <code>\"{{prompt}}, masterpiece\"</code> works. Anything you leave out takes its default.": "Placez ensuite une variable là où va chaque valeur. Une variable qui constitue la valeur <em>entière</em> garde son type, donc <code>\"steps\": {{steps}}</code> envoie le nombre 20 et non le texte « 20 » ; une variable dans une chaîne plus longue est substituée comme texte, donc <code>\"{{prompt}}, masterpiece\"</code> fonctionne. Tout ce que vous omettez prend sa valeur par défaut.",
        "Every hole a template may carry, what it fills, and what it resolves to right now. <code>{{prompt}}</code> is required — without it every image would be the same one, whatever anybody typed.": "Chaque emplacement qu'un gabarit peut contenir, ce qu'il remplit et ce qu'il vaut en ce moment. <code>{{prompt}}</code> est obligatoire — sans lui, chaque image serait la même, quoi qu'on ait tapé.",
        "Two of these are not spelled the way ComfyUI spells them, which is the mistake that costs an afternoon: <code>{{model}}</code> fills <code>ckpt_name</code> and <code>{{sampler}}</code> fills <code>sampler_name</code>.": "Deux d'entre elles ne s'écrivent pas comme dans ComfyUI, l'erreur qui coûte un après-midi : <code>{{model}}</code> remplit <code>ckpt_name</code> et <code>{{sampler}}</code> remplit <code>sampler_name</code>.",
        "The right-hand column is what an omitted placeholder resolves to today — the instance defaults from the image settings page, falling back to the built-in floor. A model may override any of them except <code>{{batch}}</code>, which is yours alone.": "La colonne de droite indique ce que vaut aujourd'hui une variable omise — les valeurs par défaut de l'instance de la page des paramètres d'images, avec repli sur le plancher intégré. Un modèle peut remplacer chacune sauf <code>{{batch}}</code>, qui n'appartient qu'à vous.",
        "Add workflow": "Ajouter le workflow",
        "Back": "Retour",
        "Delete the workflow “%(name)s”? Chats that used it fall back to the default.": "Supprimer le workflow « %(name)s » ? Les conversations qui l'utilisaient se rabattent sur celui par défaut.",
        "Set up %(name)s": "Configurer %(name)s",
        "Create administrator account": "Créer le compte administrateur",
        "%(name)s — a web UI for your language models.": "%(name)s — une interface web pour vos modèles de langage.",
        "%(n)s page": "%(n)s page",
        "%(n)s pages": "%(n)s pages",
        "truncated": "tronqué",
        "Remove %(name)s": "Retirer %(name)s",
        "On the device": "Sur l'appareil",
        "Send a message…": "Envoyer un message…",
        "Ask anything…": "Demandez n'importe quoi…",
        "Effort and subagents": "Effort et sous-agents",
        "Tools and skills": "Outils et compétences",
        "Waiting for you to confirm it on your phone…": "En attente de votre confirmation sur le téléphone…",
        "Confirm it on your phone, in the app. It is not done until you do.": "Confirmez-le sur votre téléphone, dans l’application. Rien n’est fait avant.",
        "Decline": "Refuser",
        "What to draw…": "Que dessiner…",
        "The reply to the next message is a picture drawn from it.": "La réponse au prochain message est une image dessinée d’après lui.",
        "Enter to send, Shift+Enter for a new line. %(commands)s, @ for files.": "Enter pour envoyer, Shift+Enter pour un saut de ligne. %(commands)s, @ pour les fichiers.",
        "Drag files in, or paste an image.": "Glissez des fichiers ici, ou collez une image.",
        "<strong>%(model)s has no vision</strong>, so images will not be sent — documents still will.": "<strong>%(model)s n'a pas la vision</strong>, donc les images ne seront pas envoyées — les documents, si.",
        "Switched on the device; this chat sends no model while it runs on this one": "Changé sur l'appareil ; cette conversation n'envoie pas de modèle tant qu'elle tourne sur celui-ci",
        "on the device: %(ref)s": "sur l'appareil : %(ref)s",
        "Rewind here? The %(n)s message after this one will be deleted.": "Revenir en arrière ici ? %(n)s message suivant sera supprimé.",
        "Rewind here? The %(n)s messages after this one will be deleted.": "Revenir en arrière ici ? %(n)s messages suivants seront supprimés.",
        "Send again": "Renvoyer",
        "%(n)s later message will be discarded.": "%(n)s message ultérieur sera abandonné.",
        "%(n)s later messages will be discarded.": "%(n)s messages ultérieurs seront abandonnés.",
        "Inspector": "Inspecteur",
        "Context": "Contexte",
        "%(n)s tokens": "%(n)s jetons",
        "not set — <a href=\"/admin/models/%(id)s/edit\">set it</a>": "non défini — <a href=\"/admin/models/%(id)s/edit\">le définir</a>",
        "not set": "non défini",
        "Lifetime": "Durée de vie",
        "temporary": "temporaire",
        "%(sent)s in, %(received)s out": "%(sent)s en entrée, %(received)s en sortie",
        "not reported": "non communiqué",
        "Elapsed": "Écoulé",
        "Tool calls": "Appels d'outils",
        "Rounds": "Tours",
        "State": "État",
        "It says:": "Il dit :",
        "recommended": "recommandé",
        "Answer": "Répondre",
        "Send answers": "Envoyer les réponses",
        "All of them at once. Leave any blank to skip it.": "Toutes à la fois. Laissez-en une vide pour la passer.",
        "Leave any blank to skip it.": "Laissez-en une vide pour la passer.",
        "The plan": "Le plan",
        "How to carry it out": "Comment l'exécuter",
        "Approve, and let it edit": "Approuver et le laisser modifier",
        "Edit mode: it asks only before running commands.": "Mode Edit : il ne demande qu'avant d'exécuter des commandes.",
        "Approve, and ask me each time": "Approuver et me demander à chaque fois",
        "Manual mode: every change waits for you.": "Mode Manual : chaque modification vous attend.",
        "Revise": "Réviser",
        "What to change": "Ce qu'il faut changer",
        "What to change in the plan…": "Ce qu'il faut changer dans le plan…",
        "Send it back": "Le renvoyer",
        "It says: %(purpose)s": "Il dit : %(purpose)s",
        "Nothing matches “%(q)s”.": "Rien ne correspond à « %(q)s ».",
        "Nothing to mention yet.": "Rien à mentionner pour l'instant.",
        "view extracted text": "voir le texte extrait",
        "Attached in the terminal; the file is on the device": "Joint dans le terminal ; le fichier est sur l'appareil",
        "%(kb)s KB": "%(kb)s Ko",
        "on the device": "sur l'appareil",
        "Waiting to be sent": "En attente d'envoi",
        "A message that is still waiting cannot be edited. Send it or discard it.": "Un message encore en attente ne peut pas être modifié. Envoyez-le ou supprimez-le.",
        "The computer has this message and takes it in with its next turn.": "L’ordinateur a ce message et le prendra en compte à son prochain tour.",
        "It is not known whether this reached the computer. Send it again, or discard it.": "On ne sait pas si ce message est parvenu à l’ordinateur. Renvoyez-le ou supprimez-le.",
        "Estimated.": "Estimé.",
        "What the conversation now occupies: %(n)s of %(limit)s tokens (%(percent)s%%)": "Ce qu'occupe maintenant la conversation : %(n)s jetons sur %(limit)s (%(percent)s %%)",
        "What the conversation now occupies: %(n)s tokens; the window's size is not known": "Ce qu'occupe maintenant la conversation : %(n)s jetons ; la taille de la fenêtre est inconnue",
        "in context": "en contexte",
        "Estimated: this endpoint reports no token counts.": "Estimé : ce point d'accès ne communique pas le nombre de jetons.",
        "What this reply cost: %(sent)s in, %(received)s out, the prompt paid for once in each of %(n)s rounds of tool calls": "Coût de cette réponse : %(sent)s en entrée, %(received)s en sortie, le prompt payé une fois à chacun des %(n)s tours d'appels d'outils",
        "What this reply cost: %(sent)s in, %(received)s out": "Coût de cette réponse : %(sent)s en entrée, %(received)s en sortie",
        "%(n)s processed": "%(n)s traités",
        "The reply took %(total)s s, %(thinking)s s of it thinking": "La réponse a pris %(total)s s, dont %(thinking)s s de réflexion",
        "The reply took %(total)s s": "La réponse a pris %(total)s s",
        "thought %(time)s": "réflexion %(time)s",
        "%(n)s tokens in %(ms)s ms": "%(n)s jetons en %(ms)s ms",
        "Switch this chat to Edit mode and carry out this plan? Every command will still be shown to you before it runs.": "Passer cette conversation en mode Edit et exécuter ce plan ? Chaque commande vous sera toujours montrée avant son exécution.",
        "Carry out this plan": "Exécuter ce plan",
        "Close chat settings": "Fermer les paramètres de la conversation",
        "Switched off here only. What is on to begin with is your default for this model, in Settings → Models.": "Désactivé ici seulement. Ce qui est activé au départ est votre réglage par défaut pour ce modèle, dans Paramètres → Modèles.",
        "Instructions that apply to every message in this chat.": "Des instructions qui s'appliquent à chaque message de cette conversation.",
        "Leave empty to use the folder prompt shown above.": "Laissez vide pour utiliser le prompt du dossier affiché ci-dessus.",
        "Leave empty to use the model prompt shown above.": "Laissez vide pour utiliser le prompt du modèle affiché ci-dessus.",
        "Leave empty to use the instance prompt shown above.": "Laissez vide pour utiliser le prompt de l'instance affiché ci-dessus.",
        "Overrides the model and instance prompts for this chat only.": "Remplace les prompts du modèle et de l'instance pour cette conversation seulement.",
        "Your defaults per model": "Vos réglages par défaut par modèle",
        "Thought %(label)s": "Réflexion : %(label)s",
        "Thought": "Réflexion",
        "Nothing has been run in this shell yet.": "Rien n'a encore été exécuté dans ce shell.",
        "The previous command (Ctrl+Shift+↑)": "La commande précédente (Ctrl+Shift+↑)",
        "The previous command": "La commande précédente",
        "The next command (Ctrl+Shift+↓)": "La commande suivante (Ctrl+Shift+↓)",
        "The next command": "La commande suivante",
        "%(n)s earlier messages, summarised": "%(n)s messages précédents, résumés",
        "Web search failed": "La recherche web a échoué",
        "Searched the web for “%(query)s”": "Recherche web : « %(query)s »",
        "Searched the web": "Recherche sur le web",
        "%(tool)s failed": "%(tool)s a échoué",
        "%(n)s result": "%(n)s résultat",
        "%(n)s results": "%(n)s résultats",
        "%(n)s tokens — %(percent)s%% of %(limit)s": "%(n)s jetons — %(percent)s %% de %(limit)s",
        "Nothing yet.": "Rien pour l'instant.",
        "Not recorded for %(model)s, so there is no percentage and this chat will never compact itself.": "Non renseignée pour %(model)s, donc il n'y a pas de pourcentage et cette conversation ne se compactera jamais d'elle-même.",
        "Not recorded for this model, so there is no percentage and this chat will never compact itself.": "Non renseignée pour ce modèle, donc il n'y a pas de pourcentage et cette conversation ne se compactera jamais d'elle-même.",
        "Set it under <a href=\"/admin/models\">Models</a>.": "Définissez-la sous <a href=\"/admin/models\">Modèles</a>.",
        "%(n)s tokens across %(replies)s reply": "%(n)s jetons sur %(replies)s réponse",
        "%(n)s tokens across %(replies)s replies": "%(n)s jetons sur %(replies)s réponses",
        "%(n)s tokens/second": "%(n)s jetons/seconde",
        "New chat": "Nouvelle conversation",
        "What should this chat be called?": "Comment appeler cette conversation ?",
        "Add an OpenAI-compatible connection and %(name)s will load its models.": "Ajoutez une connexion compatible OpenAI et %(name)s chargera ses modèles.",
        "No model connections have been set up yet. Ask an administrator.": "Aucune connexion à des modèles n'a encore été configurée. Demandez à un administrateur.",
        "Set up a connection": "Configurer une connexion",
        "Approve only a device you are signing in yourself, right now. It keeps access until you revoke it under Settings → Devices.": "N'approuvez qu'un appareil que vous connectez vous-même, maintenant. Il garde l'accès jusqu'à ce que vous le révoquiez sous Paramètres → Appareils.",
        "Back to your chats": "Retour à vos conversations",
        "Nothing found": "Rien de trouvé",
        "Offline": "Hors ligne",
        "%(name)s answers from your server, so there is nothing to read until it can be reached again.": "%(name)s répond depuis votre serveur, donc il n'y a rien à lire tant qu'il n'est pas de nouveau joignable.",
        "Restore chat": "Restaurer la conversation",
        "Archive chat": "Archiver la conversation",
        "Put this chat back in the list": "Remettre cette conversation dans la liste",
        "Hide this chat without deleting it": "Masquer cette conversation sans la supprimer",
        "Delete “%(title)s”? This cannot be undone.": "Supprimer « %(title)s » ? C'est irréversible.",
        "What should this folder be called?": "Comment appeler ce dossier ?",
        "Delete the folder “%(name)s”? Chats inside it are kept.": "Supprimer le dossier « %(name)s » ? Les conversations qu'il contient sont conservées.",
        "Pinned models": "Modèles épinglés",
        "Agent chats run on a machine with the LLeMbas CLI, signed in to this instance and linked. None is linked now.": "Les conversations d'agent s'exécutent sur une machine dotée de la LLeMbas CLI, connectée à cette instance et reliée. Aucune n'est reliée pour le moment.",
        "Settings → Devices": "Paramètres → Appareils",
        "offline": "hors ligne",
        "New agent chat on %(device)s": "Nouvelle conversation d'agent sur %(device)s",
        "No agent chats yet. Nothing is stirring out there.": "Pas encore de conversations d'agent. Rien ne bouge là-bas.",
        "No chats yet. The road begins here.": "Pas encore de conversations. La route commence ici.",
        "Archived": "Archivées",
        "Instance default — %(voice)s": "Valeur par défaut de l'instance — %(voice)s",
        "%(voice)s (not currently offered)": "%(voice)s (plus proposée actuellement)",
        "Devices": "Appareils",
        "Leave the date empty for a repeating schedule and it begins now. Times are %(timezone)s.": "Laissez la date vide pour une planification récurrente : elle commence maintenant. Les heures sont en %(timezone)s.",
        "next %(when)s": "prochaine %(when)s",
        "run %(n)s times": "exécutions : %(n)s",
        "%a %-d %b, %H:%M": "%a %-d %b, %H:%M",
        "Paused.": "En pause.",
        "Next run %(when)s.": "Prochaine exécution %(when)s.",
        "Nothing left to run.": "Plus rien à exécuter.",
        "Run %(n)s times so far.": "Exécutions jusqu'ici : %(n)s.",
        "Files a report each time.": "Dépose un rapport à chaque fois.",
        "Run now": "Exécuter maintenant",
        "Pause": "Mettre en pause",
        "Resume": "Reprendre",
        "Open its chat": "Ouvrir sa conversation",
        "Remove schedule": "Supprimer la planification",
        "New scheduled task": "Nouvelle tâche planifiée",
        "What do you want to schedule?": "Que voulez-vous planifier ?",
        "Times are read as %(timezone)s. Say how often, and what should happen.": "Les heures sont lues en %(timezone)s. Dites à quelle fréquence, et ce qui doit se passer.",
        "Work it out": "Analyser",
        "This will run <strong>%(summary)s</strong>. Check it below and change anything that is not what you meant.": "Ceci s'exécutera <strong>%(summary)s</strong>. Vérifiez ci-dessous et modifiez tout ce qui ne correspond pas à ce que vous vouliez.",
        "Schedule it": "Planifier",
        "Appearance": "Apparence",
        "Security": "Sécurité",
        "Language saved.": "Langue enregistrée.",
        "Timezone saved.": "Fuseau horaire enregistré.",
        "That language is not offered here.": "Cette langue n'est pas proposée ici.",
        "Switched off from the LLeMbas CLI: nothing is sent. Saving here switches it on again.": "Désactivé depuis la LLeMbas CLI : rien n'est envoyé. Enregistrer ici le réactive.",
        "Administrator": "Administrateur",
        "Member": "Membre",
        "You are an administrator, so every permission applies.": "Vous êtes administrateur, donc toutes les autorisations s'appliquent.",
        "From the instance baseline plus whatever your groups add.": "La base de l'instance, plus ce qu'ajoutent vos groupes.",
        "allowed": "autorisé",
        "not allowed": "non autorisé",
        "Which tools a model may use with you, and how hard a reasoning model thinks when a chat starts. These apply to you only, can only narrow what this instance allows, and a chat's own settings still win.": "Quels outils un modèle peut utiliser avec vous, et à quel point un modèle de raisonnement réfléchit au début d'une conversation. Ces réglages ne s'appliquent qu'à vous, ne peuvent que restreindre ce que permet cette instance, et les paramètres propres à une conversation l'emportent toujours.",
        "%(n)s tools off": "Outils désactivés : %(n)s",
        "effort %(level)s": "effort %(level)s",
        "Unticked ones are not offered to this model when you chat with it. Only what this instance already offers you is listed.": "Les outils décochés ne sont pas proposés à ce modèle quand vous conversez avec lui. Seul ce que cette instance vous propose déjà est listé.",
        "This model is offered no tools here.": "Aucun outil n'est proposé à ce modèle ici.",
        "As the instance sets it (%(level)s)": "Comme le définit l'instance (%(level)s)",
        "Where a new chat with this model starts. Change it in the chat for that chat only.": "Le point de départ d'une nouvelle conversation avec ce modèle. Modifiez-le dans la conversation pour cette conversation seulement.",
        "Follow the instance (%(language)s)": "Suivre l'instance (%(language)s)",
        "dark": "sombre",
        "light": "clair",
        "Follow the server (%(zone)s)": "Suivre le serveur (%(zone)s)",
        "Saved. It is %(time)s where you are.": "Enregistré. Il est %(time)s chez vous.",
        "It is currently %(time)s where you are.": "Il est actuellement %(time)s chez vous.",
        "Install": "Installer",
        "The voice list could not be read: %(error)s": "La liste des voix n'a pas pu être lue : %(error)s",
        "%(n)s available.": "Disponibles : %(n)s.",
        "An ISO code such as <code>en</code> or <code>sk</code>. Empty lets the server work it out, which is usually best.": "Un code ISO comme <code>en</code> ou <code>sk</code>. Vide, le serveur la détermine lui-même, ce qui est généralement le mieux.",
        "What models remember about you": "Ce que les modèles retiennent de vous",
        "One fact per record, at most %(n)s characters. Never put a password or a key here — it is sent to the model with every message.": "Un fait par entrée, %(n)s caractères au plus. N'y mettez jamais de mot de passe ni de clé — c'est envoyé au modèle avec chaque message.",
        "That connection no longer exists.": "Cette connexion n'existe plus.",
        "The base URL must start with http:// or https://": "L'URL de base doit commencer par http:// ou https://",
        "%(name)s: found 1 model.": "%(name)s : 1 modèle trouvé.",
        "%(name)s: found %(count)s models.": "%(name)s : %(count)s modèles trouvés.",
        "Spoke the test phrase: %(size)s bytes of audio.": "Phrase de test prononcée : %(size)s octets d'audio.",
        "Heard \"%(text)s\".": "Entendu : « %(text)s ».",
        "Heard nothing, as expected.": "Rien entendu, comme prévu.",
        "The endpoint answered. %(heard)s": "Le point d'accès a répondu. %(heard)s",
        "No such data group.": "Ce groupe de données n'existe pas.",
        "A data group needs a name.": "Un groupe de données a besoin d'un nom.",
        "Extraction saved.": "Extraction enregistrée.",
        "Search saved.": "Recherche enregistrée.",
        "Search saved. Rebuild the index to use the new model.": "Recherche enregistrée. Reconstruisez l'index pour utiliser le nouveau modèle.",
        "Found 1 checkpoint, %(samplers)s samplers and %(schedulers)s schedulers.": "Trouvé : 1 checkpoint, %(samplers)s samplers et %(schedulers)s schedulers.",
        "Found %(checkpoints)s checkpoints, %(samplers)s samplers and %(schedulers)s schedulers.": "Trouvé : %(checkpoints)s checkpoints, %(samplers)s samplers et %(schedulers)s schedulers.",
        "That workflow no longer exists.": "Ce workflow n'existe plus.",
        "A workflow needs a name.": "Un workflow a besoin d'un nom.",
        "The name the model uses must be lowercase letters, digits, hyphens or underscores, and start with a letter or digit.": "Le nom utilisé par le modèle doit être composé de lettres minuscules, de chiffres, de traits d'union ou de tirets bas, et commencer par une lettre ou un chiffre.",
        "There is already a workflow called “%(slug)s”.": "Il existe déjà un workflow nommé « %(slug)s ».",
        "Paste the workflow, in ComfyUI's API format.": "Collez le workflow, au format API de ComfyUI.",
        "That is not valid JSON: %(error)s": "Ce n'est pas du JSON valide : %(error)s",
        "A ComfyUI API workflow is a JSON object keyed by node id. Use “Export (API)” in ComfyUI rather than “Save”.": "Un workflow API de ComfyUI est un objet JSON indexé par identifiant de nœud. Utilisez « Export (API) » dans ComfyUI plutôt que « Save ».",
        "The workflow never uses %(placeholder)s, so every image would be the same. Put it where the text prompt goes.": "Le workflow n'utilise jamais %(placeholder)s, donc chaque image serait la même. Placez-la là où va le prompt texte.",
        "Unknown placeholder %(placeholder)s.": "Variable inconnue : %(placeholder)s.",
        "Added %(name)s.": "%(name)s ajouté.",
        "Deleted %(name)s.": "%(name)s supprimé.",
        "Saved %(name)s.": "%(name)s enregistré.",
        "Fetch a page": "Récupérer une page",
        "Ask the reader": "Demander au lecteur",
        "That model no longer exists.": "Ce modèle n'existe plus.",
        "All": "Tous",
        "Enabled": "Activés",
        "Disabled": "Désactivés",
        "Restricted": "Restreints",
        "%(n)s model(s) updated.": "Modèles mis à jour : %(n)s.",
        "This model's template accepts: %(efforts)s.": "Le gabarit de ce modèle accepte : %(efforts)s.",
        "The endpoint gave up its chat template, but nothing in it names a set of reasoning efforts. Either this model does not take one, or it accepts anything and never checks.": "Le point d'accès a fourni son gabarit de conversation, mais rien dedans ne désigne un ensemble d'efforts de raisonnement. Soit ce modèle n'en prend pas, soit il accepte tout sans jamais vérifier.",
        "This endpoint does not publish its chat template, so there is nothing to read. llama.cpp does; OpenAI and vLLM do not.": "Ce point d'accès ne publie pas son gabarit de conversation, il n'y a donc rien à lire. llama.cpp le fait ; OpenAI et vLLM non.",
        "Now the default model.": "C'est désormais le modèle par défaut.",
        "Image updated.": "Image mise à jour.",
        "Image removed.": "Image supprimée.",
        "No such image.": "Cette image n'existe pas.",
        "An ordinary chat": "Une conversation ordinaire",
        "A scheduled task, running unattended": "Une tâche planifiée, exécutée sans surveillance",
        'A subagent sent by another model': 'Un sous-agent envoyé par un autre modèle',
        "%(provider)s returned 1 result.": "%(provider)s a renvoyé 1 résultat.",
        "%(provider)s returned %(n)s results.": "%(provider)s a renvoyé %(n)s résultats.",
        "That suggestion no longer exists.": "Cette suggestion n'existe plus.",
        "A suggestion needs a name.": "Une suggestion a besoin d'un nom.",
        "That is already %(n)s, which is plenty.": "Il y en a déjà %(n)s, c'est bien assez.",
        "Text — HTML reduced to prose": "Texte — HTML réduit à de la prose",
        "JSON — parsed, narrowed by the path below": "JSON — analysé, restreint par le chemin ci-dessous",
        "Raw — exactly as it arrived": "Brut — exactement tel que reçu",
        "None — this endpoint needs no credential": "Aucun — ce point d'accès ne demande pas d'identifiants",
        "Bearer token in a header": "Jeton Bearer dans un en-tête",
        "The header named below, verbatim": "L'en-tête nommé ci-dessous, tel quel",
        "A query parameter named below": "Un paramètre de requête nommé ci-dessous",
        "That tool no longer exists.": "Cet outil n'existe plus.",
        "A tool needs a name.": "Un outil a besoin d'un nom.",
        "The identifier must be lowercase letters, digits, hyphens or underscores, start with a letter or digit, and be at most 48 characters. It is the name the model calls.": "L'identifiant doit être composé de lettres minuscules, de chiffres, de traits d'union ou de tirets bas, commencer par une lettre ou un chiffre, et faire au plus 48 caractères. C'est le nom que le modèle appelle.",
        "“%(slug)s” is the name of a built-in tool. Choose another.": "« %(slug)s » est le nom d'un outil intégré. Choisissez-en un autre.",
        "There is already a tool called “%(slug)s”.": "Il existe déjà un outil nommé « %(slug)s ».",
        "%(method)s is not a method this can send.": "%(method)s n'est pas une méthode que ceci peut envoyer.",
        "The parameters are not valid JSON: %(error)s": "Les paramètres ne sont pas du JSON valide : %(error)s",
        "The parameters must be a JSON object whose \"type\" is \"object\".": "Les paramètres doivent être un objet JSON dont le \"type\" est \"object\".",
        "Arguments must be a JSON object.": "Les arguments doivent être un objet JSON.",
        "Those arguments are not a JSON object: %(error)s": "Ces arguments ne sont pas un objet JSON : %(error)s",
        "That server no longer exists.": "Ce serveur n'existe plus.",
        "A server needs a name.": "Un serveur a besoin d'un nom.",
        "The identifier must be lowercase letters, digits, hyphens or underscores, and at most 24 characters. It prefixes every tool name this server offers.": "L'identifiant doit être composé de lettres minuscules, de chiffres, de traits d'union ou de tirets bas, et faire au plus 24 caractères. Il préfixe chaque nom d'outil proposé par ce serveur.",
        "There is already a server called “%(slug)s”.": "Il existe déjà un serveur nommé « %(slug)s ».",
        "Added %(name)s, but it could not be reached: %(error)s": "%(name)s ajouté, mais il n'a pas pu être joint : %(error)s",
        "Added %(name)s — %(count)s tool(s).": "%(name)s ajouté — outils : %(count)s.",
        "%(name)s: found 1 tool.": "%(name)s : 1 outil trouvé.",
        "%(name)s: found %(count)s tools.": "%(name)s : %(count)s outils trouvés.",
        "The update helper is not installed on this host.": "L'assistant de mise à jour n'est pas installé sur cet hôte.",
        "Request withdrawn.": "Demande retirée.",
        "That user no longer exists.": "Cet utilisateur n'existe plus.",
        "That group no longer exists.": "Ce groupe n'existe plus.",
        "That email is already registered.": "Cette adresse e-mail est déjà enregistrée.",
        "Created %(email)s.": "%(email)s créé.",
        "That is the only administrator. Promote someone else first.": "C'est le seul administrateur. Promouvez d'abord quelqu'un d'autre.",
        "Saved %(email)s.": "%(email)s enregistré.",
        "You cannot delete your own account.": "Vous ne pouvez pas supprimer votre propre compte.",
        "That is the only administrator.": "C'est le seul administrateur.",
        "Deleted %(email)s.": "%(email)s supprimé.",
        "A group needs a name.": "Un groupe a besoin d'un nom.",
        "A group with that name already exists.": "Un groupe portant ce nom existe déjà.",
        "Created %(name)s.": "%(name)s créé.",
        "Default permissions saved.": "Autorisations par défaut enregistrées.",
        "Dictation is not enabled on this instance.": "La dictée n'est pas activée sur cette instance.",
        "That recording is too long.": "Cet enregistrement est trop long.",
        "The recording was empty.": "L'enregistrement était vide.",
        "Read-aloud is not enabled on this instance.": "La lecture à voix haute n'est pas activée sur cette instance.",
        "There is nothing to read out.": "Il n'y a rien à lire.",
        "That chat no longer exists.": "Cette conversation n'existe plus.",
        "That message no longer exists.": "Ce message n'existe plus.",
        "Too many failed attempts. Try again in %(seconds)s seconds.": "Trop de tentatives échouées. Réessayez dans %(seconds)s secondes.",
        "That email and password do not match.": "Cette adresse e-mail et ce mot de passe ne correspondent pas.",
        "This account has been deactivated. Ask an administrator.": "Ce compte a été désactivé. Demandez à un administrateur.",
        "Registration is closed. Ask an administrator for an account.": "Les inscriptions sont fermées. Demandez un compte à un administrateur.",
        "Please enter a name.": "Veuillez saisir un nom.",
        "Please enter a valid email address.": "Veuillez saisir une adresse e-mail valide.",
        "An account with that email already exists.": "Un compte avec cette adresse e-mail existe déjà.",
        "This chat runs on a device, which keeps its own history. Send a new message instead.": "Cette conversation tourne sur un appareil, qui garde son propre historique. Envoyez plutôt un nouveau message.",
        "The inspector is restricted to administrators.": "L'inspecteur est réservé aux administrateurs.",
        "Wait for the current reply to finish, then compact.": "Attendez la fin de la réponse en cours, puis compactez.",
        "There is nothing here to summarise yet.": "Il n'y a encore rien à résumer ici.",
        "Not compacted: %(error)s": "Non compactée : %(error)s",
        "The device returned no summary, so nothing changed.": "L'appareil n'a renvoyé aucun résumé, donc rien n'a changé.",
        "Compaction is turned off: its prompt is empty under Admin → Prompts.": "Le compactage est désactivé : son prompt est vide sous Administration → Prompts.",
        "This chat has no model that can summarise it -- pick one in the composer first.": "Cette conversation n'a aucun modèle capable de la résumer — choisissez-en un d'abord dans la zone de saisie.",
        "Could not compact: %(error)s": "Compactage impossible : %(error)s",
        "The model returned no summary, so nothing changed.": "Le modèle n'a renvoyé aucun résumé, donc rien n'a changé.",
        "Say what to turn on or off.": "Indiquez ce qu'il faut activer ou désactiver.",
        "Too many things switched off.": "Trop d'éléments désactivés.",
        "You already have 1 reply being written, which is this account's limit. Wait for one to finish.": "Vous avez déjà 1 réponse en cours d'écriture, la limite de ce compte. Attendez qu'elle se termine.",
        "You already have %(n)s replies being written, which is this account's limit. Wait for one to finish.": "Vous avez déjà %(n)s réponses en cours d'écriture, la limite de ce compte. Attendez que l'une se termine.",
        "There are already %(n)s messages waiting to be sent.": "Il y a déjà %(n)s messages en attente d'envoi.",
        "A background job's message cannot be edited.": "Le message d'une tâche d'arrière-plan ne peut pas être modifié.",
        "A message cannot be empty.": "Un message ne peut pas être vide.",
        "Wait for the current reply to finish, or stop it.": "Attendez la fin de la réponse en cours, ou arrêtez-la.",
        "There is no plan on that message.": "Ce message ne contient pas de plan.",
        "That message is not waiting to be sent.": "Ce message n'est pas en attente d'envoi.",
        "That question is no longer waiting for an answer.": "Cette question n'attend plus de réponse.",
        "This chat will not ask about 1 more action. Clear that from the menu beside the composer.": "Cette conversation ne demandera plus rien pour 1 action. Effacez cela depuis le menu à côté de la zone de saisie.",
        "This chat will not ask about %(n)s more actions. Clear that from the menu beside the composer.": "Cette conversation ne demandera plus rien pour %(n)s actions. Effacez cela depuis le menu à côté de la zone de saisie.",
        "Allowed once. A command line that runs more than one thing cannot be stored as a rule, so this chat will ask again.": "Autorisé une fois. Une ligne de commande qui exécute plus d'une chose ne peut pas être enregistrée comme règle, donc cette conversation redemandera.",
        "A chat's connection is fixed when it is created. Start a new chat to work somewhere else.": "La connexion d'une conversation est fixée à sa création. Démarrez une nouvelle conversation pour travailler ailleurs.",
        "You may not change the model for a chat.": "Vous n'avez pas le droit de changer le modèle d'une conversation.",
        "That model is in another data group than this chat (%(group)s), so it cannot be given this chat's history. Start a new chat with it instead.": "Ce modèle est dans un autre groupe de données que cette conversation (%(group)s), il ne peut donc pas recevoir son historique. Démarrez plutôt une nouvelle conversation avec lui.",
        "That model is not available to you.": "Ce modèle ne vous est pas disponible.",
        "You may not set a system prompt.": "Vous n'avez pas le droit de définir un prompt système.",
        "You may not change sampling parameters.": "Vous n'avez pas le droit de modifier les paramètres d'échantillonnage.",
        "That reply no longer exists.": "Cette réponse n'existe plus.",
        "This area is restricted to administrators.": "Cette zone est réservée aux administrateurs.",
        "You do not have permission to do that.": "Vous n'avez pas l'autorisation de faire cela.",
        "No such device.": "Cet appareil n'existe pas.",
        "That file no longer exists.": "Ce fichier n'existe plus.",
        "That file is part of a sent message.": "Ce fichier fait partie d'un message envoyé.",
        "That file is no longer on disk.": "Ce fichier n'est plus sur le disque.",
        "That folder no longer exists.": "Ce dossier n'existe plus.",
        "Folders cannot be nested more than %(n)s deep.": "Les dossiers ne peuvent pas être imbriqués sur plus de %(n)s niveaux.",
        "A folder cannot be moved inside itself.": "Un dossier ne peut pas être déplacé dans lui-même.",
        "Memory added.": "Souvenir ajouté.",
        "That memory no longer exists.": "Ce souvenir n'existe plus.",
        "Memory updated.": "Souvenir mis à jour.",
        "Memory removed.": "Souvenir supprimé.",
        "You cannot manage folders.": "Vous ne pouvez pas gérer les dossiers.",
        "Default model updated.": "Modèle par défaut mis à jour.",
        "Saved for %(model)s.": "Enregistré pour %(model)s.",
        "Audio preferences updated.": "Préférences audio mises à jour.",
        "Your current password is not correct.": "Votre mot de passe actuel n'est pas correct.",
        "The new passwords do not match.": "Les nouveaux mots de passe ne correspondent pas.",
        "That is already your password.": "C'est déjà votre mot de passe.",
        "You may not manage your own data groups.": "Vous n'avez pas le droit de gérer vos propres groupes de données.",
        "Data groups updated.": "Groupes de données mis à jour.",
        "Data group created.": "Groupe de données créé.",
        "Personalisation is off here.": "La personnalisation est désactivée ici.",
        "Personalisation saved.": "Personnalisation enregistrée.",
        "There is no model configured to work this out, so fill it in yourself.": "Aucun modèle n'est configuré pour analyser ceci, alors remplissez-le vous-même.",
        "That schedule is not available.": "Cette planification n'est pas disponible.",
        "The shell exited.": "Le shell s'est terminé.",
        "This terminal was closed after sitting idle.": "Ce terminal a été fermé après être resté inactif.",
        "LLeMbas restarted, so this shell was closed.": "LLeMbas a redémarré, donc ce shell a été fermé.",
        "The connection behind this terminal was closed.": "La connexion derrière ce terminal a été fermée.",
        "The connection to the machine was lost.": "La connexion à la machine a été perdue.",
        "You do not have permission to open a terminal.": "Vous n'avez pas l'autorisation d'ouvrir un terminal.",
        "This is an ordinary chat, so it has no machine to open a shell on.": "C'est une conversation ordinaire, elle n'a donc pas de machine sur laquelle ouvrir un shell.",
        "The terminal is switched off on this instance.": "Le terminal est désactivé sur cette instance.",
        "That device is not yours.": "Cet appareil n'est pas à vous.",
        "%(device)s is not linked right now.": "%(device)s n'est pas relié pour le moment.",
        "This chat is not on a linked device, so it has no shell to open.": "Cette conversation n'est pas sur un appareil relié, elle n'a donc pas de shell à ouvrir.",
        "The shell could not be started.": "Le shell n'a pas pu être démarré.",
        "Reconnecting: output arrived faster than this window could draw it.": "Reconnexion : la sortie arrivait plus vite que cette fenêtre ne pouvait l'afficher.",
        "This terminal closed.": "Ce terminal s'est fermé.",
        "There is no such token.": "Ce jeton n'existe pas.",
        "Something went wrong.": "Une erreur s'est produite.",
        "Password must be at least %(n)s characters.": "Le mot de passe doit comporter au moins %(n)s caractères.",
        "Start chats": "Démarrer des conversations",
        "Create new conversations.": "Créer de nouvelles conversations.",
        "Delete chats": "Supprimer des conversations",
        "Delete their own conversations.": "Supprimer ses propres conversations.",
        "Set system prompts": "Définir des prompts système",
        "Give an individual chat its own system prompt.": "Donner à une conversation son propre prompt système.",
        "Adjust sampling": "Ajuster l'échantillonnage",
        "Change temperature, top-p and similar per chat.": "Modifier la température, le top-p et autres par conversation.",
        "Choose the model": "Choisir le modèle",
        "Switch a chat to a different model. Without this, chats use the default.": "Passer une conversation sur un autre modèle. Sans cela, les conversations utilisent le modèle par défaut.",
        "Manage folders": "Gérer les dossiers",
        "Create, rename, nest and delete folders.": "Créer, renommer, imbriquer et supprimer des dossiers.",
        "Attach files": "Joindre des fichiers",
        "Attach images, PDFs and text files to a message. Images only reach models marked as having vision.": "Joindre des images, des PDF et des fichiers texte à un message. Les images n'atteignent que les modèles marqués comme dotés de la vision.",
        "Search the web": "Rechercher sur le web",
        "Let a model look things up while it answers. Only offered to models marked as supporting tools, and only when web search is configured.": "Permettre à un modèle de chercher des informations pendant qu'il répond. Proposé uniquement aux modèles marqués comme prenant en charge les outils, et seulement quand la recherche web est configurée.",
        "Let a model retrieve one web page and read it, given its address. Addresses on this machine and this network are refused unless an administrator has allowed them.": "Permettre à un modèle de récupérer une page web et de la lire, à partir de son adresse. Les adresses sur cette machine et ce réseau sont refusées, sauf si un administrateur les a autorisées.",
        "Generate images": "Générer des images",
        "Let a model draw a picture and show it in the conversation. Only offered when an image generator has been configured, and every generation spends time on whatever machine is running it.": "Permettre à un modèle de dessiner une image et de l'afficher dans la conversation. Proposé uniquement quand un générateur d'images a été configuré, et chaque génération consomme du temps sur la machine qui le fait tourner.",
        "Use custom tools": "Utiliser les outils personnalisés",
        "Let a model call the HTTP tools an administrator has defined. Which ones depends on the groups each tool is restricted to.": "Permettre à un modèle d'appeler les outils HTTP définis par un administrateur. Lesquels dépend des groupes auxquels chaque outil est réservé.",
        "Use MCP servers": "Utiliser les serveurs MCP",
        "Let a model call tools from the MCP servers an administrator has added. Which ones depends on the groups each server is restricted to.": "Permettre à un modèle d'appeler les outils des serveurs MCP ajoutés par un administrateur. Lesquels dépend des groupes auxquels chaque serveur est réservé.",
        "Let them start agent chats on a LLeMbas CLI they have linked: its model reads files, writes files and runs commands on that machine, within the CLI's own limits and the chat's mode. Nothing runs on this server.": "Permettre de démarrer des conversations d'agent sur une LLeMbas CLI qu'on a reliée : son modèle lit des fichiers, écrit des fichiers et exécute des commandes sur cette machine, dans les limites propres à la CLI et selon le mode de la conversation. Rien ne s'exécute sur ce serveur.",
        "Open an interactive shell on their linked device, from inside an agent chat, where the device allows it. What they type there is theirs: the chat's mode governs the model, not the person at the keyboard.": "Ouvrir un shell interactif sur l'appareil relié, depuis une conversation d'agent, là où l'appareil le permet. Ce qu'on y tape appartient à la personne : le mode de la conversation régit le modèle, pas la personne au clavier.",
        'Let a model hand a self-contained piece of work to a second one that runs on its own and reports back — reading and searching in parallel rather than one thing at a time. A subagent cannot ask questions, cannot spawn subagents of its own, and can only do what this chat could already do without stopping to ask.': "Permettre à un modèle de confier un travail autonome à un second modèle qui s'exécute de son côté et rend compte — lire et chercher en parallèle plutôt qu'une chose à la fois. Un sous-agent ne peut pas poser de questions, ne peut pas lancer ses propres sous-agents, et ne peut faire que ce que cette conversation pouvait déjà faire sans s'arrêter pour demander.",
        "Be asked questions": "Recevoir des questions",
        "Let a model stop mid-reply and ask you something, with answers to pick from or a box to write your own.": "Permettre à un modèle de s'arrêter en pleine réponse pour vous demander quelque chose, avec des réponses à choisir ou un champ pour écrire la vôtre.",
        "Set things to run later, on their own — once, or on a repeating timetable. This spends model time with nobody at the keyboard, so it is a capability chosen on purpose rather than one everybody has.": "Programmer des choses pour plus tard, qui s'exécutent seules — une fois, ou selon un calendrier récurrent. Cela consomme du temps de modèle sans personne au clavier, c'est donc une capacité accordée exprès plutôt qu'une que tout le monde a.",
        "Dictate messages": "Dicter des messages",
        "Speak a message instead of typing it. Needs a transcription endpoint.": "Prononcer un message au lieu de le taper. Nécessite un point d'accès de transcription.",
        "Play replies aloud": "Lire les réponses à voix haute",
        "Have a reply read out. Needs a speech endpoint.": "Faire lire une réponse à voix haute. Nécessite un point d'accès de synthèse vocale.",
        "Use the library": "Utiliser la bibliothèque",
        "Remember things": "Retenir des choses",
        "Let a model record short facts about this user, shown to it on every turn.": "Permettre à un modèle d'enregistrer de courts faits sur cet utilisateur, qui lui sont montrés à chaque tour.",
        "Use and write skills": "Utiliser et écrire des compétences",
        "Let a model follow saved instructions, and write new ones. Every change is recorded and can be rolled back.": "Permettre à un modèle de suivre des instructions enregistrées, et d'en écrire de nouvelles. Chaque modification est enregistrée et peut être annulée.",
        "Record memories": "Enregistrer des souvenirs",
        "Let a model add and forget short facts about this person. Without it, the memories it already has are still shown to it every turn.": "Permettre à un modèle d'ajouter et d'oublier de courts faits sur cette personne. Sans cela, les souvenirs qu'il a déjà lui sont toujours montrés à chaque tour.",
        "Write skills": "Écrire des compétences",
        "Let a model write new skills and change existing ones. Without it, it follows the skills that are there and cannot add to them — which is the setting for an instance whose skills are curated by hand.": "Permettre à un modèle d'écrire de nouvelles compétences et de modifier celles qui existent. Sans cela, il suit les compétences présentes sans pouvoir en ajouter — c'est le réglage d'une instance dont les compétences sont choisies à la main.",
        "Manage their own data groups": "Gérer ses propres groupes de données",
        "Make personal data groups, choose which of them each connection reads for this person, and move their own records between groups.": "Créer des groupes de données personnels, choisir lequel chaque connexion lit pour cette personne, et déplacer ses propres éléments entre les groupes.",
        "Use the API": "Utiliser l'API",
        "Make API tokens and sign devices in (the LLeMbas CLI's /login): their own models through /v1, as themselves, counted in their usage.": "Créer des jetons d'API et connecter des appareils (le /login de la CLI LLeMbas) : ses propres modèles via /v1, en son nom, comptés dans sa consommation.",
        "See who signed in, who changed what and which devices were signed in, across the instance.": "Voir qui s'est connecté, qui a modifié quoi et quels appareils ont été connectés, sur toute l'instance.",
        "Workspace": "Espace de travail",
        "Agent": "Agent",
        "API": "API",
        "Tools a model may use": "Outils qu'un modèle peut utiliser",
        "Agents, devices and the API": "Agents, appareils et API",
        "Scheduling and reports": "Planification et rapports",
        "Other people": "Autres personnes",
        "Start new chats.": "Démarrer de nouvelles conversations.",
        "Delete your own chats.": "Supprimer vos propres conversations.",
        "Give a chat its own system prompt.": "Donner à une conversation son propre prompt système.",
        "Change temperature, top-p and the like for a chat.": "Modifier la température, le top-p et autres pour une conversation.",
        "Switch a chat to another model.": "Passer une conversation sur un autre modèle.",
        "Attach images, PDFs and text files to a message.": "Joindre des images, des PDF et des fichiers texte à un message.",
        "Look things up on the web while answering.": "Chercher sur le web pendant la réponse.",
        "Read a web page from its address.": "Lire une page web à partir de son adresse.",
        "Draw pictures in the conversation.": "Dessiner des images dans la conversation.",
        "Call the HTTP tools an administrator has defined.": "Appeler les outils HTTP définis par un administrateur.",
        "Use tools from the MCP servers an administrator has added.": "Utiliser les outils des serveurs MCP ajoutés par un administrateur.",
        'Hand a self-contained task to a subagent.': 'Confier une tâche autonome à un sous-agent.',
        "Stop mid-reply and ask you a question.": "S'arrêter en pleine réponse pour vous poser une question.",
        "Start agent chats on a LLeMbas CLI you have linked.": "Démarrer des conversations d'agent sur une LLeMbas CLI que vous avez reliée.",
        "Open a shell on your linked device from an agent chat.": "Ouvrir un shell sur votre appareil relié depuis une conversation d'agent.",
        "Make API tokens and sign the LLeMbas CLI in as you.": "Créer des jetons d'API et connecter la LLeMbas CLI en votre nom.",
        "Set work to run later, once or on a timetable.": "Programmer du travail pour plus tard, une fois ou selon un calendrier.",
        "Speak a message instead of typing it.": "Prononcer un message au lieu de le taper.",
        "Have replies read aloud.": "Faire lire les réponses à voix haute.",
        "Let a model see what it remembers about you.": "Permettre à un modèle de voir ce qu'il a retenu de vous.",
        "Let a model add and forget facts about you.": "Permettre à un modèle d'ajouter et d'oublier des faits sur vous.",
        "Let a model follow your saved skills.": "Permettre à un modèle de suivre vos compétences enregistrées.",
        "Let a model write and change skills.": "Permettre à un modèle d'écrire et de modifier des compétences.",
        "Make your own data groups and choose what each connection reads.": "Créer vos propres groupes de données et choisir ce que lit chaque connexion.",
        "Read the instance's audit log.": "Lire le journal d'audit de l'instance.",
        "Everything is shown to you before it happens.": "Tout vous est montré avant d'avoir lieu.",
        "Files are read and written freely; commands are shown to you first.": "Les fichiers sont lus et écrits librement ; les commandes vous sont d'abord montrées.",
        "Nothing is shown to you first. Only for work you would do yourself.": "Rien ne vous est montré d'abord. Seulement pour un travail que vous feriez vous-même.",
        "Reads freely, changes nothing, and finishes by proposing a plan.": "Lit librement, ne modifie rien, et termine en proposant un plan.",
        "A terminal opens only on a linked LLeMbas CLI device.": "Un terminal ne s'ouvre que sur un appareil LLeMbas CLI relié.",
        "This instance already has as many terminals open as it allows. Close one, or ask an administrator to raise the limit.": "Cette instance a déjà autant de terminaux ouverts qu'elle le permet. Fermez-en un, ou demandez à un administrateur de relever la limite.",
        "No audio endpoint has been configured.": "Aucun point d'accès audio n'a été configuré.",
        "The transcription endpoint returned no text.": "Le point d'accès de transcription n'a renvoyé aucun texte.",
        "The endpoint returned a response that was not JSON.": "Le point d'accès a renvoyé une réponse qui n'était pas du JSON.",
        "Waybread for the long road of thought.": "Du pain de route pour le long chemin de la pensée.",
        "Speak friend and enter.": "Parlez, ami, et entrez.",
        "No road from here": "Pas de route d'ici",
        "The Road goes ever on and on — but not without a connection.": "La Route se poursuit sans fin — mais pas sans connexion.",
        "Speak friend and enter. This door is not yours to open.": "Parlez, ami, et entrez. Cette porte n'est pas la vôtre.",
        "Not all those who wander are lost. This page, however, is.": "Tous ceux qui errent ne sont pas perdus. Cette page, en revanche, l'est.",
        "The Road goes ever on, but this stretch of it has washed out.": "La Route se poursuit sans fin, mais ce tronçon a été emporté par les eaux.",
        "This chat has no model selected.": "Aucun modèle n'est sélectionné pour cette conversation.",
        "No enabled connection currently offers the model '%(model)s'. Pick another model for this chat.": "Aucune connexion activée ne propose actuellement le modèle « %(model)s ». Choisissez un autre modèle pour cette conversation.",
        "This chat belongs to the data group %(chat_group)s, and its model is now in %(model_group)s, so it cannot be sent this chat's history. Pick a model in %(chat_group)s, or start a new chat.": "Cette conversation appartient au groupe de données %(chat_group)s, et son modèle est maintenant dans %(model_group)s, il ne peut donc pas recevoir son historique. Choisissez un modèle de %(chat_group)s, ou démarrez une nouvelle conversation.",
        "The default group cannot be deleted.": "Le groupe par défaut ne peut pas être supprimé.",
        "%(n)s %(label)s": "%(n)s %(label)s",
        "The group still holds %(listed)s. Move them out first.": "Le groupe contient encore %(listed)s. Déplacez-les d'abord.",
        "This account cannot run agent chats.": "Ce compte ne peut pas exécuter de conversations d'agent.",
        "This instance serves the API only; agent chats are switched off.": "Cette instance ne sert que l'API ; les conversations d'agent sont désactivées.",
        "Agent chats are switched off on this instance.": "Les conversations d'agent sont désactivées sur cette instance.",
        "You no longer have permission to run agent chats.": "Vous n'avez plus l'autorisation d'exécuter des conversations d'agent.",
        "This chat's device is no longer signed in as you.": "L'appareil de cette conversation n'est plus connecté à votre nom.",
        "Taking in what you just added…": "Prise en compte de ce que vous venez d'ajouter…",
        "The device reported an error.": "L'appareil a signalé une erreur.",
        "That image's dimensions are implausibly large.": "Les dimensions de cette image sont invraisemblablement grandes.",
        "That image could not be read. Is it corrupt?": "Cette image n'a pas pu être lue. Est-elle corrompue ?",
        "That file is not text, and is not a format LLeMbas can read.": "Ce fichier n'est pas du texte, ni un format que LLeMbas sait lire.",
        "That is not an image.": "Ce n'est pas une image.",
        "That file is empty.": "Ce fichier est vide.",
        "Files must be under %(mb)s MB.": "Les fichiers doivent faire moins de %(mb)s Mo.",
        "Something went wrong while generating this reply.": "Une erreur s'est produite pendant la génération de cette réponse.",
        "Summarising earlier messages…": "Résumé des messages précédents…",
        "Your reply is ready.": "Votre réponse est prête.",
        "Waiting for your answer…": "En attente de votre réponse…",
        "Waiting for your answers…": "En attente de vos réponses…",
        "Waiting for you to allow %(tool)s…": "En attente de votre autorisation pour %(tool)s…",
        "Waiting for you to allow %(n)s actions…": "En attente de votre autorisation pour %(n)s actions…",
        "A memory cannot be empty.": "Un souvenir ne peut pas être vide.",
        "There are already %(n)s memories, which is the limit, so nothing was saved. Do not remove one to make room — you are not shown all of them and would be guessing. Say that the limit has been reached, and put this in a note instead.": "Il y a déjà %(n)s souvenirs, c'est la limite, donc rien n'a été enregistré. Ne supprime pas un souvenir pour faire de la place — tu ne les vois pas tous et tu devinerais. Dis que la limite est atteinte, et mets plutôt ceci dans une note.",
        "A reply is still being written in one of your chats. Stop it, or wait for it to finish, and try again.": "Une réponse est encore en cours d'écriture dans l'une de vos conversations. Arrêtez-la, ou attendez qu'elle se termine, puis réessayez.",
        "%(n)s replies are still being written in your chats. Stop them, or wait for them to finish, and try again.": "%(n)s réponses sont encore en cours d'écriture dans vos conversations. Arrêtez-les, ou attendez qu'elles se terminent, puis réessayez.",
        "Your schedule “%(title)s” is running right now. Try again when it has finished.": "Votre planification « %(title)s » est en cours d'exécution. Réessayez quand elle sera terminée.",
        "That does not describe a time anything could run at. Say when it should happen — a date and time, or how often.": "Cela ne décrit pas un moment où quoi que ce soit pourrait s'exécuter. Dites quand cela doit se produire — une date et une heure, ou une fréquence.",
        "That schedule has no next run — its time has already passed.": "Cette planification n'a pas de prochaine exécution — son heure est déjà passée.",
        "You already have %(limit)s schedules, which is the most this instance allows. Remove one before adding another.": "Vous avez déjà %(limit)s planifications, le maximum permis par cette instance. Supprimez-en une avant d'en ajouter une autre.",
        "Start a session": "Démarrer une session",
        "Open a fresh conversation with nothing assumed.": "Ouvrir une conversation vierge, sans rien de présupposé.",
        "What can you do?": "Que sais-tu faire ?",
        "Have the model say which tools, instructions and limits it has.": "Faire dire au modèle quels outils, instructions et limites il a.",
        "Show me some code": "Montre-moi du code",
        "See how the model writes, in a language of its own choosing.": "Voir comment le modèle écrit, dans un langage de son choix.",
        "Tell me something": "Dis-moi quelque chose",
        "A fact worth knowing, from a subject picked at random.": "Un fait qui vaut d'être connu, sur un sujet tiré au hasard.",
        "Fetching pages": "Récupération de pages",
        "Asking you questions": "Vous poser des questions",
        "Generating images": "Génération d'images",
        "Scheduling work": "Planification du travail",
        'Sending subagents': 'Envoi de sous-agents',
        "Running commands": "Exécution de commandes",
        "Updating in a moment — try again shortly.": "Mise à jour imminente — réessayez dans un instant.",
        "The backup before the update failed, so nothing was requested: %(error)s": "La sauvegarde précédant la mise à jour a échoué, donc rien n'a été demandé : %(error)s",
        "The file was empty.": "Le fichier était vide.",
        "Images must be under %(mb)s MB.": "Les images doivent faire moins de %(mb)s Mo.",
        "That does not look like a PNG, JPEG, WEBP or GIF image.": "Cela ne ressemble pas à une image PNG, JPEG, WEBP ou GIF.",
        "Switch to the light theme": "Passer au thème clair",
        "Switch to the dark theme": "Passer au thème sombre",
        "Copied": "Copié",
        "Upload failed.": "Échec du téléversement.",
        "Attach a web page": "Joindre une page web",
        "The page is fetched now and its text attached, so it will not change between writing this and sending it.": "La page est récupérée maintenant et son texte joint, il ne changera donc pas entre la rédaction et l'envoi.",
        "Fetch": "Récupérer",
        "Close": "Fermer",
        "Where this chat works on the device: its trusted places and anything in them. The device has the last word.": "Là où cette conversation travaille sur l'appareil : ses emplacements approuvés et tout ce qu'ils contiennent. L'appareil a le dernier mot.",
        "Where this chat starts, and what a relative path is measured from. You can walk anywhere the account can reach.": "Là où cette conversation démarre, et à partir d'où se mesure un chemin relatif. Vous pouvez aller partout où le compte a accès.",
        "Path": "Chemin",
        "Use this directory": "Utiliser ce répertoire",
        "Could not reach that machine.": "Impossible de joindre cette machine.",
        "Already installed — you are using the installed app now.": "Déjà installée — vous utilisez l'application installée en ce moment.",
        "This page is not a secure context, so the browser will not install it. That means plain http, or https with a certificate this device does not trust — a private or self-signed certificate has to be installed on the device before any browser will treat the site as secure.": "Cette page n'est pas un contexte sécurisé, donc le navigateur ne l'installera pas. Cela signifie du http simple, ou du https avec un certificat auquel cet appareil ne fait pas confiance — un certificat privé ou auto-signé doit être installé sur l'appareil avant qu'un navigateur considère le site comme sécurisé.",
        "The service worker could not be registered, so the browser will not offer an install. The usual cause is a certificate this device does not trust. The browser said: %(reason)s": "Le service worker n'a pas pu être enregistré, donc le navigateur ne proposera pas d'installation. La cause habituelle est un certificat auquel cet appareil ne fait pas confiance. Le navigateur a indiqué : %(reason)s",
        "This browser does not support installing. On iOS, use Share → Add to Home Screen.": "Ce navigateur ne prend pas en charge l'installation. Sur iOS, utilisez Partager → Sur l'écran d'accueil.",
        "Everything this end is ready and your browser has not offered an install. Some never do — Firefox and desktop Safari — and Chrome will not offer one twice for the same app.": "Tout est prêt de ce côté et votre navigateur n'a pas proposé d'installation. Certains ne le font jamais — Firefox et Safari sur ordinateur — et Chrome ne la propose pas deux fois pour la même application.",
        "A new version is ready. Reload to use it.": "Une nouvelle version est prête. Rechargez pour l'utiliser.",
        "Reload": "Recharger",
        "Stop recording": "Arrêter l'enregistrement",
        "Transcription failed.": "La transcription a échoué.",
        "Nothing was heard in that recording.": "Rien n'a été entendu dans cet enregistrement.",
        "The microphone needs HTTPS or localhost. This page is served over plain HTTP, so the browser will not grant it.": "Le microphone nécessite HTTPS ou localhost. Cette page est servie en HTTP simple, donc le navigateur ne l'accordera pas.",
        "That reply could not be read out.": "Cette réponse n'a pas pu être lue à voix haute.",
        "Open the command menu": "Ouvrir le menu des commandes",
        "Send, from anywhere on the page": "Envoyer, depuis n'importe où sur la page",
        "Dictate": "Dicter",
        "Read the last reply aloud": "Lire la dernière réponse à voix haute",
        "Sidebar": "Barre latérale",
        "↑ in an empty box": "↑ dans un champ vide",
        "Edit your last message": "Modifier votre dernier message",
        "Close what is open, or stop the reply": "Fermer ce qui est ouvert, ou arrêter la réponse",
        "Copy and paste inside the terminal": "Copier et coller dans le terminal",
        "Commands and keyboard shortcuts": "Commandes et raccourcis clavier",
        "Tokens and context used by this chat": "Jetons et contexte utilisés par cette conversation",
        "Usage": "Consommation",
        "Could not read this chat's usage.": "Impossible de lire la consommation de cette conversation.",
        "How hard a reasoning model should think": "À quel point un modèle de raisonnement doit réfléchir",
        "Approval mode: manual, edit, auto or plan": "Mode d'approbation : manual, edit, auto ou plan",
        "Modes: manual, edit, auto, plan.": "Modes : manual, edit, auto, plan.",
        "“%(mode)s” is not a mode.": "« %(mode)s » n'est pas un mode.",
        "Mode set to %(mode)s.": "Mode réglé sur %(mode)s.",
        "Rename this chat": "Renommer cette conversation",
        "the new title": "le nouveau titre",
        "Give it a title: /title Something.": "Donnez-lui un titre : /title Quelque chose.",
        "Renamed.": "Renommée.",
        "Show or hide the terminal": "Afficher ou masquer le terminal",
        "Show or hide the request inspector": "Afficher ou masquer l'inspecteur de requête",
        "Show or hide the sidebar": "Afficher ou masquer la barre latérale",
        "Draw a picture": "Dessiner une image",
        "what to draw": "ce qu'il faut dessiner",
        "Say what to draw: /image a red bicycle in the rain.": "Dites quoi dessiner : /image un vélo rouge sous la pluie.",
        "Could not start the image.": "Impossible de lancer l'image.",
        "Start a new chat": "Démarrer une nouvelle conversation",
        "Start a temporary chat that saves nothing": "Démarrer une conversation temporaire qui n'enregistre rien",
        "Carry on from where the reply stopped": "Reprendre là où la réponse s'est arrêtée",
        "There is no reply to continue yet.": "Il n'y a pas encore de réponse à poursuivre.",
        "Stop the reply being written": "Arrêter la réponse en cours d'écriture",
        "Nothing is being written.": "Rien n'est en cours d'écriture.",
        "Your devices: the LLeMbas CLI signed in as you": "Vos appareils : la LLeMbas CLI connectée à votre nom",
        "Your scheduled tasks": "Vos tâches planifiées",
        "Effort set to %(level)s.": "Effort réglé sur %(level)s.",
        "Already summarising.": "Résumé déjà en cours.",
        "Summarise everything before the last reply? The messages stay in the transcript; they just stop being sent to the model.": "Résumer tout ce qui précède la dernière réponse ? Les messages restent dans la transcription ; ils cessent simplement d'être envoyés au modèle.",
        "Compact this chat": "Compacter cette conversation",
        "Summarising the earlier messages…": "Résumé des messages précédents…",
        "Could not compact.": "Compactage impossible.",
        "Could not compact this chat.": "Impossible de compacter cette conversation.",
        "No command called “%(name)s”. It will be sent as a message.": "Aucune commande nommée « %(name)s ». Ce sera envoyé comme message.",
        "Commands": "Commandes",
        "Commands and shortcuts": "Commandes et raccourcis",
        "Keyboard": "Clavier",
        "A message that starts with a slash but is not a command is sent as written. Type <span class='mono'>//</span> to start one with a literal slash.": "Un message qui commence par une barre oblique sans être une commande est envoyé tel quel. Tapez <span class='mono'>//</span> pour en commencer un par une barre oblique littérale.",
        "↑↓ choose · Tab complete · Enter run · Esc dismiss": "↑↓ choisir · Tab compléter · Enter exécuter · Esc fermer",
        "↑↓ choose · Enter attach · Esc dismiss": "↑↓ choisir · Enter joindre · Esc fermer",
        "Esc dismiss": "Esc fermer",
        "Could not attach that.": "Impossible de joindre cela.",
        "Choose a connection above, and this panel will open a shell on it.": "Choisissez une connexion ci-dessus, et ce panneau y ouvrira un shell.",
        "Could not connect. If this instance is behind a proxy, it may not be passing WebSocket upgrades through.": "Connexion impossible. Si cette instance est derrière un proxy, il ne transmet peut-être pas les mises à niveau WebSocket.",
        "Connected. This shell is also open in another tab, and they share a size.": "Connecté. Ce shell est aussi ouvert dans un autre onglet, et ils partagent une taille.",
        "Connected.": "Connecté.",
        "Reconnecting…": "Reconnexion…",
        "The terminal could not be loaded.": "Le terminal n'a pas pu être chargé.",
        "This shell did not load the LLeMbas command markers, so there is no way to tell where the output of one command ends.": "Ce shell n'a pas chargé les marqueurs de commande de LLeMbas, il n'y a donc aucun moyen de savoir où s'arrête la sortie d'une commande.",
        "Commands are no longer attached automatically.": "Les commandes ne sont plus jointes automatiquement.",
        "Every command you run will be put into the message box.": "Chaque commande que vous exécutez sera mise dans la zone de message.",
        "Every command you run will be sent as a message on its own.": "Chaque commande que vous exécutez sera envoyée comme un message à part.",
        "Nothing to send: select some output first.": "Rien à envoyer : sélectionnez d'abord une partie de la sortie.",
        "Copied the last of the screen, as it appeared. This shell does not mark where commands begin.": "La fin de l'écran a été copiée, telle qu'elle apparaissait. Ce shell ne marque pas où commencent les commandes.",
        "Copied.": "Copié.",
        "Value": "Valeur",
        "OK": "OK",
        "Model switched to %(model)s": "Modèle changé : %(model)s",
        "%(n)s new arrivals": "Nouveautés : %(n)s",
        "New message": "Nouveau message",
        "Reply ready in “%(title)s”": "Réponse prête dans « %(title)s »",
        "This browser has no notifications to offer.": "Ce navigateur n'a pas de notifications à proposer.",
        "Notifications are blocked for this site in your browser's own settings, which is the only place that can be undone.": "Les notifications sont bloquées pour ce site dans les paramètres de votre navigateur, le seul endroit où cela peut être annulé.",
        "Left off — nothing was changed.": "Laissées désactivées — rien n'a été modifié.",
        "Notifications on, including while LLeMbas is closed.": "Notifications activées, y compris quand LLeMbas est fermé.",
        "Notifications on while LLeMbas is open.": "Notifications activées tant que LLeMbas est ouvert.",
        "Let LLeMbas tell you when a reply, a report or a scheduled run arrives while you are looking at something else?": "Permettre à LLeMbas de vous prévenir quand une réponse, un rapport ou une exécution planifiée arrive pendant que vous regardez autre chose ?",
        "Turn on": "Activer",
        "Not now": "Pas maintenant",
        "Turn off notifications": "Désactiver les notifications",
        "Blocked for this site in your browser's settings, which is the only place that can be undone.": "Bloquées pour ce site dans les paramètres de votre navigateur, le seul endroit où cela peut être annulé.",
        "On in this browser. Nothing is shown while you are looking at the page.": "Activées dans ce navigateur. Rien n'est affiché pendant que vous regardez la page.",
        "Off in this browser.": "Désactivées dans ce navigateur.",
        "Stop generating": "Arrêter la génération",
        "Send — it waits for its turn": "Envoyer — il attend son tour",
        "Sent now, taken in at the reply's next step or after it": "Envoyé maintenant, pris en compte à la prochaine étape de la réponse ou après",
        "the connection's own default": "la valeur par défaut propre à la connexion",
        "Choose a connection first — there is nothing to browse without one.": "Choisissez d'abord une connexion — sans elle, il n'y a rien à parcourir.",
    }
)

# --- 2.2.0: Anthropic connections and provider names -------------------------------------------
MESSAGES.update(
    {
        "Provider name": "Nom du fournisseur",
        "Type": "Type",
        "How clients such as the LLeMbas CLI name this connection's models: <code>provider/model</code>, for example <code>llama/bonsai</code>. Lowercase letters, digits and hyphens, unique among connections.": "Le nom sous lequel les clients comme LLeMbas CLI désignent les modèles de cette connexion : <code>provider/model</code>, par exemple <code>llama/bonsai</code>. Lettres minuscules, chiffres et tirets, unique parmi les connexions.",
        "llama": "llama",
        "A provider name is 1 to 32 lowercase letters, digits and hyphens, and starts with a letter or a digit.": "Un nom de fournisseur compte de 1 à 32 lettres minuscules, chiffres et tirets, et commence par une lettre ou un chiffre.",
        "The connection “%(name)s” already uses the provider name “%(provider)s”.": "La connexion « %(name)s » utilise déjà le nom de fournisseur « %(provider)s ».",
    }
)

# --- 2.3.0: sidebar and search -------------------------------------------
MESSAGES.update(
    {
        "Which sessions to show on %(device)s": "Quelles sessions afficher sur %(device)s",
        "All sessions": "Toutes les sessions",
        "Active sessions": "Sessions actives",
        "Archived sessions": "Sessions archivées",
        "No archived sessions.": "Aucune session archivée.",
        "No active sessions.": "Aucune session active.",
        "Search…": "Rechercher…",
        "What to search": "Que rechercher",
        "Chats & agent sessions": "Conversations et sessions d'agent",
        "Type a word or a phrase to search everything you have here.": "Saisissez un mot ou une expression pour chercher dans tout ce que vous avez ici.",
        "Show all": "Tout afficher",
        "archived": "archivée",
        "Nothing matches “%(q)s”.": "Rien ne correspond à « %(q)s ».",
    }
)

# --- 2.3.0: settings window and composer ---------------------------------
MESSAGES.update(
    {
        "Open as a page": "Ouvrir en tant que page",
    }
)

# --- 2.4.0: credits worth money, every AI service over the API, the phone folder menu ---
MESSAGES.update(
    {
        "More for the folder %(name)s": "Plus pour le dossier %(name)s",
        "Price": "Prix",
        "Chat models answer through the API's chat completions; embedding models only through its embeddings. A model saved before this existed answers both until it is set.": "Les modèles de conversation répondent via les chat completions de l'API ; les modèles d'embeddings uniquement via ses embeddings. Un modèle enregistré avant ce réglage répond aux deux tant qu'il n'est pas défini.",
        "Cost": "Coût",
    }
)

# --- 1.1: the agent's directory, picked from the ones already used ---------------
MESSAGES.update(
    {
        "Choose a directory": "Choisir un répertoire",
        "Recent directories": "Répertoires récents",
        "Browse…": "Parcourir…",
        "Choose the directory this agent works in before sending.": "Choisissez le répertoire dans lequel cet agent travaille avant d'envoyer.",
    }
)

MESSAGES.update(
    {
        "Local": "Local",
        "This computer (%(host)s)": "Cet ordinateur (%(host)s)",
        "This computer allows no folders yet. Add one in LLeMbas Desktop, or run <code>%(command)s</code>.": "Cet ordinateur n'autorise encore aucun dossier. Ajoutez-en un dans LLeMbas Desktop, ou exécutez <code>%(command)s</code>.",
        "This device allows no folders yet. Add one there in LLeMbas Desktop, or run <code>%(command)s</code> on it.": "Cet appareil n'autorise encore aucun dossier. Ajoutez-en un dans LLeMbas Desktop sur cet appareil, ou exécutez-y <code>%(command)s</code>.",
    }
)

# --- 1.3: the plan in every chat, and Plan mode for a chat --------------------
MESSAGES.update(
    {
        'An older override, saved for <code>%(key)s</code> before it became part of this fragment — review it: it is no longer sent.': "Une modification plus ancienne, enregistrée pour <code>%(key)s</code> avant qu'il ne fasse partie de ce fragment — vérifiez-la : elle n'est plus envoyée.",
        "Mode": "Mode",
        'Answers and acts as usual.': "Répond et agit comme d'habitude.",
        "Normal": "Normal",
        "Approving ends Plan mode: the model carries the plan out in this reply, keeping it current above the message box.": "Approuver met fin au mode Plan : le modèle exécute le plan dans cette réponse et le tient à jour au-dessus de la zone de message.",
        'Carry out this plan? The model works through it in order, and the plan stays above the message box while it does.': "Exécuter ce plan ? Le modèle le suit dans l'ordre, et le plan reste au-dessus de la zone de message pendant ce temps.",
        "Show the whole plan": "Afficher tout le plan",
        'This chat has no plan.': "Cette conversation n'a pas de plan.",
        "Waiting for you to look at the plan…": "En attente que vous regardiez le plan…",
        "Ask it something back": "Lui poser une question en retour",
        "Your question for the model…": "Votre question pour le modèle…",
        "Keeping a plan": "Tenir un plan",
    }
)

# --- 1.6.0: background jobs, the helper panel, the subagent preamble ---
MESSAGES["A reply can hand a self-contained piece of work to a second model that runs on its own and reports back — several at once, which is what makes research fan out instead of queueing, and in the background, so the reply carries on and is told when the subagent is done. There are two kinds: explore, which reads and searches only, and general, which may also change things the chat itself may change. An agent chat's subagents run on its linked device instead, under the device's own limits."] = "Une réponse peut confier un travail autonome à un second modèle qui travaille seul et rend compte — plusieurs à la fois, ce qui fait que la recherche se ramifie au lieu d'attendre son tour ; et en arrière-plan, de sorte que la réponse continue et est prévenue quand le sous-agent a fini. Il en existe deux sortes : explore, qui lit et cherche seulement, et general, qui peut aussi modifier ce que la discussion elle-même peut modifier. Les sous-agents d'une discussion d'agent s'exécutent sur son appareil lié, dans les limites de cet appareil."
MESSAGES['%(job)s asks:'] = '%(job)s demande :'
MESSAGES['Subagent'] = 'Sous-agent'
MESSAGES['Close the subagent panel'] = 'Fermer le panneau du sous-agent'
MESSAGES['Open a subagent from the strip above the composer to follow it here.'] = 'Ouvrez un sous-agent depuis la bande au-dessus de la zone de saisie pour le suivre ici.'
MESSAGES['subagent'] = 'sous-agent'
MESSAGES['Stop'] = 'Arrêter'
MESSAGES['A message to the subagent'] = 'Un message pour le sous-agent'
MESSAGES['Message the subagent — it reads it at its next step; a finished one is started again with it'] = 'Écrivez au sous-agent — il le lit à sa prochaine étape ; un sous-agent terminé est relancé avec'
MESSAGES['From the main agent'] = "De l'agent principal"
MESSAGES['The task'] = 'La tâche'
MESSAGES['Working…'] = 'En cours…'
MESSAGES['Background jobs'] = 'Travaux en arrière-plan'
MESSAGES['Running for %(time)s'] = 'En cours depuis %(time)s'
MESSAGES['Follow this subagent'] = 'Suivre ce sous-agent'
MESSAGES['Follow this subagent and message it'] = 'Suivre ce sous-agent et lui écrire'
MESSAGES['Stop %(job)s'] = 'Arrêter %(job)s'
MESSAGES['Stop this job'] = 'Arrêter ce travail'
MESSAGES['Scheduled run'] = 'Exécution planifiée'
MESSAGES['The device did not answer in time.'] = "L'appareil n'a pas répondu à temps."
MESSAGES['Not done: %(error)s'] = 'Non fait : %(error)s'
MESSAGES['That job is not here any more.'] = "Ce travail n'est plus là."
MESSAGES['Write something to send.'] = 'Écrivez quelque chose à envoyer.'
MESSAGES["That subagent's conversation is gone, so it cannot be messaged."] = 'La discussion de ce sous-agent a disparu ; on ne peut plus lui écrire.'
MESSAGES['running'] = 'en cours'
MESSAGES['done'] = 'terminé'
MESSAGES['lost'] = 'perdu'

# The app's door (/api/v2) and its notifications.
MESSAGES['Read and write your chats, as the web interface does'] = 'Lire et écrire vos conversations, comme le fait l’interface web'
MESSAGES['A reply is waiting'] = 'Une réponse attend'
MESSAGES['A reply is waiting for your answer.'] = 'Une réponse attend votre réponse.'
MESSAGES['That push address cannot be used: it must be https and reachable from here.'] = 'Cette adresse de notification est inutilisable : elle doit être en https et joignable d’ici.'

# Stopping a reply, and why the microphone did not open.
MESSAGES['Stopping…'] = 'Arrêt en cours…'
MESSAGES['The reply could not be stopped. Try again.'] = "La réponse n'a pas pu être arrêtée. Réessayez."
MESSAGES["Microphone access was refused. Allow it for this site in the browser's address bar or site settings, then try again."] = "L'accès au microphone a été refusé. Autorisez-le pour ce site dans la barre d'adresse ou les paramètres du site du navigateur, puis réessayez."
MESSAGES['No microphone was found. Connect one, or check that the system can see it, then try again.'] = "Aucun microphone n'a été trouvé. Branchez-en un ou vérifiez que le système le détecte, puis réessayez."
MESSAGES['The microphone is in use by another application, or the system would not let the browser open it.'] = "Le microphone est utilisé par une autre application, ou le système n'a pas permis au navigateur de l'ouvrir."
MESSAGES['The microphone could not be opened (%(error)s).'] = "Le microphone n'a pas pu être ouvert (%(error)s)."
MESSAGES['Move to folder'] = 'Déplacer vers un dossier'
MESSAGES['Move'] = 'Déplacer'
MESSAGES['No folder'] = 'Aucun dossier'
MESSAGES['Order saved.'] = 'Ordre enregistré.'
MESSAGES['Move %(name)s: drag, or use the arrow keys'] = 'Déplacer %(name)s : faites glisser ou utilisez les flèches'
MESSAGES['Drag to put in order'] = 'Faites glisser pour ordonner'
MESSAGES['That did not work.'] = "Cela n'a pas fonctionné."
MESSAGES['That file is not here any more.'] = "Ce fichier n'est plus là."
MESSAGES['That is not a path.'] = "Ce n'est pas un chemin."
MESSAGES['That did not work: %(reason)s'] = "Cela n'a pas fonctionné : %(reason)s"
MESSAGES['Uploaded.'] = 'Envoyé.'
MESSAGES['Nothing was uploaded.'] = "Rien n'a été envoyé."
MESSAGES['A folder needs a name without a slash.'] = "Un dossier a besoin d'un nom sans barre oblique."
MESSAGES['Folder made.'] = 'Dossier créé.'
MESSAGES['A name cannot be empty or hold a slash.'] = 'Un nom ne peut être ni vide ni contenir de barre oblique.'
MESSAGES['Moved.'] = 'Déplacé.'
MESSAGES['Moved to the trash.'] = 'Placé dans la corbeille.'
MESSAGES['Restored.'] = 'Restauré.'
MESSAGES['That version is the current one again.'] = "Cette version est de nouveau l'actuelle."
MESSAGES['This file changed since you opened it. Reload it, or save anyway.'] = "Le fichier a changé depuis que vous l'avez ouvert. Rechargez-le, ou enregistrez quand même."
MESSAGES['The files are back as they were.'] = "Les fichiers sont revenus à leur état d'avant."
MESSAGES['Nothing to put back.'] = 'Rien à remettre en place.'
MESSAGES['No access'] = 'Aucun accès'
MESSAGES['Read only'] = 'Lecture seule'
MESSAGES['Read and write'] = 'Lecture et écriture'
MESSAGES['Read, write and commit'] = 'Lecture, écriture et commit'
MESSAGES['That data group no longer exists.'] = "Ce groupe de données n'existe plus."
MESSAGES['What this chat may reach'] = 'Ce que cette conversation peut atteindre'
MESSAGES['Tick what the chat may use, and how. Everything below a ticked folder comes with it unless you tick it differently. The chat never gets more than you have yourself, or more than its data group allows.'] = "Cochez ce que la conversation peut utiliser, et comment. Tout ce qui se trouve sous un dossier coché en fait partie, sauf si vous le cochez autrement. La conversation n'obtient jamais plus que ce que vous avez vous-même, ni plus que ce que son groupe de données permet."
MESSAGES["Back to the data group's preset."] = 'Retour au préréglage du groupe de données.'
MESSAGES['What a new chat in %(name)s starts with'] = 'Ce avec quoi commence une nouvelle conversation dans %(name)s'
MESSAGES['A new chat in this data group may reach what is ticked here, until somebody changes it for their chat. Nothing ticked means everything its person has.'] = "Une nouvelle conversation dans ce groupe de données peut atteindre ce qui est coché ici, jusqu'à ce que quelqu'un le change pour sa conversation. Rien de coché signifie tout ce que sa personne possède."
MESSAGES['The most any chat in %(name)s may reach'] = 'Le maximum que toute conversation dans %(name)s peut atteindre'
MESSAGES['A ceiling: no chat in this data group goes above what is ticked here, whatever it is granted. Nothing ticked means no ceiling.'] = "Un plafond : aucune conversation de ce groupe de données ne dépasse ce qui est coché ici, quoi qu'on lui accorde. Rien de coché signifie aucun plafond."
MESSAGES['Where you are'] = 'Où vous êtes'
MESSAGES['All files'] = 'Tous les fichiers'
MESSAGES['Files'] = 'Fichiers'
MESSAGES['%(n)s B'] = '%(n)s o'
MESSAGES['%(n)s KB'] = '%(n)s Ko'
MESSAGES['%(n)s MB'] = '%(n)s Mo'
MESSAGES['This chat has not changed any file that is still as it left it.'] = "Cette conversation n'a modifié aucun fichier encore tel qu'elle l'a laissé."
MESSAGES['Undoing puts these files back as they were before this chat changed them. Each is a new version, so this can be undone too.'] = "Annuler remet ces fichiers dans l'état où ils étaient avant que cette conversation ne les modifie. Chacun devient une nouvelle version, donc cela aussi peut être annulé."
MESSAGES['restored'] = 'restauré'
MESSAGES['moved to the trash'] = 'dans la corbeille'
MESSAGES['changed since by someone else'] = "modifié depuis par quelqu'un d'autre"
MESSAGES['Undo these changes'] = 'Annuler ces modifications'
MESSAGES['an older version'] = 'une version antérieure'
MESSAGES['Open in Files'] = 'Ouvrir dans Fichiers'
MESSAGES['Download'] = 'Télécharger'
MESSAGES['The page in %(name)s, sealed off from this application'] = 'La page de %(name)s, isolée de cette application'
MESSAGES['This file is too large to show here.'] = 'Ce fichier est trop volumineux pour être affiché ici.'
MESSAGES['This is not a text file, so it is not shown here.'] = "Ce n'est pas un fichier texte, il n'est donc pas affiché ici."
MESSAGES['Contents of %(name)s'] = 'Contenu de %(name)s'
MESSAGES['Not here'] = 'Pas ici'
MESSAGES['Back to all files'] = 'Retour à tous les fichiers'
MESSAGES['What should the folder be called?'] = "Comment le dossier doit-il s'appeler ?"
MESSAGES['Upload'] = 'Envoyer'
MESSAGES['Trash'] = 'Corbeille'
MESSAGES['Folders'] = 'Dossiers'
MESSAGES['Contents'] = 'Contenu'
MESSAGES['Nothing here yet. Not even a hobbit hole.'] = "Rien ici pour l'instant. Pas même un trou de hobbit."
MESSAGES['Size'] = 'Taille'
MESSAGES['Changed'] = 'Modifié'
MESSAGES['Actions'] = 'Actions'
MESSAGES['read-only'] = 'lecture seule'
MESSAGES['mount'] = 'montage'
MESSAGES['More for %(name)s'] = 'Plus pour %(name)s'
MESSAGES['Open'] = 'Ouvrir'
MESSAGES['New name'] = 'Nouveau nom'
MESSAGES['Rename'] = 'Renommer'
MESSAGES['Move “%(name)s” to the trash? It can be restored from there.'] = "Placer « %(name)s » dans la corbeille ? On peut l'y restaurer."
MESSAGES['Move to the trash'] = 'Placer dans la corbeille'
MESSAGES['The trash is empty.'] = 'La corbeille est vide.'
MESSAGES["Undo this chat's changes"] = 'Annuler les modifications de cette conversation'
MESSAGES['Versions'] = 'Versions'
MESSAGES['by a chat'] = 'par une conversation'
MESSAGES['Make this version the current one? The current one stays in the list.'] = "Faire de cette version l'actuelle ? L'actuelle reste dans la liste."
MESSAGES['Restore this version'] = 'Restaurer cette version'
MESSAGES['current'] = 'actuelle'
MESSAGES['Give %(path)s a level of its own'] = 'Donner à %(path)s un niveau à lui'
MESSAGES['Show what is in %(path)s'] = 'Afficher le contenu de %(path)s'
MESSAGES['Passage: not listed or readable; what is ticked inside is reached by its full path.'] = "Passage : ni listé ni lisible ; ce qui est coché dedans n'est atteint que par son chemin complet."
MESSAGES['As above: %(level)s'] = 'Comme au-dessus : %(level)s'
MESSAGES['Level for %(path)s'] = 'Niveau pour %(path)s'
MESSAGES['Access'] = 'Accès'
MESSAGES['Which rules'] = 'Quelles règles'
MESSAGES['Preset'] = 'Préréglage'
MESSAGES['Ceiling'] = 'Plafond'
MESSAGES["These are this chat's own grants."] = 'Ce sont les autorisations propres à cette conversation.'
MESSAGES["This chat uses its data group's preset. Saving here gives it grants of its own."] = 'Cette conversation utilise le préréglage de son groupe de données. Enregistrer ici lui donne ses propres autorisations.'
MESSAGES['Another path'] = 'Un autre chemin'
MESSAGES['For a path not in the tree above.'] = "Pour un chemin absent de l'arbre ci-dessus."
MESSAGES['Level'] = 'Niveau'
MESSAGES["Use the data group's preset"] = 'Utiliser le préréglage du groupe de données'
MESSAGES['Saving…'] = 'Enregistrement…'
MESSAGES['Not saved: the server could not be reached.'] = 'Non enregistré : le serveur est injoignable.'
MESSAGES['Changed meanwhile'] = 'Modifié entre-temps'
MESSAGES['Save anyway'] = 'Enregistrer quand même'
MESSAGES['Not saved yet'] = 'Pas encore enregistré'
MESSAGES['What it may reach'] = "Ce qu'elle peut atteindre"
MESSAGES['Undo its file changes'] = 'Annuler ses modifications de fichiers'
MESSAGES['Files a chat may reach'] = "Fichiers qu'une conversation peut atteindre"
MESSAGES['The preset is what a new chat in this group may reach until its person changes it; the ceiling is the most any chat in it ever may.'] = "Le préréglage est ce qu'une nouvelle conversation de ce groupe peut atteindre jusqu'à ce que sa personne le change ; le plafond est le maximum qu'une conversation y peut jamais atteindre."
MESSAGES['%(failed)s did not answer (%(reason)s), so %(answered)s answered instead.'] = "%(failed)s n'a pas répondu (%(reason)s), donc %(answered)s a répondu à sa place."
MESSAGES['%(ms)s ms'] = '%(ms)s ms'
MESSAGES['%(name)s: balance read.'] = '%(name)s : solde lu.'
MESSAGES['Add a fallback model'] = 'Ajouter un modèle de secours'
MESSAGES['Add a fallback model…'] = 'Ajouter un modèle de secours…'
MESSAGES['An admin key from the provider, used only to read what the account has spent. Never used for a reply; a reply never fails on it.'] = "Une clé d'administration du fournisseur, utilisée seulement pour lire ce que le compte a dépensé. Jamais utilisée pour une réponse ; une réponse n'échoue jamais à cause d'elle."
MESSAGES['Answering'] = 'Répond'
MESSAGES['Answering with an error'] = 'Répond par une erreur'
MESSAGES['As detected'] = 'Comme détecté'
MESSAGES['As the provider reported it at %(when)s UTC.'] = "Tel que le fournisseur l'a indiqué à %(when)s UTC."
MESSAGES['Balance at the provider'] = 'Solde chez le fournisseur'
MESSAGES['Billing key (optional)'] = 'Clé de facturation (facultative)'
MESSAGES['Check balance'] = 'Consulter le solde'
MESSAGES['Default currency'] = 'Devise par défaut'
MESSAGES['Detect'] = 'Détecter'
MESSAGES['Detected: no'] = 'Détecté : non'
MESSAGES['Detected: yes'] = 'Détecté : oui'
MESSAGES['Fallback models'] = 'Modèles de secours'
MESSAGES['Found:'] = 'Trouvé :'
MESSAGES['Loading a model'] = 'Charge un modèle'
MESSAGES['No'] = 'Non'
MESSAGES['Not checked yet'] = 'Pas encore vérifié'
MESSAGES['Not detected'] = 'Non détecté'
MESSAGES['Not read yet.'] = 'Pas encore lu.'
MESSAGES['Nothing at that address answered like a model server.'] = "Rien à cette adresse n'a répondu comme un serveur de modèles."
MESSAGES['Nothing reported.'] = "Rien d'indiqué."
MESSAGES['OpenAI-compatible (llama.cpp, llama-swap, vLLM, Ollama, LM Studio)'] = 'Compatible OpenAI (llama.cpp, llama-swap, vLLM, Ollama, LM Studio)'
MESSAGES["OpenRouter's answer had no credits in it."] = "La réponse d'OpenRouter ne contenait aucun crédit."
MESSAGES['Spent at the provider, last 30 days'] = 'Dépensé chez le fournisseur, 30 derniers jours'
MESSAGES['The address could not be asked.'] = "L'adresse n'a pas pu être interrogée."
MESSAGES['The endpoint says %(n)s tokens (%(source)s). A number typed here wins over it; empty follows the endpoint.'] = "Le point d'accès indique %(n)s jetons (%(source)s). Un nombre saisi ici l'emporte ; vide suit le point d'accès."
MESSAGES['The key was refused for this.'] = 'La clé a été refusée pour cela.'
MESSAGES['The provider did not answer with a balance.'] = "Le fournisseur n'a pas répondu par un solde."
MESSAGES["The provider's own figure. A reply's cost here is this instance's estimate from the model's prices, or the provider's when it reports one."] = "Le chiffre du fournisseur lui-même. Le coût d'une réponse ici est l'estimation de cette instance d'après les prix du modèle, ou celui du fournisseur quand il l'indique."
MESSAGES['This needs an admin key from the provider (the billing key).'] = "Il faut pour cela une clé d'administration du fournisseur (la clé de facturation)."
MESSAGES['This provider has no balance to read.'] = "Ce fournisseur n'a pas de solde à lire."
MESSAGES['Time to answer the last check'] = 'Temps de réponse de la dernière vérification'
MESSAGES["Tried in order when this model's connection cannot be reached, times out or answers with a server error, before anything of the reply was written — never on Stop or on a refused request. A reply from a fallback says which model answered, and keeps its cost. Only models in the same data group are tried. None listed: a failed reply fails, as it always has."] = "Essayés dans l'ordre quand la connexion de ce modèle est injoignable, expire ou répond par une erreur serveur, avant que quoi que ce soit de la réponse ait été écrit — jamais sur Arrêter ni sur une requête refusée. Une réponse de secours dit quel modèle a répondu et garde son coût. Seuls les modèles du même groupe de données sont essayés. Aucun dans la liste : une réponse échouée échoue, comme toujours."
MESSAGES['Unreachable'] = 'Injoignable'
MESSAGES["What a new connection starts in, and what speech and picture prices are typed in. Each connection has its own currency for its models' prices (Connections). A reply keeps the currency it was priced in."] = "Celle d'une nouvelle connexion au départ, et celle des prix de la voix et des images. Chaque connexion a sa propre devise pour les prix de ses modèles (Connexions). Une réponse garde la devise dans laquelle elle a été tarifée."
MESSAGES["What this connection's model prices are typed in, and what a reply on one of them costs in."] = "Dans quoi les prix des modèles de cette connexion sont saisis, et ce que coûte une réponse sur l'un d'eux."
MESSAGES['What this model can do. <strong>reasoning</strong> shows the thinking block, <strong>vision</strong> lets images be sent, and <strong>tools</strong> is whether a tool list may be sent at all — turn it on for a model that does not support tool calling and every one of its replies fails. <strong>embeddings</strong> is the odd one out: it says this is not a chat model at all, but one that turns text into vectors, and it is what <a href="/admin/extraction">Extraction</a> picks from.'] = 'Ce que ce modèle sait faire. <strong>reasoning</strong> affiche le bloc de réflexion, <strong>vision</strong> permet d\'envoyer des images, et <strong>tools</strong> dit si une liste d\'outils peut être envoyée — activez-le sur un modèle qui ne gère pas les appels d\'outils et chacune de ses réponses échoue. <strong>embeddings</strong> fait exception : il dit que ce n\'est pas un modèle de chat, mais un modèle qui transforme du texte en vecteurs, et c\'est là que choisit <a href="/admin/extraction">Extraction</a>.'
MESSAGES['Where the endpoint says (llama.cpp, Ollama, LM Studio, OpenRouter and others do), it is filled in on every refresh; what you choose here always wins.'] = "Là où le point d'accès le dit (llama.cpp, Ollama, LM Studio, OpenRouter et d'autres le font), c'est rempli à chaque actualisation ; ce que vous choisissez ici l'emporte toujours."
MESSAGES["With or without the trailing <code>/v1</code> — both are accepted. Empty takes the type's own address."] = "Avec ou sans le <code>/v1</code> final — les deux sont acceptés. Vide prend l'adresse propre au type."
MESSAGES['Yes'] = 'Oui'
MESSAGES['loading %(model)s'] = 'charge %(model)s'
MESSAGES['Invites'] = 'Invitations'
MESSAGES['The search index'] = "L'index de recherche"
MESSAGES['Files and chats are indexed as they change. A rebuild reads everything again — after changing the embedding model, or when a search misses something it should find.'] = "Les fichiers et conversations sont indexés au fil de leurs changements. Une reconstruction relit tout — après un changement de modèle d'embeddings, ou quand une recherche manque ce qu'elle devrait trouver."
MESSAGES['Waiting'] = 'En attente'
MESSAGES['Failed'] = 'Échecs'
MESSAGES['Pieces'] = 'Morceaux'
MESSAGES['With a vector'] = 'Avec vecteur'
MESSAGES['The indexer is running.'] = "L'indexeur tourne."
MESSAGES['The indexer is not running.'] = "L'indexeur ne tourne pas."
MESSAGES['Search by meaning is not available on this server (sqlite-vec is not installed); keywords still work.'] = "La recherche par le sens n'est pas disponible sur ce serveur (sqlite-vec n'est pas installé) ; les mots-clés fonctionnent toujours."
MESSAGES['Last error: %(error)s'] = 'Dernière erreur : %(error)s'
MESSAGES['The index could not be read.'] = "L'index n'a pas pu être lu."
MESSAGES['Rebuild the index'] = "Reconstruire l'index"
MESSAGES['Logo'] = 'Logo'
MESSAGES["Shown where the instance's name is: the sidebar, the sign-in page, the empty pages. A PNG, JPEG or WebP of at most 512 KB, square looks best. The themes stay as they are."] = "Affiché là où se trouve le nom de l'instance : la barre latérale, la page de connexion, les pages vides. Un PNG, JPEG ou WebP de 512 Ko au plus, carré de préférence. Les thèmes restent inchangés."
MESSAGES['The current logo'] = 'Le logo actuel'
MESSAGES['Logo image'] = 'Image du logo'
MESSAGES['Use the LLeMbas mark'] = 'Utiliser la marque LLeMbas'
MESSAGES['Python in the browser'] = 'Python dans le navigateur'
MESSAGES['Offer the python tool in chats'] = "Proposer l'outil python dans les conversations"
MESSAGES["Code runs in the person's own browser (Pyodide), never on this server, with only the files the chat hands it, and only while a page of that chat is open."] = "Le code s'exécute dans le navigateur de la personne (Pyodide), jamais sur ce serveur, avec seulement les fichiers que la conversation lui confie, et seulement tant qu'une page de cette conversation est ouverte."
MESSAGES['Notifications when LLeMbas is closed'] = 'Notifications quand LLeMbas est fermé'
MESSAGES['Allow Web Push'] = 'Autoriser Web Push'
MESSAGES["A browser's push goes through its maker's relay — Google's, Mozilla's or Apple's — so they learn that this server sent something, and when. What is sent says only that something is waiting, never what. Off, people still get notified while a LLeMbas page is open, and the apps are not affected."] = "Le push d'un navigateur passe par le relais de son éditeur — Google, Mozilla ou Apple —, qui apprend ainsi que ce serveur a envoyé quelque chose, et quand. Ce qui est envoyé dit seulement que quelque chose attend, jamais quoi. Désactivé, les personnes sont toujours averties tant qu'une page LLeMbas est ouverte, et les applications ne sont pas concernées."
MESSAGES['Nobody can sign up here on their own. Send a person an invite link: it works once, and stops working when it expires or is revoked.'] = "Personne ne peut s'inscrire ici seul. Envoyez un lien d'invitation : il fonctionne une fois, et plus du tout quand il expire ou est révoqué."
MESSAGES['The invite link'] = "Le lien d'invitation"
MESSAGES['Copy it now: it is not shown again. Send it to the person it is for.'] = 'Copiez-le maintenant : il ne sera plus affiché. Envoyez-le à la personne à qui il est destiné.'
MESSAGES['Copy'] = 'Copier'
MESSAGES['New invite'] = 'Nouvelle invitation'
MESSAGES['For one address (optional)'] = 'Pour une adresse (facultatif)'
MESSAGES['Then only that address can use it.'] = "Alors seule cette adresse pourra l'utiliser."
MESSAGES['Joins as'] = 'Rejoint en tant que'
MESSAGES['Organisation administrator'] = "Administrateur de l'organisation"
MESSAGES['An organisation administrator manages its folders and people, not the instance.'] = "Un administrateur de l'organisation gère ses dossiers et ses personnes, pas l'instance."
MESSAGES['Expires after'] = 'Expire après'
MESSAGES['1 day'] = '1 jour'
MESSAGES['%(n)s days'] = '%(n)s jours'
MESSAGES['Make the link'] = 'Créer le lien'
MESSAGES['Waiting to be used'] = "En attente d'utilisation"
MESSAGES['Anyone with the link'] = 'Toute personne ayant le lien'
MESSAGES['Revoke this invite? Its link stops working at once.'] = 'Révoquer cette invitation ? Son lien cesse aussitôt de fonctionner.'
MESSAGES['Join %(name)s'] = 'Rejoindre %(name)s'
MESSAGES['You are invited to %(org)s.'] = 'Vous êtes invité à %(org)s.'
MESSAGES['Create my account'] = 'Créer mon compte'
MESSAGES['Step 2 of 3: what this place is called. Next, a connection to your models.'] = 'Étape 2 sur 3 : le nom de ce lieu. Ensuite, une connexion à vos modèles.'
MESSAGES['Organisation'] = 'Organisation'
MESSAGES['Your team, your company, or your own name. People you invite join it.'] = 'Votre équipe, votre entreprise ou votre propre nom. Les personnes que vous invitez la rejoignent.'
MESSAGES['What a device asked to sign in here is told it is signing in to. Empty is LLeMbas.'] = "Ce qu'on indique à un appareil qui se connecte ici. Vide, c'est LLeMbas."
MESSAGES['Next: a connection'] = 'Suite : une connexion'
MESSAGES['Skip for now'] = "Passer pour l'instant"
MESSAGES['Memory import'] = 'Import de la mémoire'
MESSAGES['Back to Memory'] = 'Retour à Mémoire'
MESSAGES['Imported'] = 'Importés'
MESSAGES['Nothing.'] = 'Rien.'
MESSAGES['Left out'] = 'Laissés de côté'
MESSAGES['Export, import, forget'] = 'Exporter, importer, oublier'
MESSAGES['Export'] = 'Exporter'
MESSAGES['Every data group'] = 'Tous les groupes de données'
MESSAGES['A file you can import here or on another LLeMbas.'] = 'Un fichier à importer ici ou sur un autre LLeMbas.'
MESSAGES['Import'] = 'Importer'
MESSAGES['Into which data group'] = 'Dans quel groupe de données'
MESSAGES['The group of the same name'] = 'Le groupe du même nom'
MESSAGES['A memory export from LLeMbas 1.7 or later. What cannot be taken is listed, with the reason.'] = 'Un export de mémoire de LLeMbas 1.7 ou plus récent. Ce qui ne peut être repris est listé, avec la raison.'
MESSAGES['Forget every memory in this data group? This cannot be undone; export first if you may want them.'] = "Oublier tous les souvenirs de ce groupe de données ? C'est irréversible ; exportez d'abord si vous pourriez les vouloir."
MESSAGES['Forget all'] = 'Tout oublier'
MESSAGES['Every memory in that data group, at once.'] = "Tous les souvenirs de ce groupe de données, d'un coup."
MESSAGES['The logo can be at most 512 KB.'] = 'Le logo peut faire au plus 512 Ko.'
MESSAGES['The logo must be a PNG, JPEG or WebP image.'] = 'Le logo doit être une image PNG, JPEG ou WebP.'
MESSAGES['Logo saved.'] = 'Logo enregistré.'
MESSAGES['The LLeMbas mark is back.'] = 'La marque LLeMbas est de retour.'
MESSAGES['The index is being rebuilt.'] = "L'index est en cours de reconstruction."
MESSAGES['This invite link is not valid.'] = "Ce lien d'invitation n'est pas valide."
MESSAGES['This invite has already been used.'] = 'Cette invitation a déjà été utilisée.'
MESSAGES['This invite has expired.'] = 'Cette invitation a expiré.'
MESSAGES['This invite is for another email address.'] = 'Cette invitation est destinée à une autre adresse e-mail.'
MESSAGES['Only an administrator can invite.'] = 'Seul un administrateur peut inviter.'
MESSAGES['That invite is not there any more.'] = "Cette invitation n'existe plus."
MESSAGES['Invite revoked.'] = 'Invitation révoquée.'
MESSAGES['That data group is not one of yours.'] = "Ce groupe de données n'est pas le vôtre."
MESSAGES['Forgotten.'] = 'Oublié.'
MESSAGES['There was nothing to forget.'] = "Il n'y avait rien à oublier."
MESSAGES['Settings'] = 'Paramètres'
MESSAGES['Python is not switched on here.'] = "Python n'est pas activé ici."
MESSAGES['That file is too large to be a memory export.'] = 'Ce fichier est trop volumineux pour être un export de mémoire.'
MESSAGES['That file is not an export: it is not JSON.'] = "Ce fichier n'est pas un export : ce n'est pas du JSON."
MESSAGES['That file is not a LLeMbas export.'] = "Ce fichier n'est pas un export LLeMbas."
MESSAGES['That export is format version %(theirs)s; this server reads version %(ours)s.'] = 'Cet export est au format version %(theirs)s ; ce serveur lit la version %(ours)s.'
MESSAGES["That is not a memory export; an administrator's export is imported elsewhere."] = "Ce n'est pas un export de mémoire ; l'export d'un administrateur s'importe ailleurs."
MESSAGES['That export has no items.'] = 'Cet export ne contient aucun élément.'
MESSAGES['not an item'] = 'pas un élément'
MESSAGES['not a memory (%(type)s)'] = 'pas un souvenir (%(type)s)'
MESSAGES['already remembered'] = 'déjà retenu'
MESSAGES['Go to'] = 'Aller à'
MESSAGES['Go to a chat, a file, a model or a setting…'] = 'Aller à une conversation, un fichier, un modèle ou un paramètre…'
MESSAGES['Commands…'] = 'Commandes…'
MESSAGES['Something new is waiting for you.'] = 'Quelque chose de nouveau vous attend.'

# --- Import from 1.x and backups (2.0) ---
MESSAGES['%(count)s memories were left in the 1.x database; they come across only when asked for, into the account with the same email address.'] = '%(count)s souvenirs sont restés dans la base 1.x ; ils ne sont repris que sur demande, dans le compte qui a la même adresse e-mail.'
MESSAGES['%(count)s values'] = '%(count)s valeurs'
MESSAGES['%(field)s did not open with the passphrase'] = "%(field)s ne s'est pas ouvert avec la phrase secrète"
MESSAGES['%(field)s was left out of the file (%(why)s)'] = '%(field)s manque dans le fichier (%(why)s)'
MESSAGES['%(n)s notes, reports, skills and documents'] = '%(n)s notes, rapports, compétences et documents'
MESSAGES['%(name)s in the backup does not match its manifest.'] = '%(name)s dans la sauvegarde ne correspond pas à son manifeste.'
MESSAGES['%(name)s in the backup failed its integrity check.'] = "%(name)s dans la sauvegarde a échoué au contrôle d'intégrité."
MESSAGES['%(path)s belongs to someone else; the import cannot write there.'] = "%(path)s appartient à quelqu'un d'autre ; l'import ne peut pas y écrire."
MESSAGES['%d %B %Y, %H:%M UTC'] = '%d %B %Y, %H:%M UTC'
MESSAGES['2.0 has no credits'] = "2.0 n'a pas de crédits"
MESSAGES['A backup from the list'] = 'Une sauvegarde de la liste'
MESSAGES["A backup is one file: both databases, the uploaded files, and a manifest with every file's size and checksum. Taken while the instance runs, without stopping anything."] = "Une sauvegarde est un seul fichier : les deux bases, les fichiers envoyés et un manifeste avec la taille et la somme de contrôle de chaque fichier. Faite pendant que l'instance tourne, sans rien arrêter."
MESSAGES['A restore is waiting: the backup of %(when)s (LLeMbas %(version)s). It is put in place when the service restarts; the data it replaces is kept in a pre-restore folder.'] = "Une restauration attend : la sauvegarde du %(when)s (LLeMbas %(version)s). Elle est mise en place au redémarrage du service ; les données qu'elle remplace sont gardées dans un dossier pre-restore."
MESSAGES['Also bring memories across'] = 'Reprendre aussi les souvenirs'
MESSAGES["An administrator's export; a memory export is imported under Settings → Memory."] = "Un export d'administration ; un export de mémoire s'importe dans Paramètres → Mémoire."
MESSAGES['And the newest of each of the last this many weeks. Both 0 keeps every backup.'] = 'Et la plus récente de chacune des dernières semaines, autant que ce nombre. Les deux à 0 gardent toutes les sauvegardes.'
MESSAGES['Back to Import'] = "Retour à l'import"
MESSAGES['Back up every day'] = 'Sauvegarder chaque jour'
MESSAGES['Back up now'] = 'Sauvegarder maintenant'
MESSAGES['Backed up: %(name)s'] = 'Sauvegardé : %(name)s'
MESSAGES['Backups'] = 'Sauvegardes'
MESSAGES['Backups go to <code>%(dir)s</code> (set by <code>LEMBAS_BACKUP_DIR</code>).'] = 'Les sauvegardes vont dans <code>%(dir)s</code> (défini par <code>LEMBAS_BACKUP_DIR</code>).'
MESSAGES['Cancel the restore'] = 'Annuler la restauration'
MESSAGES["Chats, attachments, connections and models are not imported from the 1.x database. Connections and models come from an administrator's export file."] = "Les conversations, pièces jointes, connexions et modèles ne sont pas importés de la base 1.x. Les connexions et modèles viennent d'un fichier d'export d'administration."
MESSAGES['Check and stage'] = 'Vérifier et préparer'
MESSAGES['Choose a backup, or upload one.'] = 'Choisissez une sauvegarde, ou envoyez-en une.'
MESSAGES['Custom tool'] = 'Outil personnalisé'
MESSAGES['Days to keep'] = 'Jours à garder'
MESSAGES['Delete this backup? It cannot be brought back.'] = 'Supprimer cette sauvegarde ? Elle ne pourra pas être récupérée.'
MESSAGES['Deleted.'] = 'Supprimé.'
MESSAGES['Document'] = 'Document'
MESSAGES['Every 1.x account, a folder each'] = 'Chaque compte 1.x, chacun dans son dossier'
MESSAGES['Export file'] = "Fichier d'export"
MESSAGES['From an export file'] = "Depuis un fichier d'export"
MESSAGES['From the 1.x database'] = 'Depuis la base 1.x'
MESSAGES['Image workflow'] = "Flux d'images"
MESSAGES['Import the file'] = 'Importer le fichier'
MESSAGES['Import the library'] = 'Importer la bibliothèque'
MESSAGES['Imported skills are files, not live skills yet: move one into <code>/skills/</code> or your own <code>skills/</code> folder to use it.'] = "Les compétences importées sont encore des fichiers, pas des compétences actives : déplacez-en une dans <code>/skills/</code> ou dans votre propre dossier <code>skills/</code> pour l'utiliser."
MESSAGES["In the server's time."] = "À l'heure du serveur."
MESSAGES['Into the 2.0 account with the same email address only, as memories rather than files.'] = 'Seulement dans le compte 2.0 qui a la même adresse e-mail, comme souvenirs et non comme fichiers.'
MESSAGES['It failed: %(error)s'] = 'Échec : %(error)s'
MESSAGES['Its passphrase (optional)'] = 'Sa phrase secrète (facultatif)'
MESSAGES['Key'] = 'Clé'
MESSAGES['Keys to enter again'] = 'Clés à saisir de nouveau'
MESSAGES['LLeMbas 2.0 started on a new database. What you want to keep from 1.x comes across here, by hand: the library from the old database, and the connections, models and services from an export file made on 1.7.'] = "LLeMbas 2.0 a démarré sur une nouvelle base. Ce que vous voulez garder de 1.x passe ici, à la main : la bibliothèque de l'ancienne base, et les connexions, modèles et services d'un fichier d'export fait sur 1.7."
MESSAGES['Last run: %(day)s.'] = 'Dernière fois : %(day)s.'
MESSAGES['MCP server'] = 'Serveur MCP'
MESSAGES['None yet.'] = "Aucune pour l'instant."
MESSAGES['None: upload one instead'] = 'Aucune : en envoyer une'
MESSAGES['Note'] = 'Note'
MESSAGES['Notes, reports, skills and knowledge from <code>lembas.db.old</code> become files in the home folder of the person you choose, under <code>Imported/</code>, private to them. The old file is only read. Running it again skips what is already there.'] = "Les notes, rapports, compétences et connaissances de <code>lembas.db.old</code> deviennent des fichiers dans le dossier personnel de la personne choisie, sous <code>Imported/</code>, privés pour elle. L'ancien fichier est seulement lu. Relancer saute ce qui est déjà là."
MESSAGES['Only the library of (optional)'] = 'Seulement la bibliothèque de (facultatif)'
MESSAGES['Or a backup file'] = 'Ou un fichier de sauvegarde'
MESSAGES['Passphrase'] = 'Phrase secrète'
MESSAGES['Passphrase for the secret key'] = 'Phrase secrète pour la clé secrète'
MESSAGES['Passphrase for the secret key (optional)'] = 'Phrase secrète pour la clé secrète (facultatif)'
MESSAGES['Report'] = 'Rapport'
MESSAGES['Schedule'] = 'Planification'
MESSAGES['Scheduled backups carry the secret key under this passphrase. Empty leaves it out. Keep the passphrase somewhere other than this server.'] = 'Les sauvegardes planifiées contiennent la clé secrète sous cette phrase secrète. Vide, elle est laissée de côté. Gardez la phrase secrète ailleurs que sur ce serveur.'
MESSAGES['Skill'] = 'Compétence'
MESSAGES['Stage this backup? At the next restart it replaces everything here.'] = 'Préparer cette sauvegarde ? Au prochain redémarrage, elle remplace tout ici.'
MESSAGES['That account is not here.'] = "Ce compte n'est pas ici."
MESSAGES['That backup is format version %(theirs)s; this server reads version %(ours)s.'] = 'Cette sauvegarde est au format version %(theirs)s ; ce serveur lit la version %(ours)s.'
MESSAGES['That backup is from LLeMbas %(theirs)s; only a backup from %(major)s.x can be restored here.'] = 'Cette sauvegarde vient de LLeMbas %(theirs)s ; seule une sauvegarde de %(major)s.x peut être restaurée ici.'
MESSAGES['That backup is not there any more.'] = "Cette sauvegarde n'est plus là."
MESSAGES['That file carries no encrypted keys.'] = 'Ce fichier ne contient aucune clé chiffrée.'
MESSAGES['That file is not a LLeMbas 1.x database.'] = "Ce fichier n'est pas une base LLeMbas 1.x."
MESSAGES['That file is not a LLeMbas backup.'] = "Ce fichier n'est pas une sauvegarde LLeMbas."
MESSAGES["That file is too large to be an administrator's export."] = "Ce fichier est trop gros pour un export d'administration."
MESSAGES["That is not an administrator's export; memories are imported under Settings."] = "Ce n'est pas un export d'administration ; les souvenirs s'importent dans Paramètres."
MESSAGES['The 1.x database could not be read: %(error)s'] = "La base 1.x n'a pas pu être lue : %(error)s"
MESSAGES['The 1.x database has no account %(email)s.'] = "La base 1.x n'a pas de compte %(email)s."
MESSAGES["The backup carries its secret key, but no passphrase was given: stored keys will open only if this instance's secret key is the one the backup was taken under."] = "La sauvegarde contient sa clé secrète, mais aucune phrase secrète n'a été donnée : les clés enregistrées ne s'ouvriront que si cette instance a la même clé secrète que celle de la sauvegarde."
MESSAGES["The backup does not carry its secret key: stored keys will open only if this instance's secret key is the one the backup was taken under."] = "La sauvegarde ne contient pas sa clé secrète : les clés enregistrées ne s'ouvriront que si cette instance a la même clé secrète que celle de la sauvegarde."
MESSAGES['The backup failed: %(error)s'] = 'La sauvegarde a échoué : %(error)s'
MESSAGES['The backup has no database in it.'] = 'La sauvegarde ne contient aucune base.'
MESSAGES['The backup holds a file its manifest does not name: %(name)s'] = 'La sauvegarde contient un fichier que son manifeste ne nomme pas : %(name)s'
MESSAGES['The backup is checked and staged. It is put in place when the service restarts.'] = 'La sauvegarde est vérifiée et préparée. Elle est mise en place au redémarrage du service.'
MESSAGES["The backup is checked first: its manifest, every file's checksum, both databases' integrity, and that it is from this major version. Then it waits until the service restarts, and the data it replaces is moved aside, not deleted."] = "La sauvegarde est d'abord vérifiée : son manifeste, la somme de contrôle de chaque fichier, l'intégrité des deux bases, et qu'elle vient de cette version majeure. Puis elle attend le redémarrage du service, et les données qu'elle remplace sont mises de côté, pas supprimées."
MESSAGES['The backup is missing files its manifest names: %(names)s'] = 'Il manque à la sauvegarde des fichiers que son manifeste nomme : %(names)s'
MESSAGES["The backup's manifest is damaged."] = 'Le manifeste de la sauvegarde est endommagé.'
MESSAGES['The database in the backup is not a 2.x database.'] = "La base de la sauvegarde n'est pas une base 2.x."
MESSAGES['The file 1.7 writes under Admin → Updates → Export the configuration: connections and their models, data groups, speech, web search, image generation, custom tools and MCP servers. Anything 2.0 has no place for is listed, with the reason.'] = "Le fichier que 1.7 écrit dans Administration → Mises à jour → Exporter la configuration : connexions et leurs modèles, groupes de données, parole, recherche web, génération d'images, outils personnalisés et serveurs MCP. Ce qui n'a pas de place dans 2.0 est listé, avec la raison."
MESSAGES['The newest backup of each of the last this many days.'] = 'La sauvegarde la plus récente de chacun des derniers jours, autant que ce nombre.'
MESSAGES["The one chosen at export, if the file's keys were encrypted. Without one, the keys were left out and are listed to be entered again."] = "Celle choisie à l'export, si les clés du fichier ont été chiffrées. Sans elle, les clés ont été laissées de côté et sont listées pour être saisies de nouveau."
MESSAGES['The staged restore is cancelled.'] = 'La restauration préparée est annulée.'
MESSAGES['The time must be HH:MM, for example 03:00.'] = "L'heure doit être au format HH:MM, par exemple 03:00."
MESSAGES['There is no 1.x database here (lembas.db.old) to import from.'] = "Il n'y a pas ici de base 1.x (lembas.db.old) à importer."
MESSAGES['There is no <code>lembas.db.old</code> in the data directory. The update to 2.0 leaves the 1.x database there under that name; a new installation has none.'] = "Il n'y a pas de <code>lembas.db.old</code> dans le dossier des données. La mise à jour vers 2.0 y laisse la base 1.x sous ce nom ; une nouvelle installation n'en a pas."
MESSAGES["They go into this person's organisation, and only this person can see them until they share them."] = "Ils vont dans l'organisation de cette personne, et elle seule les voit jusqu'à ce qu'elle les partage."
MESSAGES['This backup is zstd-compressed and the zstandard module is not installed here.'] = "Cette sauvegarde est compressée avec zstd et le module zstandard n'est pas installé ici."
MESSAGES["This file's keys are encrypted: enter the passphrase it was exported with."] = "Les clés de ce fichier sont chiffrées : saisissez la phrase secrète utilisée à l'export."
MESSAGES['This instance runs on a temporary secret key, so no backup carries one.'] = "Cette instance tourne avec une clé secrète temporaire, aucune sauvegarde n'en contient donc."
MESSAGES['Weeks to keep'] = 'Semaines à garder'
MESSAGES["When the backup carries its secret key, the stored keys are re-encrypted for this instance. Without it, they open only if this instance's secret key is the one the backup was taken under."] = "Quand la sauvegarde contient sa clé secrète, les clés enregistrées sont rechiffrées pour cette instance. Sans elle, elles ne s'ouvrent que si cette instance a la même clé secrète que celle de la sauvegarde."
MESSAGES['Whose files they become'] = 'À qui reviennent les fichiers'
MESSAGES["With more than one account, each one's files go into a folder named after it."] = 'Avec plusieurs comptes, les fichiers de chacun vont dans un dossier à son nom.'
MESSAGES["With one, the secret key goes into the backup, encrypted, and a restore on another machine can read the stored keys. Empty uses the schedule's passphrase, if one is set."] = "Avec elle, la clé secrète entre chiffrée dans la sauvegarde, et une restauration sur une autre machine peut lire les clés enregistrées. Vide utilise la phrase secrète de la planification, s'il y en a une."
MESSAGES['Worth knowing'] = 'Bon à savoir'
MESSAGES['Wrong passphrase for the secret key in this backup.'] = 'Mauvaise phrase secrète pour la clé secrète de cette sauvegarde.'
MESSAGES["Wrong passphrase, or the file's encryption is damaged."] = 'Mauvaise phrase secrète, ou le chiffrement du fichier est endommagé.'
MESSAGES['a connection with the provider name %(provider)s is already here'] = 'une connexion avec le nom de fournisseur %(provider)s est déjà là'
MESSAGES['a data group of that name is already here'] = 'un groupe de données de ce nom est déjà là'
MESSAGES['already here'] = 'déjà là'
MESSAGES['already imported'] = 'déjà importé'
MESSAGES['as %(type)s'] = 'en tant que %(type)s'
MESSAGES['capabilities as set by hand'] = 'capacités réglées à la main'
MESSAGES['it could not be saved: %(error)s'] = "n'a pas pu être enregistré : %(error)s"
MESSAGES['it failed in 1.x'] = 'a échoué en 1.x'
MESSAGES['it has no model id'] = "pas d'identifiant de modèle"
MESSAGES['it has no name'] = 'pas de nom'
MESSAGES['it has no name or no http(s) address'] = "pas de nom ou pas d'adresse http(s)"
MESSAGES['its connection was not imported'] = "sa connexion n'a pas été importée"
MESSAGES["its name cannot be a skill's name"] = "son nom ne peut pas être celui d'une compétence"
MESSAGES['its prices were credits, which 2.0 does not have'] = "ses prix étaient en crédits, que 2.0 n'a pas"
MESSAGES['neither the original file nor any extracted text is left'] = "ni le fichier d'origine ni aucun texte extrait ne reste"
MESSAGES['no account with that email address here (%(count)s memories)'] = 'aucun compte avec cette adresse e-mail ici (%(count)s souvenirs)'
MESSAGES['no place here for: %(keys)s'] = 'pas de place ici pour : %(keys)s'
MESSAGES['not a server this release can use'] = 'pas un serveur que cette version peut utiliser'
MESSAGES['not a tool this release can use'] = 'pas un outil que cette version peut utiliser'
MESSAGES['not a workflow this release can use'] = 'pas un flux que cette version peut utiliser'
MESSAGES["the default group is this instance's own"] = 'le groupe par défaut est celui de cette instance'
MESSAGES['this release does not know what that is'] = "cette version ne sait pas ce que c'est"
MESSAGES['this release has no such settings'] = "cette version n'a pas de tels paramètres"
MESSAGES['unknown kind %(kind)s'] = 'type inconnu %(kind)s'
MESSAGES['user groups not here: %(names)s'] = "groupes d'utilisateurs absents ici : %(names)s"
MESSAGES['with %(count)s earlier versions'] = 'avec %(count)s versions antérieures'
# --- 2.0: files, memory and money in place of the library and credits ---------
MESSAGES["Its models read only this group's memories, and a chat started on one of them stays in it. Moving a connection does not move any data: it starts reading the other group."] = "Ses modèles ne lisent que les souvenirs de ce groupe, et une conversation commencée sur l'un d'eux y reste. Déplacer une connexion ne déplace aucune donnée : elle se met à lire l'autre groupe."
MESSAGES["A subagent cannot ask anybody anything, so nothing in its chat can stop for approval. It therefore gets only what this chat could already do <em>without</em> asking: it reads and searches files and the web, and the general kind writes what the chat may write. It cannot send subagents of its own; it can message the main agent, and be messaged, while it works. <strong>%(mode)s</strong> is not inherited: a subagent's task text can have come from a page it read."] = "Un sous-agent ne peut rien demander à personne, donc rien dans sa discussion ne peut s'arrêter pour une approbation. Il n'obtient donc que ce que cette discussion pouvait déjà faire <em>sans</em> demander : il lit et cherche dans les fichiers et sur le web, et la sorte general écrit ce que la discussion peut écrire. Il ne peut pas envoyer de sous-agents à son tour ; il peut écrire à l'agent principal, et en recevoir des messages, pendant qu'il travaille. <strong>%(mode)s</strong> n'est pas hérité : le texte de la tâche d'un sous-agent peut venir d'une page qu'il a lue."
MESSAGES["A data group keeps one provider's models away from the data another provider's models have been given. Every connection is in one group. Its models read only that group's memories and personalities, and a chat stays in the group it was started in."] = "Un groupe de données tient les modèles d'un fournisseur à l'écart des données confiées aux modèles d'un autre. Chaque connexion appartient à un groupe. Ses modèles ne lisent que les souvenirs et personnalités de ce groupe, et une conversation reste dans le groupe où elle a commencé."
MESSAGES['Prices'] = 'Prix'
MESSAGES['API only switches off chats, agent chats, scheduled tasks and the MCP server; the API, device sign-in, Settings and Admin keep working.'] = "API seule désactive les conversations, les conversations d'agent, les tâches planifiées et le serveur MCP ; l'API, la connexion des appareils, les Paramètres et l'Administration continuent de fonctionner."
MESSAGES['Several tools can be called in one round, so this is not a count of tools. Leave room for at least two: <code>search</code> finds a passage and <code>read</code> reads the file around it, so a ceiling of one leaves files searchable and not readable. <code>0</code> means no ceiling, which is how an agent chat already works — those are bounded under <a href="/admin/agents">Agents</a> by time and tokens instead.'] = 'Plusieurs outils peuvent être appelés en un seul tour, donc ce n\'est pas un nombre d\'outils. Laissez de la place pour au moins deux : <code>search</code> trouve un passage et <code>read</code> lit le fichier qui l\'entoure, si bien qu\'un plafond de un laisse les fichiers consultables par recherche mais illisibles. <code>0</code> signifie aucun plafond, ce qui est déjà le fonctionnement d\'une conversation d\'agent — celles-ci sont bornées sous <a href="/admin/agents">Agents</a> par le temps et les jetons.'
MESSAGES['A temporary chat is not listed in the sidebar, may read files and memories but cannot change anything — no files, memories, skills or schedules — and is deleted when its time is up. Keep this chat turns one into an ordinary chat.'] = "Une conversation temporaire n'apparaît pas dans la barre latérale, peut lire les fichiers et les souvenirs mais ne peut rien modifier — ni fichiers, ni souvenirs, ni compétences, ni planifications — et est supprimée quand son temps est écoulé. « Garder cette conversation » en fait une conversation ordinaire."
MESSAGES['%d %B %Y'] = '%-d %B %Y'
MESSAGES["What a reply on this model costs, in %(currency)s. Per million tokens, except per reply. Each reply's cost is worked out when it is written and kept with it, so a new price does not change old replies. Leave everything empty to make it free — a local model, say."] = 'Ce que coûte une réponse de ce modèle, en %(currency)s. Par million de tokens, sauf par réponse. Le coût de chaque réponse est calculé quand elle est écrite et conservé avec elle, donc un nouveau prix ne change pas les anciennes réponses. Laissez tout vide pour le rendre gratuit — un modèle local, par exemple.'
MESSAGES['Delete %(email)s? Their chats and folders go with them.'] = 'Supprimer %(email)s ? Ses conversations et dossiers disparaissent avec le compte.'
MESSAGES['Their chats and folders go too.'] = 'Ses conversations et dossiers disparaissent aussi.'
MESSAGES['Tools, skills, prompt, sampling'] = 'Outils, compétences, prompt, échantillonnage'
MESSAGES['Not listed in the sidebar. It may read your files but saves nothing, and is deleted %(after)s.'] = "Absente de la barre latérale. Elle peut lire vos fichiers mais n'enregistre rien, et elle est supprimée %(after)s."
MESSAGES['This instance serves the API only; chats and scheduled tasks are switched off.'] = "Cette instance ne sert que l'API ; les conversations et les tâches planifiées sont désactivées."
MESSAGES['Short facts, shown to every model you talk to on every turn — so they are few and short on purpose. Anything longer belongs in a file. Nothing here is shared with anyone else, ever.'] = "De courts faits, montrés à chaque modèle avec qui vous parlez, à chaque tour — ils sont donc peu nombreux et courts exprès. Tout ce qui est plus long a sa place dans un fichier. Rien ici n'est jamais partagé avec personne."
MESSAGES['The LLeMbas CLI on your machines, signed in as you. Each uses your models, your memory and your usage, and an agent chat here runs on one of them — under its own limits — while it is linked.'] = "La LLeMbas CLI sur vos machines, connectée à votre nom. Chacune utilise vos modèles, votre mémoire et votre consommation, et une conversation d'agent ici s'exécute sur l'une d'elles — selon ses propres limites — tant qu'elle est reliée."
MESSAGES["A model reads only the memories of the data group its connection is in, and a chat stays in the group it was started in. Two providers in different groups never see each other's."] = "Un modèle ne lit que les souvenirs du groupe de données où se trouve sa connexion, et une conversation reste dans le groupe où elle a commencé. Deux fournisseurs dans des groupes différents ne voient jamais les données l'un de l'autre."
MESSAGES['Both of the above, and your schedules. Kept: your account, password, settings, groups, usage, and your files, which you delete from the file tree.'] = "Les deux ci-dessus, plus vos planifications. Conservés : votre compte, votre mot de passe, vos paramètres, vos groupes, votre consommation et vos fichiers, que vous supprimez depuis l'arborescence des fichiers."
MESSAGES['Read and write your memory'] = 'Lire et écrire votre mémoire'
MESSAGES['Keep memories and skills of their own.'] = 'Conserver leurs propres souvenirs et compétences.'
MESSAGES['Keep memories and skills of your own.'] = 'Conserver vos propres souvenirs et compétences.'
MESSAGES['Working with files'] = 'Travail sur les fichiers'
MESSAGES['Running Python'] = 'Exécution de Python'
MESSAGES['Recalling earlier results'] = 'Rappel de résultats précédents'
# --- Pyodide by download, apps beside devices (2.0) ---
MESSAGES['Pyodide %(version)s'] = 'Pyodide %(version)s'
MESSAGES['Downloading Pyodide'] = 'Téléchargement de Pyodide'
MESSAGES['Downloading: %(done)s of %(total)s'] = 'Téléchargement : %(done)s sur %(total)s'
MESSAGES['On this server: %(count)s files, %(size)s, each checked against its pinned SHA-256.'] = 'Sur ce serveur : %(count)s fichiers, %(size)s, chacun vérifié par rapport à son SHA-256 épinglé.'
MESSAGES["Not on this server. Downloading fetches %(count)s files (%(size)s) once, from the Pyodide release's own address, and refuses them unless each matches the SHA-256 pinned in this version of LLeMbas. Nothing is loaded from anywhere else afterwards."] = "Pas sur ce serveur. Le téléchargement récupère %(count)s fichiers (%(size)s) une seule fois, depuis l'adresse propre de la version de Pyodide, et les refuse si l'un d'eux ne correspond pas au SHA-256 épinglé dans cette version de LLeMbas. Rien n'est chargé d'ailleurs ensuite."
MESSAGES['The last download was refused: %(why)s'] = 'Le dernier téléchargement a été refusé : %(why)s'
MESSAGES['Remove Pyodide?'] = 'Retirer Pyodide ?'
MESSAGES['The python tool is switched off, and its files are deleted from this server. It can be downloaded again.'] = "L'outil python est désactivé et ses fichiers sont supprimés de ce serveur. Il peut être téléchargé à nouveau."
MESSAGES['Download Pyodide'] = 'Télécharger Pyodide'
MESSAGES['Pyodide is not on this server yet, so there is nothing to switch on.'] = "Pyodide n'est pas encore sur ce serveur, il n'y a donc rien à activer."
MESSAGES['app'] = 'application'
MESSAGES['Its agent may'] = 'Son agent peut'
MESSAGES['Apps'] = 'Applications'
MESSAGES['Sign this app out?'] = 'Déconnecter cette application ?'
MESSAGES['Pyodide is already on this server.'] = 'Pyodide est déjà sur ce serveur.'
MESSAGES['Downloading Pyodide.'] = 'Téléchargement de Pyodide en cours.'
MESSAGES['There is no Pyodide on this server to remove.'] = "Il n'y a pas de Pyodide à retirer sur ce serveur."
MESSAGES['Pyodide removed, and the python tool switched off.'] = "Pyodide retiré, et l'outil python désactivé."
MESSAGES['The download was answered with %(status)s.'] = 'Le téléchargement a reçu la réponse %(status)s.'
MESSAGES['%(name)s is larger than its pinned size.'] = '%(name)s est plus grand que sa taille épinglée.'
MESSAGES['%(name)s is not its pinned size.'] = "%(name)s n'a pas sa taille épinglée."
MESSAGES['%(name)s does not match its pinned SHA-256.'] = '%(name)s ne correspond pas à son SHA-256 épinglé.'
MESSAGES['The download failed: %(why)s'] = 'Le téléchargement a échoué : %(why)s'
MESSAGES['LLeMbas %(label)s, a new major version, is out. It is not offered here: moving to a new major version is done by hand.'] = "LLeMbas %(label)s, une nouvelle version majeure, est sorti. Elle n'est pas proposée ici : le passage à une nouvelle version majeure se fait à la main."
MESSAGES['The update helper on this host was installed by an older release and does not keep to one major version: it would install a new major version as soon as one is out. Re-run the installer with <code>INSTALL_UPDATE_HELPER=1</code> to replace it.'] = "L'assistant de mise à jour de cet hôte a été installé par une version antérieure et ne s'en tient pas à une seule version majeure : il installerait une nouvelle version majeure dès sa sortie. Relancez l'installateur avec <code>INSTALL_UPDATE_HELPER=1</code> pour le remplacer."
MESSAGES['The update helper on this host would install %(label)s, a new major version. Re-run the installer with INSTALL_UPDATE_HELPER=1 to replace it; nothing was requested.'] = "L'assistant de mise à jour de cet hôte installerait %(label)s, une nouvelle version majeure. Relancez l'installateur avec INSTALL_UPDATE_HELPER=1 pour le remplacer ; rien n'a été demandé."

# The explorer in the whole window, new files, and Run (2.0.0-beta.2).
MESSAGES['A file needs a name without a slash.'] = 'Un fichier a besoin d’un nom sans barre oblique.'
MESSAGES['Back to the current one'] = 'Revenir à l’actuelle'
MESSAGES['Back to your files'] = 'Revenir à vos fichiers'
MESSAGES['Failed after %(s)s s'] = 'Échec après %(s)s s'
MESSAGES['Finished in %(s)s s'] = 'Terminé en %(s)s s'
MESSAGES['Home'] = 'Accueil'
MESSAGES['Make a file or a folder above, or drop files here to upload them.'] = 'Créez un fichier ou un dossier ci-dessus, ou déposez des fichiers ici pour les téléverser.'
MESSAGES['New file'] = 'Nouveau fichier'
MESSAGES['Run'] = 'Exécuter'
MESSAGES['Run %(name)s with Python in this browser'] = 'Exécuter %(name)s avec Python dans ce navigateur'
MESSAGES['Run with Python (Pyodide), in this browser'] = 'Exécuter avec Python (Pyodide), dans ce navigateur'
MESSAGES['Running…'] = 'En cours…'
MESSAGES['Starting Python… (the first run downloads it)'] = 'Démarrage de Python… (la première exécution le télécharge)'
MESSAGES['Stopped'] = 'Arrêté'
MESSAGES['There is already something called %(name)s here.'] = 'Il y a déjà quelque chose nommé %(name)s ici.'
MESSAGES['What should the file be called? With its extension, such as notes.md.'] = 'Comment le fichier doit-il s’appeler ? Avec son extension, par exemple notes.md.'
MESSAGES['folder'] = 'dossier'

# One way to say what an action did, and confirmations (2.0.0-beta.3).
MESSAGES['Not saved'] = 'Non enregistré'
MESSAGES['Remove the uploaded logo and show the LLeMbas mark again?'] = 'Retirer le logo téléversé et afficher de nouveau la marque LLeMbas ?'
MESSAGES['Remove this model’s image? It gets its generated badge again.'] = 'Retirer l’image de ce modèle ? Il retrouve son badge généré.'

# Teams: subagents that work together (2.0.0-beta.5, harness spec 3.2.0).
MESSAGES['Stop %(name)s'] = 'Arrêter %(name)s'
MESSAGES['Stop %(name)s and the members under it? They leave the team.'] = 'Arrêter %(name)s et les membres qui en dépendent ? Ils quittent l’équipe.'
MESSAGES['Room'] = 'Salle'
MESSAGES['report'] = 'rapport'
MESSAGES['Nothing has been said in the room yet.'] = 'Rien n’a encore été dit dans la salle.'
MESSAGES['That member is not on the team.'] = 'Ce membre ne fait pas partie de l’équipe.'
MESSAGES["You may not change the team's size."] = "Vous n'avez pas le droit de modifier la taille de l’équipe."
MESSAGES['Team size for new chats saved.'] = 'Taille de l’équipe pour les nouvelles conversations enregistrée.'
MESSAGES['working'] = 'au travail'
# The activity panel: context, outputs, background tasks and the team's room.
MESSAGES['Outputs'] = 'Sorties'
MESSAGES['No files written in this chat yet.'] = 'Aucun fichier n’a encore été écrit dans cette conversation.'
MESSAGES['Background tasks'] = 'Tâches en arrière-plan'
MESSAGES['Not measured.'] = 'Non mesuré.'
MESSAGES['%(percent)s%% used'] = '%(percent)s %% utilisés'
MESSAGES['%(tokens)s tokens'] = '%(tokens)s jetons'
MESSAGES['window unknown'] = 'fenêtre inconnue'
MESSAGES['%(percent)s%% of the context window used'] = '%(percent)s %% de la fenêtre de contexte utilisés'
MESSAGES['Counted by the model at the last reply; the categories are estimated.'] = 'Compté par le modèle lors de la dernière réponse ; les catégories sont estimées.'
MESSAGES['Estimated: no reply has been counted yet.'] = 'Estimation : aucune réponse n’a encore été comptée.'
MESSAGES['%(n)s tools offered.'] = '%(n)s outils proposés.'
MESSAGES['Activity'] = 'Activité'
MESSAGES['Close the activity panel'] = 'Fermer le panneau d’activité'
MESSAGES['Loading…'] = 'Chargement…'
MESSAGES['%(steps)s steps, %(tools)s tools'] = '%(steps)s étapes, %(tools)s outils'
MESSAGES['Open its conversation'] = 'Ouvrir sa conversation'
MESSAGES["Nothing runs in the background. Subagents, commands and a team's members show here while they work."] = 'Rien ne tourne en arrière-plan. Les sous-agents, les commandes et les membres d’une équipe s’affichent ici pendant qu’ils travaillent.'
MESSAGES['Nothing running.'] = 'Rien en cours.'
MESSAGES['Team: %(size)s of %(max)s agents'] = 'Équipe : %(size)s agents sur %(max)s'
MESSAGES['Show %(n)s more'] = 'Afficher %(n)s de plus'
MESSAGES['%(n)s finished'] = '%(n)s terminés'
MESSAGES['team member'] = 'membre de l’équipe'
MESSAGES['Open the activity panel'] = 'Ouvrir le panneau d’activité'
MESSAGES['Context, outputs, background tasks and the plan'] = 'Contexte, sorties, tâches en arrière-plan et plan'
MESSAGES['That agent is not here.'] = 'Cet agent n’est pas ici.'
MESSAGES['That agent is not running.'] = 'Cet agent ne tourne pas.'
MESSAGES['queued'] = 'en file d’attente'
MESSAGES['waiting'] = 'en attente'
MESSAGES['%(n)s queued'] = '%(n)s en file d’attente'
MESSAGES['%(n)s waiting'] = '%(n)s en attente'
MESSAGES['Messages'] = 'Messages'
MESSAGES['Memory and personal'] = 'Mémoire et informations personnelles'
MESSAGES['Instruction files'] = 'Fichiers d’instructions'
MESSAGES['MCP tools'] = 'Outils MCP'
MESSAGES['Since the last reply'] = 'Depuis la dernière réponse'
MESSAGES['Compaction buffer'] = 'Réserve de compactage'
MESSAGES['Free space'] = 'Espace libre'

# Effort levels and the thinking switch, requests at once (2.0.0-beta.5, harness spec 3.2.0).
MESSAGES['Can switch thinking off'] = 'Peut désactiver la réflexion'
MESSAGES['Tick this when the model\'s server turns thinking off for a request that sends <span class="mono">chat_template_kwargs.enable_thinking: false</span> — Qwen3 and Nemotron 3 models on llama.cpp, vLLM or SGLang. A chat then offers <em>off</em>, which sends exactly that and no effort. Without it there is no off: sending no effort leaves such a model thinking at its server\'s default.'] = 'Cochez ceci quand le serveur du modèle désactive la réflexion pour une requête qui envoie <span class="mono">chat_template_kwargs.enable_thinking: false</span> — modèles Qwen3 et Nemotron 3 sur llama.cpp, vLLM ou SGLang. Une conversation propose alors <em>désactivé</em>, qui envoie exactement cela et aucun effort. Sans cela il n\'y a pas de désactivation : sans effort envoyé, un tel modèle réfléchit selon le réglage par défaut de son serveur.'
MESSAGES['Not set — medium where offered, else the first effort'] = 'Non défini — medium là où il est proposé, sinon le premier effort'
MESSAGES['off — thinking switched off'] = 'désactivé — réflexion désactivée'
MESSAGES["default — the model's own"] = 'par défaut — celui du modèle'
MESSAGES['Sent two ways at once, because there is no one field that works: OpenAI and vLLM read <span class="mono">reasoning_effort</span>, while llama.cpp drops it silently and reads only <span class="mono">chat_template_kwargs</span> — which is the route by which it reaches gpt-oss. Both go out on every chat with a model marked <strong>Reasoning</strong>: not set here, a chat starts at medium where the model takes it, else at its first effort. <em>Off</em> sends only <span class="mono">enable_thinking: false</span>, and a model not marked <strong>Reasoning</strong> is sent no effort at all.'] = 'Envoyé de deux façons à la fois, parce qu\'aucun champ unique ne fonctionne : OpenAI et vLLM lisent <span class="mono">reasoning_effort</span>, tandis que llama.cpp l\'abandonne sans rien dire et ne lit que <span class="mono">chat_template_kwargs</span> — qui est le chemin par lequel il atteint gpt-oss. Les deux partent pour chaque conversation avec un modèle marqué <strong>Reasoning</strong> : si rien n\'est défini ici, une conversation commence à medium là où le modèle l\'accepte, sinon à son premier effort. <em>Désactivé</em> n\'envoie que <span class="mono">enable_thinking: false</span>, et un modèle non marqué <strong>Reasoning</strong> ne reçoit aucun effort.'
MESSAGES['Requests at once'] = 'Requêtes simultanées'
MESSAGES["How many requests the model's server answers at the same time — llama.cpp's slots, a vLLM batch. Empty is no limit, right for a hosted API. At 1 the model cannot be its own subagent, because the subagent would take the only slot and push out the conversation the server has cached, so the waiting reply would have to read it all again. Other models can still be its subagents."] = "Combien de requêtes le serveur du modèle traite en même temps — les emplacements de llama.cpp, un lot vLLM. Vide signifie aucune limite, ce qui convient à une API hébergée. À 1, le modèle ne peut pas être son propre sous-agent, car le sous-agent prendrait le seul emplacement et évincerait la conversation que le serveur a en cache, si bien que la réponse en attente devrait tout relire. D'autres modèles peuvent toujours être ses sous-agents."
MESSAGES['Think before answering'] = 'Réfléchir avant de répondre'
MESSAGES['thinking off'] = 'réflexion désactivée'
MESSAGES["This model offers no choice of effort. An administrator sets what it takes on the model's page."] = "Ce modèle ne propose pas de choix d'effort. Ce qu'il accepte est réglé par un administrateur sur la page du modèle."
MESSAGES['Effort is %(level)s. /effort %(levels)s.'] = "L'effort est %(level)s. /effort %(levels)s."
MESSAGES['“%(level)s” is not a level this model offers. Try %(levels)s.'] = "« %(level)s » n'est pas un niveau que ce modèle propose. Essayez %(levels)s."
MESSAGES['Thinking switched off.'] = 'Réflexion désactivée.'
MESSAGES['Models for scheduled work'] = 'Modèles pour les tâches planifiées'
MESSAGES["A run takes its schedule's own model when it is free, else the first free one of these, in this order. A model is free when it is hosted, when it has a slot nobody is using, or — on a server that holds one model at a time — when nothing is being answered there. When none is free, the run waits and tries again. People can untick any of these for their own runs."] = "Une exécution prend le modèle propre à sa planification quand il est libre, sinon le premier libre parmi ceux-ci, dans cet ordre. Un modèle est libre quand il est hébergé, quand il a un emplacement que personne n'utilise, ou — sur un serveur qui ne garde qu'un modèle à la fois — quand rien n'y est en train de répondre. Quand aucun n'est libre, l'exécution attend et réessaie. Chacun peut en décocher n'importe lequel pour ses propres exécutions."
MESSAGES['one model at a time'] = 'un modèle à la fois'
MESSAGES['%(n)s at once'] = '%(n)s à la fois'
MESSAGES['no stated limit'] = 'aucune limite indiquée'
MESSAGES['Order'] = 'Ordre'
MESSAGES['Tick the models scheduled work may use and number them in the order they are tried. With none ticked, a run uses its own model only.'] = "Cochez les modèles que les tâches planifiées peuvent utiliser et numérotez-les dans l'ordre où ils sont essayés. Si aucun n'est coché, une exécution n'utilise que son propre modèle."
MESSAGES['There are no chat models yet.'] = "Il n'y a pas encore de modèles de conversation."
MESSAGES['History'] = 'Historique'
MESSAGES["Keep each run's record for"] = 'Conserver la trace de chaque exécution pendant'
MESSAGES["Days. Older runs are forgotten, and the chats of fresh runs with them; a schedule's current chat is kept."] = "Jours. Les exécutions plus anciennes sont oubliées, et avec elles les conversations des exécutions séparées ; la conversation actuelle d'une planification est conservée."
MESSAGES['Or by its place in the month'] = 'Ou par sa place dans le mois'
MESSAGES['Not used'] = 'Non utilisé'
MESSAGES['First'] = 'Premier'
MESSAGES['Second'] = 'Deuxième'
MESSAGES['Third'] = 'Troisième'
MESSAGES['Fourth'] = 'Quatrième'
MESSAGES['Fifth'] = 'Cinquième'
MESSAGES['Last'] = 'Dernier'
MESSAGES['Day'] = 'Jour'
MESSAGES['day of the month'] = 'jour du mois'
MESSAGES['The second Monday, the last Friday, the last day of the month. When set, it replaces the days and dates above.'] = "Le deuxième lundi, le dernier vendredi, le dernier jour du mois. S'il est défini, il remplace les jours et les dates ci-dessus."
MESSAGES['Show the next runs'] = 'Afficher les prochaines exécutions'
MESSAGES['How it runs'] = "Comment elle s'exécute"
MESSAGES['The first free one of your scheduling models'] = 'Le premier libre de vos modèles de planification'
MESSAGES['Tried first. When it is busy answering someone, the next free model runs it instead.'] = "Essayé en premier. S'il est occupé à répondre à quelqu'un, le modèle libre suivant s'en charge à sa place."
MESSAGES['Each run'] = 'Chaque exécution'
MESSAGES['A fresh chat is told what the previous run found.'] = "Une nouvelle conversation apprend ce que l'exécution précédente a trouvé."
MESSAGES["The model's own"] = 'Celle du modèle'
MESSAGES['Used when the model that runs it offers it.'] = "Utilisé quand le modèle qui l'exécute le propose."
MESSAGES['When a run was missed'] = 'Quand une exécution a été manquée'
MESSAGES['A run up to half its period late still runs; past that, this decides.'] = "Une exécution en retard d'au plus la moitié de sa période a encore lieu ; au-delà, ceci décide."
MESSAGES['Still run when late by up to'] = "Exécuter encore avec un retard jusqu'à"
MESSAGES['automatic'] = 'automatique'
MESSAGES['Minutes. Empty: half the time between runs, from 2 minutes to 2 hours.'] = 'Minutes. Vide : la moitié du temps entre les exécutions, de 2 minutes à 2 heures.'
MESSAGES['Tools a run may use'] = "Outils qu'une exécution peut utiliser"
MESSAGES['Nobody is there to answer a question during a run, and a run never sets up schedules of its own.'] = "Personne n'est là pour répondre à une question pendant une exécution, et une exécution ne crée jamais ses propres planifications."
MESSAGES['Last run'] = 'Dernière exécution'
MESSAGES['Paused'] = 'En pause'
MESSAGES['This does not describe a time anything could run at yet.'] = "Ceci ne décrit pas encore un moment où quoi que ce soit pourrait s'exécuter."
MESSAGES['%a %-d %b %Y, %H:%M'] = '%A %-d %B %Y, %H:%M'
MESSAGES['Times are %(timezone)s.'] = 'Heures en %(timezone)s.'
MESSAGES['It has not run yet.'] = "Elle ne s'est pas encore exécutée."
MESSAGES['missed ×%(n)s'] = 'manquées ×%(n)s'
MESSAGES['%(name)s was busy'] = '%(name)s était occupé'
MESSAGES['tries again at %(when)s'] = 'nouvel essai à %(when)s'
MESSAGES['Open the report'] = 'Ouvrir le rapport'
MESSAGES['Older runs'] = 'Exécutions plus anciennes'
MESSAGES['%H:%M'] = '%H:%M'
MESSAGES['A run takes its own model when it is free, else the first free one of these, in this order. Untick the ones your runs should not use.'] = 'Une exécution prend son propre modèle quand il est libre, sinon le premier libre parmi ceux-ci, dans cet ordre. Décochez ceux que vos exécutions ne doivent pas utiliser.'
MESSAGES['Every run'] = 'À chaque exécution'
MESSAGES['A fresh chat each time'] = 'Une nouvelle conversation à chaque fois'
MESSAGES['One chat that keeps growing'] = "Une seule conversation qui s'allonge"
MESSAGES['Run once when it can'] = "L'exécuter une fois dès que possible"
MESSAGES['Skip it'] = "L'ignorer"
MESSAGES['Earlier results'] = 'Résultats précédents'
MESSAGES['Reading web pages'] = 'Lecture de pages web'
MESSAGES['Pictures'] = 'Images'
MESSAGES['Monday'] = 'lundi'
MESSAGES['Tuesday'] = 'mardi'
MESSAGES['Wednesday'] = 'mercredi'
MESSAGES['Thursday'] = 'jeudi'
MESSAGES['Friday'] = 'vendredi'
MESSAGES['Saturday'] = 'samedi'
MESSAGES['Sunday'] = 'dimanche'
MESSAGES['Nothing new'] = 'Rien de nouveau'
MESSAGES['Skipped'] = 'Ignorée'
MESSAGES['Missed'] = 'Manquée'
MESSAGES['on time'] = "à l'heure"
MESSAGES['late'] = 'en retard'
MESSAGES['caught up'] = 'rattrapée'
MESSAGES['run by hand'] = 'lancée à la main'
MESSAGES['Say what you want to happen.'] = "Dites ce que vous voulez qu'il se passe."
MESSAGES['That run is not available.'] = "Cette exécution n'est pas disponible."
MESSAGES['A scheduled task failed 3 times in a row. Pause it?'] = 'Une tâche planifiée a échoué 3 fois de suite. La mettre en pause ?'
MESSAGES['A scheduled task failed.'] = 'Une tâche planifiée a échoué.'
MESSAGES['A scheduled task has finished.'] = 'Une tâche planifiée est terminée.'
MESSAGES['That model is not one you can use.'] = "Ce modèle n'est pas l'un de ceux que vous pouvez utiliser."
MESSAGES['Planning'] = 'Planification'

# --- 2.0.0-beta.7: Subagents (harness spec 3.3.0), the activity panel's compaction and tasks ---
MESSAGES.update(
    {
        'This model serves one request at a time: subagents need another model, on another server, named in the chat.': 'Ce modèle traite une requête à la fois : les sous-agents ont besoin d’un autre modèle, sur un autre serveur, nommé dans la discussion.',
        '%(tokens)s until auto-compact': '%(tokens)s avant le compactage automatique',
        'Automatic compaction is off.': 'Le compactage automatique est désactivé.',
        'Tasks: %(n)s': 'Tâches : %(n)s',
        'Finished': 'Terminés',
        '%(n)s running': '%(n)s en cours',
    }
)

# --- 2.0.0 Unreleased: the Subagents setting as one Min/Max range; 1 is the agent alone ---
MESSAGES.update(
    {
        'Min': 'Min',
        'Max': 'Max',
        "Counted with this chat's own agent: 1 is the agent alone, no subagents; Max 4 is the agent and up to 3 subagents, which do the work while it leads them.": 'L’agent propre de la discussion compte : 1 est l’agent seul, sans sous-agents ; Max 4 est l’agent et jusqu’à 3 sous-agents, qui font le travail pendant qu’il les dirige.',
        "How many agents a new chat may have, counted with its own: 1 is the agent alone, no subagents; Max 4 is the agent and up to 3 subagents, working beside it while it leads them. With Min 2 or more it leads from the start. A subagent runs on the chat's own model, or on another only when you name it in the chat. Existing chats keep their own.": 'Combien d’agents une nouvelle discussion peut avoir, le sien compris : 1 est l’agent seul, sans sous-agents ; Max 4 est l’agent et jusqu’à 3 sous-agents, qui travaillent à côté de lui pendant qu’il les dirige. À partir de Min 2, il dirige dès le départ. Un sous-agent tourne sur le modèle propre de la discussion, ou sur un autre seulement si vous le nommez dans la discussion. Les discussions existantes gardent le leur.',
        "Max agents on a run, counted with its own: 1 is the agent alone, no subagents; 4 is the agent and up to 3 subagents. Only where its model can serve more than one request at once: a run's subagents run on its model, since nobody names another.": 'Max d’agents sur une exécution, le sien compris : 1 est l’agent seul, sans sous-agents ; 4 est l’agent et jusqu’à 3 sous-agents. Seulement lorsque son modèle peut traiter plus d’une requête à la fois : les sous-agents d’une exécution tournent sur son modèle, puisque personne n’en nomme un autre.',
        'Max agents in a chat': 'Max d’agents par discussion',
        "Each subagent is a whole generation of its own. People choose Min and Max for a chat, counted with its own agent (1 is the agent alone, no subagents), up to this. Offered where some model can serve as a subagent: the chat's own, serving two requests at once, or another off its one-model server, named by the person in the chat. Nobody sets a subagent's model.": 'Chaque sous-agent est une génération entière à part. Les personnes choisissent Min et Max pour une discussion, son propre agent compris (1 est l’agent seul, sans sous-agents), jusqu’à cette valeur. Proposé là où un modèle peut servir de sous-agent : celui de la discussion, s’il traite deux requêtes à la fois, ou un autre hors de son serveur à modèle unique, nommé par la personne dans la discussion. Personne ne règle le modèle d’un sous-agent.',
        "Min and Max are 1 to %(cap)s, counted with the chat's own agent, and Min cannot be more than Max.": 'Min et Max vont de 1 à %(cap)s, l’agent propre de la discussion compris, et Min ne peut pas dépasser Max.',
    }
)

# Progress (harness spec 3.4.0, progress.md): the shared texts every client
# draws a reply's phase with, keyed by the spec's English with its {{fields}}.
MESSAGES.update(
    {
        'Queued': 'En file d’attente',
        'Queued: {{ahead}} ahead': 'En file d’attente : {{ahead}} avant',
        'Waiting for {{model}}: {{reason}}': 'En attente de {{model}} : {{reason}}',
        'Loading {{model}}': 'Chargement de {{model}}',
        'Reading the prompt: {{done}} / {{total}} tokens ({{percent}}%)': 'Lecture du prompt : {{done}} / {{total}} jetons ({{percent}} %)',
        'Reading the prompt': 'Lecture du prompt',
        'Writing: {{rate}} tok/s': 'Écriture : {{rate}} jetons/s',
        'Writing': 'Écriture',
        'Running {{tool}}: {{what}}': 'Exécution de {{tool}} : {{what}}',
        'Running {{tool}}': 'Exécution de {{tool}}',
        'Waiting for you: {{what}}': 'En attente de vous : {{what}}',
        'Waiting for subagents: {{running}} running': 'En attente des sous-agents : {{running}} en cours',
        'Compacting the conversation': 'Compactage de la conversation',
        'Retrying in {{in}} s: {{reason}}': 'Nouvel essai dans {{in}} s : {{reason}}',
        'Stopped: {{reason}}': 'Arrêté : {{reason}}',
        'Failed: {{reason}}': 'Échec : {{reason}}',
        'it serves one request at a time and is answering another': 'il traite une requête à la fois et en traite une autre',
        'all its slots are in use': 'tous ses emplacements sont occupés',
        'its server holds another model now': 'son serveur a maintenant un autre modèle chargé',
        'allow {{tool}}?': 'autoriser {{tool}} ?',
        'an approval': 'une approbation',
        'a question': 'une question',
        'the plan': 'le plan',
        'by you': 'par vous',
        'step limit': 'limite d’étapes',
        'budget': 'budget',
    }
)

# Subagents in agent chats (harness spec 3.4.0).
MESSAGES.update(
    {
        'Subagent %(name)s (%(id)s), %(position)s, asks:': 'Le sous-agent %(name)s (%(id)s), %(position)s, demande :',
        'The computer this chat runs on does not run subagents: update its LLeMbas CLI.': 'L’ordinateur sur lequel tourne cette conversation n’exécute pas de sous-agents : mettez-y à jour LLeMbas CLI.',
    }
)

# The subagent tree in the activity panel (harness spec 3.4.0).
MESSAGES.update(
    {
        'the main agent': 'l’agent principal',
        'Context used': 'Contexte utilisé',
        'Stop %(name)s and the subagents under it?': 'Arrêter %(name)s et les sous-agents en dessous ?',
        'messages: %(n)s': 'messages : %(n)s',
        'findings: %(n)s': 'constats : %(n)s',
        'Findings': 'Constats',
        '%(size)s of %(max)s': '%(size)s sur %(max)s',
        'Open slots: %(n)s': 'Places libres : %(n)s',
        'They run on the computer this chat runs on.': 'Ils tournent sur l’ordinateur où tourne cette conversation.',
        'Ended': 'Terminés',
        'No findings yet.': 'Pas encore de constats.',
        'No subagent with that id in this chat.': 'Aucun sous-agent avec cet identifiant dans cette conversation.',
        'That is kept on the computer this chat runs on, which is not linked right now.': 'C’est conservé sur l’ordinateur où tourne cette conversation, qui n’est pas connecté pour l’instant.',
        'Choose a directory, and the terminal opens there.': 'Choisissez un dossier, et le terminal s’y ouvre.',
        'waiting for a slot': 'attend une place',
        'finished': 'terminé',
        'idle': 'inactif',
        'paused: context full': 'en pause : contexte plein',
        'out of context': 'contexte épuisé',
    }
)

# Scheduled-run notifications: the full and the lock screen's version.
MESSAGES.update(
    {
        'Scheduled task': 'Tâche planifiée',
        'Failed 3 times in a row. Pause it?': 'Échec 3 fois de suite. La mettre en pause ?',
        'Run again': 'Relancer',
    }
)

# Monitor mode: a schedule that watches a web address.
MESSAGES.update(
    {
        'Only when this page changes': 'Seulement quand cette page change',
        'Optional. Each run first looks at this address; when nothing changed since the last look, the run stops there and you are not told.': 'Facultatif. Chaque exécution regarde d’abord cette adresse ; si rien n’a changé depuis la dernière fois, l’exécution s’arrête là et vous n’êtes pas averti.',
        'Unchanged': 'Inchangé',
        'Say which address to watch.': 'Indiquez quelle adresse surveiller.',
        'That address is too long.': 'Cette adresse est trop longue.',
        'Only http and https addresses can be watched.': 'Seules les adresses http et https peuvent être surveillées.',
    }
)

# Pinned chats.
MESSAGES.update(
    {
        'Pinned chats': 'Discussions épinglées',
        'Pin chat': 'Épingler la discussion',
        'Unpin chat': 'Désépingler la discussion',
    }
)

# /api/v2 parity: folders, language and theme.
MESSAGES.update(
    {
        'A folder needs a name.': 'Un dossier a besoin d’un nom.',
        'That language is not offered.': 'Cette langue n’est pas proposée.',
        'That theme is not offered.': 'Ce thème n’est pas proposé.',
    }
)

# Scheduled work on a linked computer (harness spec 3.5.0).
MESSAGES.update(
    {
        'Only a web address or a command can be watched.': 'Seule une adresse web ou une commande peut être surveillée.',
        'Say which command to watch.': 'Indiquez quelle commande surveiller.',
        'That command is too long.': 'Cette commande est trop longue.',
        'A command is watched on a linked computer: choose the computer it runs on.': 'Une commande est surveillée sur un ordinateur relié : choisissez l’ordinateur où elle s’exécute.',
        'Say which computer to run it on.': 'Indiquez sur quel ordinateur l’exécuter.',
        'Only a linked computer can say "this" computer.': 'Seul un ordinateur relié peut dire « cet » ordinateur.',
        'That computer is not one of your linked computers.': 'Cet ordinateur ne fait pas partie de vos ordinateurs reliés.',
        'Say which folder on the computer, as a full path.': 'Indiquez le dossier sur l’ordinateur, sous forme de chemin complet.',
        'A scheduled run cannot use plan mode: nobody is there to approve a plan.': 'Une exécution planifiée ne peut pas utiliser le mode plan : personne n’est là pour approuver un plan.',
        'Choose Manual, Edit or Auto.': 'Choisissez Manual, Edit ou Auto.',
        "That computer's LLeMbas CLI is too old to run scheduled work. Update it.": 'Le LLeMbas CLI de cet ordinateur est trop ancien pour le travail planifié. Mettez-le à jour.',
        'Where it runs': 'Où elle s’exécute',
        'Computer': 'Ordinateur',
        'not linked now': 'non relié pour l’instant',
        'does not accept scheduled work': 'n’accepte pas le travail planifié',
        'Folder on the computer': 'Dossier sur l’ordinateur',
        'A full path, inside a folder the computer allows remote work in.': 'Un chemin complet, dans un dossier où l’ordinateur autorise le travail à distance.',
        'Edit unless you choose otherwise; Auto runs commands without asking. The computer may lower it.': 'Edit sauf choix contraire ; Auto exécute les commandes sans demander. L’ordinateur peut l’abaisser.',
        'An approval waits (minutes)': 'Une approbation attend (minutes)',
        'A command the run needs approved comes to your phone as a card. Unanswered by then, it counts as denied.': 'Une commande que l’exécution doit faire approuver arrive sur votre téléphone sous forme de carte. Sans réponse d’ici là, elle compte comme refusée.',
        "Only when this command's output changes": 'Seulement quand la sortie de cette commande change',
        'Optional, on the computer. Run in the folder before each run; when its output is the same as last time, the run stops there. A command the mode would ask about is refused.': 'Facultatif, sur l’ordinateur. Exécutée dans le dossier avant chaque exécution ; quand sa sortie est la même que la dernière fois, l’exécution s’arrête là. Une commande pour laquelle le mode demanderait est refusée.',
        'The command may take (seconds)': 'La commande peut durer (secondes)',
        'Stopped after this; the run then fails.': 'Arrêtée au-delà ; l’exécution échoue alors.',
        'a computer no longer signed in': 'un ordinateur qui n’est plus connecté',
        'Earlier messages': 'Messages précédents',
        'Name one thing to attach: an attachment, a path or a URL.': 'Indiquez une seule chose à joindre : une pièce jointe, un chemin ou une URL.',
        'That is not available to attach here.': 'Cela ne peut pas être joint ici.',
        'That file is too large to attach.': 'Ce fichier est trop volumineux pour être joint.',
        'End this shell': 'Terminer ce shell',
        'Your open shells': 'Vos shells ouverts',
        'Reconnect': 'Reconnecter',
        'This shell was ended.': 'Ce shell a été terminé.',
        "%(device)s does not open terminals. Switch it on there: in LLeMbas Desktop's settings, or with the LLeMbas CLI's remote.terminal setting.": "%(device)s n'ouvre pas de terminaux. Activez-le là-bas : dans les réglages de LLeMbas Desktop ou avec le réglage remote.terminal de LLeMbas CLI.",
        'That shell is no longer open.': "Ce shell n'est plus ouvert.",
        'You already have as many terminals open as you may (%(n)s). End one first.': "Vous avez déjà autant de terminaux ouverts que permis (%(n)s). Terminez-en un d'abord.",
        'Disconnected.': 'Déconnecté.',
        'Reconnected. This is a new shell: the one before ended with the connection.': "Reconnecté. Ceci est un nouveau shell : le précédent s'est terminé avec la connexion.",
        '%(why)s Press Reconnect to try again.': '%(why)s Appuyez sur Reconnecter pour réessayer.',
        '%(why)s Trying again in %(n)s s…': '%(why)s Nouvel essai dans %(n)s s…',
        'just now': "à l'instant",
        '%(n)s min': '%(n)s min',
        '%(n)s h': '%(n)s h',
        'End': 'Terminer',
        'End the shell on %(device)s in %(dir)s': 'Terminer le shell sur %(device)s dans %(dir)s',
        'End this shell?': 'Terminer ce shell ?',
        'Whatever is running in it stops, and what it showed is gone.': "Ce qui s'y exécute s'arrête, et ce qu'il affichait disparaît.",
        'End shell': 'Terminer le shell',
        'The browser did not allow reading the clipboard. Use its own paste (the menu, or Shift+Insert).': "Le navigateur n'a pas autorisé la lecture du presse-papiers. Utilisez son propre collage (le menu ou Maj+Inser).",
        'running': 'en cours',
        'not run': 'non exécuté',
        'Still running.': 'Toujours en cours.',
        'Where this chat runs': "Où ce chat s'exécute",
        'Folder': 'Dossier',
        'Allow once': 'Autoriser une fois',
        'Always allow': 'Toujours autoriser',
        'Deny, and say why': 'Refuser et dire pourquoi',
        'Details': 'Détails',
        'Back to the report': 'Retour au rapport',
        'Reports': 'Rapports',
        'All schedules': 'Toutes les planifications',
        'Unread only': 'Non lus seulement',
        'No reports match.': 'Aucun rapport ne correspond.',
        'No reports yet. A scheduled task files one when it has something to tell you.': 'Aucun rapport pour l’instant. Une tâche planifiée en dépose un lorsqu’elle a quelque chose à vous dire.',
        'Unread': 'Non lu',
        'Important': 'Important',
        'Continue this report as a conversation. It stays under Reports.': 'Poursuivre ce rapport sous forme de conversation. Elle reste dans Rapports.',
        'Reply': 'Répondre',
        'Delete this report? The conversation that continued it goes with it.': 'Supprimer ce rapport ? La conversation qui l’a prolongé est supprimée avec lui.',
        'Open the conversation': 'Ouvrir la conversation',
        'Also save each report as a file': 'Enregistrer aussi chaque rapport dans un fichier',
        'In your reports folder, as Markdown, beside the report under Reports.': 'Dans votre dossier de rapports, en Markdown, en plus du rapport dans Rapports.',
        'Notify when': 'Notifier quand',
        'A report every time, also when nothing was found.': 'Un rapport à chaque fois, même si rien n’a été trouvé.',
        'When…': 'Quand…',
        'A report only when this holds; otherwise the run leaves one line in the history.': 'Un rapport seulement si cette condition est remplie ; sinon l’exécution laisse une ligne dans l’historique.',
        'When to write a report': 'Quand rédiger un rapport',
        'No report and no notification: each run is only a line in the history.': 'Ni rapport ni notification : chaque exécution n’est qu’une ligne dans l’historique.',
        'Also saved as a file in your reports folder': 'Également enregistrés dans un fichier de votre dossier de rapports',
        'Open the run': 'Ouvrir l’exécution',
        'Open the file': 'Ouvrir le fichier',
        'That report no longer exists.': 'Ce rapport n’existe plus.',
        'New report': 'Nouveau rapport',
        'Stops it running and removes the chats its runs worked in. Its reports stay under Reports.': 'L’arrête et supprime les discussions dans lesquelles ses exécutions ont travaillé. Ses rapports restent dans Rapports.',
        'Remove this schedule? It will stop running, and the chats of its runs are removed. Its reports stay.': 'Supprimer cette planification ? Elle ne s’exécutera plus et les discussions de ses exécutions seront supprimées. Ses rapports restent.',
        'HTML pages in answers (experimental)': 'Pages HTML dans les réponses (expérimental)',
        'Let models add pages to their answers': 'Autoriser les modèles à ajouter des pages à leurs réponses',
        'Can write HTML pages': 'Sait écrire des pages HTML',
        'Pages in answers': 'Pages dans les réponses',
        'Experimental. The model may add a small page — a chart, a diagram — to an answer, shown here in a sealed frame without scripts or network access.': 'Expérimental. Le modèle peut ajouter à une réponse une petite page — un graphique, un schéma — affichée ici dans un cadre scellé, sans scripts ni accès au réseau.',
        'Pages in answers are switched off here.': 'Les pages dans les réponses sont désactivées ici.',
        'Writing the page…': 'Écriture de la page…',
        'The page “%(title)s”, sealed off from this application': 'La page « %(title)s », isolée de cette application',
        'This answer has a page: %(title)s': 'Cette réponse contient une page : %(title)s',
        'Open larger': 'Ouvrir en grand',
        'View source': 'Voir le code source',
        'Pages in answers are not offered in this chat.': 'Les pages dans les réponses ne sont pas proposées dans cette discussion.',
        'New report: %(title)s': 'Nouveau rapport : %(title)s',
        "A report's conversation stays with its report: it cannot be archived, pinned or moved.": 'La conversation d’un rapport reste avec son rapport : elle ne peut être ni archivée, ni épinglée, ni déplacée.',
        "A model may then put a small page — a chart, a diagram, a table laid out with colour — into its answer, shown in a sealed frame at that place. This switch is all it takes: pages are then on in every chat, and a person can switch them off in a chat's settings. The page is shown without scripts and without any network access: HTML, CSS and drawings only. On a phone and in a terminal there is a one-line note in its place. Experimental: off by default, and it may change.": 'Un modèle peut alors placer une petite page — un graphique, un schéma, un tableau mis en couleur — dans sa réponse, affichée à cet endroit dans un cadre scellé. Cet interrupteur suffit : les pages sont alors activées dans chaque discussion, et une personne peut les désactiver dans les réglages d’une discussion. La page est affichée sans scripts et sans accès au réseau : HTML, CSS et dessins uniquement. Sur un téléphone et dans un terminal, une note d’une ligne la remplace. Expérimental : désactivé par défaut, et susceptible de changer.',
        'Tick this for a model that writes a working, self-contained page when asked — the larger models do, the small ones mostly do not. It matters where pages in answers are offered on chosen models only (<a href="/admin/general">General</a>): there an unticked model is simply not asked to. Where they are offered on all models, every model has them.': 'Cochez pour un modèle qui écrit sur demande une page fonctionnelle et autonome — les grands modèles y arrivent, les petits rarement. Cela compte là où les pages dans les réponses ne sont proposées qu’aux modèles choisis (<a href="/admin/general">Général</a>) : là, on ne le demande tout simplement pas à un modèle décoché. Là où elles sont proposées à tous les modèles, chaque modèle les a.',
        'Which models may write pages': 'Quels modèles peuvent écrire des pages',
        'Only the models marked “Can write HTML pages”': 'Seulement les modèles marqués « Sait écrire des pages HTML »',
        'Pages are off: no model is offered them.': 'Les pages sont désactivées : elles ne sont proposées à aucun modèle.',
        '%(able)s of %(all)s chat models are offered pages now.': 'Les pages sont actuellement proposées à %(able)s modèles de discussion sur %(all)s.',
        'A model is marked on its own page, under <a href="/admin/models">Models</a>.': 'Un modèle se marque sur sa propre page, sous <a href="/admin/models">Modèles</a>.',
        "Not available with this model: pages are offered only on models an administrator chose (Admin → General).": "Indisponible avec ce modèle : les pages ne sont proposées qu’aux modèles choisis par un administrateur (Administration → Général).",
        'Not available in an agent chat.': 'Indisponible dans une discussion d’agent.',
        'Not available in this chat.': 'Indisponible dans cette discussion.',
        'Open in viewer': 'Ouvrir dans la visionneuse',
        'Run page': 'Exécuter la page',
        'This page has scripts or other parts that only work when it runs, so it is not shown until you run it. It runs sealed off from LLeMbas.': 'Cette page contient des scripts ou d’autres éléments qui ne fonctionnent qu’à l’exécution ; elle n’est donc affichée que lorsque vous l’exécutez. Elle s’exécute isolée de LLeMbas.',
    }
)

MESSAGES.update(
    {
        "The provider has no balance to read with a model key and does not say what a reply cost: a cost here is this instance's estimate from the model's prices.": "Le fournisseur n'a pas de solde lisible avec une clé de modèles et ne dit pas ce qu'une réponse a coûté : un coût ici est l'estimation de cette instance d'après les prix du modèle.",
        'Region': 'Région',
        'As typed above': 'Comme saisi ci-dessus',
        "Fills the base URL, which stays editable. A key works only with the address of its own product and region; for a workspace's own host, change the host and keep the path.": "Remplit l'URL de base, qui reste modifiable. Une clé ne fonctionne qu'avec l'adresse de son propre produit et de sa région ; pour l'hôte propre à un espace de travail, changez l'hôte et gardez le chemin.",
        "This key does not look like one for this type: a plan's key starts with sk-sp-, a pay-as-you-go key does not. A key works only with its own product's address.": "Cette clé ne ressemble pas à une clé de ce type : la clé d'un forfait commence par sk-sp-, pas celle du paiement à l'usage. Une clé ne fonctionne qu'avec l'adresse de son propre produit.",
        "This model's connection is a subscription. Its replies are counted — tokens, cached tokens, time — and never priced: a figure per token would be made up. What the plan has left is in the provider's console.": "La connexion de ce modèle est un abonnement. Ses réponses sont comptées — jetons, jetons en cache, temps — et jamais chiffrées : un montant par jeton serait inventé. Ce qu'il reste au forfait se trouve dans la console du fournisseur.",
        "Replace {WorkspaceId} in the base URL with your workspace's id: the provider's console shows the whole host.": "Remplacez {WorkspaceId} dans l'URL de base par l'identifiant de votre espace de travail : la console du fournisseur affiche l'hôte entier.",
        "%(model)s is on a connection for interactive use only: its provider's terms do not allow scheduled or background work. Choose a model on a pay-as-you-go connection.": "%(model)s est sur une connexion réservée à l'usage interactif : les conditions de son fournisseur n'autorisent ni travail planifié ni travail en arrière-plan. Choisissez un modèle sur une connexion payée à l'usage.",
        "This chat's model is on a connection for interactive use only, and compacting is background work its provider's terms do not allow. It needs the same model on a pay-as-you-go connection, or a default model that is not interactive-only.": "Le modèle de cette conversation est sur une connexion réservée à l'usage interactif, et le compactage est un travail en arrière-plan que les conditions de son fournisseur n'autorisent pas. Il faut le même modèle sur une connexion payée à l'usage, ou un modèle par défaut qui ne soit pas réservé à l'usage interactif.",
        'Singapore (international)': 'Singapour (international)',
        'China (Beijing)': 'Chine (Pékin)',
        'US (Virginia)': 'États-Unis (Virginie)',
        'China (Hong Kong)': 'Chine (Hong Kong)',
        "Germany (Frankfurt), your workspace's host": "Allemagne (Francfort), l'hôte de votre espace de travail",
        "Japan (Tokyo), your workspace's host": "Japon (Tokyo), l'hôte de votre espace de travail",
        'Token Plan, Singapore': 'Token Plan, Singapour',
        'Token Plan, China (Beijing)': 'Token Plan, Chine (Pékin)',
        'Coding Plan (international)': 'Coding Plan (international)',
        'Alibaba Cloud Model Studio (pay-as-you-go)': "Alibaba Cloud Model Studio (paiement à l'usage)",
        'Alibaba Cloud Model Studio (Token Plan, Coding Plan)': 'Alibaba Cloud Model Studio (Token Plan, Coding Plan)',
        "The plan's quota is used up. The provider does not fall back to pay-as-you-go: wait for the plan's next month, add to the plan, or choose a model on another connection.": "Le quota du forfait est épuisé. Le fournisseur ne bascule pas vers le paiement à l'usage : attendez le mois suivant du forfait, complétez le forfait ou choisissez un modèle sur une autre connexion.",
        "That model is on a connection for interactive use only: its provider's terms do not allow scheduled work. Choose a model on a pay-as-you-go connection.": "Ce modèle est sur une connexion réservée à l'usage interactif : les conditions de son fournisseur n'autorisent pas le travail planifié. Choisissez un modèle sur une connexion payée à l'usage.",
    }
)

MESSAGES.update(
    {
        'Last used here: %(model)s. A new chat in this directory starts on it unless you choose another.': 'Dernier utilisé ici : %(model)s. Une nouvelle conversation dans ce dossier commence avec lui, sauf si vous en choisissez un autre.',
        "Runs on this server, like a chat: with the server's tools (search, your files here, memory) and on a scheduling model.": "S'exécute sur ce serveur, comme une conversation : avec les outils du serveur (recherche, vos fichiers ici, mémoire) et sur un modèle de planification.",
        'Agentic': 'Agentique',
        "Runs on one of your computers, in one folder there, as an agent: with the agent's tools on that computer — its files and its shell — under the computer's own limits. It belongs to that computer and folder.": "S'exécute sur l'un de vos ordinateurs, dans un dossier de celui-ci, en tant qu'agent : avec les outils de l'agent sur cet ordinateur — ses fichiers et son shell — dans les limites propres à l'ordinateur. Elle appartient à cet ordinateur et à ce dossier.",
        'None of your computers accepts scheduled work now. Link one and switch on “Accept scheduled work” in its LLeMbas CLI (lembas service scheduled on).': "Aucun de vos ordinateurs n'accepte de travail planifié pour l'instant. Reliez-en un et activez « Accept scheduled work » dans son LLeMbas CLI (lembas service scheduled on).",
        "The computer must allow it: “Accept scheduled work” in its LLeMbas CLI (lembas service scheduled on). When it is not linked at the time of a run, the run waits for it; if it has not come back before the run's time has passed, the run is recorded as missed and you are told.": "L'ordinateur doit l'autoriser : « Accept scheduled work » dans son LLeMbas CLI (lembas service scheduled on). S'il n'est pas relié au moment d'une exécution, l'exécution l'attend ; s'il n'est pas revenu avant que son heure soit passée, l'exécution est enregistrée comme manquée et vous en êtes informé.",
        'Browse': 'Parcourir',
        "The folder's usual model": 'Le modèle habituel du dossier',
        "The folder's usual model is the one you last used in that folder on that computer — the computer remembers it, and each run asks it — or your default model where there is none. A model chosen here is the run's, whatever the folder's is. A run never changes the folder's model.": "Le modèle habituel du dossier est celui que vous avez utilisé en dernier dans ce dossier sur cet ordinateur — l'ordinateur s'en souvient et chaque exécution le lui demande — ou votre modèle par défaut s'il n'y en a pas. Un modèle choisi ici est celui de l'exécution, quel que soit celui du dossier. Une exécution ne change jamais le modèle du dossier.",
        "the folder's usual model": 'le modèle habituel du dossier',
    }
)

MESSAGES.update(
    {
        "Interactive use only: the provider's terms forbid automated services, batch scripts and scheduled background jobs on a plan, and a key used for them can be suspended. So this server sends no scheduled or background work of its own to this connection — it goes to a pay-as-you-go one, or is not done — and refuses its models to personal API keys. A linked LLeMbas CLI may use them and is trusted to keep its own scheduled and background calls off them. A plan is sold for its subscriber's own use in coding and agent tools; whether this instance's use fits is yours to judge.": "Usage interactif uniquement : les conditions du fournisseur interdisent, avec un forfait, les services automatisés, les scripts par lots et les tâches planifiées en arrière-plan, et une clé utilisée pour cela peut être suspendue. Ce serveur n'envoie donc à cette connexion aucun travail planifié ou en arrière-plan qui lui soit propre — il va à une connexion payée à l'usage, ou n'est pas fait — et refuse ses modèles aux clés d'API personnelles. Un LLeMbas CLI relié peut les utiliser ; on lui fait confiance pour en tenir à l'écart ses propres appels planifiés et en arrière-plan. Un forfait est vendu pour l'usage propre de son abonné dans des outils de programmation et d'agents ; c'est à vous de juger si l'usage de cette instance y correspond.",
        'The earlier turns of this chat were not summarised: its model is on a connection for interactive use only, and there is no other model to ask for the summary. Switch model or start a new chat before the conversation outgrows this one.': "Les échanges précédents de cette conversation n'ont pas été résumés : son modèle est sur une connexion réservée à l'usage interactif, et il n'y a pas d'autre modèle à qui demander le résumé. Changez de modèle ou commencez une nouvelle conversation avant que celle-ci ne dépasse ce modèle.",
    }
)

# Media from connections: speech and pictures a connection carries itself.
MESSAGES.update(
    {
        "Use this connection's own speech models for its chats": 'Utiliser les modèles vocaux propres à cette connexion pour ses discussions',
        "Use this connection's own image model for its chats": "Utiliser le modèle d'image propre à cette connexion pour ses discussions",
        'On': 'Actif',
        'Speech to text': 'Voix vers texte',
        'Text to speech': 'Texte vers voix',
        'model id': 'id du modèle',
        'voice': 'voix',
        'per minute': 'par minute',
        'per 1M characters': 'par million de caractères',
        'per picture': 'par image',
        "On a plan this is for a person's own turns only — dictation, a reply they asked to hear, a picture inside their own reply — never for scheduled work or a personal API key, and it is counted, not priced.": "Sur un forfait, ceci ne sert qu'aux tours d'une personne — la dictée, une réponse qu'elle a demandé à entendre, une image dans sa propre réponse — jamais au travail planifié ni à une clé d'API personnelle, et c'est compté, non tarifé.",
        'QwenCloud, Singapore': 'QwenCloud, Singapour',
        'QwenCloud, US (Virginia)': 'QwenCloud, États-Unis (Virginie)',
        'QwenCloud, Germany (Frankfurt)': 'QwenCloud, Allemagne (Francfort)',
        'QwenCloud, Japan (Tokyo)': 'QwenCloud, Japon (Tokyo)',
        'QwenCloud, China (Hong Kong)': 'QwenCloud, Chine (Hong Kong)',
        'QwenCloud, China (Beijing)': 'QwenCloud, Chine (Pékin)',
        'Token Plan, QwenCloud': 'Token Plan, QwenCloud',
        "This connection's base URL is not an address.": "L'URL de base de cette connexion n'est pas une adresse.",
        '%(name)s answered %(status)s: %(said)s': '%(name)s a répondu %(status)s : %(said)s',
        "The provider's answer named no result.": "La réponse du fournisseur n'indiquait aucun résultat.",
        "The provider's result could not be fetched: %(why)s": "Le résultat du fournisseur n'a pas pu être récupéré : %(why)s",
        "The provider's result is larger than this server keeps.": 'Le résultat du fournisseur est plus volumineux que ce que ce serveur conserve.',
        'Nothing is configured to do that on this instance.': "Rien n'est configuré pour faire cela sur cette instance.",
        'The image endpoint returned a picture that could not be read.': "Le point d'accès d'images a renvoyé une image illisible.",
        'The image endpoint returned no picture.': "Le point d'accès d'images n'a renvoyé aucune image.",
        'That recording is longer than this provider transcribes at once.': 'Cet enregistrement est plus long que ce que ce fournisseur transcrit en une fois.',
        'The speech endpoint returned audio that could not be read.': "Le point d'accès vocal a renvoyé un audio illisible.",
        'The speech endpoint returned no audio.': "Le point d'accès vocal n'a renvoyé aucun audio.",
        "Transcribed by %(source)s: this chat's own speech model did not answer.": "Transcrit par %(source)s : le modèle vocal propre à cette discussion n'a pas répondu.",
        "Read by %(source)s: this chat's own speech model did not answer.": "Lu par %(source)s : le modèle vocal propre à cette discussion n'a pas répondu.",
    }
)
MESSAGES["The endpoint's answer is larger than this server reads."] = "La réponse du point d'accès est plus volumineuse que ce que ce serveur lit."
MESSAGES['The image endpoint returned something that is not a picture.'] = "Le point d'accès d'images a renvoyé autre chose qu'une image."
MESSAGES['The picture is larger than this instance stores.'] = "L'image est plus volumineuse que ce que cette instance stocke."

# Files: copy, the folder picker, selecting several, the trash for good, limits.
MESSAGES['The limits of the file tree itself, apart from what a chat may be handed above.'] = 'Les limites de l’arborescence de fichiers elle-même, en dehors de ce qui peut être remis à un chat ci-dessus.'
MESSAGES['Largest file uploaded to Files'] = 'Plus gros fichier envoyé dans Fichiers'
MESSAGES['Megabytes. A larger file is refused, with a message that says so.'] = 'Mégaoctets. Un fichier plus gros est refusé, avec un message qui le dit.'
MESSAGES['Largest download as a zip'] = 'Plus gros téléchargement en zip'
MESSAGES['Megabytes of files, before they are packed. A larger selection is refused before anything is sent.'] = 'Mégaoctets de fichiers, avant compression. Une sélection plus grosse est refusée avant tout envoi.'
MESSAGES['Selected'] = 'Sélection'
MESSAGES['Copy to…'] = 'Copier vers…'
MESSAGES['Download as a zip'] = 'Télécharger en zip'
MESSAGES['Clear the selection'] = 'Effacer la sélection'
MESSAGES['Select everything here'] = 'Tout sélectionner ici'
MESSAGES['Remove everything in the trash for good? This cannot be undone.'] = 'Supprimer définitivement tout le contenu de la corbeille ? C’est irréversible.'
MESSAGES['Empty the trash'] = 'Vider la corbeille'
MESSAGES['Remove “%(name)s” for good? This cannot be undone.'] = 'Supprimer définitivement « %(name)s » ? C’est irréversible.'
MESSAGES['Remove for good'] = 'Supprimer définitivement'
MESSAGES['Remove %(name)s for good'] = 'Supprimer définitivement %(name)s'
MESSAGES['%(name)s is larger than %(n)s MB, the most that can be uploaded here.'] = '%(name)s dépasse %(n)s Mo, le maximum qui peut être envoyé ici.'
MESSAGES['Copied as %(name)s.'] = 'Copié sous le nom %(name)s.'
MESSAGES['Choose at least one file or folder.'] = 'Choisissez au moins un fichier ou un dossier.'
MESSAGES['Done: %(done)s. Not done: %(failed)s. %(reason)s'] = 'Fait : %(done)s. Non fait : %(failed)s. %(reason)s'
MESSAGES['Moved: %(n)s.'] = 'Déplacés : %(n)s.'
MESSAGES['Copied: %(n)s.'] = 'Copiés : %(n)s.'
MESSAGES['Moved to the trash: %(n)s.'] = 'Placés dans la corbeille : %(n)s.'
MESSAGES['That is more than %(n)s MB, the most a zip may hold. Choose less.'] = 'Cela dépasse %(n)s Mo, le maximum qu’un zip peut contenir. Choisissez-en moins.'
MESSAGES['Removed for good.'] = 'Supprimé définitivement.'
MESSAGES['There is no text to save.'] = 'Il n’y a pas de texte à enregistrer.'
MESSAGES['At most %(n)s files or folders at once.'] = 'Au plus %(n)s fichiers ou dossiers à la fois.'
MESSAGES['That is not something to do.'] = 'Ce n’est pas une chose à faire.'
MESSAGES['Choose a folder.'] = 'Choisissez un dossier.'
MESSAGES['No folder chosen yet.'] = 'Aucun dossier choisi pour l’instant.'
MESSAGES['Move to which folder?'] = 'Déplacer vers quel dossier ?'
MESSAGES['Move here'] = 'Déplacer ici'
MESSAGES['Copy to which folder?'] = 'Copier vers quel dossier ?'
MESSAGES['Copy here'] = 'Copier ici'
MESSAGES['%(n)s selected'] = 'Sélectionnés : %(n)s'
MESSAGES['Move the %(n)s selected to the trash? They can be restored from there.'] = 'Placer les %(n)s éléments sélectionnés dans la corbeille ? Ils peuvent y être restaurés.'
MESSAGES['shared sign-in'] = 'connexion partagée'
MESSAGES['each person signs in'] = 'chacun se connecte'
MESSAGES['%(count)s signed in'] = '%(count)s connecté(s)'
MESSAGES['How it is signed in to'] = "Comment on s'y connecte"
MESSAGES['Nothing — the server is open'] = 'Rien — le serveur est ouvert'
MESSAGES['A secret this instance sends'] = 'Un secret envoyé par cette instance'
MESSAGES["OAuth — people sign in at the server's provider"] = 'OAuth — on se connecte chez le fournisseur du serveur'
MESSAGES['Where to sign in is read from the server itself. Most servers also register this instance by themselves, and the three fields below stay empty.'] = "L'endroit où se connecter est lu sur le serveur lui-même. La plupart des serveurs enregistrent aussi cette instance d'eux-mêmes, et les trois champs ci-dessous restent vides."
MESSAGES['Client ID'] = 'ID client'
MESSAGES['Only for a provider where applications are registered by hand. The redirect address to register there is <code>%(address)s</code>.'] = "Seulement pour un fournisseur où les applications sont enregistrées à la main. L'adresse de redirection à y enregistrer est <code>%(address)s</code>."
MESSAGES['Client secret'] = 'Secret client'
MESSAGES['Separated by spaces. Empty asks for what the server itself names.'] = 'Séparées par des espaces. Vide demande ce que le serveur lui-même indique.'
MESSAGES['One shared sign-in for everyone allowed to use this server'] = 'Une connexion partagée pour tous ceux qui peuvent utiliser ce serveur'
MESSAGES["Off, each person signs in with an account of their own, and a person who has not is not offered this server's tools. On, an administrator signs in once and everyone acts as that account: whatever it may read or change there, every one of them may, through a model."] = "Désactivé, chacun se connecte avec son propre compte, et les outils de ce serveur ne sont pas proposés à qui ne l'a pas fait. Activé, un administrateur se connecte une fois et tout le monde agit sous ce compte : tout ce qu'il peut y lire ou y modifier, chacun d'eux le peut, par l'intermédiaire d'un modèle."
MESSAGES['Signed in now: %(count)s. Changing the address or the client signs everyone out.'] = "Connectés en ce moment : %(count)s. Changer l'adresse ou le client déconnecte tout le monde."
MESSAGES['Sign in to an MCP server'] = 'Se connecter à un serveur MCP'
MESSAGES["Signed in. The server's tools are offered in your chats from now on. You can close this tab."] = 'Connecté. Les outils du serveur sont désormais proposés dans vos conversations. Vous pouvez fermer cet onglet.'
MESSAGES['Server'] = 'Serveur'
MESSAGES['Address'] = 'Adresse'
MESSAGES['This server has one shared sign-in. Everyone allowed to use it acts as the account you sign in with.'] = "Ce serveur a une connexion partagée. Tous ceux qui peuvent l'utiliser agissent sous le compte avec lequel vous vous connectez."
MESSAGES['You reached this instance over plain HTTP. Most providers only send a sign-in back to an https address, and may refuse this one.'] = 'Vous avez atteint cette instance en HTTP non chiffré. La plupart des fournisseurs ne renvoient une connexion que vers une adresse https et peuvent refuser celle-ci.'
MESSAGES["The provider's page is ready."] = 'La page du fournisseur est prête.'
MESSAGES['Continue to the provider'] = 'Continuer vers le fournisseur'
MESSAGES["You are sent to the server's own sign-in page and come back here. This instance keeps the sign-in encrypted and never shows it."] = "Vous êtes envoyé vers la page de connexion du serveur lui-même, puis vous revenez ici. Cette instance conserve la connexion chiffrée et ne l'affiche jamais."
MESSAGES['This server has one shared sign-in, which an administrator makes.'] = 'Ce serveur a une connexion partagée, établie par un administrateur.'
MESSAGES['Back to settings'] = 'Retour aux paramètres'
MESSAGES['signed in'] = 'connecté'
MESSAGES['as %(account)s'] = 'en tant que %(account)s'
MESSAGES['by %(who)s'] = 'par %(who)s'
MESSAGES['renewed by itself'] = "renouvelée d'elle-même"
MESSAGES['until %(when)s'] = "jusqu'au %(when)s"
MESSAGES['needs sign-in'] = 'connexion nécessaire'
MESSAGES['not signed in'] = 'non connecté'
MESSAGES['%Y-%m-%d %H:%M'] = '%Y-%m-%d %H:%M'
MESSAGES['Sign-ins to MCP servers'] = 'Connexions aux serveurs MCP'
MESSAGES["These servers are used with an account of your own there. A server's tools are offered in your chats while you are signed in to it."] = "Ces serveurs s'utilisent avec un compte à vous chez eux. Les outils d'un serveur sont proposés dans vos conversations tant que vous y êtes connecté."
MESSAGES['Added %(name)s. Sign in to it to discover its tools.'] = '%(name)s ajouté. Connectez-vous-y pour découvrir ses outils.'
MESSAGES['Signed out of %(name)s, and its provider withdrew the sign-in.'] = 'Déconnecté de %(name)s, et son fournisseur a retiré la connexion.'
MESSAGES['Signed out of %(name)s.'] = 'Déconnecté de %(name)s.'
MESSAGES['This cell is longer than is shown here.'] = 'Cette cellule est plus longue que ce qui est affiché ici.'
MESSAGES['A picture the notebook made'] = 'Une image produite par le notebook'
MESSAGES['An output of the type %(type)s is not shown here.'] = "Une sortie de type %(type)s n'est pas affichée ici."
MESSAGES['This notebook has no cells.'] = "Ce notebook n'a aucune cellule."
MESSAGES['%(n)s more cells are not shown.'] = '%(n)s autres cellules ne sont pas affichées.'
MESSAGES['Show as text'] = 'Afficher comme texte'
MESSAGES['%(name)s, drawn sealed off from this application'] = "%(name)s, dessiné à l'écart de cette application"
MESSAGES['What is inside this kind of archive cannot be listed here.'] = "Le contenu de ce type d'archive ne peut pas être listé ici."
MESSAGES['This archive could not be read.'] = "Cette archive n'a pas pu être lue."
MESSAGES['Only the first %(n)s entries are listed.'] = 'Seules les %(n)s premières entrées sont listées.'
MESSAGES['%(n)s entries. Nothing is unpacked here.'] = "%(n)s entrées. Rien n'est décompressé ici."
MESSAGES['There is no viewer for this kind of file.'] = "Il n'y a pas de visionneuse pour ce type de fichier."
MESSAGES['Only the first rows and columns are laid out. The text has all of it.'] = 'Seules les premières lignes et colonnes sont mises en tableau. Le texte contient tout.'
MESSAGES['Show as a table'] = 'Afficher comme tableau'
MESSAGES['This file could not be shown here. It can still be downloaded.'] = "Ce fichier n'a pas pu être affiché ici. Il peut toujours être téléchargé."
MESSAGES['More pages'] = 'Pages suivantes'
MESSAGES['This model is stored in a way this viewer cannot read. It can still be downloaded.'] = "Ce modèle est enregistré d'une façon que cette visionneuse ne sait pas lire. Il peut toujours être téléchargé."
MESSAGES['This model keeps its data in other files, which cannot be read here. It can still be downloaded.'] = "Ce modèle garde ses données dans d'autres fichiers, qui ne peuvent pas être lus ici. Il peut toujours être téléchargé."
MESSAGES['This browser cannot draw 3D here.'] = 'Ce navigateur ne peut pas dessiner de 3D ici.'
MESSAGES['Drag to turn it, scroll to zoom.'] = 'Faites glisser pour le tourner, défiler pour zoomer.'
MESSAGES['Only part of this model is drawn.'] = 'Seule une partie de ce modèle est dessinée.'

# --- The unified Connections, Models and Media pages (2.x): 171 strings ---
MESSAGES['Test'] = 'Tester'
MESSAGES['Media'] = 'Médias'
MESSAGES['%(name)s is on. Switch it off — applies at once.'] = '%(name)s est activé. Le désactiver — effet immédiat.'
MESSAGES['%(name)s is off. Switch it on — applies at once.'] = "%(name)s est désactivé. L'activer — effet immédiat."
MESSAGES['Applies at once'] = 'Effet immédiat'
MESSAGES['Off'] = 'Inactif'
MESSAGES['Sections'] = 'Sections'
MESSAGES['Where it is'] = 'Où elle se trouve'
MESSAGES['Enabled — its models are offered'] = 'Activée — ses modèles sont proposés'
MESSAGES['Options'] = 'Options'
MESSAGES['Longest generation, in seconds'] = 'Génération la plus longue, en secondes'
MESSAGES['A generation is tens of seconds, and a queue in front of it can be minutes. After this long the reply stops waiting.'] = "Une génération prend des dizaines de secondes, et une file d'attente devant elle peut durer des minutes. Passé ce délai, la réponse cesse d'attendre."
MESSAGES["Preserve VRAM: unload the chat's model while this ComfyUI draws"] = 'Préserver la VRAM : décharger le modèle de la conversation pendant que ce ComfyUI dessine'
MESSAGES["For a machine that cannot hold a chat model and a checkpoint at once. The chat's connection is asked to unload (its Unload URL), and the ComfyUI is freed afterwards. It makes every picture slower; leave it off where there is memory for both."] = 'Pour une machine qui ne peut pas tenir à la fois un modèle de conversation et un checkpoint. La connexion de la conversation est priée de décharger (son URL de déchargement), puis le ComfyUI est libéré. Chaque image en est ralentie ; laissez désactivé là où il y a de la mémoire pour les deux.'
MESSAGES['What it was found to have'] = "Ce qu'on y a trouvé"
MESSAGES['%(samplers)s samplers and %(schedulers)s schedulers. Its checkpoints are under Models. Test asks again.'] = '%(samplers)s samplers et %(schedulers)s schedulers. Ses checkpoints sont sous Modèles. Tester repose la question.'
MESSAGES["Everything this connection offers: the chat models it lists, and the speech and picture models added to it. A line opens the model's own page."] = "Tout ce qu'offre cette connexion : les modèles de conversation qu'elle liste, et les modèles de voix et d'image qui lui ont été ajoutés. Une ligne ouvre la page propre au modèle."
MESSAGES["A ComfyUI's models are its checkpoints. Refresh asks it which it has; a new one arrives switched off, so a list you narrowed stays narrow."] = "Les modèles d'un ComfyUI sont ses checkpoints. Actualiser lui demande lesquels il possède ; un nouveau arrive désactivé, de sorte qu'une liste que vous avez restreinte le reste."
MESSAGES["A speech server's models are the ids it is asked with: one that transcribes, one that reads aloud. They are typed, not found."] = "Les modèles d'un serveur vocal sont les id avec lesquels on l'interroge : un qui transcrit, un qui lit à voix haute. Ils sont saisis, non détectés."
MESSAGES['Refresh from the provider'] = 'Actualiser depuis le fournisseur'
MESSAGES['No models here yet.'] = 'Pas encore de modèles ici.'
MESSAGES['Add a model'] = 'Ajouter un modèle'
MESSAGES['Capability'] = 'Capacité'
MESSAGES['Model id'] = 'Id du modèle'
MESSAGES['As the provider spells it: the name sent with every request.'] = "Tel que le fournisseur l'écrit : le nom envoyé avec chaque requête."
MESSAGES['This provider documents: %(models)s.'] = 'Ce fournisseur documente : %(models)s.'
MESSAGES['Add model'] = 'Ajouter le modèle'
MESSAGES['Speech and pictures for its own chats'] = 'Voix et images pour ses propres conversations'
MESSAGES["A chat whose model is on this connection uses these when the switch is on and a model of that kind is ticked — the first ticked one. Otherwise, and once when this connection's own does not answer, the instance's default under Media is used; the result says which answered. A chat on another connection is never sent here unless you make one of these the default there."] = "Une conversation dont le modèle est sur cette connexion les utilise quand l'interrupteur est activé et qu'un modèle de ce type est coché — le premier coché. Sinon, et une fois lorsque celui de cette connexion ne répond pas, c'est le modèle par défaut de l'instance, sous Médias, qui est utilisé ; le résultat indique lequel a répondu. Une conversation sur une autre connexion n'est jamais envoyée ici, sauf si vous faites de l'un de ceux-ci le modèle par défaut là-bas."
MESSAGES['Its media models'] = 'Ses modèles médias'
MESSAGES["Ticked is on. A model's voice, options and price are on its own page; new ones are added under Models."] = "Coché signifie activé. La voix, les options et le prix d'un modèle sont sur sa propre page ; les nouveaux s'ajoutent sous Modèles."
MESSAGES['None yet. Add a speech or picture model under Models.'] = "Aucun pour l'instant. Ajoutez un modèle de voix ou d'image sous Modèles."
MESSAGES['A workflow is a ComfyUI graph with holes where the prompt, the checkpoint and the numbers go. A model picks one by the name and description you give it.'] = "Un workflow est un graphe ComfyUI avec des trous là où vont le prompt, le checkpoint et les nombres. Un modèle en choisit un d'après le nom et la description que vous lui donnez."
MESSAGES['every ComfyUI'] = 'tous les ComfyUI'
MESSAGES['The first in the list'] = 'Le premier de la liste'
MESSAGES['Used when neither the model nor the chat names one.'] = "Utilisé quand ni le modèle ni la conversation n'en désigne un."
MESSAGES['No workflow yet. Without one this ComfyUI has nothing to draw with.'] = "Pas encore de workflow. Sans workflow, ce ComfyUI n'a rien avec quoi dessiner."
MESSAGES['Remove this connection'] = 'Retirer cette connexion'
MESSAGES['Its models go with it: %(chat)s listed and %(media)s added. Existing chats keep their history, and a chat on one of its models has to be moved to another model to go on.'] = "Ses modèles partent avec elle : %(chat)s listés et %(media)s ajoutés. Les conversations existantes gardent leur historique, et une conversation sur l'un de ses modèles doit être déplacée vers un autre modèle pour continuer."
MESSAGES['Its workflows stay, for every ComfyUI.'] = 'Ses workflows restent, pour tous les ComfyUI.'
MESSAGES['One of its models is a default under Media. Removing it leaves that default pointing at nothing until you choose another there: nothing is quietly served in its place.'] = "L'un de ses modèles est un choix par défaut sous Médias. La retirer laisse ce choix par défaut ne pointer vers rien jusqu'à ce que vous en choisissiez un autre là-bas : rien n'est servi discrètement à sa place."
MESSAGES['Add connection'] = 'Ajouter une connexion'
MESSAGES['What kind of connection'] = 'Quel type de connexion'
MESSAGES['What is at the address? The kind decides which questions the form asks, and what the connection can offer.'] = "Qu'y a-t-il à cette adresse ? Le type décide des questions que pose le formulaire et de ce que la connexion peut offrir."
MESSAGES['http://workstation:8188'] = 'http://workstation:8188'
MESSAGES['http://workstation:8000/v1'] = 'http://workstation:8000/v1'
MESSAGES['Where the ComfyUI answers, without a path. Its checkpoints, samplers and schedulers are asked for as soon as it is added.'] = "Là où le ComfyUI répond, sans chemin. Ses checkpoints, samplers et schedulers sont demandés dès qu'il est ajouté."
MESSAGES['The address whose <code>/audio/transcriptions</code> and <code>/audio/speech</code> are asked, usually ending in <code>/v1</code>. One server may do both, or only one.'] = "L'adresse dont <code>/audio/transcriptions</code> et <code>/audio/speech</code> sont interrogés, se terminant généralement par <code>/v1</code>. Un même serveur peut faire les deux, ou un seul."
MESSAGES['Speech'] = 'Voix'
MESSAGES["A connection is anything this instance reaches at an address: a provider of chat models, a ComfyUI that draws, a server that transcribes and reads aloud. What each one offers are models, listed under Models; a line here opens the connection's own page."] = 'Une connexion est tout ce que cette instance atteint à une adresse : un fournisseur de modèles de conversation, un ComfyUI qui dessine, un serveur qui transcrit et lit à voix haute. Ce que chacune offre, ce sont des modèles, listés sous Modèles ; une ligne ici ouvre la page propre à la connexion.'
MESSAGES['No roads lead anywhere yet. Add a connection and its models appear under Models.'] = 'Aucune route ne mène encore nulle part. Ajoutez une connexion et ses modèles apparaîtront sous Modèles.'
MESSAGES['no models'] = 'aucun modèle'
MESSAGES['Speech and pictures, for the whole instance: whether each is on, which model is the default, and what is not any one model\'s. Where it comes from is a <a href="/admin/connections">connection</a>, and how a model is asked is on the <a href="/admin/models">model\'s</a> own page.'] = 'Voix et images, pour toute l\'instance : si chacune est activée, quel modèle est celui par défaut, et ce qui ne relève d\'aucun modèle en particulier. D\'où cela vient, c\'est une <a href="/admin/connections">connexion</a>, et la façon dont un modèle est interrogé se trouve sur la page propre au <a href="/admin/models">modèle</a>.'
MESSAGES['Dictation is on'] = 'La dictée est activée'
MESSAGES['Read-aloud is on'] = 'La lecture à voix haute est activée'
MESSAGES['Image generation is on'] = "La génération d'images est activée"
MESSAGES["Off is off for every source, a connection's own included."] = 'Désactivé vaut pour toutes les sources, y compris celle propre à une connexion.'
MESSAGES['An address from an older release (it becomes a connection at the next start)'] = "Une adresse issue d'une version antérieure (elle devient une connexion au prochain démarrage)"
MESSAGES['Not chosen yet'] = 'Pas encore choisi'
MESSAGES['(no longer available)'] = "(n'est plus disponible)"
MESSAGES['Chosen from the models that are added and switched on. It serves every chat whose own connection has none of its own.'] = "Choisi parmi les modèles ajoutés et activés. Il sert toute conversation dont la propre connexion n'en a pas."
MESSAGES["Open the default model's page"] = 'Ouvrir la page du modèle par défaut'
MESSAGES['The model chosen as the default can no longer serve: it was removed, switched off, or its connection was. Until you choose again nothing is served by default.'] = "Le modèle choisi par défaut ne peut plus servir : il a été retiré ou désactivé, ou sa connexion l'a été. Tant que vous n'aurez pas choisi de nouveau, rien n'est servi par défaut."
MESSAGES['No model of this kind is added yet. Add one on a <a href="/admin/connections">connection</a>\'s Models tab.'] = 'Aucun modèle de ce type n\'est encore ajouté. Ajoutez-en un dans l\'onglet Modèles d\'une <a href="/admin/connections">connexion</a>.'
MESSAGES['The order sources are tried in'] = "L'ordre dans lequel les sources sont essayées"
MESSAGES["The chat's own connection, where that connection is set to use its own:"] = 'La propre connexion de la conversation, lorsque cette connexion est réglée pour utiliser les siens :'
MESSAGES['none is, at present.'] = "aucune pour l'instant."
MESSAGES['The default above:'] = 'Le modèle par défaut ci-dessus :'
MESSAGES['nothing.'] = 'rien.'
MESSAGES["One step, in this direction only, and the answer says which source gave it. A chat on a local model is never sent to a provider unless that provider's model is the default here."] = "Une seule étape, dans ce sens uniquement, et la réponse indique quelle source l'a fournie. Une conversation sur un modèle local n'est jamais envoyée à un fournisseur, sauf si le modèle de ce fournisseur est ici celui par défaut."
MESSAGES['Read replies aloud by default'] = 'Lire les réponses à voix haute par défaut'
MESSAGES["Where each person's own setting starts. It forces nothing on anyone."] = "Le point de départ du réglage propre à chaque personne. Cela n'impose rien à personne."
MESSAGES['Review of generated pictures'] = 'Examen des images générées'
MESSAGES["A vision model looks at what a ComfyUI drew and says whether to keep it. A provider's model is never reviewed: every retry would be a picture somebody pays for."] = "Un modèle de vision regarde ce qu'un ComfyUI a dessiné et dit s'il faut le garder. Le modèle d'un fournisseur n'est jamais examiné : chaque nouvelle tentative serait une image que quelqu'un paie."
MESSAGES['Review each picture before it is kept'] = 'Examiner chaque image avant de la garder'
MESSAGES["The chat's own, when it has vision"] = "Celui de la conversation, s'il a la vision"
MESSAGES['Only models marked as having vision can review.'] = 'Seuls les modèles marqués comme dotés de la vision peuvent examiner.'
MESSAGES['Tries'] = 'Tentatives'
MESSAGES['How many pictures may be drawn for one request before the last is kept.'] = "Combien d'images peuvent être dessinées pour une demande avant que la dernière soit gardée."
MESSAGES['Limits and price'] = 'Limites et prix'
MESSAGES['Pictures per API request'] = 'Images par requête API'
MESSAGES['The most one <code>/v1/images/generations</code> may ask for.'] = "Le maximum qu'un appel à <code>/v1/images/generations</code> peut demander."
MESSAGES['Price per picture'] = 'Prix par image'
MESSAGES['For a picture a ComfyUI draws, unless its checkpoint has a price of its own.'] = 'Pour une image dessinée par un ComfyUI, sauf si son checkpoint a son propre prix.'
MESSAGES['Instructions to the model'] = 'Instructions au modèle'
MESSAGES["Given to every model that can draw, beside the tool's own guidance. Where “always add these words to the negative prompt” lives."] = "Données à chaque modèle capable de dessiner, en plus des consignes propres à l'outil. C'est ici que va « ajoute toujours ces mots au prompt négatif »."
MESSAGES['Drawing defaults for a ComfyUI'] = 'Valeurs de dessin par défaut pour un ComfyUI'
MESSAGES["What a generation uses when neither the request nor the checkpoint's own page says. Empty is no opinion: the built-in floor applies."] = "Ce qu'une génération utilise quand ni la demande ni la page propre au checkpoint ne le précisent. Vide signifie sans avis : le plancher intégré s'applique."
MESSAGES['CFG'] = 'CFG'
MESSAGES['Pictures per run'] = 'Images par exécution'
MESSAGES['What to keep out of every picture, unless the request says its own.'] = "Ce qu'il faut écarter de chaque image, sauf si la demande précise le sien."
MESSAGES['Kept and listed. Nothing on this instance asks a model of this capability for anything yet.'] = 'Conservé et listé. Rien sur cette instance ne demande encore quoi que ce soit à un modèle de cette capacité.'
MESSAGES["There is no Test for a provider's picture model: the only test would be a picture somebody pays for."] = "Il n'y a pas de Tester pour le modèle d'image d'un fournisseur : le seul test serait une image que quelqu'un paie."
MESSAGES['For whoever administers this instance next: what it is, and why it is here.'] = "Pour la prochaine personne qui administrera cette instance : ce que c'est, et pourquoi c'est là."
MESSAGES['On — may be used'] = 'Activé — peut être utilisé'
MESSAGES['Off, it cannot be the default and is not offered to a chat.'] = "Désactivé, il ne peut pas être le modèle par défaut et n'est proposé à aucune conversation."
MESSAGES["Off, it serves neither its connection's own chats nor as the default."] = 'Désactivé, il ne sert ni les conversations de sa propre connexion ni comme modèle par défaut.'
MESSAGES["This model's connection is a subscription. What it does is counted and never priced: a figure would be made up."] = "La connexion de ce modèle est un abonnement. Ce qu'il fait est compté et jamais chiffré : un montant serait inventé."
MESSAGES["What one picture from this checkpoint costs. Empty takes the instance's price per picture, under Media."] = "Ce que coûte une image de ce checkpoint. Vide reprend le prix par image de l'instance, sous Médias."
MESSAGES["In the connection's currency, in the unit the provider bills in. Empty is free, which is what a server of your own is."] = "Dans la devise de la connexion, dans l'unité de facturation du fournisseur. Vide signifie gratuit, ce qu'est un serveur à vous."
MESSAGES['How this model is asked'] = 'Comment ce modèle est interrogé'
MESSAGES["Each of these is this model's own. An empty box is no opinion: the instance's setting, or the provider's own default, applies."] = "Chacun de ces réglages est propre à ce modèle. Un champ vide signifie sans avis : le réglage de l'instance, ou la valeur par défaut du fournisseur, s'applique."
MESSAGES["The server's own"] = 'Celle du serveur'
MESSAGES['Read in when a person has chosen none of their own.'] = "Utilisée pour lire quand une personne n'en a pas choisi une elle-même."
MESSAGES["0.25 to 4. A person's own speed wins."] = "De 0,25 à 4. La vitesse propre à une personne l'emporte."
MESSAGES['Audio format'] = 'Format audio'
MESSAGES['What the model is asked to answer in.'] = 'Le format dans lequel le modèle doit répondre.'
MESSAGES['Language hint'] = 'Indication de langue'
MESSAGES['A code such as en or sk. Empty lets the model detect it, which it usually does best.'] = "Un code tel que en ou sk. Vide laisse le modèle la détecter, ce qu'il fait généralement le mieux."
MESSAGES['More is slower, not always better.'] = "Plus, c'est plus lent, pas toujours mieux."
MESSAGES['How closely to follow the prompt.'] = 'À quel point suivre le prompt.'
MESSAGES['Voices'] = 'Voix'
MESSAGES['one voice per line'] = 'une voix par ligne'
MESSAGES['The voices this model has, one per line: what a person chooses from where this model is the default. Empty asks the server each time.'] = 'Les voix de ce modèle, une par ligne : ce parmi quoi une personne choisit là où ce modèle est celui par défaut. Vide interroge le serveur à chaque fois.'
MESSAGES['Ask the server for its voices'] = 'Demander ses voix au serveur'
MESSAGES['Sizes'] = 'Tailles'
MESSAGES['Width x height, one per line; the first is what a picture is drawn at when nothing asks for a size.'] = "Largeur x hauteur, une par ligne ; la première est la taille à laquelle une image est dessinée quand rien n'en demande une."
MESSAGES['Remove this model'] = 'Retirer ce modèle'
MESSAGES['It is taken off its connection, with its options and its price. Nothing is deleted at the provider.'] = "Il est retiré de sa connexion, avec ses options et son prix. Rien n'est supprimé chez le fournisseur."
MESSAGES['A checkpoint the ComfyUI still has comes back, switched off, at the next refresh.'] = 'Un checkpoint que le ComfyUI possède encore revient, désactivé, à la prochaine actualisation.'
MESSAGES['This is a default under Media. Removing it leaves that default pointing at nothing until you choose another there: nothing is quietly served in its place.'] = "C'est un choix par défaut sous Médias. Le retirer laisse ce choix par défaut ne pointer vers rien jusqu'à ce que vous en choisissiez un autre là-bas : rien n'est servi discrètement à sa place."
MESSAGES['Remove the model “%(name)s” from %(connection)s?'] = 'Retirer le modèle « %(name)s » de %(connection)s ?'
MESSAGES['Icon'] = 'Icône'
MESSAGES['Limits'] = 'Limites'
MESSAGES['Longest reply'] = 'Réponse la plus longue'
MESSAGES['The endpoint says this model writes at most %(n)s tokens in one reply. A ceiling only: no request asks for all of it by default.'] = "Le point d'accès indique que ce modèle écrit au plus %(n)s jetons en une réponse. Un plafond seulement : aucune requête n'en demande la totalité par défaut."
MESSAGES['The endpoint does not say how much this model can write in one reply.'] = "Le point d'accès n'indique pas combien ce modèle peut écrire en une réponse."
MESSAGES['Pages and plans'] = 'Pages et forfaits'
MESSAGES['Interactive use only'] = 'Usage interactif uniquement'
MESSAGES['Yes — from its connection, <a href="/admin/connections/%(id)s">%(name)s</a>, a provider\'s plan: a person\'s own turns only, never scheduled or background work.'] = 'Oui — de par sa connexion, <a href="/admin/connections/%(id)s">%(name)s</a>, le forfait d\'un fournisseur : uniquement les tours d\'une personne, jamais de travail planifié ni d\'arrière-plan.'
MESSAGES['No. Its connection allows scheduled and background work.'] = "Non. Sa connexion autorise le travail planifié et d'arrière-plan."
MESSAGES["Every model of every connection, whatever it is for: chat, embedding, speech, pictures. A line opens the model's own page; the switch at its end turns it on or off at once."] = "Tous les modèles de toutes les connexions, quel que soit leur usage : conversation, embeddings, voix, images. Une ligne ouvre la page propre au modèle ; l'interrupteur au bout l'active ou le désactive immédiatement."
MESSAGES['The order of the chat models here is the order people see in the picker, and the <strong>default</strong> is what a new chat starts with.'] = "L'ordre des modèles de conversation ici est celui que les gens voient dans le sélecteur, et le modèle <strong>par défaut</strong> est celui avec lequel une nouvelle conversation commence."
MESSAGES['Every capability'] = 'Toutes les capacités'
MESSAGES['On or off'] = 'Activé ou désactivé'
MESSAGES['On and off'] = 'Activés et désactivés'
MESSAGES['Select every chat model on this page'] = 'Sélectionner tous les modèles de conversation de cette page'
MESSAGES["Drag a chat model's handle to put the picker in order."] = "Faites glisser la poignée d'un modèle de conversation pour ordonner le sélecteur."
MESSAGES['Every ComfyUI'] = 'Tous les ComfyUI'
MESSAGES["The ComfyUI this graph was written for: it needs that one's nodes and models. Offered only where that ComfyUI draws."] = 'Le ComfyUI pour lequel ce graphe a été écrit : il a besoin de ses nœuds et de ses modèles. Proposé uniquement là où ce ComfyUI dessine.'
MESSAGES['%(name)s was a default under Media. Choose another there: until then nothing is served by default.'] = "%(name)s était un choix par défaut sous Médias. Choisissez-en un autre là-bas : d'ici là, rien n'est servi par défaut."
MESSAGES['Overview'] = "Vue d'ensemble"
MESSAGES['That page does not exist.'] = "Cette page n'existe pas."
MESSAGES["A server of your own, or any cloud that speaks OpenAI's API. Chat and embedding models; speech and pictures too where it has them."] = "Un serveur à vous, ou n'importe quel cloud qui parle l'API d'OpenAI. Modèles de conversation et d'embedding ; voix et images aussi, là où il en a."
MESSAGES['Chat models, and its speech and picture models.'] = "Modèles de conversation, et ses modèles de voix et d'image."
MESSAGES['Chat models.'] = 'Modèles de conversation.'
MESSAGES['Chat models, with a balance to read.'] = 'Modèles de conversation, avec un solde consultable.'
MESSAGES["Many providers' chat models behind one key."] = 'Les modèles de conversation de nombreux fournisseurs derrière une seule clé.'
MESSAGES['Qwen and more, paid as used: chat, speech and picture models.'] = "Qwen et d'autres, payés à l'usage : modèles de conversation, de voix et d'image."
MESSAGES["A subscription, for a person's own turns only."] = "Un abonnement, uniquement pour les tours d'une personne."
MESSAGES['A server that transcribes and reads aloud, such as whisper.cpp or Kokoro. No chat models.'] = 'Un serveur qui transcrit et lit à voix haute, comme whisper.cpp ou Kokoro. Pas de modèles de conversation.'
MESSAGES['Pictures drawn with your own workflows and checkpoints. No chat models.'] = 'Des images dessinées avec vos propres workflows et checkpoints. Pas de modèles de conversation.'
MESSAGES['This connection cannot have a model of that kind.'] = 'Cette connexion ne peut pas avoir de modèle de ce type.'
MESSAGES["Type the model's id."] = "Saisissez l'id du modèle."
MESSAGES['That model is already here.'] = 'Ce modèle est déjà ici.'
MESSAGES['This connection has as many models as it can keep.'] = "Cette connexion a autant de modèles qu'elle peut en garder."
MESSAGES["%(name)s · the chat's checkpoint, or its first"] = '%(name)s · le checkpoint de la conversation, sinon son premier'
MESSAGES['The server listed no voices. Type them below.'] = "Le serveur n'a listé aucune voix. Saisissez-les ci-dessous."
MESSAGES['Found %(count)s voices.'] = '%(count)s voix trouvées.'
MESSAGES['Only a model that is switched on, on a connection that is on, can be the default.'] = 'Seul un modèle activé, sur une connexion activée, peut être le modèle par défaut.'
MESSAGES['Removed.'] = 'Retiré.'
MESSAGES['Limits and reasoning'] = 'Limites et raisonnement'
MESSAGES['Speech server (OpenAI-compatible transcriptions and speech)'] = 'Serveur vocal (transcription et synthèse vocale compatibles OpenAI)'
MESSAGES['Picture editing'] = "Retouche d'images"
MESSAGES['Video'] = 'Vidéo'
MESSAGES['Music'] = 'Musique'
MESSAGES['3D models'] = 'Modèles 3D'
MESSAGES['The ComfyUI has this checkpoint.'] = 'Le ComfyUI possède ce checkpoint.'
MESSAGES['The ComfyUI answered, and does not list this checkpoint.'] = 'Le ComfyUI a répondu, et ne liste pas ce checkpoint.'
MESSAGES['There is nothing to try for this model without generating something.'] = "Il n'y a rien à essayer pour ce modèle sans générer quelque chose."
MESSAGES['%(name)s has no model switched on yet. Add one under Models, then test again.'] = "%(name)s n'a encore aucun modèle activé. Ajoutez-en un sous Modèles, puis testez de nouveau."
MESSAGES['Import a workflow'] = 'Importer un workflow'
MESSAGES['Starters for the other kinds'] = 'Workflows de départ pour les autres types'
MESSAGES["One way to make each kind of thing, built on ComfyUI's own nodes. Each names model files you must have, and none has been run against your ComfyUI: add one, press Test on its page, and switch it on once Test passes."] = "Une façon de produire chaque type de chose, construite sur les nœuds propres à ComfyUI. Chacun nomme des fichiers de modèle que vous devez avoir, et aucun n'a été exécuté sur votre ComfyUI : ajoutez-en un, appuyez sur Tester sur sa page, et activez-le une fois que Tester réussit."
MESSAGES['For pictures. Which workflow makes an edit, a video, music or a 3D model is chosen under Media.'] = 'Pour les images. Le workflow qui produit une retouche, une vidéo, de la musique ou un modèle 3D se choisit sous Médias.'
MESSAGES['This is on'] = "C'est activé"
MESSAGES['On a ComfyUI, add a workflow of this kind on its Workflows tab: a starter is offered there.'] = 'Sur un ComfyUI, ajoutez un workflow de ce type dans son onglet Workflows : un workflow de départ y est proposé.'
MESSAGES['This takes minutes, so it runs as a job: the chat is answered at once and told when it is ready.'] = "Cela prend des minutes, donc cela s'exécute comme un travail : le chat reçoit une réponse aussitôt et est prévenu quand c'est prêt."
MESSAGES["A ComfyUI makes these with a workflow of this kind; a provider with a model of this kind. A provider's model has its own price on its page."] = "Un ComfyUI les produit avec un workflow de ce type ; un fournisseur, avec un modèle de ce type. Le modèle d'un fournisseur a son propre prix sur sa page."
MESSAGES['Price on a ComfyUI'] = 'Prix sur un ComfyUI'
MESSAGES['Longest, in seconds'] = 'Durée maximale, en secondes'
MESSAGES['Largest file kept, in MB'] = 'Plus gros fichier conservé, en MB'
MESSAGES['Jobs one person may have at once'] = "Travaux qu'une personne peut avoir en même temps"
MESSAGES['For video, music and 3D models together.'] = 'Pour la vidéo, la musique et les modèles 3D réunis.'
MESSAGES['Give up after, in minutes'] = 'Abandonner après, en minutes'
MESSAGES["A starter: it was written from ComfyUI's stock nodes and has not been run against your ComfyUI. It is added switched off."] = "Un workflow de départ : il a été écrit à partir des nœuds standard de ComfyUI et n'a pas été exécuté sur votre ComfyUI. Il est ajouté désactivé."
MESSAGES['Imported and not saved yet: look the placeholders over, give it a name, and add it. It is added switched off.'] = 'Importé et pas encore enregistré : parcourez les variables, donnez-lui un nom et ajoutez-le. Il est ajouté désactivé.'
MESSAGES['After adding it, press Test on its page; switch it on once Test passes.'] = "Après l'avoir ajouté, appuyez sur Tester sur sa page ; activez-le une fois que Tester réussit."
MESSAGES['What it makes'] = "Ce qu'il produit"
MESSAGES['A picture, an edited picture, a video, music or a 3D model. It decides which tool uses it and which file is taken from what the run saves.'] = "Une image, une image retouchée, une vidéo, de la musique ou un modèle 3D. Cela détermine quel outil l'utilise et quel fichier est pris parmi ce que l'exécution enregistre."
MESSAGES['What this workflow uses'] = 'Ce que ce workflow utilise'
MESSAGES['Placeholders it uses'] = "Variables qu'il utilise"
MESSAGES['Its kind requires'] = 'Son type exige'
MESSAGES['(missing)'] = '(manquante)'
MESSAGES['Model files it expects'] = "Fichiers de modèle qu'il attend"
MESSAGES['None named outright.'] = 'Aucun nommé explicitement.'
MESSAGES["The files must be in the ComfyUI's model folders under exactly these names. Nothing here checks that: Test does."] = "Les fichiers doivent se trouver dans les dossiers de modèles du ComfyUI sous ces noms exacts. Rien ici ne le vérifie : c'est Tester qui le fait."
MESSAGES['Last test failed: %(why)s'] = 'Le dernier test a échoué : %(why)s'
MESSAGES['Last test passed.'] = 'Le dernier test a réussi.'
MESSAGES['Not tested against a ComfyUI yet.'] = 'Pas encore testé sur un ComfyUI.'
MESSAGES['Runs the saved workflow once against its ComfyUI. It can take minutes.'] = 'Exécute une fois le workflow enregistré sur son ComfyUI. Cela peut prendre des minutes.'
MESSAGES['Test this workflow'] = 'Tester ce workflow'
MESSAGES['Paste or choose a workflow exported from ComfyUI with <strong>Export (API)</strong>. You are shown where placeholders would go before anything is changed, and nothing is saved until you add it.'] = "Collez ou choisissez un workflow exporté depuis ComfyUI avec <strong>Export (API)</strong>. On vous montre où iraient les variables avant que quoi que ce soit ne soit modifié, et rien n'est enregistré tant que vous ne l'ajoutez pas."
MESSAGES['A file'] = 'Un fichier'
MESSAGES['Or pasted'] = 'Ou collé'
MESSAGES['Read it'] = 'Le lire'
MESSAGES['%(n)s nodes were read. Below is each place a placeholder is proposed, from what kind of node it is. Untick what you do not want; nothing else in the workflow is touched.'] = "%(n)s nœuds ont été lus. Ci-dessous, chaque endroit où une variable est proposée, selon le type de nœud. Décochez ce que vous ne voulez pas ; rien d'autre dans le workflow n'est touché."
MESSAGES['Read from its save nodes. Change it if that is wrong.'] = "Lu depuis ses nœuds d'enregistrement. Modifiez-le si c'est faux."
MESSAGES['in node %(node)s (%(cls)s), input %(input)s'] = 'dans le nœud %(node)s (%(cls)s), entrée %(input)s'
MESSAGES['now: %(value)s'] = 'actuellement : %(value)s'
MESSAGES['Nothing was proposed.'] = "Rien n'a été proposé."
MESSAGES['Use these and continue'] = 'Utiliser celles-ci et continuer'
MESSAGES['Waiting to start'] = 'En attente de démarrage'
MESSAGES['Being made'] = 'En cours de création'
MESSAGES['Cancelled'] = 'Annulé'
MESSAGES['Given up on'] = 'Abandonné'
MESSAGES['A workflow of this kind needs %(placeholder)s, and this one never uses it.'] = "Un workflow de ce type a besoin de %(placeholder)s, et celui-ci ne l'utilise jamais."
MESSAGES['There is no ComfyUI connection to test it on.'] = "Il n'y a aucune connexion ComfyUI sur laquelle le tester."
MESSAGES['It did not pass: %(why)s'] = "Il n'a pas réussi : %(why)s"
MESSAGES['It ran on %(name)s and made: %(what)s'] = "Il s'est exécuté sur %(name)s et a produit : %(what)s"
MESSAGES['That job no longer exists.'] = "Ce travail n'existe plus."
MESSAGES['per second'] = 'par seconde'
MESSAGES['per track'] = 'par morceau'
MESSAGES['per model'] = 'par modèle'
MESSAGES['What came back is not a picture.'] = "Ce qui est revenu n'est pas une image."
MESSAGES['What came back is not a video.'] = "Ce qui est revenu n'est pas une vidéo."
MESSAGES['What came back is not sound.'] = "Ce qui est revenu n'est pas du son."
MESSAGES['What came back is not a 3D model this instance knows.'] = "Ce qui est revenu n'est pas un modèle 3D que cette instance connaît."
MESSAGES['The file could not be given a name.'] = "Le fichier n'a pas pu recevoir de nom."
MESSAGES['That is not a picture this instance can send.'] = "Ce n'est pas une image que cette instance peut envoyer."
MESSAGES['That picture is larger than the provider takes for editing.'] = 'Cette image est plus grande que ce que le fournisseur accepte pour la retouche.'
MESSAGES['The provider accepted the request but named no task.'] = "Le fournisseur a accepté la demande mais n'a indiqué aucune tâche."
MESSAGES['The provider could not make it.'] = "Le fournisseur n'a pas pu le produire."
MESSAGES['The provider no longer knows this task.'] = 'Le fournisseur ne connaît plus cette tâche.'
MESSAGES['Resolutions'] = 'Résolutions'
MESSAGES['Of 480P, 720P and 1080P, the ones this model takes, separated by commas. The first is the one asked for.'] = 'Parmi 480P, 720P et 1080P, celles que ce modèle accepte, séparées par des virgules. La première est celle qui est demandée.'
MESSAGES['Sign-in provider'] = 'Fournisseur de connexion'
MESSAGES['This client ID is pinned to <code>%(issuer)s</code>, the provider this server named when the client was first used. A sign-in is refused, and the secret sent nowhere, if the server later names another.'] = "Cet identifiant client est lié à <code>%(issuer)s</code>, le fournisseur que ce serveur a indiqué lors de la première utilisation du client. Si le serveur en indique un autre par la suite, la connexion est refusée et le secret n'est envoyé nulle part."
MESSAGES['Re-pin at the next sign-in'] = 'Lier à nouveau à la prochaine connexion'
MESSAGES['Re-pinning signs everyone out of this server.'] = 'Lier à nouveau déconnecte tout le monde de ce serveur.'
MESSAGES['Too many archives are being read at the moment. Open it again shortly.'] = "Trop d'archives sont en cours de lecture. Rouvrez-la dans un instant."
MESSAGES['%(name)s takes the provider it names at the next sign-in.'] = "%(name)s prendra le fournisseur qu'il indique à la prochaine connexion."
MESSAGES['The reply to this was not recorded.'] = 'La réponse à ceci n’a pas été enregistrée.'

# --- An editor's models: autocomplete and main ---
MESSAGES['Autocomplete'] = 'Autocomplétion'
MESSAGES['autocomplete default'] = "par défaut pour l'autocomplétion"
MESSAGES['What an editor asks for while a person types: the text to insert at the cursor. A small, fast model suits it best.'] = "Ce qu'un éditeur demande pendant qu'une personne tape : le texte à insérer au curseur. Un petit modèle rapide convient le mieux."
MESSAGES['Allowed for autocomplete'] = "Autorisé pour l'autocomplétion"
MESSAGES['While no model is ticked, people may choose any of their chat models for autocomplete. Once one is ticked, only the ticked models can be chosen.'] = "Tant qu'aucun modèle n'est coché, chacun peut choisir n'importe lequel de ses modèles de conversation pour l'autocomplétion. Dès qu'un modèle est coché, seuls les modèles cochés peuvent être choisis."
MESSAGES["The instance's autocomplete model"] = "Modèle d'autocomplétion de l'instance"
MESSAGES['Stop using this model as the default'] = 'Ne plus utiliser ce modèle par défaut'
MESSAGES['Make this the autocomplete default'] = "Définir par défaut pour l'autocomplétion"
MESSAGES['This model is what a person completes with until they choose their own in their settings.'] = "C'est avec ce modèle que l'on complète, jusqu'à ce que chacun choisisse le sien dans ses paramètres."
MESSAGES['The default is %(model)s: what a person completes with until they choose their own in their settings.'] = "Le modèle par défaut est %(model)s : c'est avec lui que l'on complète, jusqu'à ce que chacun choisisse le sien dans ses paramètres."
MESSAGES["No default is set: autocomplete waits for each person's own choice in their settings."] = "Aucun modèle par défaut n'est défini : l'autocomplétion attend le choix de chacun dans ses paramètres."
MESSAGES['Models in an editor'] = 'Modèles dans un éditeur'
MESSAGES['What LLeMbas uses in an editor signed in as you: Neovim, VS Code and the workspace of LLeMbas Desktop. Two separate choices, which may be the same model.'] = "Ce que LLeMbas utilise dans un éditeur connecté en votre nom : Neovim, VS Code et l'espace de travail de LLeMbas Desktop. Deux choix distincts, qui peuvent être le même modèle."
MESSAGES['Autocomplete model'] = "Modèle d'autocomplétion"
MESSAGES['Use the instance default (%(model)s)'] = "Utiliser la valeur par défaut de l'instance (%(model)s)"
MESSAGES['Use the instance default (none is set)'] = "Utiliser la valeur par défaut de l'instance (aucune n'est définie)"
MESSAGES['Writes the text an editor offers while you type. A small, fast model suits it best.'] = "Écrit le texte qu'un éditeur propose pendant que vous tapez. Un petit modèle rapide convient le mieux."
MESSAGES['An administrator chose which models can be used for it.'] = 'Un administrateur a choisi les modèles utilisables pour cela.'
MESSAGES['Main model'] = 'Modèle principal'
MESSAGES['No choice: start as a new session does'] = 'Aucun choix : démarrer comme une nouvelle session'
MESSAGES['Answers a question about your code, rewrites a selection and starts a chat in an editor.'] = 'Répond à une question sur votre code, réécrit une sélection et démarre une conversation dans un éditeur.'
MESSAGES['The instance has no autocomplete model now.'] = "L'instance n'a plus de modèle d'autocomplétion."
MESSAGES['An embedding model cannot write text.'] = "Un modèle d'embedding ne peut pas écrire de texte."
MESSAGES["Now the instance's autocomplete model."] = "C'est désormais le modèle d'autocomplétion de l'instance."
MESSAGES['Editor models updated.'] = "Modèles de l'éditeur mis à jour."
MESSAGES['That is an embedding model: it cannot write text.'] = "C'est un modèle d'embedding : il ne peut pas écrire de texte."
MESSAGES['That model is not allowed for autocomplete here.'] = "Ce modèle n'est pas autorisé ici pour l'autocomplétion."
MESSAGES['A model is named by its id, or null for none.'] = 'Un modèle se désigne par son id, ou null pour aucun.'

# --- A linked computer's files ---
MESSAGES['Nothing here.'] = 'Rien ici.'
MESSAGES['This computer shares no folder. Its LLeMbas CLI decides which it shares.'] = "Cet ordinateur ne partage aucun dossier. C'est son LLeMbas CLI qui décide lesquels il partage."
MESSAGES['protected'] = 'protégé'
MESSAGES['outside the shared folders'] = 'hors des dossiers partagés'
MESSAGES['Download %(name)s'] = 'Télécharger %(name)s'
MESSAGES['Only the first entries of this folder are listed.'] = 'Seules les premières entrées de ce dossier sont listées.'
MESSAGES['Back to this computer'] = 'Retour à cet ordinateur'
MESSAGES['Linked computers'] = 'Ordinateurs liés'
MESSAGES['linked computer'] = 'ordinateur lié'
MESSAGES['A linked computer'] = 'Un ordinateur lié'
MESSAGES['No file was named.'] = "Aucun fichier n'a été indiqué."
MESSAGES['That text is over 1 MB: too large to save from an editor here.'] = 'Ce texte dépasse 1 Mo : trop volumineux pour être enregistré ici depuis un éditeur.'
MESSAGES['This save does not say what it is based on.'] = 'Cet enregistrement ne dit pas sur quoi il se fonde.'
MESSAGES['This file changed on the computer since you opened it. Reload it, or save anyway.'] = "Ce fichier a changé sur l'ordinateur depuis que vous l'avez ouvert. Rechargez-le, ou enregistrez quand même."
MESSAGES['No folder was named.'] = "Aucun dossier n'a été indiqué."
MESSAGES['%(n)s file(s) uploaded.'] = '%(n)s fichier(s) envoyé(s).'
MESSAGES['`%(name)s` is required: a path on the computer.'] = "`%(name)s` est requis : un chemin sur l'ordinateur."
MESSAGES['`base` is a hash, or null for a new file.'] = '`base` est un hachage, ou null pour un nouveau fichier.'
MESSAGES["`text` is required: the file's text."] = '`text` est requis : le texte du fichier.'
MESSAGES['An uploaded file has no name.'] = "Un fichier envoyé n'a pas de nom."
MESSAGES['%(name)s is larger than this instance takes in one upload (%(mb)s MB).'] = '%(name)s dépasse ce que cette instance accepte en un envoi (%(mb)s Mo).'
MESSAGES['That computer is not one of yours, or is not linked to this account.'] = "Cet ordinateur n'est pas le vôtre, ou n'est pas lié à ce compte."
MESSAGES['This computer is not linked right now.'] = "Cet ordinateur n'est pas lié en ce moment."
MESSAGES["This computer's LLeMbas CLI is too old to show its files here. Update it there."] = 'Le LLeMbas CLI de cet ordinateur est trop ancien pour montrer ses fichiers ici. Mettez-le à jour là-bas.'
MESSAGES['The computer did not answer.'] = "L'ordinateur n'a pas répondu."
MESSAGES['The computer answered with something this server cannot read.'] = "L'ordinateur a répondu par quelque chose que ce serveur ne peut pas lire."
MESSAGES['That file is larger than can be sent through this server.'] = 'Ce fichier dépasse ce qui peut être envoyé par ce serveur.'
MESSAGES['The file changed on the computer while it was read.'] = "Le fichier a changé sur l'ordinateur pendant sa lecture."

# --- A linked computer's files: names, batches, files that run code ---
MESSAGES['A name is one name: no slash in it.'] = 'Un nom est un seul nom : sans barre oblique.'
MESSAGES['`paths` is required: a list of paths.'] = '`paths` est requis : une liste de chemins.'
MESSAGES['Too many paths in one request.'] = 'Trop de chemins dans une seule requête.'
MESSAGES['this computer does not let files that run code be changed from here'] = "cet ordinateur ne permet pas de modifier d'ici les fichiers qui exécutent du code"
MESSAGES['This computer does not let files that run code be changed from here.'] = "Cet ordinateur ne permet pas de modifier d'ici les fichiers qui exécutent du code."

# --- The editor's context with a message ---
MESSAGES['`editor` is an object: what is open in the editor.'] = "`editor` est un objet : ce qui est ouvert dans l'éditeur."

# --- Skills and Notes: the central store, its queue and its settings ---
MESSAGES['Skills and notes'] = 'Compétences et notes'
MESSAGES['As for all notes'] = 'Comme pour toutes les notes'
MESSAGES['Manual: only a person edits'] = 'Manuel : seule une personne modifie'
MESSAGES["Approve: an agent's change waits"] = 'Approbation : la modification d’un agent attend'
MESSAGES['Auto: applied at once'] = 'Automatique : appliquée aussitôt'
MESSAGES['One collection of skills and notes for every agent connected to this instance, kept as files in a git repository in the data folder. Every change is a commit that says who made it.'] = 'Une seule collection de compétences et de notes pour chaque agent connecté à cette instance, conservée sous forme de fichiers dans un dépôt git du dossier de données. Chaque modification est un commit qui dit qui l’a faite.'
MESSAGES['Who may change what'] = 'Qui peut modifier quoi'
MESSAGES["The level alone decides, on every route: the MCP tools, a chat's skill tools and these pages. A skill is an instruction agents follow, so who changes one matters."] = 'Le niveau seul décide, par toutes les voies : les outils MCP, les outils de compétences d’un chat et ces pages. Une compétence est une instruction que les agents suivent ; il importe donc de savoir qui la modifie.'
MESSAGES['Changing skills'] = 'Modifier les compétences'
MESSAGES["Adding, editing and removing a skill, and the main skill's prose."] = 'Ajouter, modifier et retirer une compétence, et le texte de la compétence principale.'
MESSAGES['Adding notes'] = 'Ajouter des notes'
MESSAGES['A new note, adding to one, and confirming one.'] = 'Une nouvelle note, un ajout à une note et une confirmation.'
MESSAGES["Changing somebody else's note"] = 'Modifier la note de quelqu’un d’autre'
MESSAGES['Changing, archiving or removing what another account or another agent wrote.'] = 'Modifier, archiver ou retirer ce qu’un autre compte ou un autre agent a écrit.'
MESSAGES['Who approves skills'] = 'Qui approuve les compétences'
MESSAGES['Instance administrators'] = 'Administrateurs de l’instance'
MESSAGES["Administrators, and each organisation's owners and admins"] = 'Les administrateurs, ainsi que les propriétaires et administrateurs de chaque organisation'
MESSAGES["They also edit skills by hand; anybody else's edit waits."] = 'Ils modifient aussi les compétences à la main ; la modification de toute autre personne attend.'
MESSAGES['Who approves changes to notes'] = 'Qui approuve les modifications des notes'
MESSAGES["The note's author, the account that asked, or an administrator"] = 'L’auteur de la note, le compte qui a demandé, ou un administrateur'
MESSAGES['Only somebody who can see the note: a data group stays closed to everybody outside it.'] = 'Seulement quelqu’un qui peut voir la note : un groupe de données reste fermé à tous ceux qui sont en dehors.'
MESSAGES['By kind of note'] = 'Par type de note'
MESSAGES['Seen in every data group'] = 'Visible dans tous les groupes de données'
MESSAGES['Remote repository'] = 'Dépôt distant'
MESSAGES["Optional. A git repository of yours that keeps a second copy of the store, reached over https or ssh — on a hosting service or on a server of your own. LLeMbas sends every change there, and takes in the changes made there when they continue from its own. When both sides have changed it stops and says so here; it never merges."] = "Facultatif. Un dépôt git à vous, qui garde une seconde copie du magasin, joignable par https ou ssh — chez un service d’hébergement ou sur un serveur à vous. LLeMbas y envoie chaque modification et prend celles qui y sont faites quand elles font suite aux siennes. Quand les deux côtés ont changé, il s’arrête et le dit ici ; il ne fusionne jamais."
MESSAGES['Whoever can read the remote repository reads every skill and every note in it, whatever data group a note belongs to. Data groups are kept by LLeMbas, not by git.'] = 'Quiconque peut lire le dépôt distant lit chaque compétence et chaque note qu’il contient, quel que soit le groupe de données d’une note. Les groupes de données sont tenus par LLeMbas, pas par git.'
MESSAGES['In sync'] = 'Synchronisé'
MESSAGES['Diverged: syncing has stopped'] = 'Divergence : la synchronisation est arrêtée'
MESSAGES['Refused what the remote sent'] = 'Ce que le dépôt distant a envoyé a été refusé'
MESSAGES['Could not reach the remote'] = 'Le dépôt distant n’a pas pu être joint'
MESSAGES['Not synced yet'] = 'Pas encore synchronisé'
MESSAGES['%(when)s UTC'] = '%(when)s UTC'
MESSAGES['Sync now'] = 'Synchroniser maintenant'
MESSAGES["Take the remote's side? What this instance has is first kept as a branch in the remote, then the store follows the remote."] = 'Prendre le côté du dépôt distant ? Ce que cette instance possède est d’abord conservé comme une branche dans le dépôt distant, puis le magasin suit le dépôt distant.'
MESSAGES["Take the remote's side"] = 'Prendre le côté du dépôt distant'
MESSAGES['https://… or ssh://… (or user@host:path). Empty: no remote.'] = 'https://… ou ssh://… (ou user@host:path). Vide : pas de dépôt distant.'
MESSAGES['Branch'] = 'Branche'
MESSAGES['User name (https)'] = 'Nom d’utilisateur (https)'
MESSAGES['Many hosts take any name with a token.'] = 'Beaucoup d’hôtes acceptent n’importe quel nom avec un jeton.'
MESSAGES['Token (https)'] = 'Jeton (https)'
MESSAGES['Set. Leave empty to keep it.'] = 'Défini. Laissez vide pour le conserver.'
MESSAGES['Stored encrypted and never shown again.'] = 'Stocké chiffré et plus jamais affiché.'
MESSAGES['Private key (ssh)'] = 'Clé privée (ssh)'
MESSAGES["A key without a passphrase, made for this purpose only. Stored encrypted and never shown again. The first connection remembers the host's key; if the host later shows another, the connection is refused until you forget the remembered keys below."] = 'Une clé sans phrase secrète, créée pour ce seul usage. Stockée chiffrée et plus jamais affichée. La première connexion retient la clé de l’hôte ; si l’hôte en présente une autre plus tard, la connexion est refusée jusqu’à ce que vous fassiez oublier les clés retenues ci-dessous.'
MESSAGES['Save and sync'] = 'Enregistrer et synchroniser'
MESSAGES['Upkeep'] = 'Entretien'
MESSAGES['%(skills)s skills in the store; %(waiting)s changes waiting. The files are the truth: the index used for lookups can be made again from them at any time.'] = '%(skills)s compétences dans le magasin ; %(waiting)s modifications en attente. Les fichiers font foi : l’index des recherches peut être refait à partir d’eux à tout moment.'
MESSAGES['Forget remembered host keys'] = 'Oublier les clés d’hôte retenues'
MESSAGES['Notes'] = 'Notes'
MESSAGES['What agents and people found out and wrote down: plans, findings, incidents. A note belongs to the data group it was written under and is seen there, unless it is shared.'] = 'Ce que les agents et les personnes ont découvert et consigné : plans, constats, incidents. Une note appartient au groupe de données sous lequel elle a été écrite et y est visible, sauf si elle est partagée.'
MESSAGES['Subject'] = 'Sujet'
MESSAGES['All kinds'] = 'Tous les types'
MESSAGES['Status'] = 'État'
MESSAGES['Current'] = 'En cours'
MESSAGES['No notes match.'] = 'Aucune note ne correspond.'
MESSAGES['No notes yet.'] = 'Pas encore de notes.'
MESSAGES['Shared'] = 'Partagée'
MESSAGES['confirmed %(date)s'] = 'confirmée le %(date)s'
MESSAGES['New note'] = 'Nouvelle note'
MESSAGES['Title'] = 'Titre'
MESSAGES['Subjects'] = 'Sujets'
MESSAGES['The words it is looked up by, with commas between.'] = 'Les mots par lesquels on la recherche, séparés par des virgules.'
MESSAGES['Summary'] = 'Résumé'
MESSAGES['One line: what a lookup shows.'] = 'Une ligne : ce qu’une recherche affiche.'
MESSAGES['Text'] = 'Texte'
MESSAGES['Markdown. Never a password, a key or a token.'] = 'Markdown. Jamais un mot de passe, une clé ou un jeton.'
MESSAGES['Add the note'] = 'Ajouter la note'
MESSAGES['Say you checked this note and it is still true.'] = 'Dites que vous avez vérifié cette note et qu’elle est toujours vraie.'
MESSAGES['Confirm'] = 'Confirmer'
MESSAGES['said by the caller'] = 'selon l’appelant'
MESSAGES['Created'] = 'Créée'
MESSAGES['Updated'] = 'Mise à jour'
MESSAGES['Last confirmed'] = 'Dernière confirmation'
MESSAGES['Add to this note'] = 'Ajouter à cette note'
MESSAGES['Goes at the end, dated and signed. Nothing already there changes.'] = 'Placé à la fin, daté et signé. Rien de ce qui s’y trouve déjà ne change.'
MESSAGES['Keeping'] = 'Conservation'
MESSAGES['Bring back'] = 'Rétablir'
MESSAGES['Archive'] = 'Archiver'
MESSAGES['A shared note is seen in every data group, by every provider.'] = 'Une note partagée est vue dans tous les groupes de données, par tous les fournisseurs.'
MESSAGES['Stop sharing'] = 'Ne plus partager'
MESSAGES['Share with every data group'] = 'Partager avec tous les groupes de données'
MESSAGES['Remove this note? It stays in the history.'] = 'Retirer cette note ? Elle reste dans l’historique.'
MESSAGES['Remove the note'] = 'Retirer la note'
MESSAGES['from the remote'] = 'du dépôt distant'
MESSAGES['brought in'] = 'importé'
MESSAGES['approved by %(name)s'] = 'approuvé par %(name)s'
MESSAGES['Change %(sha)s'] = 'Modification %(sha)s'
MESSAGES['Nothing to show for this change.'] = 'Rien à afficher pour cette modification.'
MESSAGES['Main skill'] = 'Compétence principale'
MESSAGES["How things are done here, written down once for every agent connected to this instance. Agents read them over the instance's MCP endpoint, and change them as the policy allows."] = 'Comment les choses se font ici, écrit une fois pour chaque agent connecté à cette instance. Les agents les lisent par le point d’accès MCP de l’instance et les modifient dans la mesure où la politique le permet.'
MESSAGES['Category'] = 'Catégorie'
MESSAGES['All categories'] = 'Toutes les catégories'
MESSAGES['No skills match.'] = 'Aucune compétence ne correspond.'
MESSAGES['No skills yet. Write the first one below, or let an agent add one.'] = 'Pas encore de compétences. Écrivez la première ci-dessous, ou laissez un agent en ajouter une.'
MESSAGES['Pinned'] = 'Épinglée'
MESSAGES['%(count)s reads in 30 days'] = '%(count)s lectures en 30 jours'
MESSAGES['New skill'] = 'Nouvelle compétence'
MESSAGES['Lowercase letters, digits and dashes.'] = 'Lettres minuscules, chiffres et tirets.'
MESSAGES['Group in the category'] = 'Groupe dans la catégorie'
MESSAGES['When to use it'] = 'Quand l’utiliser'
MESSAGES['One line. It is what an agent reads to decide whether to open the skill.'] = 'Une ligne. C’est ce qu’un agent lit pour décider d’ouvrir la compétence.'
MESSAGES['Instructions'] = 'Instructions'
MESSAGES['Markdown. Headings make the sections an agent reads one at a time.'] = 'Markdown. Les titres forment les sections qu’un agent lit une à une.'
MESSAGES['Add the skill'] = 'Ajouter la compétence'
MESSAGES["A skill is shared by everyone here, so what you write waits for an administrator's approval."] = 'Une compétence est partagée par tous ici ; ce que vous écrivez attend donc l’approbation d’un administrateur.'
MESSAGES['Waiting for approval'] = 'En attente d’approbation'
MESSAGES['Changes agents asked for that the policy holds until a person says yes. Nothing here is applied yet.'] = 'Modifications demandées par des agents et que la politique retient jusqu’à ce qu’une personne dise oui. Rien ici n’est encore appliqué.'
MESSAGES['Nothing is waiting.'] = 'Rien n’attend.'
MESSAGES['skill'] = 'compétence'
MESSAGES['note'] = 'note'
MESSAGES['Reason'] = 'Raison'
MESSAGES['Through'] = 'Par'
MESSAGES['The text changed since this was proposed, so it can no longer be applied as it is.'] = 'Le texte a changé depuis la proposition ; elle ne peut plus être appliquée telle quelle.'
MESSAGES['This would remove it.'] = 'Cela la retirerait.'
MESSAGES['A word back (optional)'] = 'Un mot en retour (facultatif)'
MESSAGES['The agent that asked can read it.'] = 'L’agent qui a demandé peut le lire.'
MESSAGES['Reject'] = 'Refuser'
MESSAGES['Decided lately'] = 'Décidé récemment'
MESSAGES['Approved'] = 'Approuvé'
MESSAGES['Rejected'] = 'Refusé'
MESSAGES['Set aside'] = 'Mis de côté'
MESSAGES['decided by %(name)s'] = 'décidé par %(name)s'
MESSAGES['%-d %b %Y, %H:%M'] = '%-d %b %Y, %H:%M'
MESSAGES['A pinned skill is listed first among the main skills.'] = 'Une compétence épinglée est citée en premier parmi les compétences principales.'
MESSAGES['Unpin'] = 'Désépingler'
MESSAGES['Pin'] = 'Épingler'
MESSAGES['Last changed by %(name)s'] = 'Dernière modification par %(name)s'
MESSAGES['The main skill is what every agent reads first: your conventions for how skills and notes are used here. Only this prose is edited; the list of skills below it is made by LLeMbas.'] = 'La compétence principale est ce que chaque agent lit en premier : vos conventions sur la façon dont les compétences et les notes sont utilisées ici. Seul ce texte est modifié ; la liste des compétences au-dessous est faite par LLeMbas.'
MESSAGES['Why (optional)'] = 'Pourquoi (facultatif)'
MESSAGES['Kept with the change in the history.'] = 'Conservé avec la modification dans l’historique.'
MESSAGES['The list agents are given'] = 'La liste donnée aux agents'
MESSAGES['No skills yet.'] = 'Pas encore de compétences.'
MESSAGES['Remove this skill? It stays in the history.'] = 'Retirer cette compétence ? Elle reste dans l’historique.'
MESSAGES['Remove the skill'] = 'Retirer la compétence'
MESSAGES['The store has no remote now.'] = 'Le magasin n’a plus de dépôt distant.'
MESSAGES['The store and its remote agree.'] = 'Le magasin et son dépôt distant concordent.'
MESSAGES['The remote could not be reached.'] = 'Le dépôt distant n’a pas pu être joint.'
MESSAGES['The remembered host keys were forgotten.'] = 'Les clés d’hôte retenues ont été oubliées.'
MESSAGES['The index was rebuilt from the files.'] = 'L’index a été refait à partir des fichiers.'
MESSAGES['Not applied yet: the change waits in the queue for approval.'] = 'Pas encore appliqué : la modification attend son approbation dans la file.'
MESSAGES['Nothing changed.'] = 'Rien n’a changé.'
MESSAGES['That change is no longer waiting.'] = 'Cette modification n’attend plus.'
MESSAGES['Approved and applied.'] = 'Approuvé et appliqué.'
MESSAGES['Rejected.'] = 'Refusé.'
MESSAGES['That skill no longer exists.'] = 'Cette compétence n’existe plus.'
MESSAGES['That note no longer exists.'] = 'Cette note n’existe plus.'
MESSAGES["This file's header names a field more than once (%(fields)s). The first is the one that is read."] = 'L’en-tête de ce fichier nomme un champ plusieurs fois (%(fields)s). C’est le premier qui est lu.'
MESSAGES['This request is larger than %(size)s, the most this address takes.'] = 'Cette requête dépasse %(size)s, le maximum que cette adresse accepte.'
MESSAGES['Changing your password signs out your other browser sessions; you stay signed in here. Apps and linked computers stay signed in unless you tick the box below.'] = 'Changer de mot de passe déconnecte vos autres sessions de navigateur ; vous restez connecté ici. Les applications et les ordinateurs liés restent connectés, sauf si vous cochez la case ci-dessous.'
MESSAGES['Also sign out every app and linked computer'] = 'Déconnecter aussi toutes les applications et tous les ordinateurs liés'
MESSAGES['Every API token is revoked, linked computers have to be linked again, and open terminals close.'] = 'Tous les jetons d’API sont révoqués, les ordinateurs liés doivent être liés à nouveau et les terminaux ouverts se ferment.'
MESSAGES['Signs them out everywhere: every browser session, every app and linked computer (their API tokens are revoked), and open terminals close. An administrator resetting a password usually means the account is compromised or the person has gone.'] = 'Déconnecte la personne partout : chaque session de navigateur, chaque application et ordinateur lié (ses jetons d’API sont révoqués), et les terminaux ouverts se ferment. Un administrateur qui réinitialise un mot de passe signifie généralement que le compte est compromis ou que la personne est partie.'
MESSAGES['Password reset. Every browser session, app and linked computer of this account is signed out, and its open terminals are closed.'] = 'Mot de passe réinitialisé. Chaque session de navigateur, application et ordinateur lié de ce compte est déconnecté, et ses terminaux ouverts sont fermés.'
MESSAGES['Password changed. Your other browser sessions are signed out; apps and linked computers stay signed in.'] = 'Mot de passe modifié. Vos autres sessions de navigateur sont déconnectées ; les applications et les ordinateurs liés restent connectés.'
MESSAGES['Password changed. Your other browser sessions, every app and every linked computer are signed out, and open terminals are closed.'] = 'Mot de passe modifié. Vos autres sessions de navigateur, toutes les applications et tous les ordinateurs liés sont déconnectés, et les terminaux ouverts sont fermés.'
