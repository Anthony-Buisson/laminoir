# LAMINOIR · Timetable

Timetable d'un festival **fictif** (techno, hard techno, hardcore) créé pour présenter Easy Timetable. Artistes, lieux et bios sont inventés.

- Page statique sans build : `index.html` contient le style, les données et le script.
- Deux soirées chaque semaine, jeudi et vendredi, avec un compte à rebours entre deux.
- Sets en cours, favoris gardés sur l'appareil, plan du site, installable et consultable hors ligne (`manifest.webmanifest`, `sw.js`).
- « Tester une autre heure », en bas de page, simule une heure de la soirée.
- Fond et icônes générés par les scripts de `src/` (Pillow).

En local :

```bash
python3 -m http.server 8000
```
