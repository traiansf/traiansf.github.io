Ești analist (asistent AI). Mai jos sunt un enunț și o specificație pentru o diagramă
de clase cu interfață. Desenează diagrama în Mermaid (classDiagram), respectând
specificația: o interfață numai pentru variația din enunț, realizările ei, cine o
folosește, cine fixează realizarea, contractul interfeței ca notă. Pune regula stabilă
într-un singur loc, astfel încât nicio realizare să nu o poată încălca.
După diagramă, pentru fiecare punct al listei de verificare, citează regula din enunț
pe care te sprijini, apoi spune ce se modifică la fiecare schimbare din enunț.
Listează separat tot ce ai presupus. Nu scrie cod.

Varianta de desenat, L: registrul numără depășirile. Dacă cel mai vechi tichet a fost depășit de două ori, registrul îl admite; altfel întreabă regula de alegere.

ENUNȚ:

# Enunț — coada de conectare la serverul unui joc

Exemplu didactic pentru Laboratorul 5, după cursurile 9–10. Versiune: 4 decembrie 2026. Discutăm proprietăți, explorarea unui model finit, limitele ei și o abstractizare. Nu se cere o aplicație, migrarea unui sistem existent sau un instrument de verificare formală.

În ziua lansării unui joc online, jucătorii care se conectează primesc câte un tichet de coadă de la **serviciul de conectare**. Când se eliberează un loc, **serverul** jocului admite următorul tichet. Un **registru al cozii**, componenta pe care o proiectăm, numerotează tichetele și alege tichetul admis.

## Reguli convenite

- **R1 — context:** un singur server; evenimentele se produc secvențial. Nu modelăm durata, renunțarea unui jucător care așteaptă sau mai multe servere.
- **R2 — tichet:** un tichet are un număr, dat în ordinea sosirii, și un fel: **obișnuit** sau **prioritar** (de exemplu, pentru jucătorii cu acces anticipat).
- **R3 — sosire:** `sosește(fel)` este permis numai dacă așteaptă mai puțin de N tichete: tichetul primește numărul următor, intră în coadă, iar numărul este întors. Altfel întoarce `refuz`, fără modificări.
- **R4 — admitere:** `admite()` este permis numai dacă așteaptă cel puțin un tichet: registrul alege un tichet care așteaptă, îl scoate din coadă și îi întoarce numărul. Altfel întoarce `refuz`, fără modificări.
- **R5 — regula de alegere:** alegerea urmează regula hotărâtă de studioul jocului; operatorul o fixează de la server, prin `fixează regula(r)`. Regula se schimbă de la o perioadă la alta, fără să se schimbe sosirea și admiterea. Regulile folosite azi sunt „În ordinea sosirii” și „Prioritarii întâi”.
- **R6 — depășire:** un tichet care așteaptă este **depășit** când este admis un tichet sosit după el.

## Proprietăți cerute

- **A1 — admis o dată:** un tichet este admis cel mult o dată.
- **A2 — admitere permisă:** cât timp așteaptă cel puțin un tichet, `admite()` este permis.
- **A3 — așteptare limitată:** niciun tichet nu este depășit de mai mult de două ori.

## Reguli de alegere

- **În ordinea sosirii:** cel mai vechi tichet care așteaptă.
- **Prioritarii întâi:** cel mai vechi tichet prioritar; dacă nu așteaptă niciunul, cel mai vechi tichet.
- **Doi la rând** (propunere de discutat): ca „Prioritarii întâi”, dar, după doi prioritari admiși unul după altul, urmează cel mai vechi tichet obișnuit, dacă așteaptă vreunul.

## Starea modelului și scenariile

Starea modelului cuprinde tichetele care așteaptă, în ordinea sosirii, fiecare cu felul lui și cu numărul lui de depășiri; la regula „Doi la rând”, și câți prioritari au fost admiși unul după altul. Notăm tichetele prin felul și numărul lor de ordine: o1 este obișnuit, primul sosit; p2 este prioritar, al doilea. La început coada este goală. Scenariile sunt independente și pornesc de acolo; în scenarii pot aștepta cel mult trei tichete (N = 3).

| Scenariu | Evenimente |
|---|---|
| S1 — câte unul | sosesc o1, p2; două admiteri |
| S2 — un obișnuit | sosește o1; apoi, de trei ori: sosește un prioritar (p2, p3, p4) și urmează o admitere |
| S3 — doi obișnuiți | sosesc o1, o2, p3; o admitere; sosește p4; o admitere; sosește p5; două admiteri |

