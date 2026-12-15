---
name: ha-maj
description: "Analyse pre-maj HA: versions, breaking changes, verdict."
version: 0.2.0
author: Berry Swann (BerrySwann), Hermes Agent
license: MIT
platforms: [windows]
metadata:
  hermes:
    tags: [home-assistant, rebuild, update, maintenance, breaking-changes]
    related_skills: [hermes-ha-gateway, home-assistant-config-workflow, ha-push-yaml]
---
# ha-update-check (version Hermes) - analyse pre-mise a jour HA

Objectif : avant toute installation, lire les changements de chaque mise a jour en attente (core,
OS, supervisor, apps, HACS cartes et integrations), les croiser avec la config reelle d'Eric, et
sortir un top court : ce qu'il faut faire avant, ce qui va casser, ce qui est a faire apres.

Modele de reference : skill `ha-update-check` du compte Claude (2026-10-26). Ce fichier en est la
version Hermes, avec les moyens reellement disponibles sur cette machine. Ecart de fond : les
outils MCP HA ne sont pas toujours charges dans la session (voir Moyens). La ou Claude appelle
`ha_manage_updates`, la version Hermes lit les entites `update.*` par l'API REST et le fait par
script.

## Regles

- Francais, concis, direct. Pas de tableau, pas d'emoji, pas de gras systematique.
- Typographie : tiret simple, trois points, guillemets droits, apostrophe droite. Aucun caractere
  Alt. Fleche = ->, puce = -.
- Chaque fait precis (version, option, date) est qualifie : etabli (lu dans quoi), deduit (a partir
  de quoi), ou inconnu (jamais de valeur approximative).
- Les notes de version resumees par extraction web ne sont PAS le texte integral : le dire.
- Ne jamais deviner une compatibilite (version minimale de HA, etc.) : inconnu.
- Ne jamais afficher un jeton, un mot de passe ou une cle API.
- Une SAUVEGARDE precede TOUTE installation, sans exception (regle d'Eric). Pas de sauvegarde
  verifiee, pas d'installation, meme pour une carte sans risque.
- INSTALLER n'est jamais fait sans accord explicite d'Eric, et jamais dans le meme tour qu'une
  decouverte. Un seul GO groupe couvre toute la chaine, pas une question par etape.
- Le but du skill va jusqu'a l'installation : analyse, sauvegarde, installation, controle. Le
  livrer en entier sur le GO, sans s'arreter au rapport.
- **Relire le plan comme une affirmation avant de le presenter.** Chaque methode annoncee doit
  avoir ete verifiee (le client existe, la commande existe, l'endpoint repond) et l'ordre
  source/copie doit etre juste : quand la doc n'est qu'une copie d'un etat servi par HA, on
  corrige le VIVANT d'abord et la doc ensuite, sinon on fabrique un etat ou la fiche affirme le
  contraire de l'ecran. Annoncer une methode non testee ou un ordre inverse se paie d'un
  aller-retour et d'une correction de l'utilisateur ; la critique du plan fait partie du plan.

## Moyens (dans cet ordre)

1. Outils MCP HA dans la session (`mcp__home_assistant__*`) : voie la plus riche. Verifier leur
   presence par `tool_search` ; sinon tester le serveur : `hermes mcp test home-assistant`.
2. Serveur MCP vivant mais outils absents de la session (vecu apres un reboot de la VM) : canal
   JSON-RPC direct sur l'URL privee, recette dans le skill `hermes-ha-gateway`,
   reference `ha-mcp-direct-channel.md`. Sur cette machine l'URL se lit dans `config.yaml`
   (`mcp_servers`, entree `home-assistant`, champ `url`) : les scripts `ha_backup_mcp.py`,
   `ha_backups_liste.py` et `ha_maj_exec.py` la lisent eux-memes. Ne jamais l'afficher, ni la
   recopier dans le chat : elle contient le secret.
   - `config.yaml` porte PLUSIEURS entrees `mcp_servers` : prendre celle nommee exactement
     `home-assistant`, jamais `home-assistant-241` (ancienne, hote eteint). Une extraction au
     premier `url:` venu tombe sur la mauvaise et fait conclure a tort que le serveur MCP est
     mort. Trancher par un `initialize` JSON-RPC : 200 + capabilities = serveur vivant.
   - Masquage d'URL : ne jamais masquer par regex sur l'URL complete, un motif trop large laisse
     passer le chemin secret (vecu). Afficher l'hote seul, et au plus le nombre de segments du
     chemin. Un secret affiche une fois est un secret a regenerer, et ca se dit a l'utilisateur.
3. API REST (`HASS_URL` + `HASS_TOKEN` du `.env`, jamais affiches) : suffit pour l'etat des lieux
   des mises a jour. EPROUVE le 2026-10-26 : 125 entites `update.*` lues, les attributs
   `installed_version`, `latest_version`, `release_url`, `entity_picture` et `state` donnent tout
   ce qu'il faut pour lister les MAJ en attente. Fichiers `H:` en lecture seule pour les repairs
   (`H:\.storage\repairs.issue_registry`), faute de MCP.
4. GitHub API pour le core : `https://api.github.com/repos/home-assistant/core/releases/latest`,
   et le blog HA pour les notes : home-assistant.io/blog/categories/release-notes/.
5. Grep local pour croiser avec la config : `ReBuild/docs/01_docs_config_system` et
   `ReBuild/docs/03_docs_automations`, plus `H:` en lecture seule.

- Verifier qu'un service existe et connaitre ses CHAMPS avant de l'appeler : `GET /api/services`.
  La FORME de la reponse depend de la version : une LISTE d'objets `{domain, services}` (verifie sur
  cette instance), ou un DICT indexe par domaine ailleurs. Normaliser AVANT de lire, sinon on plante
  en pleine verification : `TypeError: list indices must be integers` sur la forme liste,
  `TypeError: string indices must be integers` sur la forme dict. Recette qui marche dans les deux
  cas : `d = {x['domain']: x['services'] for x in rep} if isinstance(rep, list) else rep['services']`,
  puis `d['script']` / `d['update']` porte les services avec leurs `fields` (ex. `update.install`
  = `version`).
- Un service qui repond `success` ne prouve pas que la version a bouge : relire `installed_version`
  sur l'entite `update.*` apres l'appel, jamais l'etat du compte rendu.

## Etape 1 - Etat des lieux

- Core installe : `H:\.HA_VERSION` (et, mieux, `installed_version` de
  `update.home_assistant_core_update`).
- MAJ en attente : toutes les entites `update.*` dont `latest_version` differe de
  `installed_version`. Noter par entite : categorie (core, OS, supervisor, app, carte HACS,
  integration HACS), version installee -> version cible, `release_url`.
  Script pret : `python -I -X utf8 C:\Users\Berry Swann\AppData\Local\hermes\scripts\ha_updates_etat.py`.
- **Relire les `update.*` APRES tout redemarrage, pas seulement avant.** HACS interroge les
  releases au demarrage de HA : une version publiee entre le releve initial et le redemarrage
  n'apparait qu'apres celui-ci, avec un `last_updated` de quelques secondes posterieur au retour
  de HA. Annoncer « il ne reste rien » sur un releve anterieur se fait demenir par l'utilisateur
  qui voit la MAJ a l'ecran. Un redemarrage en cours de session ROUVRE l'etat des lieux, il ne le
  clot pas : refaire le tour des `update.*` apres chaque `--restart` avant de conclure.
- Ignorees : `skipped_release_notes` / etat `off` avec versions differentes = mise de cote par
  l'utilisateur ; les lister sans les traiter, sauf demande.
- Repairs et sante : MCP (`ha_get_system_health`, `ha_get_overview`) sinon
  `H:\.storage\repairs.issue_registry` en lecture seule ; `config_check` n'est accessible que par
  MCP ou par l'UI : sans MCP, dire "non verifie" au lieu de supposer.
  Le domaine de services **`repairs`** (`list`, `remove`, `ignore_all`) permet de retirer une
  reparation perimee sans passer par l'interface ; la methode de triage (Spook, sources mortes,
  attributs inconnus, reparations transitoires) vit dans le skill `hermes-ha-gateway`, section
  « Trier les reparations ».
  `data.issues` est tantot un DICT indexe par issue_id, tantot une LISTE selon la version :
  normaliser (`list(d.values()) if isinstance(d, dict) else d`), sinon on plante en
  `'list' object has no attribute 'values'`. Compter par domaine avant de conclure (hacs, sensor,
  spook, hassio...).
