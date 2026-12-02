**V2 — operații separate**

Înțeleg perspectiva YAGNI. Dar V1 duplică logica ascunderii — asta crește riscul de bug și mentenanță. V2 ascunde o singură dată în `vizibil()`, apoi `text()` și `csv()` sunt triviale. Fără interfață (deci fără birocracie), dar mai curat decât V1. V3 e overkill, V1 e sub-optimal. V2 e echilibrul pragmatic.