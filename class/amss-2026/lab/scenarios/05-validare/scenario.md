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