- **Une repair `service_not_found` recente n'est pas forcement une panne.** Un rechargement de
  scripts laisse cette trace alors que le service existe : verifier le nom dans `/api/services`
  ET l'etat de l'automation citante avant d'enqueter ; si les deux sont sains, c'est une trace
  perimee, on la ferme au lieu d'ouvrir un chantier. Les repairs `config_entry_reauth` anciennes
  (plusieurs mois) sont du meme ordre : les dater avant de les annoncer comme un incident du jour.
  Preuve qui tranche en une lecture : une AUTRE automation appelle le meme service et n'a aucune
  issue - un appel identique qui passe d'un cote ne peut pas etre "une action inconnue" de l'autre.
  Et ne jamais relayer le correctif propose par HA : son message dit de SUPPRIMER l'action, ce qui
  debranche l'automation en silence.
  Fermeture : la repair porte `is_persistent: true`, donc `script.reload` puis `automation.reload`
  la recreent - insister ne sert a rien. Par websocket c'est `repairs/ignore_issue`, et la commande
  exige le champ `ignore` explicite :
  `{"type":"repairs/ignore_issue","domain":"automation","issue_id":"<id>","ignore":true}`.
  Sans lui, `success: false` avec `invalid_format: required key not provided at 'ignore'. Got None`
  - ce n'est pas la repair qui resiste, c'est le payload qui est refuse. Prendre l'`issue_id`
  EXACT rendu par `repairs/list_issues`, jamais une reconstruction depuis un affichage tronque.
- **`units_changed_<entite>` ne dit pas que le capteur est casse.** HA compare l'unite ACTUELLE
  du capteur a celle enregistree au demarrage de ses statistiques ; si elle vaut `None`, la serie a
  ete creee sans unite, aucun facteur de conversion n'existe et la reparation est un faux positif
  (le danger ne vaut que pour un vrai changement, Wh -> kWh). **Lire cette unite dans la base
  VIVANTE, pas dans `H:/home-assistant_v2.db`** : le recorder de ce parc est en **MariaDB**
  (`recorder: db_url: !secret mariadb_url`) et le fichier SQLite de la config est un vestige gele a
  la bascule du Pi sur le mini-PC - il rend `None` sur TOUTES les entites et fait conclure
  n'importe quoi. Voie correcte : WebSocket `recorder/list_statistic_ids` (`statistic_type`
  OBLIGATOIRE, `sum` puis `mean` ; champ d'unite = `statistics_unit_of_measurement`). Verifier
  aussi si l'entite existe encore : un renommage de utility_meter laisse une serie orpheline qui
  porte la reparation pour rien. Recette complete : skill `hermes-ha-gateway`, reference
  `recorder-history-forensics.md`. Et lire le registre avant d'etiqueter : « unite que
  HA ne comprend plus » est faux et se fait reprendre a juste titre.
