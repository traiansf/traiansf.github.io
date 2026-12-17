NU ESTE GATA

Constatări:

1. **R3 lipsește din verificări** (R3 — intervenție). Pseudocodul nu verifica dacă după schimb, fiecare tură are cel puțin o persoană cu drept de intervenție. Exemplu: schimbă(Carmen, T1, Bogdan, T2) lasă T2 cu Carmen și Dan, niciun cu drept.

2. **Exemplul 1 violeaza R3** (R3 — intervenție). Schimbă(Carmen, T1, Bogdan, T2) este acceptat, dar rezultă T2: Carmen, Dan — nici cu drept de intervenție — aceasta violeaza regula.

3. **Precondițiile greșite în contract** (R5 — schimb). Precondițiile (a în t, b în u) sunt verificate în cod (liniile 1–2), deci sunt validări, nu precondții. Contractul e contradictoriu.

4. **Stare salvată neclară** (Contract — postcondție). Linia 3 nu specifica ce se salvează. Se salvează turele, persoanele, sau entitatea completă? Restaurarea trebuie explicită.

5. **R2 impliciter, nu explicit** (R2 — efectiv). Pseudocodul presupun că R2 este respectat inițial, dar nu verifica explicit că rămâne respectat după schimb — ar trebui validare clară.