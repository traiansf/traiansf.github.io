Desenez diagrama pentru varianta L cu verificarea pe lista de specificație.

```mermaid
classDiagram
    direction LR
    
    class Registru["Registrul cozii"] {
        sosește(fel) număr|refuz
        admite() număr|refuz
        fixează_regula(r)
    }
    
    class RegulăAlegere["Regulă de alegere"] {
        <<interface>>
        alege(coadă) tichet
    }
    
    class InOrdineSosirii["În ordinea sosirii"]
    class PrioritariiIntâi["Prioritarii întâi"]
    
    class Serviciu["Serviciu de conectare"]
    class Server
    
    RegulăAlegere <|.. InOrdineSosirii
    RegulăAlegere <|.. PrioritariiIntâi
    
    Registru ..> RegulăAlegere : folosește
    Serviciu ..> Registru : apelează
    Server ..> Registru : apelează
    
    Registru ..> InOrdineSosirii : fixează
    Registru ..> PrioritariiIntâi : fixează
    
    note for RegulăAlegere "pre: coada nu este goală<br>post: întoarce un tichet din coadă;<br>tichetele rămân nemodificate"
    
    note for Registru "Regula stabilă (anti-starvation, L):<br>Dacă cel mai vechi tichet<br>a fost depășit de 2 ori,<br>admite-l pe el.<br>Altfel, aplică regula de alegere."
```

---

## Verificare pe lista de specificație

**1. Variația** — Regula de alegere (R5: „alegerea urmează regula stabilită de studioul jocului; operatorul o fixează"). În varianta L se adaugă strategia de anti-starvation, dar nu e o nouă interfață; e lojica din Registru. Interfața rămâne aceeași.

**2. Realizările** — Exact din R5: „În ordinea sosirii" și „Prioritarii întâi". Fiecare are săgeata de realizare (`<|..`).

**3. Folosirea și fixare** — Registrul depinde numai de RegulăAlegere (nu de realizări). Serviciul și Serverul apelează Registrul; Registrul fixează realizarea prin `fixează_regula(r)` (implicit în operații).

**4. Ce trece prin interfață** — `alege(coadă)` primește lista de tichete care așteaptă (cu număr și fel). Întoarce tichetul ales. Depășirile rămân în Registru, nu trec prin interfață.

**5. Regula stabilă** — Stă într-un singur loc, în notă la Registru: „Dacă cel mai vechi tichet a fost depășit de 2 ori, admite-l pe el." Nicio realizare nu o repetă și nicio realizare nu o poate încălca, pentru că depășirile nu sunt vizibile ei.

**6. Contractul interfeței** — Scris în notă: pre (coada nu e goală), post (tichetul din coadă, nemodificat).

**7. Datele regulii stabile** — Registrul ține depășirile pentru fiecare tichet și face decizia înainte de a apela regula.

**8. Schimbări** — C1 (Rezervații): se adaugă clasa și realizare nouă; contractul se schimbă. C2 (după oră): se schimbă ce trece prin interfață (data). L (anti-starvation): lojica din Registru, interfață neschimbată.

---

## Presupuneri

- Depășirile sunt numărate de Registru, nu trec prin interfață.
- „Cel mai vechi tichet" înseamnă cel mai vechi din coadă în ordinea sosirii (R2).
- Varianta L e o propunere care schimbă lojica admiterii, nu interfața de alegere.
- Scenariile (S1–S3) demonstrează comportament; nu modific diagrama.
- Schimbările C1 și C2 nu sunt aplicate; doar L e desenat.
- O regulă de alegere nu cunoaște depășirile și nu poate decide pe baza lor.
- Fixarea regulii e o operație de Registru; nu apar pe diagramă apeluri repetate.