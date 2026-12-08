**NU ESTE GATA**

1. **R3 nu e clarificat în contract** (Regula R5) — R5 cere verificarea R2–R4, nu R3. Exemplu: schimbă(Carmen, T1, Bogdan, T2) acceptat, dar T2 rămâne fără persoane cu drepturi de intervenție, ceea ce violează R3 — deși e conform R5, contractul nu clarifică asta.

2. **R2 nu e explicit verificat** (Regula R2) — Pseudocodul nu verific explicit că turele au exact 2 persoane post-schimb; presupune asta implicit prin simetria schimbului (elimină-adaugă).

3. **Postcondție incompletă** (Contract) — Spune „se interschimbă pozițiile" fără a specifica care reguli se verific (R2–R4) și care se ignora (R3).

4. **Precondițiile redundante** (Liniile 1–2) — Pseudocodul verific a ∈ t și b ∈ u, dar contractul le enumeră ca precondiționi (presupuse adevărate); creează ambiguitate.

5. **Salvare/restabilire ineficientă** (Liniile 3–11) — Modifica starea, apoi o restaurează dacă R4 violeaza; ar putea verifica R4 mai eficient înainte de modificare.