## Schimbări

- **C1 — rezervați:** apare felul **rezervat** (pentru jucătorii care au precomandat jocul) și regula „Rezervații întâi”: cel mai vechi tichet rezervat; dacă nu așteaptă niciunul, ca „Prioritarii întâi”.
- **C2 — după oră:** o regulă nouă alege și după ora la care a fost dat tichetul.

## Întrebările discuției

Prin ce este infirmată și prin ce este stabilită fiecare proprietate? Ce spun scenariile și ce spune explorarea unui model cu N tichete? Ce se schimbă dacă N crește? Unde stă limita din A3? Ce trece prin interfața regulii de alegere?

Puteți schița sau nota idei, fără documente de predat. În atelierul de diagrame, fiecare construiește diagrama de clase cu interfață a variantei discutate în plen, după [specificația ei](../../diagrame/clase-interfata.md): de mână, în Mermaid sau cu un asistent AI, și o revizuiește față de acest enunț. Asistentul AI este opțional; nu sunt necesare conturi AI. [Exploratorul](model/explorare.py) modelului este opțional; rezultatele lui sunt pe slide-uri.

SPECIFICAȚIE:

# Diagrama de clase cu interfață

Specificație pentru atelierul de diagrame din [Laboratorul 5](../05-validare.md), după cursurile 9–10. Diagrama arată cum separăm ce variază de ce rămâne: o **interfață**, **realizările** ei și componenta care o folosește, numită aici **componenta comună**. Pornește de la [diagrama de clase cu operații](clase-operatii.md) (Laboratorul 3) și adaugă numai ce este necesar pentru interfețe.

