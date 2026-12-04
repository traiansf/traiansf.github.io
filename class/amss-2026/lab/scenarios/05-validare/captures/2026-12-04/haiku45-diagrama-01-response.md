# Diagrama de clase — Varianta L

```mermaid
classDiagram
    direction LR
    
    class Server
    class RegistrulCozii {
        + sosește(fel) număr|refuz
        + admite() număr|refuz
        + fixează regula(r)
    }
    class RegulăAlegere["Regulă de alegere"] {
        <<interface>>
        + alege(candidates) tichet
    }
    class ÎnOrdineaSosirii["În ordinea sosirii"]
    class PrioritariiÎntâi["Prioritarii întâi"]
    
    Server ..> RegistrulCozii : fixează regula prin
    RegistrulCozii ..> RegulăAlegere : folosește
    RegulăAlegere <|.. ÎnOrdineaSosirii
    RegulăAlegere <|.. PrioritariiÎntâi
    
    note for RegulăAlegere "pre: o coadă de tichete cu nr., fel și nr_depășiri<br>post: un tichet din coadă, ales conform regulii<br>coadă rămâne neschimbată"
    note for RegistrulCozii "Regula stabilă L: la admite(),<br>dacă cel mai vechi tichet are nr_depășiri ≥ 2,<br>registrul îl admite direct;<br>altfel, apelează regula de alegere<br>post: A3 — niciun tichet nu este depășit de mai mult de 2 ori"
```

---

## Verificare pe lista de verificare

**1. Variația**
- *Citez din enunț:* R5 — „alegerea urmează regula hotărâtă de studioul jocului; operatorul o fixează de la server".
- *Ce e variabil:* modalitatea de a alege tichetul. Interfața RegulăAlegere o ascunde.
- *Ce se schimbă la varianta L:* logica din metoda `admite()` a RegistrulCozii — se adaugă condiția că dacă cel mai vechi tichet a fost depășit de 2 ori, registrul îl admite forțat, independvent de regulă. Varianta L nu introduce o nouă interfață, ci o nouă *strategie de aplicare* a regulilor.

**2. Realizările**
- *Citez din enunț:* R5 — „Regulile folosite azi sunt 'În ordinea sosirii' și 'Prioritarii întâi'".
- *Ce se schimbă la varianta L:* nu se adaugă sau se șterg realizări. Realizările rămân ÎnOrdineaSosirii și PrioritariiÎntâi, cu același contract.

**3. Folosirea și fixare**
- *Citez din enunț:* R5 — „operatorul o fixează de la server, prin `fixează regula(r)`".
- *Diagram:* Server fixează regula prin metoda `fixează regula()` a RegistrulCozii; RegistrulCozii folosește RegulăAlegere.
- *Ce se schimbă la varianta L:* nimic. Mecanismul de fixare rămâne același.

**4. Ce trece prin interfață**
- *Citez din enunț:* R5 — regula decide „ce tichet să admit"; R6 — „un tichet este depășit când se admite tichet sosit după el"; starea modelului — „fiecare cu felul lui și cu numărul lui de ordine" și „numărul lui de depășiri".
- *Prin alege():* lista de tichete care așteaptă, fiecare cu nr., fel și nr_depășiri. Rezultat: un tichet din listă.
- *Ce se schimbă la varianta L:* nr_depășiri pe fiecare tichet se transmite regulii (era deja necesar pentru a verifica A3 în alte variante).

**5. Regula stabilă — într-un singur loc**
- *Citez din enunț:* A3 — „niciun tichet nu este depășit de mai mult de două ori".
- *Unde stă:* exclusiv în RegistrulCozii, în metoda `admite()`. Varianta L o implementează: dacă cel mai vechi tichet ≥ 2 depășiri, admite-l forțat.
- *Realizările nu o cunoaște:* RegulăAlegere nu vede nr_depășiri și nu decide niciodată să depășească; doar RegistrulCozii o face.
- *Ce se schimbă la varianta L:* regula L *garantează* că A3 e respectată: cel mai vechi, dacă a fost depășit de 2 ori, e salvat imediat; alții nu pot fi niciodată mai depășiți.

**6. Contractul interfeței**
- *Citez din enunț:* R5, R6, starea modelului.
- *Contract scris în notă:* pre = coadă cu date; post = tichet ales conform regulii, coadă neschimbată.
- *Ce se schimbă la varianta L:* contractul regulii (alege) nu se schimbă. Contractul RegistrulCozii adaugă: post — A3 e respectat.

**7. Datele pentru regula stabilă**
- *Citez din enunț:* „registrul numără depășirile".
- *Unde:* RegistrulCozii memorează nr_depășiri pe fiecare tichet din coadă.
- *Cum se calculează:* la fiecare admitere de tichet T, pentru toți tichete mai vechi din coadă, se incrementează nr_depășiri.
- *Ce se schimbă la varianta L:* nr_depășiri becomes crucial — pe el se decide forțarea.

**8. Schimbări din enunț**
- **C1 — Rezervații:** 
  - Se adaugă realizare RezervatiiÎntâi a RegulăAlegere.
  - Contractul regulii nu se schimbă; candidații au acum și tip „rezervat".
  - RegistrulCozii nu se schimbă structural.
  
- **C2 — După oră:**
  - Se schimbă ce trece prin interfață: fiecare tichet primește și ora sosirii.
  - Contractul regulii se revizuiește: regulile noi depind de oră.
  - Regula stabilă L (depășiri) rămâne aceeași.

- **Varianta L (nu e schimbare standard, e strategie nouă):**
  - Logica din admite() devine condiționată: dacă cel mai vechi ≥ 2 depășiri, forțează.
  - Datele necesare: nr_depășiri pe fiecare tichet.
  - Interfața RegulăAlegere rămâne aceeași, dar acum e apelată condiționat, nu necondiționat.

---

## Presupuneri

1. **Serverul** este componenta care fixează regula (dedus din „operatorul o fixează de la server").
2. **Tichetele** sunt obiecte interne RegistrulCozii; conțin: nr., fel, nr_depășiri.
3. **alege()** primește lista complet de tichete candidate, cu toate datele necesare realizărilor existente și viitoare (nr., fel, nr_depășiri, și la C2 ora).
4. **Numărarea depășirilor:** la fiecare admitere de tichet T, pentru toți tichete din coadă mai vechi decât T, nr_depășiri se incrementează cu 1.
5. **Varianta L** nu schimbă interfață, doar aplică regula diferit: registrul decide când să apeleze regula (dacă cel mai vechi nu e blocat de A3).
6. **Societatea de rulare:** sosirea și admiterea sunt secvențiale (R1); registrul și regula se execută la fiecare pas (nu modelez race conditions).