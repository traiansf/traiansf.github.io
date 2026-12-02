# Diagrama variantei L

```mermaid
classDiagram
    direction LR
    class Server
    class Registru["Registrul cozii"] {
        sosește(fel) număr|refuz
        admite() număr|refuz
        fixează regula(r)
    }
    class ReglăAlegere["Regulă de alegere"] {
        <<interface>>
        alege(tichete) tichet
    }
    class Tichet {
        număr
        fel
        depășiri
    }
    class Sosire["În ordinea sosirii"]
    class Prioritari["Prioritari întâi"]
    class DoiLaRand["Doi la rând"]
    
    Server ..> Registru : apelează
    Server ..> Sosire : fixează
    Server ..> Prioritari : fixează
    Server ..> DoiLaRand : fixează
    Registru ..> ReglăAlegere : folosește
    ReglăAlegere <|.. Sosire
    ReglăAlegere <|.. Prioritari
    ReglăAlegere <|.. DoiLaRand
    Registru --> Tichet : ține
    
    note for ReglăAlegere "pre: o colecție de tichete care așteaptă<br>post: un tichet din colecție"
    note for Registru "admite · dacă cel mai vechi tichet<br>a fost depășit de 2 ori, se admite,<br>altfel se apelează alege()"
```

---

# Verificare pe lista de control

**1. Variația** — R5 și R6: "regula se schimbă de la o perioadă la alta" și "un tichet este depășit când este admis un tichet sosit după el". Regula de alegere variază: trei realizări sunt desenate. Varianta L schimbă **cum** se aplică regula, nu interfața ei.

**2. Realizările** — Exact cele trei din enunț: „În ordinea sosirii", „Prioritari întâi", „Doi la rând", fiecare cu săgeata de realizare spre interfață.

**3. Folosirea** — Registrul depinde de interfață, nu de realizări (Server cunoaște realizările). Server fixează realizarea prin operația `fixează regula(r)` a Registrului (R5).

**4. Ce trece prin interfață** — `alege()` primește coada de tichete (cu câmpurile lor necesare pentru alegere: `număr`, `fel`) și întoarce un tichet din acea colecție. Registrul poate verifica că alegerea e validă.

**5. Regula stabilă** — Stă la Registru, în notă: „dacă cel mai vechi tichet a fost depășit de 2 ori, se admite, altfel se apelează alege()". Nicio realizare nu o repetă și nicio realizare nu o poate încălca, pentru că nici nu vede `depășiri`.

**6. Contractul interfeței** — E scris: pre: o colecție de tichete care așteaptă; post: un tichet din colecție. Garantează că alegerea e validă.

**7. Datele regulii stabile** — Fiecare tichet are `depășiri` (Tichet); Registrul le ține și le numără. Realizările regulii de alegere nu au acces la `depășiri` (sunt datele Registrului).

**8. Schimbări**
- **C1** — Apare fel „rezervat" și regula „Rezervații întâi". Diagrama se extinde cu o realizare nouă a ReglăAlegere.
- **C2** — Regula folosește și ora tichete. Contractul interfeței se schimbă: `alege()` primește și informații temporale. O nouă realizare sau o variantă a unei realizări existente.

---

# Presupuneri

- Fiecare tichet are atribut `depășiri` care numără de câte ori a fost depășit (incrementat când se admite un tichet mai tânăr).
- Interfața `ReglăAlegere` primește o colecție a tichete care stau în coadă și întoarce un tichet (sau referință la el).
- Server este componenta apelantă care cunoaște realizările și le transmite Registrului prin `fixează regula(r)`.
- Registrul implementează logica variantei L: condiția pe `depășiri == 2` e în Registru și nu se delegă regulii de alegere.
- Realizarea „Doi la rând" are stare internă (câți prioritari consecutivi au fost admiși) care nu trece prin interfață.
- Atributele „fel" și „număr" ale Tichet sunt suficiente pentru alegere (cu excepția orei în varianta C2).
- Nicio realizare a regulii de alegere nu poate ignora sau ocoli decizia Registrului din varianta L.