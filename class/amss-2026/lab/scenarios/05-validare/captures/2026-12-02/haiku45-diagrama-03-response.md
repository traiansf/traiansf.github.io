# Diagrama de clase cu interfață — Varianta L

```mermaid
classDiagram
    direction LR
    
    class RegistruCozi {
        sosește(fel) număr|refuz
        admite() număr|refuz
        fixează regula(r)
    }
    
    class RegulaAlegere["Regula de alegere"] {
        <<interface>>
        alege(așteptând) tichet
    }
    
    class InordineSosirii["În ordinea sosirii"]
    class PrioritariiIntâi["Prioritarii întâi"]
    
    class Serviciu["Serviciu de conectare"]
    class Server
    
    Serviciu ..> RegistruCozi : apelează
    Server ..> RegistruCozi : apelează
    Server ..> InordineSosirii : fixează
    Server ..> PrioritariiIntâi : fixează
    RegistruCozi ..> RegulaAlegere : folosește
    
    RegulaAlegere <|.. InordineSosirii
    RegulaAlegere <|.. PrioritariiIntâi
    
    note for RegulaAlegere "pre: coada de tichete așteptând (cu tip și ordinea)<br>post: tichet din coadă; coada nemodificată"
    
    note for RegistruCozi "A1: fiecare tichet admis o dată<br>A3: niciun tichet depășit de mai mult de două ori<br>L: dacă vechi depășit 2×, se admite direct; altfel regula alege"
```

---

## Verificare pe lista de control

**1. Variația**
- Regula din enunț: **R5** — "alegerea urmează regula stabilită de studioul jocului; operatorul o fixează de la server"
- **Da.** RegulaAlegere corespunde R5; variantele sunt "În ordinea sosirii" și "Prioritarii întâi", ambele în enunț.
- Sosirea, admiterea și numărul de tichete nu variază → nu au interfață.

**2. Realizările**
- Regula din enunț: **R5** — "Regulile folosite azi sunt […]"
- **Da.** InordineSosirii și PrioritariiIntâi sunt exact din R5. Fiecare are săgeata de realizare.

**3. Folosirea și fixarea**
- Reguli din enunț: **R5** — "operatorul o fixează de la server"; RegulaAlegere variază, deci trebuie abstrasă.
- **Da.** RegistruCozi depinde numai de RegulaAlegere (folosește), nu de realizări. Server fixează realizări; operația `fixează regula(r)` pe RegistruCozi primește realizarea.

**4. Ce trece prin interfață**
- Reguli din enunț: **R5** — regula alege pe baza felului și ordinii; nu are nevoie de depășiri (acea decizie e în registru).
- **Ce primește:** coada de tichete așteptând (cu tipul și ordinea de sosire).
- **Ce întoarce:** tichetul ales.
- **Nu trec:** depășirile, datele de timp — RegistruCozi le ține și le aplică (varianta L).

**5. Regula stabilă** — în RegistruCozi, nu în realizări
- Reguli din enunț: **A1**, **A3**, **L**.
- **A1** — „un tichet este admis cel mult o dată": implementat în RegistruCozi (tichetul se scoate din coadă o singură dată).
- **A3** — „niciun tichet nu este depășit de mai mult de două ori": RegistruCozi numără depășirile (varianta L).
- **L** — „Dacă cel mai vechi tichet a fost depășit de două ori, registrul îl admite": logica de bypass e în RegistruCozi, în operația `admite()`. Nicio realizare nu o poate încălca, pentru că nu vede contoarele.

**6. Contractul interfeței**
- Regula din enunț: (formulată de aici din scenarii și reguli: R5, A1, A3).
- **Pe RegulaAlegere:**
  - `pre:` coada de tichete așteptând, cu tipul și ordinea de sosire.
  - `post:` tichet ales din coadă; coada nu se modifică; regula nu vede depășirile.

**7. Datele necesare regulii stabile**
- Regula din enunț: **L** — „registrul numără depășirile".
- **La RegistruCozi:** contoarele de depășiri ale fiecărui tichet. RegulaAlegere nu vede aceste date.

**8. Schimbări (C1 și C2)**
- **C1 — apare tipul Rezervat și regula „Rezervații întâi":**
  - Pe diagramă: o realizare nouă `Rezervații["Rezervații întâi"]` cu săgeată la RegulaAlegere.
  - Server fixează și aceasta.
  - Ce trece prin interfață: se adaugă un tip nou, dar logica regulii (alege pe bază de tip și ordinea) e aceeași.
  - Regula stabilă (A1, A3, L) rămâne în RegistruCozi, neschimbată.

- **C2 — o regulă nouă după ora:**
  - Pe diagramă: o realizare nouă (ex. `DupaOra["După ora"]`).
  - Ce trece prin interfață: se schimbă `pre:` — se adaugă ora de deschidere a tichetului.
  - Nicio schimbare în regula stabilă (A1, A3, L).

---

## Presupuneri

1. **RegistruCozi ține** coada de tichete cu tipurile și contoarele de depășiri ale fiecăruia.
2. **RegulaAlegere nu are stare** — fiecare apel `alege()` primește toata coada și o analizează.
3. **Depășire** (R6) se numără în RegistruCozi: când se admite un tichet `t`, toți tichetele din coadă care sosiseră înainte de `t` și se află încă în coadă primesc +1 la contorul de depășiri.
4. **Server fixează orice realizare** poate folosi; apelurile sunt secvențiale (R1).
5. **Varianta L schimbă comportamentul `admite()`**: în RegistruCozi, se verifică dacă cel mai vechi tichet are depășiri ≥ 2; dacă da, se admite direct; altfel se apelează regula. Regula nu vede această logică.
6. **Scenariile S1–S3** presupun regula „În ordinea sosirii"; pentru alte reguli sau variante, scenariile se reinterpretează.