# Renommage des entites : friendly_name, entity_name, device_name

Depuis la 2026.11, Home Assistant compose les noms affiches a partir de l'entite et de son
contexte (appareil, zone). Cette fiche dit ce qui change vraiment, ce qu'il faut mesurer avant
d'annoncer un impact, et l'idiome de template qui garde le meme texte qu'avant.

## Ce qui change, ce qui ne change pas

- **Rien ne disparait en 2026.11.** La position officielle est : `friendly_name` est garde pour la
  compatibilite ascendante, il sera deprecie puis supprime, et la suppression sera annoncee a
  l'avance. Ne jamais dire a l'utilisateur que ses noms vont disparaitre a la prochaine mise a jour.
- **Inchange** : `entity_id`, automations, scripts, scenes, dashboards (ils referencent par ID).
- **Change** : le CONTENU de `friendly_name`, qui devient "nom de l'appareil + nom de l'entite".
  Les cartes, badges et lignes SANS nom defini affichent desormais ce nom compose au lieu du
  friendly name.
- **Migration au premier demarrage** : les entites renommees a la main sont reprises. Si le nom
  commencait deja par celui de l'appareil, la partie appareil en est retiree ; sinon le nom est
  garde et le contexte est ajoute devant, ce qui peut surprendre ("Prise 3 Cafetiere").
- Les noms d'origine sont ajoutes en alias pour Assist, Alexa et Google.

## Mesurer avant d'annoncer

Un grep dans `docs` compte des fichiers, pas des usages : les exports dates
(`Dashboard_AAAA_MM_JJ.yaml`) et les pages de doc qui recopient un dashboard gonflent le total et
l'utilisateur le sait. Le vivant se lit dans `H:/.storage/lovelace.<dashboard>`, `H:/automations.yaml`,
`H:/scripts.yaml`, `H:/templates`, `H:/sensors`.

Sur cette installation, les usages reels se repartissent en deux familles :

- les messages de notification, sous la forme `state_attr(id, 'friendly_name')` dans une boucle ;
- les `custom:button-card`, sous la forme `name: "[[[ return entity.attributes.friendly_name ]]]"`,
  et les `sort: { method: friendly_name }` d'auto-entities ;
- **les cartes qui affichent une entite sans jamais nommer l'attribut** : un `auto-entities` +
  `bar-card` (ou tout `entity` sans `name:`) prend le nom que HA lui donne, donc le friendly name.
  Ce sont des lectures IMPLICITES, invisibles au grep : un balayage qui cherche la chaine
  `friendly_name` ne les voit pas et sous-estime l'exposition. Le reconnaitre, et le dire quand
  l'utilisateur presente une carte du parc - il a raison de demander si elle en fait partie.

Toujours qualifier par emplacement (vue + type de carte, ou fichier + ligne), jamais par fichier.

