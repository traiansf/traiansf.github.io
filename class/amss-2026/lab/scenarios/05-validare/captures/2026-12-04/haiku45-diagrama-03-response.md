# Diagrama de clase cu interfață — Coada de conectare (Varianta L)

```mermaid
classDiagram
    direction LR
    
    class RegistrulCozii {
        +sosește(fel) număr|refuz
        +admite() număr|refuz
        +fixează regula(r)
    }
    
    class RegulAlegere {
        <<interface>>
        +alege(coadă) tichet
    }
    
    class InOrdineSosirii["În ordinea sosirii"]
    class PrioritariiIntai["Prioritarii întâi"]
    class DoiLaRand["Doi la rând"]
    
    class Serviciu["Serviciul de conectare"]
    class Server["Serverul jocului"]
    class Studio
    
    Serviciu ..> RegistrulCozii : apelează
    Server ..> RegistrulCozii : apelează
    Studio ..> RegistrulCozii : fixează regula
    Studio ..> InOrdineSosirii : fixează
    Studio ..> PrioritariiIntai : fixează
    
    RegistrulCozii ..> RegulAlegere : folosește
    
    RegulAlegere <|.. InOrdineSosirii
    RegulAlegere <|.. PrioritariiIntai
    RegulAlegere <|.. DoiLaRand
    
    note for RegulAlegere "pre: coada nu e goală, fiecare tichet cu id și fel<br>post: tichet din coada, niadmis încă<br>coada neschimbată"
    
    note for RegistrulCozii "Regula stabilă (L):<br>dacă cel mai vechi tichet al cozii<br>a fost depășit de 2 ori → admite;<br>altfel consulă regula de alegere"
```

---

## Verificare pe lista de control

**1. Variația** — R5: „alegerea urmează regula hotărâtă de studioul jocului". Regula de alegere variază între trei realizări (în ordinea sosirii, prioritari întâi, doi la rând); sosirea, admiterea și numărarea depășirilor nu variază.

**2. Realizările** — Din enunț: exact trei realizări — „În ordinea sosirii", „Prioritarii întâi" și „Doi la rând", fiecare cu săgeata ei de realizare (`<|..`) spre interfață.

**3. Folosirea și fixarea** — R5: Studioul fixează regula prin operația `fixează regula(r)`. RegistrulCozii depinde numai de **RegulAlegere**, nu de realizări; Studio cunoaște realizările și le fixează.

**4. Ce trece prin interfață** — Operația `alege` primește lista tichetelor care așteaptă (fiecare cu id și fel), și întoarce tichetul ales (apelantul — RegistrulCozii — poate verifica că este din coadă).

**5. Regula stabilă** — A3 și L: „niciun tichet nu este depășit de mai mult de două ori" și logica L. Stă **numai la RegistrulCozii**: dacă cel mai vechi a fost depășit de 2 ori, admite direct; altfel consulă regula. Nicio realizare nu vede depășirile și nu poate bypassa aceasta.

**6. Contractul interfeței** — Scris: `alege` nu garantează ordin (asta depinde de realizare), dar garantează că întoarce un tichet din coadă și nu modifică coada.

**7. Datele regulii stabile** — RegistrulCozii ține contorul de depășiri per tichet și nu le pasează prin interfață; regula de alegere nu are nevoie să le cunoască.

**8. Schimbările:**
   - **C1 — Rezervații**: apare felul nou, regula nouă „Rezervații întâi". Diagrama se adaugă: o realizare nouă a **RegulAlegere** (RezervatiiIntai), cu săgeata ei de realizare, și Studio o fixează.
   - **C2 — După oră**: schimbarea modului în care se alege. Interfața se lărgește: `alege` primește și ora fiecărui tichet. Realizările pot folosi ora. Contractul se schimbă.

---

## Presupuneri

- Fiecare tichet în coadă are: **id** (numărul de ordine de sosire), **fel** (obișnuit / prioritar), și un **contador de depășiri** (doar la RegistrulCozii).
- Operația `alege(coadă)` primește starea completă a tichetelor din coadă, fiecare cu id și fel; nu vede depășirile.
- Studio este o componentă externă care fixează pe ce regulă se folosește, apelând `fixează regula(r)` cu o instanță a unei realizări de **RegulAlegere**.
- Varianta L modifică comportamentul **RegistrulCozii** (admitere), nu interfața regulii.
- Nicio realizare de **RegulAlegere** nu are acces la depășiri și nu poate accesa direct tichetele sau să modifice coada.
- Serviciul de conectare și Serverul sunt entități externe care apelează sosire și admite, nu controlează cum se alege.