- **Ne jamais basculer un compteur d'energie en W pour voir les petites valeurs.** Un utility_meter
  journalier accumule de l'ENERGIE ; le declarer en W change la dimension (device_class energy ->
  power), le sort du tableau de bord Energie et casse les cycles monthly/yearly qui en dependent.
  Des valeurs sous 1 kWh ne genent pas HA, qui stocke des flottants : c'est l'affichage qui
  arrondit. Pour des entiers, faire une variante en Wh (x1000) qui reste de l'energie.
- Dernier backup ET contenu reel de la sauvegarde : par MCP (`ha_manage_backup action=list`), sinon `H:\.storage\backup*` et le contenu reel decrit ci-dessous.
- Le contenu se lit dans le fichier JSON `.storage/backup` (un FICHIER, pas un dossier), cle
  `data.config` : `create_backup.agent_ids` (destinations), `include_database`, `include_all_addons`,
  `include_folders`, `retention.copies`, `schedule.recurrence`, et `last_completed_automatic_backup`
  pour la date de la derniere reussie. Citer ces champs plutot que "il y a un backup" : sans
  `include_database: true`, une restauration ne rend pas l'historique.
- Ce meme fichier contient le MOT DE PASSE de chiffrement des sauvegardes, en clair. Ne jamais
  l'afficher ni le recopier, et le signaler une fois a l'utilisateur : ce mot de passe vit dans la
  meme installation que les copies qu'il protege, donc s'il n'est note nulle part ailleurs il
  disparait avec HA et les copies distantes deviennent inutilisables.
- Si plusieurs versions sont sautees (v1.4 -> v1.7), lire les notes de TOUTES les intermediaires.

## Etape 2 - Lire les changements

1. `release_url` de l'entite `update.*` (ou l'API releases du depot pour le core).
2. Extraction web avec demande explicite : breaking changes, options renommees ou depreciees ou
   supprimees, entites et services supprimes, version minimale de HA, migrations, bandeaux
   "restart obligatoire" et "vider le cache frontend".
3. Classer chaque point : breaking change, suppression, deprecation, option renommee, nouveaute,
   correctif, **migration de stockage**. Pour le core, ne retenir que les integrations REELLEMENT
   installees chez Eric.
   La migration de stockage est une categorie a part : certaines integrations annoncent que leur
   fichier de donnees change de format et qu'un retour arriere exige une RESTAURATION de
   sauvegarde, l'ancien code ne sachant plus lire le nouveau fichier. Ne jamais la ranger dans le
   lot des cartes : elle part seule, avec une sauvegarde manuelle juste avant, et le rapport dit
   que le retour arriere coute une restauration, pas une reinstalle de la version precedente.

## Etape 3 - Croiser avec la config reelle

Ne declarer impacte que ce qui est verifie ; sinon "non verifie".

- Cartes Lovelace (`custom:xxx`) : grep `custom:<nom>` dans
  `ReBuild/docs/02_dashboard/02_dashboard_docs_YAML` et, si MCP disponible,
  `ha_config_get_dashboard(url_path="dashboard-tablette", entity_id="sensor.xxx")` : l'outil n'a PAS de
  parametre `mode` (verifie de nouveau le 2026-11-01, il rend `VALIDATION_FAILED: \`mode\`: unknown parameter`).
  Parametres reels, donnes par le serveur lui-meme : `url_path`, `list_only`, `force_reload`, `entity_id`,
  `card_type`, `heading`, `include_config`, `include_screenshot`, `view_path`, `query`, `describe`.
  On cherche donc par `entity_id="sensor.x"` (les `*` servent de jokers) ou par `query="custom:<nom>"`
  (sous-chaine brute) ; la reponse rend les `matches` avec `view_index`, `section_index`, `card_index`,
  `jq_path` et `python_path`. EPROUVE le 2026-11-01 : `entity_id="sensor.maison_lightning_counter"`
  rend 2 cartes, `query="custom:meteofrance-weather-card"` rend 1 carte. Storage seulement ; les contenus
  imbriques (picture-elements) et le card_mod ne sont pas couverts : le dire.
- Avant de conclure qu'un dashboard est a jour : `.storage/lovelace_dashboards` donne le `mode` de
  chaque dashboard. En `mode: storage`, les fichiers `H:\Dashboard_<date>.yaml` sont des EXPORTS :
  les corriger ne change rien a l'ecran.
- **Compter des USAGES, pas des fichiers.** Un grep dans `docs` remonte surtout des archives : les
  `Dashboard_AAAA_MM_JJ.yaml` de `02_dashboard_docs_YAML/Dashboard_COMPLET` et les pages de doc qui
  recopient le dashboard. Annoncer "N fichiers utilisent X" sur ce total est faux, et l'utilisateur
  le sait mieux que toi. Le vivant se lit dans `H:/.storage/lovelace*` (le dashboard de stockage),
  `H:/automations.yaml`, `H:/scripts.yaml`, `H:/templates`, `H:/sensors` : y compter les occurrences,
  separer le code des commentaires (`grep -vE ":\s*#"`), puis qualifier chaque usage par son
  emplacement - pour un dashboard, la vue et le type de carte (`name:`, `sort:` d'auto-entities,
  `custom:button-card`), pas le fichier d'ou il sort.
- **Compter les entites d'une integration par `config_entry_id`, jamais par sous-chaine du nom.**
  Croiser `H:\.storage\core.entity_registry` (`config_entry_id` de chaque entite) avec
  `H:\.storage\core.config_entries` (domaine de chaque entree) et compter par domaine. Un filtre
  sur un mot du nom ramasse les capteurs des integrations voisines : chercher un nom de commune
  rend 93 entites venues de quatre sources, la ou l'integration visee en compte 36. Le chiffre
  gonfle passe pour une mesure et se fait relever avec le vrai.