Puteți desena diagrama de mână, o puteți scrie în Mermaid sau o puteți genera cu un asistent AI și apoi revizui. În toate cazurile, o verificați cu [lista de verificare](#lista-de-verificare), punct cu punct, față de enunț. Nu se predă și nu se notează.

## La ce întrebări răspunde

- Ce **variază** și în spatele cărei interfețe stă? Ce realizări are interfața acum?
- Cine **folosește** interfața și cine **fixează** realizarea?
- Ce **trece prin interfață**: ce primește și ce întoarce fiecare operație a ei?
- Unde stă **regula stabilă**, cea care trebuie respectată oricare ar fi realizarea? Ce poate și ce nu poate încălca o realizare?

**Ce nu arată:** ordinea apelurilor, algoritmul din interiorul unei realizări, stările modelului. Nu arată nici dacă variația este confirmată: aceasta se citește din enunț.

## Elementele folosite

Elementele diagramei de clase cu operații (clasă, atribut, operație, relație cu cardinalitate, dependență, notă cu contract) își păstrează sensul. Se adaugă:

| Element | Desen UML | Ce înseamnă |
|---|---|---|
| **Interfață** | dreptunghi cu «interface» deasupra numelui | Ce operații oferă orice realizare a ei, cu intrări, rezultate și sensul lor. În acest atelier, interfețele arată numai operații; nu le desenăm atribute. |
| **Realizare** | săgeată punctată cu vârf triunghiular gol, de la clasă la interfață | Clasa oferă toate operațiile interfeței și respectă contractul ei. Operațiile interfeței nu se mai repetă în realizare. |
| **Folosirea interfeței** | săgeată punctată deschisă, cu eticheta „folosește” | Componenta cunoaște numai interfața, nu realizările. Aceeași etichetă, pe o săgeată de la interfață la o clasă, arată ce primește operația interfeței (în exemplul de mai jos, Traseu). |
| **Fixarea realizării** | săgeată punctată deschisă, cu eticheta „fixează”, spre realizări | Componenta care alege ce realizare se folosește (în cursul 10: apelantul care dă formatorul); spunem că o **fixează**. Cineva trebuie să cunoască realizările; diagrama arată cine. Componenta comună oferă operația prin care primește realizarea fixată. |
| **Contractul interfeței** | notă legată de interfață, cu `pre:` și `post:` | Ce garantează orice realizare, indiferent de algoritm. |

În schița de la cursul 10, săgeata continuă însemna „folosește”, iar cea punctată, „realizează”; în UML amândouă sunt punctate și se deosebesc prin vârf: deschis la folosire, triunghi gol la realizare.

**Nu folosim:** clase abstracte, generalizare între realizări, o interfață pentru fiecare clasă, fabrici și injectare de dependențe, tipuri ale unui limbaj. Dacă enunțul nu dă o variație, nu desenăm o interfață.

## Notația Mermaid

| Element | Mermaid |
|---|---|
| Interfață | în blocul clasei, primul rând: `<<interface>>` |
| Nume cu spații sau diacritice | `class Lungime["După lungime"]` |
| Realizare | `Interfata <\|.. Realizare` |
| Folosire, fixare | `Componenta ..> Interfata : folosește` |
| Contract | `note for Interfata "pre: …<br>post: …"` |

Limitele Mermaid pe care trebuie să le știți:

- Eticheta `class X["…"]` se scrie o singură dată; în relații se folosește identificatorul X.
- Mermaid nu verifică dacă o realizare oferă operațiile interfeței și nici dacă săgeata de realizare are sensul corect: `Interfata <|.. Realizare` și `Realizare ..|> Interfata` înseamnă același lucru; `Realizare <|.. Interfata` se randează la fel de curat și înseamnă contrariul. `Interfata <|-- Realizare`, cu linie continuă, este o generalizare (Laboratorul 2), nu o realizare, și se randează tot fără erori.
- Rezultatul unei operații se scrie după `)`, despărțit de ea printr-un spațiu; în rezultat nu se pun spații: `înregistrează intrare(cod) acceptat|refuz`, ca la Laboratorul 3.
- Unde două săgeți se încrucișează, unele versiuni Mermaid desenează continuu o săgeată punctată; sensul este cel din text.
- **O diagramă randată fără erori arată doar că sintaxa este corectă.**

## Lista de verificare

Fiecare punct se verifică față de enunț: pentru un „da”, arătați regula sau schimbarea care îl susține.

1. **Variația:** interfața corespunde unei variații din enunț; nu există interfețe pentru lucruri care nu variază.
2. **Realizările** sunt exact cele din enunț, fiecare cu săgeata ei de realizare spre interfață.
3. **Folosirea:** componenta comună depinde de interfață, nu de realizări. Este desenat cine fixează realizarea și prin ce operație ajunge realizarea la componenta comună.
4. **Ce trece prin interfață:** operațiile interfeței primesc numai ce le trebuie realizărilor pentru decizia lor și întorc un rezultat pe care apelantul îl poate verifica.
5. **Regula stabilă** stă într-un singur loc, în componenta comună; nicio realizare nu o repetă și nicio realizare nu o poate încălca.
6. **Contractul interfeței** este scris: ce presupune (`pre:`), ce garantează orice realizare (`post:`), inclusiv ce nu modifică.
7. **Datele** necesare regulii stabile sunt la componenta care o aplică sau la obiectele pe care le ține ea.
8. **Schimbările** din enunț: pentru fiecare, puteți arăta pe diagramă ce se adaugă și ce se schimbă.

## Erori frecvente

- **Săgeata realizării inversată**, desenată ca dependență obișnuită sau ca generalizare (linie continuă).
- **Componenta comună depinde și de realizări**, deci le cunoaște pe toate: interfața nu mai ascunde nimic.
- **Nimeni nu fixează realizarea** sau alegerea este ascunsă în componenta comună printr-o condiție pe numele realizării.
- **Regula stabilă copiată în fiecare realizare.** Funcționează până când apare o realizare care o uită.
- **Prin interfață trece tot** (componenta întreagă, „ca să fie flexibil”): orice realizare poate modifica orice.
- **Interfață fără variație**, cu o singură realizare, pe care enunțul nu o cere.
- **Interfață cu atribute** (în atelier, interfețele arată numai operații) sau cu operații de care are nevoie o singură realizare.
- **Încredere în desen:** o diagramă cu toate acestea se randează la fel de curat.

## Exemplu rezolvat: durata unei livrări cu bicicleta

Exemplu didactic, din alt domeniu decât problemele laboratoarelor și cursurilor.

**Enunț.**

- **E1 — context:** un panou afișează, pentru fiecare livrare cu bicicleta, durata estimată. Apelurile sunt secvențiale.
- **E2 — traseu:** un traseu are o lungime și un număr de semafoare.
- **E3 — estimare:** firma schimbă metoda de estimare de la un sezon la altul. Metodele de azi: „După lungime” și „Cu semafoare”.
- **E4 — afișare:** oricare ar fi metoda, durata afișată este de cel puțin 10 minute.
- **E5 — alegere:** dispecerul fixează metoda, prin `fixează metoda(m)`.

**Diagrama.**

```mermaid
classDiagram
    direction LR
    class Dispecer
    class Panou {
        arată(traseu) minute
        fixează metoda(m)
    }
    class Metoda["Metodă de estimare"] {
        <<interface>>
        estimează(traseu) minute
    }
    class Traseu {
        lungime
        semafoare
    }
    class Lungime["După lungime"]
    class Semafoare["Cu semafoare"]
    Dispecer ..> Panou : apelează
    Dispecer ..> Lungime : fixează
    Dispecer ..> Semafoare : fixează
    Panou ..> Metoda : folosește
    Metoda ..> Traseu : folosește
    Metoda <|.. Lungime
    Metoda <|.. Semafoare
    note for Metoda "pre: traseu cunoscut<br>post: un număr pozitiv de minute<br>traseul rămâne neschimbat"
    note for Panou "arată · post: cel mai mare dintre<br>10 minute și valoarea estimată"
```

**Verificarea pe listă.**

1. Variația: metoda de estimare (E3). Panoul și traseul nu variază.
2. Realizările: cele două din E3.
3. Folosirea: Panoul depinde numai de Metodă; dispecerul fixează metoda, prin operația panoului (E5).
4. Prin interfață trece traseul; rezultatul este un număr de minute, pe care panoul îl poate compara cu 10.
5. Regula stabilă (E4) este la Panou; o metodă care întoarce 3 nu o poate încălca.
6. Contractul este scris; orice metodă întoarce un număr pozitiv și nu modifică traseul.
7. Limita de 10 minute este la Panou, care o aplică.
8. O metodă nouă care folosește lungimea sau semafoarele: o realizare nouă, pe care o fixează dispecerul. O metodă care are nevoie de starea vremii: se schimbă ce trece prin interfață, deci și contractul ei.

**Exemplu greșit: o diagramă care se randează fără erori, dar nu respectă enunțul.** Cu limita de 10 minute scrisă în nota fiecărei realizări, regula E4 este copiată: a treia metodă o poate uita. O săgeată „folosește” de la Panou la „După lungime” ar spune că panoul cunoaște metoda.

## Un prompt sugerat pentru un asistent AI

Dacă generați diagrama cu un asistent AI, dați-i enunțul integral și această specificație; nu îi dați o soluție:

```text
Ești analist (asistent AI). Mai jos sunt un enunț și o specificație pentru o diagramă
de clase cu interfață. Desenează diagrama în Mermaid (classDiagram), respectând
specificația: o interfață numai pentru variația din enunț, realizările ei, cine o
folosește, cine fixează realizarea, contractul interfeței ca notă. Pune regula stabilă
într-un singur loc, astfel încât nicio realizare să nu o poată încălca.
După diagramă, pentru fiecare punct al listei de verificare, citează regula din enunț
pe care te sprijini, apoi spune ce se modifică la fiecare schimbare din enunț.
Listează separat tot ce ai presupus. Nu scrie cod.

<enunțul integral>

<această specificație>
```

## Cum verificăm răspunsul asistentului AI

- **O randare curată nu arată că diagrama este corectă.** Luați lista punct cu punct, față de enunț.
- Începeți cu punctele 4 și 5: presupuneți că o realizare nouă este scrisă greșit. Ce poate strica, având în vedere ceea ce primește?
- Căutați interfețele în plus. Pentru fiecare, cereți variația din enunț; dacă nu există, ștergeți interfața.
- Lista de verificare bifată de asistentul AI nu este verificată: pentru fiecare „da”, găsiți elementul în diagramă, nu în explicație, și căutați punctele care se contrazic între ele.
- „Am verificat că toate proprietățile sunt respectate” este o afirmație, nu un rezultat (cursul 9): cereți scenariul urmărit sau rularea.
- Dacă îi cereți o altă variantă, judecați după motive, nu după cât de repede este de acord cu voi (cursul 10).
- Corectați direct diagrama; nu este nevoie de un nou prompt pentru fiecare corectură.
