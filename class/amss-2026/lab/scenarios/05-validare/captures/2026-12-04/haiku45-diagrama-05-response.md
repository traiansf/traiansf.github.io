# Diagrama variantei L

```mermaid
classDiagram
    direction LR
    
    class ServiciuConectare
    class ServerulJocului
    class StudioulJocului
    
    class RegistrulCozii {
        sosește(fel) număr|refuz
        admite() număr|refuz
        fixează_regula(r)
    }
    
    class RegulaAlegere["Regula de alegere"] {
        <<interface>>
        alege(coadă) tichet
    }
    
    class InordineSosirii["În ordinea sosirii"]
    class PrioritariiIntai["Prioritarii întâi"]
    class DoiLaRand["Doi la rând"]
    
    ServiciuConectare ..> RegistrulCozii : sosește
    ServerulJocului ..> RegistrulCozii : admite
    StudioulJocului ..> RegistrulCozii : fixează
    
    RegistrulCozii ..> RegulaAlegere : folosește
    RegulaAlegere <|.. InordineSosirii
    RegulaAlegere <|.. PrioritariiIntai
    RegulaAlegere <|.. DoiLaRand
    
    StudioulJocului ..> InordineSosirii : fixează
    StudioulJocului ..> PrioritariiIntai : fixează
    StudioulJocului ..> DoiLaRand : fixează
    
    note for RegulaAlegere "pre: coadă cu tichete în așteptare<br>post: tichet din coadă; coada neschimbată"
    
    note for RegistrulCozii "Varianta L (A3):<br>Dacă cel mai vechi tichet<br>a fost depășit de 2 ori (R6),<br>îl admite direct;<br>altfel apelează regula"
```

---

## Verificare pe lista de 8 puncte

**1. Variația** — interfață corespunde unei variații din enunț; nu sunt interfețe pentru lucruri care nu variază.

**Regula:** R5 — "alegerea urmează regula hotărâtă de studioul jocului; operatorul o fixează de la server, prin `fixează regula(r)`. Regula se schimbă de la o perioadă la alta."

**Corect:** RegulaAlegere variază; RegistrulCozii și componentele externe nu.

---

**2. Realizările** — sunt exact cele din enunț, fiecare cu săgeata de realizare spre interfață.

**Regula:** Enunțul dă trei reguli: "În ordinea sosirii", "Prioritarii întâi", "Doi la rând".

**Corect:** Trei realizări, trei săgeți punctate cu vârf gol spreRegulaAlegere.

---

**3. Folosirea** — componenta comună depinde de interfață, nu de realizări; este desenat cine fixează și prin ce operație ajunge realizarea.

**Regula:** R5 — "operatorul o fixează de la server, prin `fixează regula(r)`"; R4 — "registrul alege un tichet".

**Corect:** RegistrulCozii ..> RegulaAlegere : folosește. StudioulJocului fixează pe fiecare realizare. RegistrulCozii.fixează_regula(r) este operația prin care realizarea ajunge la registru.

---

**4. Ce trece prin interfață** — operațiile primesc numai ce le trebuie pentru decizia lor; rezultatul e verificabil de apelant.

**Regula:** RegistrulCozii.admite() apelează RegulaAlegere.alege(coadă). Regula primește coada (lista tichete cu fel, ordinea sosirii) și întoarce tichetul ales. RegistrulCozii primește înapoi tichetul și admite. Nu trece stare din RegistrulCozii care să fie modificată de regulă.

**Corect:** Interfață minimă; nu trec conturi de depășiri sau alte detalii de implementare.

---

**5. Regula stabilă** — stă într-un singur loc, în componenta comună; nicio realizare nu o repetă și nicio realizare nu o poate încălca.

**Regula:** Varianta L este forma acestei reguli stabile — confirmă proprietatea A3: "niciun tichet nu este depășit de mai mult de două ori".  
*Regula:* R6 — "un tichet care așteaptă este **depășit** când este admis un tichet sosit după el"; A3 — "niciun tichet nu este depășit de mai mult de două ori".

**Corect:** Logica „dacă cel mai vechi a fost depășit de 2 ori, admite-l direct" stă în RegistrulCozii.admite(). Nicio realizare a RegulaAlegere nu o poate ignora: fiecare apel la admite() o execută.

---

**6. Contractul interfeței** — ce presupune (pre:), ce garantează (post:), ce nu modifică.

**Regula:** Rezultatul pe care apelantul (RegistrulCozii) îl poate verifica este tichetul din coadă.

**Corect:** Notat pe interfață. pre: coada are tichete; post: tichet din coadă; coada neschimbată de regulă (doar RegistrulCozii o modifică prin extragere).

---

**7. Datele** — necesare regulii stabile sunt la componenta care o aplică.

**Regula:** Varianta L are nevoie de contador al depășirilor per tichet (R6, A3).

**Corect:** Contoarele sunt atribute interne ale RegistrulCozii, nu ai regulii. Regula nu vede contoarele; doar RegistrulCozii le consultă înainte de a apela regula.

---

**8. Schimbările** — pentru fiecare, ce se adaugă și ce se schimbă pe diagramă.

**C1 — Rezervații:**  
*Regula:* "apare felul **rezervat**... și regula „Rezervații întâi": cel mai vechi tichet rezervat; dacă nu așteaptă niciunul, ca „Prioritarii întâi"."

*Ce se schimbă:*
- R2 (tichet) se extinde: fel ∈ {obișnuit, prioritar, **rezervat**}
- O nouă realizare a RegulaAlegere: `class Rezervatii["Rezervații întâi"]` cu săgeată `RegulaAlegere <|.. Rezervatii`
- StudioulJocului o fixează: `StudioulJocului ..> Rezervatii : fixează`

**C2 — După oră:**  
*Regula:* "o regulă nouă alege și după ora la care a fost dat tichetul."

*Ce se schimbă:*
- R2 (tichet) se extinde: fiecare tichet memorează ora sosirii
- Ce trece prin interfață se schimbă: alege(coadă) primește acum și ora curentă (implicit din coadă) pentru a putea decide după oră
- O nouă realizare de RegulaAlegere: `class DupaOra["După oră"]` cu săgeată
- Contractul pe RegulaAlegere se schimbă: post-condiția garantează că tichetul ales respectă o prioritate dată și ora

---

## Presupuneri

1. Cel mai vechi tichet = primul din coadă (ordinea FIFO de sosire, conform R2).
2. Depășire = conform R6; contorul de depășiri crește la fiecare admitere de alt tichet în timp ce el așteaptă.
3. Varianta L garantează A3 prin logica din RegistrulCozii: dacă maxim 2 depășiri, admite direct, fără apel la regulă.
4. N = 3 tichete în coadă (din scenarii); dacă N crește, se păstrează aceeași logică.
5. Realizarea (orice regulă) nu are acces la contoarele de depășiri; nu poate decide pe baza lor.
6. ServiciuConectare și ServerulJocului sunt entități externe care apelează RegistrulCozii; nu variază și nu au internă logica de alegere.
7. StudioulJocului este singura entitate care cunoaște și fixează realizările RegulaAlegere.
8. Coada și atributele tichete (număr, fel, depășiri) sunt gestionate exclusiv de RegistrulCozii.