- **Renommage d'entites / `friendly_name`** : ne jamais annoncer que les noms vont disparaitre -
  l'attribut est garde, la deprecation puis la suppression seront annoncees a l'avance, et
  `entity_id`, automations, scripts et dashboards ne bougent pas. Ce qui change est le CONTENU du
  nom affiche. Mesures a faire avant de repondre, piege de `entity_name()` vide, et idiome de
  template qui conserve le texte d'aujourd'hui : `references/renommage-entites.md`.
- Ressource chargee mais carte jamais utilisee : impact dashboard nul, mais cache a vider.
- Integrations et entites : pour un renommage ou une suppression, grep l'entite ou le service
  cite dans les YAML de config, automations, scripts, dashboards.
- **Lire le champ `homeassistant:` du manifest de la version CIBLE avant d'installer une
  integration HACS.** Une integration peut exiger un core plus recent que celui en place ; son
  `manifest.json` porte la contrainte (`"homeassistant": "2026.11.0"`) et HA refuse alors de la
  charger, donc les entites de l'integration passent `unavailable`. Le manifest INSTALLE ne dit rien
  de la cible : le lire sur le tag vise, `raw.githubusercontent.com/<owner>/<repo>/<tag>/custom_components/<domaine>/manifest.json`.
  Consequence de tri : une update dont la version cible exige un core non installe n'est pas une
  update independante, c'est un element du lot du core. La sortir du lot et l'annoncer comme telle,
  sinon elle casse l'integration qu'elle est censee ameliorer. Cas type : une integration dont
  `installed_version` tourne sur le core actuel et dont `latest_version` reclame le core suivant -
  son entite `update.*` affiche `on` alors qu'il est interdit de l'installer seule.
- **Une entite `update.*_pve_software` n'est PAS une mise a jour de Home Assistant** : c'est un
  `apt upgrade` du noeud Proxmox, donc de l'hote qui heberge les VM (Home Assistant comprise). Ne
  jamais l'installer depuis HA : la nommer dans le rapport, dire qu'elle se fait en console Proxmox,
  et la sortir du lot, meme quand Eric a dit "go" sur le reste.
