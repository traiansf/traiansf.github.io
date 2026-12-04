# Diagrama de clase cu interfață — Varianta L

```mermaid
classDiagram
    direction LR
    
    class Registru {
        sosește(fel) număr|refuz
        admite() număr|refuz
        fixează regula(r)
    }
    
    class RegulăAlegere["Regulă de alegere"] {
        <<interface>>
        alege(tichete) tichet
    }
    
    class InordineSosirii["În ordinea sosirii"]
    class PrioritariiÎntâi["Prioritarii întâi"]
    
    class Server
    class Tichet {
        număr
        fel
        depășiri
    }
    
    Registru --> Tichet
    Registru ..> RegulăAlegere : folosește
    Server ..> Registru
    Server ..> InordineSosirii : fixează
    Server ..> PrioritariiÎntâi : fixează
    RegulăAlegere <|.. InordineSosirii
    RegulăAlegere <|.. PrioritariiÎntâi
    RegulăAlegere ..> Tichet : folosește
    
    note for RegulăAlegere "pre: lista de tichete care așteaptă<br>post: un tichet din listă este ales<br>lista rămâne neschimbată"
    
    note for Registru "varianta L — admite:<br>pre: coada de tichete nu este goală<br>post: dacă cel mai vechi tichet are depășiri ≥ 2,<br>îl admite; altfel cere regula de alegere<br>pentru tichete mai vechi decât cel admis,<br>incrementează depășiri cu 1"
```

---

## Verificarea pe listă

### 1. **Variația**
**Regula din enunț:** R5 — „alegerea urmează regula hotărâtă de studioul jocului; operatorul o fixează de la server, prin `fixează regula(r)`. Regula se schimbă de la o perioadă la alta, fără să se schimbe sosirea și admiterea."

Interfața `RegulăAlegere` corespunde acestei variații. Realizările sunt „În ordinea sosirii" și „Prioritarii întâi", ambele din enunț. Varianta L nu introduce o nouă interfață, ci o logică de protecție la nivelul Registrului.

---

### 2. **Realizările**
**Regula din enunț:** R5 și secțiunea „Reguli de alegere".

Ambele realizări sunt desenate cu săgeți de realizare (`<|..`) punctate spre interfață:
- `InordineSosirii` — cea mai veche care așteaptă  
- `PrioritariiÎntâi` — prioritari, apoi cei mai vechi obișnuiți

---

### 3. **Folosirea și fixarea**
**Regula din enunț:** R5 — „operatorul o fixează de la server, prin `fixează regula(r)`."

- Registrul depinde numai de interfață: `Registru ..> RegulăAlegere : folosește`
- Server cunoaște realizările și le fixează: `Server ..> InordineSosirii : fixează` și `Server ..> PrioritariiÎntâi : fixează`
- Server apelează Registrul prin operațiile sale (`sosește`, `admite`, `fixează regula`)

---

### 4. **Ce trece prin interfață**
**Regula din enunț:** R2 (tichetul are număr și fel), R6 (depășire).

Operația `alege(tichete)` primește:
- Lista de tichete care așteaptă, fiecare cu: **număr**, **fel** (obișnuit/prioritar), **depășiri**

Întoarce: **un tichet** din coadă, pe care Registrul îl va admite.

Tichetele transmise conțin informațiile necesare oricărei realizări pentru a decide (felul, ordinea). Depășirile sunt gestionate de Registru după alegere.

---

### 5. **Regula stabilă**
**Regula din enunț:** A3 — „niciun tichet nu este depășit de mai mult de două ori"; varianta L — „dacă cel mai vechi tichet a fost depășit de două ori, registrul îl admite."

Regula specială a variantei L stă **numai în Registru**, în logica metodei `admite()`:
- Dacă `cel mai vechi tichet.depășiri ≥ 2`: **admite-l direct**
- Altfel: **cere regulii de alegere**

Nicio realizare a `RegulăAlegere` nu repetă această regulă și nu o poate încălca. O realizare nouă a `RegulăAlegere` va primi tichetul al cărui indice îi dă Registrul, indiferent de algoritm.

