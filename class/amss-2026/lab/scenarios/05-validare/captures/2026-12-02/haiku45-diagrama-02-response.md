# Diagrama variantei L

```mermaid
classDiagram
    direction LR
    
    class RegistrulCozii {
        sosește(fel) număr|refuz
        admite() număr|refuz
        fixează_regula(regula)
    }
    
    class ReguladeAlegere["Regula de alegere"] {
        <<interface>>
        alege(tichetele) tichet
    }
    
    class InordineSosirii["În ordinea sosirii"]
    class PrioritariiIntai["Prioritarii întâi"]
    class DoiLaRand["Doi la rând"]
    
    class Serverul
    
    RegistrulCozii ..> ReguladeAlegere : folosește
    Serverul ..> InordineSosirii : fixează
    Serverul ..> PrioritariiIntai : fixează
    Serverul ..> DoiLaRand : fixează
    
    ReguladeAlegere <|.. InordineSosirii
    ReguladeAlegere <|.. PrioritariiIntai
    ReguladeAlegere <|.. DoiLaRand
    
    note for ReguladeAlegere "pre: tichetele_in_asteptare cu fel și ordine<br>post: tichetul ales din așteptare;<br>tichetele neschimbate, fără acces la depășiri"
    
    note for RegistrulCozii "Regula stabilă L: dacă cel mai vechi tichet<br>a fost depășit de 2 ori, îl admite direct;<br>altfel, apelează regula de alegere.
<br>Numai RegistrulCozii numără și incrementează depășirile."
```

---

## Verific lista de verificare

**1. Variația: interfața corespunde unei variații din enunț**

✓ **R5 — regula de alegere:** „alegerea urmează regula stabilită de studioul jocului; operatorul o fixează de la server, prin `fixează regula(r)`". Regula se schimbă de la o perioadă la alta, fără să se schimbe sosirea și admiterea.

La varianta L: Regula de alegere rămâne interfață; varianta L adaugă logică în RegistrulCozii (numărarea și admiterea automată la 2 depășiri), dar nu schimbă interfața, deci nu introduce o interfață nouă.

**2. Realizările sunt exact cele din enunț**

✓ Cele trei realizări: „În ordinea sosirii", „Prioritarii întâi" și „Doi la rând".
- „Regulile folosite azi sunt «În ordinea sosirii» și «Prioritarii întâi»" (R5)
- „«Doi la rând» (propunere de discutat)" — adaugă o logică de schimbare după doi admiși.

**3. Folosirea: componenta comună depinde de interfață, cine fixează**

✓ RegistrulCozii ..> ReguladeAlegere : folosește — depinde numai de interfață, nu cunoaște realizările.
✓ Serverul ..> (realizări) : fixează — Serverul alege ce realizare se folosește.
✓ Operația de fixare: `fixează_regula(regula)` — Serverul pasează implementarea către RegistrulCozii.

**4. Ce trece prin interfață**

✓ **Intrare:** tichetele în așteptare cu fel și ordine (suficient pentru orice regula de alegere de bază).
✓ **Ieșire:** tichetul ales — un tichet din așteptare, pe care apelantul îl poate admite.
✓ **Ce nu trece:** depășirile. Regula nu le vede, deci nu le poate modifica sau ignora.

**5. Regula stabilă: într-un singur loc**

✓ Varianta L: *"Dacă cel mai vechi tichet a fost depășit de două ori, registrul îl admite; altfel întreabă regula de alegere."*

Stă **exclusiv în RegistrulCozii**, în logica operației `admite()`. Nicio realizare a Regulii nu o repetă, pentru că regula nu vede depășirile. RegistrulCozii:
- Numără depășirile și le incrementează la fiecare admitere care nu e cea mai veche.
- Verific dacă cel mai vechi tichet a fost depășit de 2 ori.
- Dacă da, îl admite direct.
- Dacă nu, apelează Regula pentru a alege.

**6. Contractul interfeței**

✓ 
- **pre:** tichetele în așteptare cu fel și ordine
- **post:** tichetul ales (din lista primită); tichetele neschimbate; fără acces la depășiri

**7. Datele necesare regulii stabile**

✓ RegistrulCozii ține:
- Tichetele în așteptare (cu fel, ordine, și depășiri)
- Regula de alegere (referință fixată)

Regula de alegere nu ține date persistente; decide pe baza tichetelor pe care le primește.

**8. Schimbările din enunț**

**C1 — Rezervații:**

Regula din enunț: *"Rezervații întâi: cel mai vechi tichet rezervat; dacă nu așteaptă niciunul, ca «Prioritarii întâi»"*

**Ce se adaugă:**
- Nouă realizare: `Rezervații["Rezervații întâi"]`
- Săgeți de realizare și fixare: `ReguladeAlegere <|.. Rezervații` și `Serverul ..> Rezervații : fixează`

**Ce se schimbă:**
- Tichetele trebuie să aibă trei feluri: obișnuit, prioritar, **rezervat**
- Contractul Regulii se extinde: tichetele au acum trei categorii (dar Regula nu schimbă cu ce le primește, doar interpretarea fiecăreia)

---

**C2 — După oră:**

Regula din enunț: *"o regulă nouă alege și după ora la care a fost dat tichetul"*

**Ce se adaugă:**
- Nouă realizare (exemplu: `DupaOra["După oră"]`)
- Tichetele trebuie să aibă timestamp

**Ce se schimbă:**
- Contractul Regulii se extinde: fiecare tichet primește și informația de timp
- Alte realizări pot ignora ora (rămân compatibile, decid doar pe fel și ordine)

---

## Presupuneri

1. **RegistrulCozii și Serverul**: Serverul este responsabil să fixeze regula; poate fi o operație la inițiere sau o schimbare în timp de rulare.

2. **Interfața Regulii**: primește tichetele cu cel puțin `fel` și `ordine`; pentru C2 adaugă și `timestamp`. Regula nu vede `depășiri`, deci nu le poate obiedta.

3. **Numărarea depășirilor**: doar RegistrulCozii o face, nu regula. La fiecare admitere:
   - Dacă cel mai vechi tichet a fost depășit de 2 ori (varianta L), admite-l
   - Altfel, apelează Regula; incrementează depășirile tuturor tichetelor mai vechi decât cel ales

4. **Cardinalitate**: RegistrulCozii ține **o referință** la Regula (instance fixată), nu colecție.

5. **Scenariile (S1–S3)**: Funcționează cu orice realizare a Regulii, iar varianta L nu le contrazice.

6. **Proprietatea A3** (*niciun tichet nu este depășit de mai mult de două ori*): este garantată de varianta L — tichetul e forțat admis la 2 depășiri, deci nu poate ajunge la 3.

7. **Alte componente** (Serviciul de conectare, care apelează `sosește`, și Serverul, care apelează `admite`): nu sunt desenate pe diagramă, dar sunt implicite în context.