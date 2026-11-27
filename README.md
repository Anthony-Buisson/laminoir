# LAMINOIR · Timetable (démo)

Festival **fictif** inventé pour montrer une appli Easy Timetable : techno, hard techno et hardcore à la Friche des Forges (Port-Ferrand, lieu inventé), trois salles (Fonderie, Haut-Fourneau, Chaudière), 47 sets d'artistes inventés. Les soirées reviennent chaque semaine, le jeudi et le vendredi à partir de 22h00.

## Organisation

Page statique, sans build ni dépendance :

- `index.html` contient tout : le style, le balisage (timetable, plan SVG de la friche, fiches artistes), les données et le script.
  - Données : `STAGES` (salles), `DAYS` (nuits : jour de la semaine, horaires des portes), `ARTISTS` (styles et bios), `SLOTS` (`[nuit, salle, nom, début, fin]`, les sets après minuit restent rattachés à la nuit qui a commencé la veille).
  - État de la page (`selected`, `view`, `weekKey`) déclaré en tête du script, avant toute fonction qui le lit.
  - `syncWeek()` date les nuits dans la semaine en cours (du dimanche au samedi) ; `render()` met à jour le direct, les sets repliés et le compte à rebours toutes les 20 s.
- `sw.js` : service worker, réseau d'abord puis cache pour le hors ligne.
- `manifest.webmanifest`, `icons/` : installation sur l'écran d'accueil.
- `bg.jpg`, `fonts/` : fond et polices.
- `src/make_bg.py`, `src/make_icons.py` : scripts Python (Pillow) qui génèrent le fond et les icônes.

## Lancer en local

```bash
python3 -m http.server 8095
```

Puis ouvrir http://localhost:8095. Pour tester une heure précise : « Tester une autre heure » en bas de page, ou `?t=02:20&d=1` dans l'adresse (`d=0` jeudi, `d=1` vendredi).

## Après une modification

- Ouvrir la page et vérifier la console : une seule erreur JavaScript au chargement suffit à bloquer toute la page.
- Monter la version du cache (`CACHE`) dans `sw.js` quand des fichiers changent.
