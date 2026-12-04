# Diagrama pentru Varianta L

```mermaid
classDiagram
    direction LR
    
    class RegistruCozii {
        tichete : Tichet*
        regula : RegulăAlegere
        sosește(fel) număr|refuz
        admite() număr|refuz
        fixează regula(r)
    }
    
    class Tichet {
        număr : int
        fel : obișnuit|prioritar
        depășiri : int
    }
    
    class RegulăAlegere["Regulă de alegere"] {
        <<interface>>
        alege(tichete) tichet
    }
    
    class InordineSosirii["În ordinea sosirii"]
    class PrioritariIntâi["Prioritari întâi"]
    
    class Serviciu["Serviciu conectare"]
    class Server["Server joc"]
    
    RegistruCozii --> "0..*" Tichet
    RegistruCozii ..> RegulăAlegere : folosește
    RegulăAlegere <|.. InordineSosirii
    RegulăAlegere <|.. PrioritariIntâi
    
    Serviciu ..> RegistruCozii : apelează
    Server ..> RegistruCozii : apelează
    Server ..> InordineSosirii : fixează
    Server ..> PrioritariIntâi : fixează
    
    note for RegulăAlegere "pre: lista tichete cu tip și ordinea de sosire<br>post: un tichet din listă | refuz; nu modifică starea"
    note for RegistruCozii "post (regula L): dacă cel mai vechi tichet<br>a fost depășit de 2 ori, îl admite;<br>altfel aplică regula de alegere curență"
```

---

## Verificare pe Lista de Verificare

**1. Variația**  
Regula din enunț: *R5 — regula de alegere: alegerea urmează regula hotărâtă de studioul jocului... Regulile folosite azi sunt „În ordinea sosirii" și „Prioritarii întâi".*

Varianta L: *Dacă cel mai vechi tichet a fost depășit de două ori, registrul îl admite; altfel întreabă regula de alegere.*

Interfața RegulăAlegere corespunde variației: cum se alege tichetul următor. Ceea ce nu variază (sosirea, admiterea, numerotarea) rămâne în RegistruCozii.

**2. Realizările**  
Regula din enunț: *Regulile folosite azi sunt „În ordinea sosirii" și „Prioritarii întâi".*

Diagrama include exact aceste două: InordineSosirii și PrioritariIntâi, fiecare cu săgeată de realizare punctată către interfață.

**3. Folosirea**  
Regula din enunț: *R4 — admitere: ... registrul alege un tichet... R5 — ... operatorul o fixează de la server, prin `fixează regula(r)`.*

RegistruCozii depinde de RegulăAlegere (nu de realizări). Server fixează realizarea, transmițând-o prin operația `fixează regula(r)` a RegistruCozii.

**4. Ce trece prin interfață**  
Regula din enunț: *R4 — ... registrul alege un tichet care așteaptă, îl scoate din coadă și îi întoarce numărul.*

Interfața `alege(tichete) tichet` primește lista tichete (cu tip, ordinea de sosire și numărul de depășiri, necesare pentru orice regulă). Întoarce tichetul ales (un Tichet din listă) sau refuz.

**5. Regula stabilă**  
Regula din enunț: *A3 — așteptare limitată: niciun tichet nu este depășit de mai mult de două ori.* Și varianta L: *Dacă cel mai vechi tichet a fost depășit de două ori, registrul îl admite.*

Regula stă în nota RegistruCozii, în operația `admite()`: **dacă cel mai vechi tichet a fost depășit de 2 ori, el este admis**. Nicio realizare a RegulăAlegere nu o repetă și nu o poate încălca—Server nu poate fixa o regulă care să ignore această condiție.

**6. Contractul interfeței**  
Regula din enunț: *R4 — ... alege un tichet care așteaptă... altfel întoarce `refuz`.*

Pre: lista de tichete în așteptare cu tip, ordinea de sosire și depășiri.  
Post: un tichet din listă, sau refuz dacă lista goală; nu modifică starea.

**7. Datele regulii stabile**  
Regula din enunț: *R6 — depășire: ... când este admis un tichet sosit după el.*

Datele necesare: fiecare Tichet are atribut `depășiri` (incrementat când un tichet mai recent este admis). RegistruCozii menține tichetele în ordinea sosirii. Ambele sunt disponibile în componenta comună.

**8. Schimbările din enunț**  
- **C1 — Rezervații:** Apare fel **rezervat** (se adaugă la Tichet). Regula „Rezervații întâi" devine o nouă realizare, care îl include pe cel mai vechi tichet rezervat, apoi ca „Prioritarii întâi".
- **C2 — După oră:** Fiecare tichet are atribut suplimentar (ora). Se transmite prin interfață: `alege(tichete, oraactualgloria) tichet`. Realizările au nevoie de această informație pentru a compara după oră.

---

## Presupuneri

- RegistruCozii menține o listă ordonată de tichete în ordinea sosirii.
- `sosește(fel)` generează următorul număr (secvență crescătoare) și adaugă tichetul nou în coadă.
- `admite()` : (a) dacă cel mai vechi tichet are depășiri ≥ 2, îl admite direct; (b) altfel apelează `regula.alege(tichete)`, incrementează `depășiri` pentru toți tichete mai vechi decât cel ales, îl scoate din coadă și îl întoarce; (c) dacă coada goală, întoarce refuz.
- `fixează regula(r)` setează implementarea curentă a interfeței RegulăAlegere.
- Fiecare realizare (InordineSosirii, PrioritariIntâi) implementează `alege()` conform definiției din enunț, fără a cunoaște sau modifica regula L.
- Server este componenta care alege și fixează care realizare a regulii se folosește.
- Serviciul conectare apelează `sosește()` la sosirea unui jucător.