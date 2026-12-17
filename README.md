# No Xmas Loading Music (World of Tanks)

Garde les **musiques de chargement d'origine** des cartes pendant l'Opé des fêtes.

## Le problème

Pendant l'Opé des fêtes, la musique de chargement et du début de bataille est remplacée par une version de Noël, alors que la musique en combat reste l'originale.

## Comment ça marche

Au début de chaque bataille, le module de l'événement (`holiday_ops.pkg`, contrôleur `HolidayOpsSoundController`) appelle :

```python
WWISE.activateRemapping('holidayOps')
```

Ce remapping Wwise est défini dans `scripts/arena_defs/_default_.xml` de l'événement : il remplace la musique de chargement de chaque carte par sa version Noël (par exemple `music_karelia_loading_screen` devient `music_karelia_loading_screen_newyear`).

Ce mod ignore **uniquement** le remapping `holidayOps`. Le reste de l'événement (garage, missions, récompenses) n'est pas touché.

C'est un mod **purement sonore, côté client**, sans aucun avantage en jeu.

## Installation

1. Télécharger `noxmas_loading_music_1.0.0.wotmod`.
2. Le placer dans `World of Tanks\mods\<version du jeu>\` (par exemple `mods\2.4.2.2\`).
3. Relancer le jeu.

Après une mise à jour du jeu, déplacer le fichier dans le nouveau dossier de version.

**Désinstallation** : supprimer le fichier.

Quand le mod est chargé, `[NoXmasLoadingMusic] charge` apparaît dans `python.log` / `game.log`.

## Fichiers

- `noxmas_loading_music_1.0.0.wotmod` : le mod prêt à installer.
- `mod_noxmas_loading_music.py` : le code source (Python 2.7), à vérifier librement.
- `meta.xml` : les informations du paquet.

## Crédits

Mod réalisé avec Claude (l'IA d'Anthropic).

Conçu pour le client EU 2.4.2.2, Opé des fêtes 2026-2027.