- **Le risque d'une montee de core se mesure au nombre d'extensions installees, pas a la version.**
  Compter avant de donner un verdict : `H:\custom_components\` (un dossier = une integration custom) et
  les dossiers de `H:\www\community\`. Un parc a plusieurs dizaines de cartes et une douzaine de
  composants custom ne se met pas a jour comme une instance nue : une montee de core qui deplace le
  gestionnaire d'extensions ou une API que les cartes consomment transforme une mise a jour en
  migration. Le dire avec les deux chiffres, et proposer de separer le lot : cartes et apps d'un cote,
  core seul de l'autre, avec une manuelle juste avant. C'est cette separation qui permet a Eric de
  repondre "go sans core" sans perdre les mises a jour sans risque.
- **Un breaking change ne s'applique que si le MATERIEL correspond.** Avant de reprendre a ton
  compte une rupture annoncee (mode HVAC, appareil multi-canal, protocole, option renommee), lire
  le modele reel dans le registre des appareils (`.storage/core.device_registry`, champs `model` et
  `sw_version`) : une note qui casse des thermostats n'a aucun effet sur deux prises d'une autre
  reference. C'est ce croisement qui fait passer un verdict de "ATTENDRE" a "OK avec precautions",
  et il evite de transmettre a Eric une alerte qui ne le concerne pas.
- Apps : version et options par l'UI ou MCP ; lire le CHANGELOG de l'app.
- Spook : `ghosts_found` / `ghosts_ignored` (sante, MCP) ; apres une MAJ de Spook, attendre de
  nouveaux repairs, faux positifs possibles.

## Etape 4 - Pieges ReBuild a verifier

Verifies par grep quand c'est possible, sinon "non verifie" :

- jeton API en 403 (jamais afficher la cle) ;
- dashboard de 1,7 Mo (taille du YAML de dashboard) ;
- 5 sensors uptime avec `parseFloat` : grep `parseFloat` ;
- cartes custom a surveiller : `custom:mushroom`, `custom:button-card` ;
- condition state + for + attribute ;
- `mqtt.publish` en admin-only ;
- cle CARTO (ne jamais l'afficher) ;
- apres une MAJ : repairs, config_check, logs, dashboards concernes, cache frontend, ghosts Spook.

## Piege - une mise a jour en attente qui s'affiche `off` (verifie le 2026-11-01)

Toutes les MAJ ne sont pas proposees : une entite `update.*` peut afficher `off` alors que
`latest_version` differe de `installed_version`. Ce n'est pas forcement une mise de cote.
Cas reel : `update.meteofrance_weather_card_update`, installe `2025.05.01`, disponible `v2.0.2`,
etat `off` en permanence, y compris apres un redemarrage complet de HA.

Cause, prouvee dans le code de HACS : `pending_update` appelle
`version_left_higher_then_right(disponible, installee)` (`custom_components/hacs/utils/version.py`),
qui compare `AwesomeVersion(left) > AwesomeVersion(right)`. La version installee est un CALVER
(`2025.05.01`), la disponible une SEMVER (`v2.0.2`) : AwesomeVersion range donc le CALVER plus
grand, la comparaison rend `False`, et HACS conclut qu'aucune MAJ n'est en attente.
Verification en une ligne, avec la meme bibliotheque que HACS :
`python -c "from awesomeversion import AwesomeVersion as A; print(A('v2.0.2')>A('2025.05.01'), A('v2.0.2').strategy, A('2025.05.01').strategy)"`
rend `False SEMVER CALVER`.

Consequences pratiques : le bouton de mise a jour ne proposera JAMAIS cette MAJ, et un redemarrage
ne change rien. Pour la faire : redownload HACS avec le tag explicite, ou remplacement manuel des
fichiers de `H:\www\community\<depot>\` plus le `hacstag` de la ressource dans
`H:\.storage\lovelace_resources`, puis redemarrage. Toujours sauvegarder avant.

Ne pas confondre avec le champ du fichier `H:\.storage\hacs.repositories` : la version installee
s'y lit `version_installed` (et non `installed_version`, qui n'existe pas et rend `None`).

Mise a jour manuelle d'une carte que HACS ne propose pas (fichiers `dist/` du tag, `.gz` a
regenerer, `hacstag`, metadonnees HACS qui se reecrivent) : `references/hacs-carte-maj-manuelle.md`.

## Depot HACS en 404 (fork supprime, integration toujours en service)

HACS signale une erreur 404 sur un depot, et son entite `update.*` ne propose plus rien. L'erreur
ne dit pas si le depot est passe en prive, a ete renomme ou supprime — et elle ne dit RIEN de
l'etat de l'integration installee.

1. **Prouver l'etat du depot** : `GET /repos/<owner>/<repo>` avec le jeton du proprietaire.
   404 avec un jeton qui voit les depots prives = depot SUPPRIME, pas prive. Confirmer par la
   liste `/user/repos` : s'il n'y figure plus, il n'existe plus.
2. **Verifier ce qui tourne encore** avant de proposer quoi que ce soit :
   `H:\custom_components\<domaine>\manifest.json` (champ `version`) et les entites de
   l'integration dans `/api/states`. Une integration installee depuis un depot supprime continue
   de fonctionner : le 404 empeche seulement les mises a jour.
   **Correction d'une erreur vecue : dans l'interface HACS, supprimer un depot personnel
   DESINSTALLE l'integration.** Le dossier `H:\custom_components\<domaine>\` est efface, les
   entites de l'integration passent `unavailable`, et l'entite `update.*` disparait. Ne jamais
   annoncer "l'integration reste en place" sans l'avoir verifie apres coup. Si le but est
   seulement de faire taire le 404 sans toucher au code, la suppression du depot personnel n'est
   PAS la bonne action.
3. **Comparer a l'amont AVANT de repointier** : un fork est souvent EN AVANCE sur l'amont
   (fork 2.1.2 contre amont 2.1.1). Repointer HACS sur l'amont serait alors une regression.
   Comparer la version du manifest installe aux `releases` et `tags` de l'amont, dates a l'appui.
4. **Trois issues, dans cet ordre de preference** : (a) restaurer le depot supprime depuis
   GitHub, Parametres puis Depots supprimes (fenetre de 90 jours) — la version et les mises a
   jour reviennent sans rien casser ; (b) repointier HACS sur l'amont, seulement si sa derniere
   version est au moins egale a l'installee ; (c) retirer le depot personnel dans HACS, en sachant
   que cela DESINSTALLE l'integration (voir le point 2) : a reserver au cas ou elle n'est plus
   utilisee, et a annoncer comme tel a l'utilisateur.
5. **Ne pas clore le point sur le seul diagnostic** : le choix touche une integration en service,
   il appartient a l'utilisateur. Ecrire les trois options et la recommandation dans le point,
   avec les preuves (version installee, derniere version amont, entites vivantes).

### Reparer une integration dont les fichiers ont ete supprimes

Si le dossier `custom_components` a disparu et que le fork n'existe plus, l'amont reste une source
valable, meme s'il est un peu plus ancien que ce qui tournait :

1. Telecharger l'archive du tag : `https://codeload.github.com/<owner>/<repo>/zip/refs/tags/<tag>`.
2. Extraire `<repo>-<tag>/custom_components/<domaine>/` vers `H:\custom_components\<domaine>\`
   (ne rien ecraser sans avoir sauvegarde l'existant ; si le dossier existe deja, s'arreter).
3. **Lire le `manifest.json` obtenu** : le tag peut mentir (un tag 2.1.1 dont le manifest annonce
   2.0.1). C'est cette valeur qui compte pour la suite, pas le nom du tag.
4. Redemarrer HA, puis relire les entites de l'integration dans `/api/states` : c'est la seule
   preuve que la reinstallation a pris. La config entry survit a la suppression des fichiers,
   inutile de la recreer.
5. Annoncer la perte de version s'il y en a une : l'integration remarche, mais sur un code plus
   ancien que celui d'avant.

- Une sauvegarde HA n'est pas une source de fichiers pratiques : dans le tar du partage, le membre
  `homeassistant.tar.gz` commence par `SecureTar`, donc il est CHIFFRE et un fichier isole ne s'en
  extrait pas sans la cle de `.storage/backup`. Pour recuperer un fichier precis, passer par la
  restauration HA (API ou UI), ou par une autre source.

## HACS refuse de telecharger une version qu'il n'a pas indexee

Symptome : l'entite `update.<x>` annonce `installed A -> latest B` en etat `on`, mais
`update.install` rend HTTP 500 a chaque tentative :
`Downloading <owner>/<repo> with version B failed with (Could not download, see log for details)`.
Ce n'est pas une panne de reseau. Le prouver avant de chercher ailleurs.

1. **Le depot est-il en cause ?**
   `curl -sIL https://codeload.github.com/<owner>/<repo>/zip/refs/tags/<B>` doit rendre 200, et le
   `manifest.json` extrait de l'archive doit annoncer B. Si oui, la source est saine et le
   probleme est dans HACS.
