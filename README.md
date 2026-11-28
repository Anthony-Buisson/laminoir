# LAMINOIR · Timetable

Festival **fictif** créé pour présenter Easy Timetable : techno, hard techno et hardcore dans une friche industrielle inventée, trois salles, chaque jeudi et vendredi à partir de 22h00. Artistes, lieux et bios sont inventés.

En ligne : https://laminoir.easy-timetable.app

## Organisation

- `index.html` : page statique sans build (style, données, script). Les données sont en tête du script : `STAGES`, `DAYS`, `ARTISTS`, `SLOTS`.
- `sw.js`, `manifest.webmanifest`, `icons/` : installation et hors ligne.
- `src/` : scripts Python (Pillow) qui génèrent `bg.jpg` et les icônes.

## En local

```bash
python3 -m http.server 8095
```

« Tester une autre heure », en bas de page, ou `?t=02:20&d=1` dans l'adresse (`d=0` jeudi, `d=1` vendredi) simule une heure de la soirée.

Après une modification, monter la version de `CACHE` dans `sw.js`.