Pour chiffrer l'impact sur une carte implicite, extraire ses `entity_id` du YAML colle par
l'utilisateur, puis comparer, entite par entite, l'affichage actuel et l'affichage calcule
(`device_name + ' ' + entity_name`, ou `entity_name` seul s'il commence deja par le nom de
l'appareil). Mesure faite sur une carte a 40 entites : 37 inchangees, 1 seule perdant une double
espace. Ce resultat se presente tel quel - il renverse l'inquietude au lieu de la rassurer a vide.

## Piege : entity_name() n'est pas toujours rempli

Mesure faite sur cette instance avant migration :

- `entity_name()` rend une chaine VIDE pour les entites qui n'ont pas de nom propre distinct de
  l'appareil (prises, lampes creees par une integration) ;
- `device_name()` rend `None` pour les capteurs template qui n'ont pas d'appareil ;
- `area_name()` rend `None` quand l'entite n'a pas de zone.

Consequence : remplacer `friendly_name` par `entity_name()` "parce que c'est le nouveau nom"
produit des lignes vides dans une notification.

## Idiome : garder exactement le meme texte

`{{ entity_name(id) or state_attr(id, 'friendly_name') }}` n'est PAS equivalent : il rend le nom
COURT des que l'entite a un nom propre, donc il perd le nom de l'appareil (mesure : 3 entites sur
7 changeaient de texte). Il garantit seulement de ne pas rendre de vide.

Pour conserver le texte affiche aujourd'hui :

```jinja
{{ [device_name(id), entity_name(id)] | select('string') | select('ne','') | join(' ')
   or state_attr(id, 'friendly_name') }}
```

Verifie sur sept entites de l'installation (capteur d'appareil, capteur template sans appareil,
lampe Hue sans nom propre, prise, capteur d'alerte, binaire) : rend le meme texte que
`friendly_name` dans les sept cas.

## Verifier au lieu de supposer : /api/template

Les trois variantes se comparent en une requete, sans toucher a la configuration :

```
POST /api/template  {"template": "{% set id='sensor.x' %}{{ <variante> }}"}
```

A faire sur quelques entites representatives avant de proposer une reecriture : c'est ce qui
distingue "le nouveau nom" de "le meme nom".

## Repondre a « est-ce que celui-la va casser ? »

Quand l'utilisateur colle une entite et demande si ELLE va casser, ne pas repondre depuis la regle
generale : mesurer les quatre valeurs sur cette entite et comparer l'affichage calcule a l'affichage
actuel.

```
friendly_name      l'affichage d'aujourd'hui
entity_name / device_name / area_name      les morceaux
2026.11            device_name + ' ' + entity_name, si le nom d'entite ne commence pas par
                   celui de l'appareil ; sinon le nom d'entite seul
```

Un `entity_id` enorme (`binary_sensor.bureau_<appareil>_<nom>_binary_vence`) n'est pas un signe de
casse : l'ID ne bouge jamais, seule la partie affichee compte. Et une entite SANS appareil
(`device_id: None`) ne recoit aucun prefixe : son nom reste identique.

Deux confusions reviennent, sans rapport avec la migration :

- **Le `friendly_name` vu dans le panneau des attributs n'est pas un usage.** Dans une fiche
d'entite, dans un log ou dans `GET /api/states`, `friendly_name:` est un attribut que HA remplit et
affiche. Ce qui cassera un jour, c'est `state_attr(x,'friendly_name')` dans un template, ou
`entity.attributes.friendly_name` dans une carte. Demander OU l'utilisateur l'a lu avant de
compter : afficher n'est pas lire.
- **Un capteur declare avec `name:` n'utilise pas l'attribut.** Un `command_line` (ou tout YAML
maison) ecrit `name: "Backup GitHub Journal"` et HA en derive l'attribut. Ce n'est pas une
occurrence a corriger : le declarer, et repondre « rien ne change » avec cette preuve plutot
qu'avec une formule rassurante.

## Compter l'exposition avant de dire « rien ne casse »

Pour repondre par un chiffre a « ca va casser quelque chose si on ne fait rien ? », compter au
registre les entites dont le nom ne commence pas par celui de leur appareil : ce sont celles qui
gagneront un prefixe a l'affichage.

```python
# H:\.storage\core.entity_registry + core.device_registry
# entites actives avec device_id et un nom :
#   nom.lower().startswith(device_name.lower())  -> inchange
#   sinon                                        -> contexte ajoute a l'affichage
```

Donner les deux nombres (inchanges / prefixes a ajouter) et deux ou trois exemples reels du parc
(« Sun + Lever du soleil -> Sun Lever du soleil »), en disant que c'est laid et non casse, et
qu'une carte portant un nom fixe ne bouge pas du tout. Un total brut sans exemples se lit comme une
menace ; deux exemples et un chiffre se lisent comme un diagnostic.

## Quand basculer

Pas avant la migration : c'est elle qui remplit les noms d'entites, donc les fonctions ne donnent
leur sens qu'apres. Ordre recommande : laisser passer le `.1` du coeur, puis passer les
notifications sur l'idiome compose, puis reprendre les vues une par une (le selecteur de nom des
cartes natives permet de composer entite / appareil / zone, ou de fixer un nom).

Les cartes custom peuvent continuer a lire le friendly name : leur nom changera au prochain
renommage d'entite ou d'appareil. Le corriger sur la carte, ou attendre la version de l'auteur.