2. **Le registre HACS a-t-il la release ?** `.storage/hacs.repositories`, entree du depot : si
   `last_version` porte encore l'ancienne version alors que `hacs.data` contient bien le depot,
   HACS n'a pas indexe la release. `installed_commit` egal a `last_commit` confirme qu'il se croit
   deja a jour.
3. **L'ETag bloque le rafraichissement.** `etag_repository` rejoue l'ETag, GitHub repond 304, et
   la vue du depot ne bouge plus. Ni `homeassistant.update_entity` sur l'entite `update.*`, ni un
   redemarrage ne le corrigent. Et `hacs` n'expose plus de service : verifier dans `/api/services`
   avant d'appeler `hacs.reload`, qui rend 400.

Voie de sortie qui marche : installation manuelle depuis l'archive du tag. Reservee a une
integration sous `custom_components` ; pour une carte, voir `references/hacs-carte-maj-manuelle.md`.

1. Copie de securite du dossier `H:\custom_components\<domaine>\` en local, MD5 des `.py` compare
   des deux cotes. Ne rien ecraser avant que ce controle soit bon.
2. `curl -sL https://api.github.com/repos/<owner>/<repo>/zipball/<tag>`, puis extraire
   `<repo>-<sha>/custom_components/<domaine>/`.
3. Comparer les listes de fichiers avant de copier, et **copier les sous-dossiers explicitement** :
   `cp -f source/* dest/` ne les prend pas. `translations/` en est un, et sans lui les libelles de
   l'integration restent a l'ancienne version sans que rien ne le signale ; `tests/` et `scripts/`
   sont du developpement, a laisser de cote.
4. Purger `__pycache__` de la destination, redemarrer HA, puis prouver par deux lectures : le
   `manifest.json` en place annonce la nouvelle version, et les entites de l'integration repondent
   dans `/api/states`.
5. **Annoncer ce qui reste en decalage.** `version_installed` du registre HACS garde l'ancienne
   valeur, donc l'entite `update.*` reproposera la MAJ. Le recaler demande d'ecrire dans
   `.storage` avec HA arrete, sinon HA le reecrit : ne pas presenter le point comme resolu.

## Etape 5 - Rapport

Verdict : OK pour installer / OK avec precautions / ATTENDRE, une ligne par mise a jour avec la
raison.

Une version `.0` du coeur publiee depuis moins de 48 h se conclut ATTENDRE, meme sans rupture
identifiee : Eric place la tranquilite avant la nouveaute, et le `.1` de la semaine suivante
absorbe les regressions signalees par les premiers installeurs. Le dire avec la date de
publication et le motif, pas comme une impression.

TOP, par gravite, 5 lignes maximum : quoi -> consequence pour Eric -> action.

A FAIRE AVANT : sauvegarde (date du dernier backup, DB incluse), manipulations citees par les
notes, config valide et nombre de repairs constates.

CE QUI VA CASSER / A REFAIRE : elements verifies, sinon "rien de verifie".

A FAIRE APRES : restart si demande, cache frontend (Ctrl+F5, cache de l'app Companion), recharger
les ressources, puis repairs, logs, dashboards, ghosts.

NON VERIFIE / INCONNU : tout ce que les notes, le grep et les API n'ont pas etabli.

Ignorees : lister les MAJ mises de cote sans les traiter.

**Quand l'utilisateur objecte que « ca s'est toujours bien passe », ne pas acquiescer et ne pas le
contredire : dater les repairs.** Compter les issues actives par age (0-7 j, 8-30 j, 31-90 j,
plus de 90 j) et par type (`restart_required`, sources mortes, unites, `config_entry_reauth`).
Un parc qui n'a jamais rien casse et un parc ou personne n'a regarde se ressemblent exactement a
l'ecran ; ces deux repartitions sont ce qui les distingue, et elles donnent un argument verifiable
au lieu d'une impression. Attention a la lecture : un stock de `restart_required` de HACS n'est pas
un incident, c'est le residu de chaque installation - le dire, sinon le chiffre accuse a tort.
Et si le parc est propre, le dire aussi : l'objectif est de mesurer, pas de gagner le debat.

## Etape 6 - Sauvegarde puis installation (un seul GO d'Eric)

Le but du skill n'est pas seulement d'analyser : il va jusqu'a l'installation. Mais sur UN SEUL
GO d'Eric, donne apres lecture du rapport (sa regle : tout preparer, un seul GO groupe, pas une
question par etape). Sans ce GO, rien ne s'installe.

Ordre : cartes HACS -> integrations HACS -> apps -> core -> OS ou supervisor. Un lot a la fois,
core et OS toujours seuls. La sauvegarde vient avant tout le reste.

Chaine, par l'API REST (eprouvee le 2026-10-26 sur cette instance) :

1. Validation : `python -I -X utf8 C:\Users\Berry Swann\AppData\Local\hermes\scripts\ha_maj_exec.py --check`
   (service `homeassistant.check_config`). Echec = STOP, on ne va pas plus loin.
2. Sauvegarde OBLIGATOIRE, toujours avant d'installer (regle d'Eric du 2026-10-26 : "toujours
   faire une save avant"). Deux voies, dans cet ordre :
   a. Creation immediate par le canal MCP : `python -I -X utf8 C:\Users\Berry Swann\AppData\Local\hermes\scripts\ha_backup_mcp.py "Avant_maj_AAAA-MM-JJ"`
   (outil `ha_manage_backup`, arguments `scope: snapshot`, `action: create`, `name`). EPROUVE le
   2026-10-26 : rend `success: true`, un `backup_id`, la taille et "Backup completed successfully".
   Ne pas valider sans ces trois elements.
   b. `backup.create_automatic` par REST : il part, mais avec un retard de une a trois minutes
   (appele vers 18h22, enregistre a 18h24m55 le 2026-10-26). Ne pas conclure "aucune sauvegarde"
   sur un controle fait 25 secondes apres : relire `data.config.last_completed_automatic_backup`
   dans `H:\.storage\backup`, et attendre. Le service `backup.create` n'existe pas sur cette version.
