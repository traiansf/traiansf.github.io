**NU ESTE GATA**

**Constatări:**

1. **R3 (intervenție) nu e verificat** — Pseudocodul verifica doar R4, dar nu asigură că fiecare tură menține cel puțin o persoană cu drept de intervenție. Exemplul 1 lăsa T2 cu Dan și Carmen, ambii fără drepturi.

2. **Exemplul 1 e incorect** — schimbă(Carmen, T1, Bogdan, T2) ar trebui respins: după schimb, Bogdan ar fi în T1 și T2 (ture consecutive, încalcă R4). Pseudocodul ar returneza false, dar exemplul zice acceptat.

3. **R2 (efectiv) nu e verificat explicit** — Pseudocodul nu asigură că fiecare tură menține exact 2 persoane după schimb, deși implicit e menținut prin operații simetrice.

4. **Precondițiile din pseudocod sunt redundante** — Contractul garantează că a e în t și b e în u (precondițiile), dar liniile 1–2 le verifica din nou.

5. **Descrierea minimizează R3** — Rezumatul menționează doar R4, deși R3 e la fel de critic pentru corectitudine.