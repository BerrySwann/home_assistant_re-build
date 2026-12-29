# MODIFS 2026-12-25 - antigravity

- [2026-12-25 05:58] `Card_meteocss_home.yaml` (L0C0, L=PM + API `dashboard-tablette` `views[0].sections[0].cards[0].elements[1]`) : remplacement des SVG `/local/images/meteocons/moon-*.svg` par les PNG `/local/images/moon_phases/<phase>.png` (`.bak_2026_12_25_05h58m11s`).
- [2026-12-25 06:02] `Card_meteocss_home.yaml` (L0C0, L=PM + API `dashboard-tablette`) : correction proportions PNG lune (`height:56px;width:auto;object-fit:contain` au lieu de `56x56` force, car les 7 phases visibles font toutes `322 px` de haut pour des largeurs de `136` a `255 px`) (`.bak_2026_12_25_06h01m56s`).
- [2026-12-25 06:12] `Card_meteocss_home.yaml` (L0C0, L=PM + API `dashboard-tablette` `elements[3]`) : bandeau Vigilance calcule sur les 8 risques hors `Avalanches` (`sensor.alerte_avalanches` conserve actif pour la tuile pop-up Meteo) (`.bak_2026_12_25_06h12m04s`).
