NU ESTE GATA

1. **R3 nu este verificat**: Pseudocodul ignoră regula intervenției. După `schimbă(Carmen, T1, Bogdan, T2)`, tura T2 rămâne cu Carmen și Dan — nici unu cu drept de intervenție în producție.

2. **Exemple contravin R4**: După `schimbă(Dan, T2, Elena, T3)`, Elena și Dan ar fi în turele consecutive T2–T3, violând regula odihnei. Totuși, exemplul e marcat acceptat.

3. **Lipsesc verificări**: Pseudocodul verifica R4 (liniile 8–11), dar nu verifica R3. Verifica și precondițiile (liniile 1–2), deși contractul le garantează deja.

4. **Sprconcordanță**: Starea inițială respectă R4, dar exemplele 1–3 nu pot fi acceptate conform regulilor. Ori regulile, ori exemplele sunt eronate.

5. **Implementare incompleta**: O operație gata ar trebui să verifice R2–R4 complet. Lipsește implementarea pentru R3 (cel puțin o persoană cu drept de intervenție în fiecare tură după schimb).