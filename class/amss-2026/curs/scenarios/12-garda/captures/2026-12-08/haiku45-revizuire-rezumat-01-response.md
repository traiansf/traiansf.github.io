NU ESTE GATA

1. **Validare incompletă** – Regula: intrări valide. Exemplu: persoanele a, b trebuie distincte și să existe; turele t, u trebuie să existe în program.

2. **Cazuri degenerate nespecificate** – Regula: cazuri marginale explicitate. Exemplu: dacă a == b sau t == u, operația ar trebui permisă/interzisă clar.

3. **Regula turilor consecutive ambigă** – Regula: constrângeri precise. Exemplu: se verifică doar dacă t și u sunt consecutive (indici ± 1), sau se revalidează intreg programul?

4. **Atomicitate nedefinită** – Regula: operații complexe atomice. Exemplu: dacă mutarea lui b esuează după mutarea lui a, cum se revert schimbul parțial?

5. **Coerență post-operație** – Regula: program valid după modificare. Exemplu: se verifică că nu lipsesc turi, că alte constrângeri nu sunt încalcate indirect?