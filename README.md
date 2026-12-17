# No Xmas Loading Music (World of Tanks)

🇫🇷 [Français](#-français) | 🇬🇧 [English](#-english)

---

## 🇫🇷 Français

Garde les **musiques de chargement d'origine** des cartes pendant l'Opé des fêtes.

### Le problème

Pendant l'Opé des fêtes, la musique de chargement et du début de bataille est remplacée par une version de Noël, alors que la musique en combat reste l'originale.

### Comment ça marche

Au début de chaque bataille, le module de l'événement (`holiday_ops.pkg`, contrôleur `HolidayOpsSoundController`) appelle :

```python
WWISE.activateRemapping('holidayOps')
```

Ce remapping Wwise est défini dans `scripts/arena_defs/_default_.xml` de l'événement : il remplace la musique de chargement de chaque carte par sa version Noël (par exemple `music_karelia_loading_screen` devient `music_karelia_loading_screen_newyear`).

Ce mod ignore **uniquement** le remapping `holidayOps`. Le reste de l'événement (garage, missions, récompenses) n'est pas touché.

C'est un mod **purement sonore, côté client**, sans aucun avantage en jeu.

### Installation

1. Télécharger `noxmas_loading_music_1.0.0.wotmod`.
2. Le placer dans `World of Tanks\mods\<version du jeu>\` (par exemple `mods\2.4.2.2\`).
3. Relancer le jeu.

Après une mise à jour du jeu, déplacer le fichier dans le nouveau dossier de version.

**Désinstallation** : supprimer le fichier.

Quand le mod est chargé, `[NoXmasLoadingMusic] charge` apparaît dans `python.log` / `game.log`.

### Fichiers

- `noxmas_loading_music_1.0.0.wotmod` : le mod prêt à installer.
- `mod_noxmas_loading_music.py` : le code source (Python 2.7), à vérifier librement.
- `meta.xml` : les informations du paquet.

### Crédits

Mod réalisé avec Claude (l'IA d'Anthropic).

Testé et fonctionnel sur le client EU 2.4.2.2, Opé des fêtes 2026-2027.

---

## 🇬🇧 English

Keeps the **original map loading music** during Holiday Ops.

### The problem

During Holiday Ops, the loading screen and battle start music is replaced by a Christmas version, while the in-battle music stays the original one.

### How it works

At the start of each battle, the event module (`holiday_ops.pkg`, `HolidayOpsSoundController`) calls:

```python
WWISE.activateRemapping('holidayOps')
```

This Wwise remapping is defined in the event's `scripts/arena_defs/_default_.xml`: it replaces each map's loading music with its Christmas version (for example `music_karelia_loading_screen` becomes `music_karelia_loading_screen_newyear`).

This mod **only** ignores the `holidayOps` remapping. The rest of the event (garage, missions, rewards) is left untouched.

It is a **sound-only, client-side** mod with no gameplay advantage.

### Installation

1. Download `noxmas_loading_music_1.0.0.wotmod`.
2. Put it in `World of Tanks\mods\<game version>\` (for example `mods\2.4.2.2\`).
3. Restart the game.

After a game update, move the file into the new version folder.

**Uninstall**: delete the file.

When the mod is loaded, `[NoXmasLoadingMusic] charge` appears in `python.log` / `game.log`.

### Files

- `noxmas_loading_music_1.0.0.wotmod`: the ready-to-install mod.
- `mod_noxmas_loading_music.py`: the source code (Python 2.7), free to review.
- `meta.xml`: package information.

### Credits

Mod made with Claude (Anthropic's AI).

Tested and working on the EU client 2.4.2.2, Holiday Ops 2026-2027.
