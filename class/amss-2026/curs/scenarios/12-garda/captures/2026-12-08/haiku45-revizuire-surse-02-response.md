**NU ESTE GATA**

1. **Regula R3 neimplementată** – Pseudocodul nu verifică că fiecare tură are cel puțin o persoană cu drept de intervenție (R3). Exemplul `schimbă(Carmen, T1, Bogdan, T2)` marcheaza acceptat, dar T2 rezultat conține Carmen și Dan, niciuna din ele cu drept de intervenție.

2. **Contradicție în contractul operației** – Precondițiile cere că a trebuie în t și b în u, dar liniile 1-2 din pseudocod le verifică din nou. Fie sunt precondiționale (și nu se verifică redundant), fie sunt validări (și nu ar trebui în precondițiile contractului).

3. **Incoerență tabel vs. reguli convenit** – Tabelul acceptă `schimbă(Carmen, T1, Bogdan, T2)`, dar rezultatul violeaza R3: T2 devine (Carmen, Dan), nici nu are persoană cu drept, ceea ce încalcă regula convenită cu șeful de echipă.