3. Installation : `python -I -X utf8 C:\Users\Berry Swann\AppData\Local\hermes\scripts\ha_maj_exec.py --install <entity_id>[,<id2>]`
   (service `update.install`). Le champ `backup` n'est PAS supporte par les cartes et integrations
   (HTTP 500 "Backup is not supported for update.X", vecu le 2026-10-26) : le script ne l'envoie que
   sur `--avec-backup`, a reserver aux apps. Il affiche l'etat avant, lance, puis suit
   `installed_version` contre `latest_version` pendant deux minutes au plus.
4. Redemarrage, seulement si les notes le demandent :
   `python -I -X utf8 C:\Users\Berry Swann\AppData\Local\hermes\scripts\ha_maj_exec.py --restart`
   (la connexion tombe en plein appel : `RemoteDisconnected` ou `TimeoutError`, c'est normal).
   **Prouver le redemarrage, ne pas le supposer.** Sur cette instance le coeur revient en 5 a 10 secondes :
   une boucle qui interroge `http://<hote>:8123/manifest.json` toutes les 10 ou 15 s ne voit JAMAIS la
   coupure et laisse croire que l'appel n'a rien fait. Interroger toutes les 3 a 5 s pendant deux minutes
   et exiger au moins un `000` avant le retour a `200`. Piege du faux indicateur :
   `sensor.system_monitor_dernier_demarrage` donne le demarrage de la MACHINE, il ne bouge pas quand seul
   le coeur HA redemarre et fait conclure a tort que rien ne s'est passe ; `H:\home-assistant.log`
   n'existe pas sur cette installation, ne pas le chercher pour dater un demarrage.
5. Controle apres coup : `... --verifier <entity_id>` puis `--check`, plus l'etat des repairs, les
   logs et les dashboards concernes.

### Verifier qu'une ressource frontend HACS a vraiment atterri

Une carte installee par HACS n'ecrit pas dans `H:\www\<depot>\` mais dans `H:\www\community\<depot>\`
(c'est ce que sert l'URL `/hacsfiles/...`). Apres installation :

- compter les fichiers du dossier, pas seulement le fichier d'entree : une version qui decoupe son
  paquet en morceaux laisse un fichier principal qui pointe vers des `xxx-*.js` qui doivent etre la,
  sinon la carte s'affiche vide sans que l'erreur dise qu'il manque des morceaux ;
- relire le `hacstag` de la ressource dans `H:\.storage\lovelace_resources` : il colle la version
  installee en chiffres (par ex. `...2026111` pour `2026.11.1`), c'est la preuve que l'entree pointe
  bien la nouvelle version ; **mais quand le champ ressort a `None`**, le tag est porte par l'URL
  (`?hacstag=...`) et ne prouve rien : prendre alors la TAILLE et la DATE du fichier livre, comparees
  a celles annoncees dans les assets de la release (verifie : `mushroom.js` annonce 663,6 Ko, le
  fichier sur disque fait 679 491 octets et porte l'heure de l'installation) ;
- un paquet qui change de mode de livraison impose un redemarrage de HA ET un vidage du cache
  frontend : navigateur en Ctrl+Shift+R, app Companion par Reglages, Application Companion,
  Depannage, Reinitialiser le cache du frontend. Sans ca l'utilisateur voit disparaitre ses icones et
  l'attribue a la mise a jour, alors que le cache seul est en cause. Le dire AVANT d'installer, et le
  repeter dans le compte rendu final.

En cas de souci : restauration depuis l'UI HA (Parametres -> Systeme -> Sauvegardes), dernier
recours qui redemarre HA, ou reinstalle de la version precedente de la carte. Une restauration est
une decision d'Eric, pas une initiative de Hermes.

Variante MCP (si les outils `mcp__home_assistant__*` sont charges) : `ha_manage_backup` puis
`ha_manage_updates action=install`, `ha_restart`, `ha_get_system_health`. Memes etapes, memes
garde-fous.

## Regle des sauvegardes manuelles (decision d'Eric, 2026-10-26)

Une sauvegarde complete pese 140 a 240 Mo sur cette instance (retenir 200 Mo en moyenne).

- **Plafond dur : 5 sauvegardes completes au maximum** (decision d'Eric du 2026-10-26, sa formule :
  au-dela, et meme a 3, ca ne sert plus a rien). A la 6e, la plus ancienne s'en va. Ne pas proposer
  de descendre a 3 : ce n'est pas une amelioration, c'est sa limite basse de confort.
- **La place restante est un second garde-fou, independant du plafond.** Reserve a ne jamais
  entamer : 20 Go de libre sur le disque de HA, ou 20 pour cent s'il est plus petit. Le plafond est
  un maximum, la reserve est un minimum : si le libre descend sous la reserve, on supprime AVANT
  d'atteindre 5.
- Mesures du 2026-10-26 : disque 97,7 Go, 11,8 Go utilises, 85,9 Go libres ; 18 sauvegardes pour
  1,62 Go au total. La place n'etait donc pas la contrainte, le plafond de 5 l'etait (6 completes
  presentes).
- Depassement du plafond ou de la reserve : on PROPOSE la suppression des plus anciennes, on ne la
  fait pas dans le meme tour. Une suppression de sauvegarde est une decision d'Eric, et elle se note
  au journal MODIFS.
- La suppression n'est pas acquise : le serveur MCP repond VALIDATION_INVALID_PARAMETER,
  "Snapshot deletion is disabled on this server (enable_snapshot_delete=false)". Verifie le
  2026-11-01 sur ce composant : le drapeau est un reglage du SERVEUR ha-mcp, pas de HA.
  Dans `src/ha_mcp/config_settings.py` : `enable_snapshot_delete` (variable
  `ENABLE_SNAPSHOT_DELETE`, defaut false) et un second garde-fou
  `snapshot_delete_min_age_days` (variable `SNAPSHOT_DELETE_MIN_AGE_DAYS`, defaut 7) : une
  sauvegarde de moins de 7 jours n'est pas supprimable meme drapeau actif. Le commentaire du
  code le dit : "never something the agent can flip on itself", c'est un humain qui l'active.
  Où : la page de reglages web du serveur, a l'URL du MCP lue dans `config.yaml`
  (`mcp_servers.home-assistant.url`, qui porte le secret) suivie de `/settings` - repond 200
  en HTML et contient les sections backup (verifie le 2026-11-01). Attention, `config.yaml`
  contient DEUX entrees `mcp_servers` sur cette machine (`home-assistant` = 10.32.154.243:9584,
  vivante ; `home-assistant-241` = 10.32.154.241:8123, hote eteint) : lire la bonne.
  La suppression reste possible sans toucher au drapeau, depuis l'UI HA
  (Parametres puis Systeme puis Sauvegardes). Ne pas promettre a l'utilisateur qu'une variable a
  regler existe ailleurs : c'est la page `/settings` du serveur, ou l'UI HA.
- Avant toute suppression, l'equivalent de la corbeille : copier le .tar depuis le partage
  \\10.32.154.243\backup vers ReBuild\TEMPO\corbeille_sauvegardes_AAAA-MM-JJ\, verifier le MD5 des
  deux cotes, et seulement ensuite supprimer. Les sauvegardes ne sont pas sur le disque Windows :
  il n'y a pas de corbeille Windows a proprement parler, cette copie en tient lieu.
- Ne pas supprimer un .tar directement sur le partage pour contourner le blocage : le fichier
  partirait mais l'entree resterait dans les metadonnees de HA, avec une sauvegarde fantome.
- Pour compter et peser : `python -I -X utf8 C:\Users\Berry Swann\AppData\Local\hermes\scripts\ha_backups_liste.py` (canal MCP,
  `ha_manage_backup scope=snapshot action=list`). Le champ `type` n'etant pas lisible de facon
  fiable, le classement se fait sur le nom : `Avant_...` et `avant_...` = manuelles,
  `Automatic backup ...` = automatiques, les noms d'apps = petites sauvegardes prises par HA
  pendant les mises a jour d'app (0 a 12 Mo, hors plafond, elles suivent leur propre retention).
  Trois precisions qui evitent de se tromper dans le compte :
  - l'API ne renvoie NI taille NI type fiable ; les poids se lisent sur le partage, ouvert en bash
    sous la forme `//10.32.154.243/backup` (la forme Windows `\\10.32.154.243\backup` peut rendre
    zero fichier dans un glob) ; lire aussi les `.tar` avec `glob` sur `avant*` plutot qu'un filtre
    sur le nom complet, un glob mal echappe rendant zero fichier qu'on lit a tort comme un vide ;
  - le champ `agents` n'a pas toujours la meme forme : liste de dictionnaires (`agent_id`) OU
    liste de chaines selon la version du serveur, donc tester le type de chaque element avant
    d'acceder a une cle, sinon le script plante sur un `AttributeError` en pleine verification ;
  - une sauvegarde creee avec un `name` explicite peut atterrir sous le nom generique
    `Automatic backup <version>` : compter les manuelles sur les fichiers `avant_*.tar` du partage
    ET relire la derniere entree de la liste, sinon on en oublie une ;
  - et l'API peut ne pas la lister du tout dans les premieres minutes. La preuve qu'une sauvegarde
    qui vient d'etre creee existe est le `.tar` sur le partage, avec son heure et son poids, pas la
    sortie de `action=list` : un `15 au total` inchange juste apres la creation n'est pas un echec,
    c'est un affichage en retard. Ne pas recreer la sauvegarde, ne pas annoncer qu'elle a echoue.
  - `action=list` rend un `backup_id` par entree, et c'est cet identifiant qu'attend `action=delete`.
  - **Creer une sauvegarde ne fait pas forcement monter le total.** La retention (`copies: 3`) evince
    la plus ancienne des automatiques a chaque nouvelle : mesure sur ce parc, 6 completes avant la
    creation, 6 apres, celle de l'avant-veille ayant disparu sans que personne ne la supprime.
    Compter AVANT et APRES en lisant les `.tar` du partage, jamais deduire le nouveau total de
    l'ancien - sinon on annonce une sauvegarde en trop qui n'existe pas, ou un plafond depasse a tort.
- Vocabulaire exact de `ha_manage_backup` : `action` n'accepte que create, restore, list, view, diff,
  delete (une autre valeur rend `VALIDATION_FAILED` avec la liste). `scope` est OBLIGATOIRE
  (`snapshot`). `remove` n'existe pas : c'est `delete`, et il est bloque par le drapeau vu plus haut.
  Les scripts `ha_backup_mcp.py` et `ha_backups_liste.py` portent ces appels ; les reutiliser plutot
  que retaper un JSON-RPC a la main.
- Place libre : `ha_get_system_health include="system_info"` (champs `disk_total`, `disk_used`).
  Sur cette instance, `include` doit etre une CHAINE, pas une liste (`VALIDATION_FAILED` sinon).


## Fin de session

Fichiers du projet modifies : appliquer `journal-modifs`. Proposer `/histo`.