---

### 6. **Contractul interfeței**
**Regula din enunț:** R6 (depășire), A3.

**Pentru `RegulăAlegere`:**
- `pre:` Registrul furnizează o coadă ordonată de tichete care așteaptă, cu informații de cel puțin (număr, fel)
- `post:` Metoda întoarce un tichet din coadă; coada rămâne neschimbată; nicio modificare de stare

**Pentru `Registru.admite()`** (varianta L):
- `pre:` Coada nu este goală (R4)
- `post:` Dacă cel mai vechi tichet are depășiri ≥ 2, îl admite; altfel cere regula. Pentru tichete mai vechi decât cel admis, incrementează depășiri cu 1. Tichetul admis se scoate din coadă. Întoarce numărul tichetului.

---

### 7. **Datele necesare regulii stabile**
**Regula din enunț:** Varianta L — „registrul numără depășirile."

- Registrul ține Tichetele (`Registru --> Tichet`) cu atributul **depășiri** (inițial 0)
- După fiecare admitere, Registrul incrementează depășiri pentru tichete mai vechi decât cel admis
- Regula specială compară `cel mai vechi tichet.depășiri` cu 2

---

### 8. **Schimbările din enunț**

#### **C1 — Rezervații**
**Regula din enunț:** „apare felul **rezervat**... și regula „Rezervații întâi": cel mai vechi tichet rezervat; dacă nu așteaptă niciunul, ca „Prioritarii întâi"."

**Ce se schimbă pe diagramă:**
- Tichetul capătă un nou fel: se adaugă valoarea `rezervat` la fel
- Se adaugă o realizare nouă: `Rezervații["Rezervații întâi"]`
- Săgeata `RegulăAlegere <|.. Rezervații`
- Server fixează și aceasta: `Server ..> Rezervații : fixează`
- Contractul `RegulăAlegere` nu se schimbă: ancora la fel și ordinea în coadă

#### **C2 — După oră**
**Regula din enunț:** „o regulă nouă alege și după ora la care a fost dat tichetul."

**Ce se schimbă pe diagramă:**
- Tichetul capătă un atribut nou: **oră** (moment de sosire)
- Se adaugă o realizare nouă: `DupaOra["După oră"]`
- Săgeata `RegulăAlegere <|.. DupaOra`
- Server fixează și aceasta: `Server ..> DupaOra : fixează`
- Contractul `RegulăAlegere` se schimbă: `pre:` precizează că tichetele au și informație de oră
- Varianta L rămâne neschimbată: comparația cu 2 depășiri se aplică la orice regulă

---

## Presupuneri

1. **Registrul stochează o coadă ordonată** de tichete, inițial goală, cu evoluție: sosire (adaugă la coadă), admitere (scoate din coadă și incrementează depășiri).

2. **Cel mai vechi tichet** este tichetul care a sosit primul și încă așteaptă (capul cozii).

3. **Depășire** (R6): când se admite un tichet `t`, toți tichete mai vechi decât `t` care încă așteaptă au depășiri incrementate cu 1.

4. **Varianta L implementează o protecție la nivel Registru**, independent de orice regulă de alegere: dacă cel mai vechi tichet ajunge la 2 depășiri, Registrul îl protejează forțând admiterea lui.

5. **Server este componenta externă** care:
   - Apelează `sosește()` (serviciul de conectare)
   - Apelează `admite()` (serverul jocului)
   - Fixează care realizare de `RegulăAlegere` se folosește prin `fixează regula(r)`

6. **Realizările nu au stare proprie**: fiecare metadă `alege()` este apel fără efect lateral, iar starea (coadă, depășiri) rămâne la Registru.

7. **Tichetele sunt imutabile după creare** (număr și fel nu se schimbă); doar depășiri se incrementează de Registru.

8. **N (limita de tichete care așteaptă)** nu apare pe diagramă: este o constantă a Registrului, parte din implementare, nu a interfeței.