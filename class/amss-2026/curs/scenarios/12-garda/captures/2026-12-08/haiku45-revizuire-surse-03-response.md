NU ESTE GATA

**Constatări:**

1. **R3 — intervenție: nu se verifica.** Pseudocodul nu asigură că fiecare tură are cel puțin o persoană cu drept după schimb. Exemplul schimbă(Carmen, T1, Bogdan, T2) demonstrează: T2 devine {Carmen, Dan}, niciuna fără drept de intervenție. Ar trebui respins, dar se acceptă.

2. **R5 — schimb: precondițiile ambigue.** Contractul nu clarifică dacă a-ul poate apărea și în u-ul inițial, și b-ul în t-ul inițial. Pseudocodul presupune că nu; altfel, R2 (exact doi oameni/tură) ar fi încălcat.

3. **R4 — odihnă: verificare incompleta.** Pseudocodul verifica R4 doar pentru noul program. Nu menționează cum se determina "persoane în turi consecutive" eficient dacă registrul este mare.

4. **Salvare/restabilire: nespecificat.** Liniile 3 și 10 mențiu "salvează/restabilește starea", dar pseudocodul nu zice cum. Implementarea trebuie să suporte aceasta corect.

5. **Acurață: linia 1 redundantă.** Precondițiile (a în t, b în u) sunt asumate conform contractului, deci verificarea în linia 1–2 ar trebui remove sau expres acceptată.