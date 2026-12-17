## Reguli convenite cu șeful de echipă

- **R1 — context:** turele sunt numerotate în ordinea lor: T1, T2, T3, …; două ture cu numere alăturate sunt consecutive. Cererile se tratează secvențial. Nu modelăm concediile, plata turelor, notificările sau aprobarea unui schimb de către șeful de echipă.
- **R2 — efectiv:** fiecare tură are exact două persoane.
- **R3 — intervenție:** în fiecare tură, cel puțin o persoană are drept de intervenție în producție: poate reporni un serviciu sau poate reveni la versiunea anterioară. Dreptul este acordat de șeful de echipă.
- **R4 — odihnă:** nimeni nu este în două ture consecutive.
- **R5 — schimb:** `schimbă(a, t, b, u)` cere ca persoana a, din tura t, să facă schimb cu persoana b, din tura u: a trece în u, iar b trece în t. Schimbul este acceptat numai dacă a este în t, b este în u, iar programul de după schimb respectă R2–R4; atunci registrul modifică programul și întoarce `acceptat`. În celelalte cazuri întoarce `refuz`, fără modificări.

## Programul

Drept de intervenție au Ana, Bogdan și Elena.

| Tura | Când | Persoane |
|---|---|---|
| T1 | 24 decembrie, zi | Ana, Carmen |
| T2 | 24 decembrie, noapte | Bogdan, Dan |
| T3 | 25 decembrie, zi | Ana, Elena |
| T4 | 25 decembrie, noapte | Bogdan, Carmen |
