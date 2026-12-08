**Scenarii.** În fiecare scenariu, produsul are primul preț din ziua 1, iar eticheta este citită în ziua 42. Etichetele din S1–S3 sunt cele pe care le scrie programul azi și trebuie să rămână aceleași; eticheta din S4 este cea cerută de C1.

| Scenariu | Prețuri | Eticheta așteptată |
|---|---|---|
| S1 — un singur preț | 120 lei | `Mouse M2: 120 lei` |
| S2 — scumpire | 300 lei; din ziua 20, 320 lei | `Mouse M2: 320 lei` |
| S3 — reducere | 500 lei; din ziua 42, 400 lei | `Tastatură K7: 400 lei (redus de la 500 lei, -20%)` |
| S4 — scumpire, apoi reducere | 400 lei; din ziua 31, 500 lei; din ziua 42, 360 lei | `Tastatură K7: 360 lei (redus de la 400 lei, -10%)` |

Nu știm din ce zi se aplică prețurile din `produse.json`.
