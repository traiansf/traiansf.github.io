# Diagrama de clase cu interfață — Varianta L

```mermaid
classDiagram
    direction LR
    
    class Serverul["Server"]
    class RegistrulCozii["Registrul cozii"] {
        sosește(fel) număr|refuz
        admite() număr|refuz
        fixează regula(r)
    }
    class ReguladeAlegere["Regula de alegere"] {
        <<interface>>
        alege(coada) tichet
    }
    class InOrdineaSosirii["În ordinea sosirii"]
    class PrioritariiIntai["Prioritarii întâi"]
    
    Serverul ..> RegistrulCozii : apelează
    Serverul ..> InOrdineaSosirii : fixează
    Serverul ..> PrioritariiIntai : fixează
    RegistrulCozii ..> ReguladeAlegere : folosește
    ReguladeAlegere <|.. InOrdineaSosirii
    ReguladeAlegere <|.. PrioritariiIntai
    
    note for ReguladeAlegere "pre: coada nu-i goală<br>post: tichet din coadă,<br>coada rămâne neschimbată"
    note for RegistrulCozii "varianta L — regula stabilă:<br>cât timp coada nu-i goală,<br>dacă cel mai vechi tichet<br>a fost depășit de 2 ori,<br>îl admite; altfel consulă<br>regula de alegere"
```

---

## Verificare pe lista de control

**1. Variația:** Regula de alegere (R5: „regula se schimbă de la o perioadă la alta, fără să se schimbe sosirea și admiterea"). Interfața ReguladeAlegere izolează această variație. Alte componente rămân neschimbate.

**2. Realizări:** Exact cele din enunț (Regulile folosite azi): „În ordinea sosirii" și „Prioritarii întâi", fiecare cu săgeata de realizare spre interfață.

**3. Folosirea:** Registrul depinde numai de interfață ReguladeAlegere (săgeată „folosește"), nu de realizări. Serverul fixează realizări, ceea ce înseamnă că le cunoaște și le alege. Serverul apelează Registrul; prin operația `fixează regula(r)` a Registrului, realizarea se transmite la componenta comună.

**4. Ce trece prin interfață:** 
- **Intrare:** coada — tichete care așteaptă, cu felul și ordinea sosirii. 
- **Ieșire:** tichetul ales.
- Regula nu cunoaște depășirile (R6): acelea rămân în Registru, unde sunt numărate conform variantei L.

**5. Regula stabilă:** Varianta L — „Dacă cel mai vechi tichet a fost depășit de două ori, registrul îl admite; altfel întreabă regula de alegere." Această decizie stă în RegistrulCozii și nu se repetă în nicio realizare. Nicio realizare a regulii nu o poate încălca: Registrul decide, independent de ce ar alege regula.

**6. Contract interfeței:** 
- `pre:` coada nu-i goală (altfel nu se poate alege tichet)
- `post:` se returnează un tichet din coadă; coada rămâne neschimbată (alegerea nu scoate tichetul)

**7. Date:** Registrul ține coada (cu numere și feluri) și numără depășiri pentru fiecare tichet (A3). Regula nu ține stare; decide pe baza datelor transmise prin interfață.

**8. Schimbări:**
- **C1 — Rezervații:** Apare felul **rezervat** și regula „Rezervații întâi" (cel mai vechi tichet rezervat; altfel ca „Prioritarii întâi"). Pe diagramă: o realizare nouă sub ReguladeAlegere. Coada transmisă prin interfață se extinde cu felul rezervat; contractul o mențiune.
- **C2 — După oră:** O regulă nouă care alege și după ora la care a fost dat tichetul. Pe diagramă: o realizare nouă. Coada transmisă ar trebui să conțină și ora pentru fiecare tichet.

---

## Presupuneri

1. **Serverul** este entitatea care fixează regula (operatorul de la server, din R5).
2. **Regula de alegere** primește coada cu tichete reduse la esențial: felul și ordinea. Depășirile rămân în Registru.
3. **alege(coada)** returnează un anumit tichet (identificat prin număr sau referință), nu o poziție sau logică.
4. **Varianta L** este o strategie de Registru, nu a regulilor: o regulă nu trebuie să cunoască depășiri, dar Registrul decide dacă o consultă.
5. **Tichet** are: număr (dat în ordinea sosirii), fel (obișnuit, prioritar), și depășiri (ținute de Registru).
6. **N** (limita din R3) și **refuz** sunt detalii de implementare; diagrama nu le detaliază.
7. Scenariile S1–S3 rulează pe fiecare regulă separat; varianta L le aplică pe amândouă după logica sa.