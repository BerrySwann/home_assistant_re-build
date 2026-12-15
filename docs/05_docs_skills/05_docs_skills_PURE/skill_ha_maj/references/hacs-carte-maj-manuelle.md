# Mise a jour manuelle d'une carte HACS que HACS ne propose pas

A utiliser quand l'entite `update.*` reste `off` alors que la version disponible est plus
recente : depot passe d'un calver a une semver, release sans asset, ou carte installee hors
HACS. Procedure eprouvee sur une carte Lovelace.

## 1. Trouver les fichiers a installer

La page de release peut etre vide : 0 asset. Ne pas conclure qu'il n'y a rien a installer.

- `GET https://api.github.com/repos/<owner>/<repo>/releases/tags/<tag>` puis lire `assets`.
- Si `assets` est vide, prendre l'arbre du tag :
  `GET https://api.github.com/repos/<owner>/<repo>/git/trees/<tag>?recursive=1`
  et chercher les blobs `dist/*.js` (c'est la que les cartes modernes publient leur build).
- Le `hacs.json` du tag dit ou HACS prend les fichiers (racine ou dist).

## 2. Sauvegarder avant de toucher

Copier tout le dossier installe `H:\www\community\<depot>\` dans un dossier local date, avec
les MD5. Jamais de .bak sur `H:`. Noter aussi les versions avant dans le compte rendu.

## 3. Remplacer et regenerer les .gz

- Telecharger chaque fichier :
  `https://raw.githubusercontent.com/<owner>/<repo>/<tag>/dist/<fichier>.js`
- Ecraser le fichier correspondant dans `H:\www\community\<depot>\`.
- Regenerer le `.gz` du meme nom (`gzip.open(..., 'wb')`) : le depot ne contient pas de .gz,
tandis que le dossier installe en a. Un vieux .gz laisse en place peut etre servi a la place du
nouveau .js.

## 4. Casser le cache du navigateur (hacstag)

La ressource declaree dans `H:\.storage\lovelace_resources` porte `?hacstag=<...>` : sans
changement, le navigateur garde l'ancien fichier. Format constate : identifiant numerique du depot
suivi des chiffres de la version. Exemple : depot `305501748` + version `v2.0.2` -> `305501748202`.
L'identifiant est la cle de l'entree dans `H:\.storage\hacs.repositories`. Garder une copie locale
de `lovelace_resources` avant de le reecrire.

Le websocket ne sait pas ECRIRE les ressources : `lovelace/resources` ne fait que lister et
`lovelace_resources/list` repond `unknown_command`. Le changement de `hacstag` passe donc par le
fichier `.storage/lovelace_resources` puis un redemarrage de HA (ou par l'interface) : ce
redemarrage est de toute facon a prevoir des qu'une integration est mise a jour dans la meme passe.

## 5. Ne pas compter sur les metadonnees HACS

Ecrire `version_installed` dans `H:\.storage\hacs.repositories` ne tient pas : HACS reecrit ce
fichier a l'arret et au demarrage de HA et remet l'ancienne valeur. Les fichiers installes sont
bons, mais l'affichage de HACS reste faux, et l'entite `update.*` continue d'annoncer l'ancienne
version. Le seul moyen propre de realigner les metadonnees est un Redownload depuis l'interface
HACS avec le tag. Le dire a l'utilisateur au lieu de promettre un etat propre.

## 6. Verifier ce qui est servi

- `GET <HASS_URL>/local/community/<depot>/<fichier>.js` doit rendre 200 avec la taille attendue.
- Le contenu doit definir l'element utilise par le dashboard : chercher
  `customElements.define("<nom-de-la-carte>")`. Un fichier valide mais qui ne declare pas cet
  element laisse la carte muette.
- Reste a faire par l'utilisateur : `Ctrl+F5` (cache frontend).

## 7. Avant de remplacer, verifier la compatibilite de la config

Lister les options reellement utilisees dans le dashboard (lire la carte dans
`H:\.storage\lovelace.dashboard_tablette`), puis les chercher une a une dans le README du tag
cible. Une option absente du README est un candidat a la casse silencieuse.

## Pieges

- La release marquee `latest` par GitHub peut etre plus ancienne qu'une pre-release : lire le
  champ `prerelease` avant de conseiller une version stable.
- Un `.gz` perime peut masquer un remplacement reussi : le regenerer systematiquement.
- Le nom du fichier construit peut differer du nom du depot : se fier au contenu et au `hacs.json`.
