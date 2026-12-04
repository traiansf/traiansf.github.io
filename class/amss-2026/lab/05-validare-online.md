---
title: "AMSS 2026/2027 — Laboratorul 5: Validare și abstractizare — online"
author: "Traian-Florin Șerbănuță"
lang: ro-RO
operation-names: [sosește, admite, alege, "fixează regula"]
---

# Ce proiectăm azi

În ziua lansării unui joc, jucătorii care se conectează primesc câte un tichet de coadă de la **serviciul de conectare**; când un jucător se deconectează, **serverul** admite următorul tichet. **Registrul cozii**, componenta pe care o proiectăm, alege pe cine admitem. Tichetele sunt obișnuite sau prioritare, iar studioul schimbă regula de alegere de la o perioadă la alta.

**Niciun tichet nu trebuie depășit de mai mult de două ori. Cum verificăm această proprietate pentru regula de azi și cum proiectăm registrul ca ea să fie respectată și cu regula de mâine?**

Discutăm în plen pe Teams, apoi, în **atelierul de diagrame**, fiecare construiește diagrama de clase cu interfață: o desenează de mână, o scrie în Mermaid sau o generează cu un asistent AI și o revizuiește.

Exemplu didactic. Schițele sunt facultative; nu predăm documente. Asistentul AI este opțional; nu sunt necesare conturi AI.

::: notes
Prima jumătate aplică cursul 9: proprietăți, contraexemple, ce stabilește o explorare și până unde. A doua aplică cursul 10: ce variază, ce trece prin interfață, unde stă regula stabilă. Nu cerem reconstrucția sau migrarea unui sistem existent (cursul 11) și nici un instrument de verificare formală.

**Organizare:** minutul 0 din 100; deschidere 0–10 (10 min): problema 3, citatul 2, recapitularea 5. 17 slide-uri cu copertă; Teams în plen, fără grupuri separate. Predicțiile se trimit în chat la semnal; în atelier, diagramele se arată prin partajarea ecranului sau ca text Mermaid în chat. Puneți în chat linkul prezentării, plus adresa `/now` dacă porniți sesiunea sincronizată. []{.pace at=0 of=100 dur=3}
:::

---

# Citatul zilei

> „[…] testarea programelor poate fi folosită foarte eficient pentru a arăta prezența erorilor, dar niciodată pentru a arăta absența lor.”
>
> Original: “[…] program testing can be used very efficiently to show the presence of bugs, but never to show their absence.”

— **Edsger W. Dijkstra**

[Sursa: Concern for Correctness as a Guiding Principle for Program Composition — EWD288](https://www.cs.utexas.edu/~EWD/transcriptions/EWD02xx/EWD288.html)

::: notes
Reluăm citatul din cursul 9. Azi vedem ambele jumătăți: un scenariu care arată o eroare și o explorare completă a unui model mic, care nu arată absența erorii în modelul cu un loc în plus.

**Sursă:** arhiva autorului la UT Austin, paragraful „The first moral of this story is that …”; începutul propoziției este omis. Verificat la 24 noiembrie 2026. Vezi `docs/quotations.md`.

**Organizare:** 2 min. []{.pace dur=2}
:::

---

# Ce luăm din cursurile 9–10

**Model și proprietate:** starea modelului cuprinde stările tuturor obiectelor și datele lor. O proprietate despre toate stările accesibile este infirmată de un **contraexemplu**, o execuție pe care o verificăm pas cu pas.

**Explorare:** parcurgerea tuturor stărilor accesibile stabilește proprietatea pentru **acel model finit**. Un model mai mare cere altă explorare sau un argument. Întrebarea dacă modelul și proprietățile sunt cele potrivite este una de **validare**, pentru beneficiar.

**Abstractizare:** o interfață este justificată de o variație **confirmată**, când realizările noi se adaugă fără schimbarea componentei care o folosește. **Regula stabilă** stă într-un singur loc. Ce trece prin interfață hotărăște ce poate încălca o realizare.

**Cost:** interfața ieftinește variația pentru care a fost făcută; schimbarea a ceea ce trece prin ea ajunge la toate realizările.

::: notes
Recapitulăm fără exemplele cursurilor. Întrebările de azi: ce proprietate, pe ce model, cu ce presupuneri; ce variază, ce rămâne, cine răspunde de ce rămâne. Atenție la cuvinte: azi variația este chiar „regula de alegere” (R5), iar regula stabilă este limita din A3 (așteptare limitată), pe care registrul o aplică oricare ar fi regula de alegere. La cursul 10, apelantul dădea formatorul la fiecare apel; azi realizarea este fixată o dată și păstrată de registru: spunem că operatorul, de la server, o **fixează**. Verificarea afirmată nu este o verificare executată.

**Organizare:** 5 min. []{.pace dur=5}
:::

---

# Cine așteaptă prea mult? {.transition}

**10–50 min · Predicții în chat, apoi explicații în ștafetă**

Regula „merge” pe scenariile încercate. Este de ajuns?

::: notes
Predicții pe o regulă simplă, o regulă reparată, rezultatul explorării ei și un contraexemplu într-un model mai mare; apoi unde stă limita, în două proiectări, și ce trece prin interfață. De aici pornește diagrama.

**Organizare:** minutul 10 din 100; interval 10–50 (40 min): predicții 9, explorarea 5, contraexemplul 10, două proiectări 10, interfața 6. []{.pace at=10}
:::

---

# „Prioritarii întâi”

**R4 (admitere):** `admite()` alege un tichet care așteaptă, îl scoate din coadă și îi întoarce numărul. **R6 (depășire):** un tichet este depășit când este admis unul sosit după el.

**Prioritarii întâi:** este ales cel mai vechi tichet prioritar; dacă nu așteaptă niciunul, cel mai vechi tichet.

**A1 (admis o dată):** un tichet este admis cel mult o dată. **A2 (admitere permisă):** cât timp așteaptă un tichet, `admite()` este permis. **A3 (așteptare limitată):** niciun tichet nu este depășit de mai mult de două ori.

1. În chat, la semnal, scenariul S2 (un obișnuit): sosește o1; apoi, de trei ori, sosește un prioritar (p2, p3, p4) și urmează o admitere. Cine este admis? De câte ori este depășit o1?
2. Care proprietate este infirmată? Ce le-ar stabili pe celelalte două? Ce regulă propuneți?

[Enunțul complet: R1–R6, A1–A3, S1–S3](https://github.com/traiansf/traiansf.github.io/blob/main/class/amss-2026/lab/scenarios/05-validare/scenario.md)

::: notes
1: sunt admiși p2, p3, p4; o1 este depășit de trei ori. 2: A3; S2 este un contraexemplu. A1 privește toate execuțiile, iar A2 toate stările accesibile: A1 decurge din R4 (tichetul admis iese din coadă), A2 din R4 (există un tichet de ales); sunt argumente, nu scenarii. Dacă cineva spune „S2 arată că A1 este respectată”, întrebați ce arată pentru alte execuții. Regula propusă: de obicei apare „după câțiva prioritari, un obișnuit”: este regula de pe slide-ul următor. Altă propunere bună: limita pe tichet; notați-o, revine la „Unde stă limita?”. Prioritarii pot fi și ei depășiți? Cu această regulă, nu. Beneficiarul ar spune „nimeni să nu aștepte la nesfârșit”; A3 (așteptare limitată) face cerința verificabilă stare cu stare, cu o limită aleasă: este un invariant, ca P1 (exclusivitate) de la cursul 9, nu o proprietate despre execuții, ca P4 (progres). De ce două depășiri, și nu trei, este o întrebare de validare.

**Organizare:** 9 min: 4 individual și în chat, 5 în ștafetă. []{.pace dur=9}
:::

---

# „Doi la rând”: explorarea

**Doi la rând:** ca „Prioritarii întâi”, dar, după doi prioritari admiși unul după altul, urmează cel mai vechi tichet obișnuit, dacă așteaptă vreunul. **A3 (așteptare limitată):** niciun tichet nu este depășit de mai mult de două ori.

Modelul explorat are cel mult **N = 2** tichete care așteaptă. Starea lui cuprinde ordinea, felurile și depășirile lor (0, 1, 2, „3 sau mai multe”) și seria prioritarilor admiși la rând (0, 1, „2 sau mai mulți”), nu și numerele tichetelor. Exploratorul, rulat dinainte:

```text
$ python explorare.py prioritari 2
prioritari, cel mult 2 tichete: 16 stări accesibile, 27 tranziții
  A3 (așteptare limitată): încălcată, prin sosește(o), sosește(p), admite()=p, …
$ python explorare.py doi_la_rand 2
doi_la_rand, cel mult 2 tichete: 33 stări accesibile, 56 tranziții
  A3 (așteptare limitată): respectată; depășiri maxime: 2
```

Scenariul S2 (un obișnuit) dă acum p2, p3, o1. **Execuțiile pot fi oricât de lungi: de ce sunt de ajuns 33 de stări? În chat: ce putem afirma despre „Doi la rând”? Dar despre o coadă cu treizeci de locuri?**

::: notes
33 de stări sunt de ajuns fiindcă stările se repetă: starea nu cuprinde numerele tichetelor, depășirile sunt numărate numai până la „trei sau mai multe”, iar seria prioritarilor admiși la rând, până la „doi sau mai mulți” (regula nu distinge seriile mai lungi). Este abstractizarea datelor de la cursul 9 („Dincolo de modelul explorat”); fără ea, modelul ar avea o infinitate de stări. Nu pierde ce ne interesează: A3 întreabă numai dacă un tichet a trecut de două depășiri. De aceea `admite()=p` arată felul tichetului admis, nu numărul lui. Execuțiile au cicluri, ca la cursul 9; aici nu sunt un defect, fiindcă modelul nu are o stare finală intenționată. Putem afirma: în modelul cu cel mult două tichete care așteaptă, în nicio execuție un tichet nu este depășit de mai mult de două ori. Nu putem afirma nimic despre N = 3 sau N = 30: sunt alte modele. Nu dezvăluiți rezultatul pentru N = 3. Scenariul S2 se încheie acum bine: p2, p3, o1. Modelul mai are o presupunere: o singură regulă pe toată execuția. Dacă rămâne timp, întrebați ce eveniment din enunț lipsește din model: `fixează regula(r)` (R5). Dacă operatorul fixează din nou regula cât timp așteaptă tichete, iar numărătoarea prioritarilor repornește, A3 este încălcată și cu N = 2: o1, p2, admitere, p3, admitere, p4, regula fixată din nou, admitere; o1 este depășit de trei ori. Este o întrebare de validare: modelul explorat este cel potrivit? Cine vrea poate rula exploratorul pe calculatorul propriu; nu este nevoie.

**Sursă:** `lab/scenarios/05-validare/model/explorare.py`, rulat la 2 decembrie 2026, Python 3.10.11; ieșirile complete sunt în `model/rezultate.txt`.

**Organizare:** 5 min. []{.pace dur=5}
:::

---

# Un loc în plus

**Doi la rând:** este ales cel mai vechi prioritar; după doi prioritari admiși la rând, cel mai vechi obișnuit; dacă lipsește, cel mai vechi tichet. **R6 (depășire):** un tichet este depășit la admiterea unuia mai nou. **R3 (sosire):** când așteaptă N tichete, sosirea este refuzată.

| | **S3 (doi obișnuiți), N = 3** | Tichetul admis | Depășiri o1 | Depășiri o2 |
|:--|:-------------------------------|:------------------|:-----------|:-----------|
| 1 | sosesc o1, o2, p3 | — | 0 | 0 |
| 2 | `admite()` | ? | ? | ? |
| 3 | sosește p4; `admite()` | ? | ? | ? |
| 4 | sosește p5; `admite()` | ? | ? | ? |
| 5 | `admite()` | ? | ? | ? |

În chat, la semnal: **este S3 un contraexemplu pentru A3 (așteptare limitată: cel mult două depășiri)? De ce nu a fost găsit cu N = 2? Cum ați repara regula?**

::: notes
Un coleg dictează câte un pas, completați tabelul pe ecranul partajat, iar un coleg numit verifică regula. 2: p3; o1 = 1, o2 = 1. 3: p4; 2, 2. 4: doi prioritari la rând, deci o1; o2 nu este depășit de o1 (o1 a sosit înainte): o2 = 2; p5 așteaptă. 5: p5; o2 = 3. A3 este infirmată: o2 nu așteaptă la nesfârșit (este admis imediat după), dar a trecut de limita de două depășiri. Cu N = 2, cei doi obișnuiți ar umple coada și niciun prioritar nu ar mai putea sosi (R3): contraexemplul are nevoie de trei locuri. Regula numără prioritarii la rând, nu depășirile unui tichet: după o1, numărătoarea repornește și îl ignoră pe o2. Exploratorul găsește același contraexemplu la N = 3, 142 de stări. Reparații propuse: un obișnuit după un singur prioritar (pe S3 merge, iar explorarea stabilește A3 pentru ea cu N = 2 și N = 3; cu trei obișnuiți și N = 4 apare un contraexemplu: aceeași lecție, cu un loc în plus); numărarea depășirilor fiecărui tichet (este de ajuns). Rețineți a doua: este varianta L de pe slide-ul următor.

**Organizare:** 10 min: 5 individual și în chat, 5 în ștafetă; ajungem la minutul 34. []{.pace dur=10}
:::

---

# Unde stă limita?

**A3 (așteptare limitată):** niciun tichet nu este depășit de mai mult de două ori. **R6 (depășire):** un tichet este depășit când este admis unul sosit după el.

- **Varianta E (fiecare regulă):** regula primește coada, cu depășirile, și răspunde singură de A3.
- **Varianta L (limita în registru):** registrul admite cel mai vechi tichet dacă a fost depășit de două ori; altfel întreabă regula.

Individual (răspunsul la 1, în chat), apoi în ștafetă:

1. Varianta L, cu „Prioritarii întâi” (cel mai vechi prioritar, altfel cel mai vechi tichet), pe scenariul S3 (doi obișnuiți), cu N = 3: o1, o2, p3; admitere; p4; admitere; p5; două admiteri. Este respectată A3?
2. **C1 (rezervați):** apare felul rezervat, cu regula „Rezervații întâi”. Ce verificați din nou în E și în L?
3. Explorarea stabilește A3 pentru L cu „Prioritarii întâi” și N = 2–5. Ce argument ar acoperi orice N și orice regulă?

::: notes
1: p3, p4, apoi o1 (depășit de două ori), apoi o2 (depășit de două ori, acum cel mai vechi), apoi rămâne p5; A3 este respectată. 2: în E, A3 trebuie verificată la fiecare regulă nouă; în L, o dată, la registru, iar regula nouă nu o poate încălca. 3: un tichet care îl depășește pe cel mai nou dintre două tichete îl depășește și pe cel mai vechi; deci cel mai vechi are cel puțin atâtea depășiri câte are oricare altul. Când el ajunge la două, este admis, iar admiterea lui nu depășește pe nimeni. Cât timp el are cel mult una, toate au cel mult una, iar o admitere adaugă cel mult una fiecăruia. Niciun tichet nu trece de două, pentru orice N și orice regulă care întoarce un tichet care așteaptă; argumentul acoperă și fixarea altei reguli între două admiteri. Este argumentul de invariant din cursul 6, a treia cale de la cursul 9: adevărat la început, păstrat de fiecare eveniment. Explorarea l-a sugerat; argumentul l-a stabilit. Costul lui L: regula „Prioritarii întâi” nu mai este respectată întotdeauna; este o întrebare de validare, pentru beneficiar.

**Sursă:** `python explorare.py limita N`: 13, 38, 94, 213 stări pentru N = 2–5; 2 decembrie 2026.

**Organizare:** 10 min: 4 individual și în chat (răspunsul la 1), 6 în ștafetă. []{.pace dur=10}
:::

---

# Ce trece prin interfață?

**Varianta L (limita în registru):** registrul admite cel mai vechi tichet dacă a fost depășit de două ori; altfel întreabă regula de alegere, prin `alege(…)`. **R5 (regula de alegere):** regula se schimbă de la o perioadă la alta, fără să se schimbe sosirea și admiterea; regulile de azi sunt „În ordinea sosirii” și „Prioritarii întâi”. **A1 (admis o dată):** un tichet este admis cel mult o dată; registrul îl scoate din coadă.

În ștafetă, câte un coleg la fiecare întrebare, înainte de a desena; obiecțiile, în chat:

- După cursul 10: de ce o interfață, și nu o condiție în registru? Ce fapt din R5 o justifică?
- Ce îi trebuie unei reguli ca să aleagă: numerele, felurile, depășirile, registrul întreg?
- Ce întoarce `alege` și ce verifică registrul înainte de a admite tichetul?
- Operatorul fixează regula, de la server, prin `fixează regula(r)`. Cine cunoaște realizările?

::: notes
Interfața: R5 confirmă că regulile se tot schimbă, de la o perioadă la alta, iar sosirea și admiterea rămân; dacă regulile noi trebuie adăugate, de altcineva sau des, fără să schimbăm registrul, interfața este justificată. Enunțul nu spune cine le scrie: întrebare pentru beneficiar. Cu două reguli fixe, scrise de noi, ar fi fost de ajuns o condiție. Unei reguli îi trebuie numerele și felurile tichetelor care așteaptă, în ordinea sosirii. Nu îi trebuie depășirile: limita este a registrului. Registrul întreg ar permite unei reguli să scoată sau să adauge tichete. `alege` întoarce numărul unui tichet dintre cele primite; registrul verifică acest lucru, altfel ar putea admite un tichet care nu așteaptă. Aici A1 (admis o dată) și A2 (admitere permisă) încetează să fie evidente: depind de ce întoarce o realizare. Realizările le cunoaște serverul, de unde operatorul fixează regula (R5); registrul cunoaște numai interfața.

**Organizare:** 6 min; ajungem la minutul 50. []{.pace dur=6}
:::

---

# Atelier: diagrama de clase cu interfață {.transition}

**50–95 min · Individual: de mână, în Mermaid sau cu un asistent AI; verificare pe ecran partajat**

Ce poate fi stricat de o realizare scrisă de altcineva?

::: notes
Desenăm varianta L. Fiecare student alege cum lucrează; scopul este o diagramă corectă la sfârșitul atelierului, verificată față de enunț. Nu predăm, nu încărcăm și nu notăm diagramele; textul Mermaid trimis în chat nu se colectează.

**Organizare:** minutul 50 din 100; interval 50–95 (45 min): sarcina și lucrul individual 16, autoverificare 4, verificarea în plen 10, schimbările pe diagramă 7, referința 8. []{.pace at=50}
:::

---

# Diagrama registrului cozii

**Individual:** construiți diagrama de clase cu interfață a variantei L: o desenați **de mână**, o scrieți **în Mermaid** (`classDiagram`) sau o generați **cu un asistent AI**, din enunț și specificație, și o revizuiți punct cu punct.

**Reguli:** R2 (tichet): un tichet are un număr, în ordinea sosirii, și un fel. R3 (sosire): `sosește(fel)`, de la serviciul de conectare, întoarce un număr sau `refuz`. R4 (admitere): `admite()`, de la server, întoarce numărul tichetului admis sau `refuz`. R5 (regula de alegere): regulile de azi sunt „În ordinea sosirii” și „Prioritarii întâi”; operatorul fixează regula de la server, prin `fixează regula(r)`. R6 (depășire): un tichet este depășit când este admis unul sosit după el. A3 (așteptare limitată): un tichet este depășit de cel mult două ori. **Varianta L:** dacă cel mai vechi tichet a fost depășit de două ori, registrul îl admite; altfel întreabă regula.

**Notația:** «interface», realizare, „folosește”, „fixează”; contractul ca notă. **Cine termină** urmărește C1 (rezervați) și C2 (după oră).

[Enunțul](https://github.com/traiansf/traiansf.github.io/blob/main/class/amss-2026/lab/scenarios/05-validare/scenario.md) · [Specificația diagramei de clase cu interfață](https://github.com/traiansf/traiansf.github.io/blob/main/class/amss-2026/lab/diagrame/clase-interfata.md)

::: notes
Arătați unde sunt, în specificație, tabelul elementelor, notația Mermaid, lista de verificare, exemplul livrărilor și promptul; nu le parcurgeți. În schița de la cursul 10, săgeata continuă însemna „folosește”, iar cea punctată, „realizează”; în UML amândouă sunt punctate și se deosebesc prin vârf: deschis la folosire, triunghi gol la realizare. Cine folosește un asistent AI îi dă enunțul și specificația, nu discuția noastră; îi dă și varianta L, de pe slide: enunțul nu o conține. Asistentul AI tinde să declare singur fiecare punct al listei îndeplinit (în toate cele cinci rulări păstrate, vezi ghidul): cereți elementul din diagramă, nu declarația. Pe Teams nu puteți trece printre bănci: cereți întrebările în chat și răspundeți la ele în plen („cine cunoaște realizările?”, „ce primește `alege`?”, „unde sunt depășirile?”). Cereți dinainte unui voluntar și unui coleg numit să se pregătească pentru verificare.

**Organizare:** 16 min: explicarea sarcinii 2, lucru individual 14. Puneți în chat linkurile enunțului și specificației. []{.pace dur=16}
:::

---

# Lista de verificare

1. **Variația:** singura interfață corespunde variației din R5 (regula de alegere).
2. **Realizările** sunt „În ordinea sosirii” și „Prioritarii întâi”, cu săgeți spre interfață.
3. **Folosirea:** registrul depinde de interfață, nu de realizări; este desenat cine fixează realizarea.
4. **Ce trece prin interfață:** `alege` primește, despre tichetele care așteaptă, numai ce îi trebuie pentru decizie și întoarce numărul unuia dintre ele.
5. **Regula stabilă,** aici proprietatea A3 (așteptare limitată), este la registru; nicio realizare nu o poate încălca.
6. **Contractul** lui `alege` este scris: `pre:`, `post:`, inclusiv ce nu modifică.
7. **Datele:** depășirile sunt ținute acolo unde se aplică limita; numărul și felul sunt ale tichetului.
8. **Schimbările** C1 (rezervați) și C2 (după oră): se vede ce se adaugă și ce se schimbă.

Individual: verificați-vă diagrama; pentru fiecare punct, găsiți în enunț regula, proprietatea sau schimbarea care îl susține. Întrebările, în chat.

::: notes
Este lista generală din specificație, aplicată enunțului. Punctele 4 și 5 sunt cele mai puternice: presupuneți o realizare scrisă greșit, care întoarce mereu ultimul tichet sosit; A3 rămâne respectată? Dar una care întoarce un număr inexistent?

**Organizare:** 4 min, autoverificare individuală; ajungem la minutul 70. []{.pace dur=4}
:::

---

# Verificare în plen: diagrama unui coleg

Un voluntar își partajează ecranul sau trimite textul Mermaid în chat. Un coleg numit verifică punctele de mai jos; ceilalți urmăresc restul listei. Fiecare observație numește punctul și regula din enunț.

- **Punctul 3:** ce se schimbă în registru când apare a treia regulă? R5 (regula de alegere): regula se schimbă de la o perioadă la alta.
- **Punctul 4:** ce primește `alege`? Ce altceva ar putea face o realizare cu ce primește?
- **Punctul 5:** A3 (așteptare limitată): niciun tichet nu este depășit de mai mult de două ori. O realizare întoarce mereu **ultimul** tichet sosit: este respectată A3?
- **Punctul 7:** cine actualizează depășirile la o admitere? R6 (depășire): un tichet este depășit când este admis unul sosit după el.

Decidem în plen ce corectăm; o diagramă corectă este la fel de utilă ca una cu greșeli.

::: notes
Punctul 3: nimic, dacă registrul depinde numai de interfață. Punctul 4: cu registrul întreg, o realizare poate scoate tichete; cu numerele și felurile, primite ca valori, poate numai să aleagă. Punctul 5: cu limita în registru, da: ultimul sosit îi depășește pe toți, dar cel mai vechi este admis când ajunge la două depășiri. Cu limita în fiecare realizare, nu. Punctul 7: registrul, la admitere, pentru tichetele sosite înaintea celui admis. Dacă diagrama este corectă, confirmați-o punct cu punct și luați un al doilea voluntar, cu alt mod de lucru. Cine a folosit un asistent AI spune ce a corectat și ce a fost afirmat fără verificare.

**Organizare:** 10 min: unul sau doi voluntari; ajungem la minutul 80. []{.pace dur=10}
:::

---

# Schimbările, pe diagramă

**C1 (rezervați):** apare felul **rezervat** și regula „Rezervații întâi”: este ales cel mai vechi tichet rezervat; dacă nu așteaptă niciunul, se alege ca la „Prioritarii întâi”. **C2 (după oră):** o regulă nouă alege și după ora la care a fost dat tichetul. **A3 (așteptare limitată):** niciun tichet nu este depășit de mai mult de două ori.

Trimiteți în chat ce se **adaugă**, ce se **schimbă** pe diagramă și ce realizări **recitiți**:

| | Adăugat | Schimbat | Realizări de recitit |
|:---------------------|:------------------|:------------------|:------------------|
| C1 (rezervați) | ? | ? | ? |
| C2 (după oră) | ? | ? | ? |

**Pentru care dintre ele a fost făcută interfața? Ce i-ați răspunde unui coleg care propune să treacă prin interfață tot registrul, „ca interfața să nu se mai schimbe niciodată”?**

::: notes
C1: adăugat, realizarea „Rezervații întâi” și valoarea „rezervat” a felului; schimbat, serverul, de la care operatorul fixează regula, și serviciul de conectare, care dă tichete rezervate; registrul și semnătura lui `alege`, nu. Dar prin interfață trece o valoare nouă a felului, deci recitim cele două realizări existente: ce face „Prioritarii întâi” cu un fel pe care nu îl cunoaște? C2: adăugat, realizarea; schimbat, tichetul (ora sosirii), registrul, care o înregistrează la sosire, și contractul interfeței (ce primește `alege`); realizările existente ignoră ora, dar toate primesc altceva. A3 nu se reverifică la niciuna: argumentul nu depinde de regulă. Interfața a fost făcută pentru C1. Coleg: interfața nu s-ar mai schimba, dar orice realizare ar putea încălca A1 și A3; flexibilitatea costă verificarea fiecărei realizări. Cine nu a terminat diagrama o corectează acum.

**Organizare:** 7 min: 4 individual și în chat, 3 în ștafetă; ajungem la minutul 87. []{.pace dur=7}
:::

---

# Diagrama de referință

```mermaid
%%{init: {"theme":"base","class":{"hideEmptyMembersBox":true},"themeVariables":{"primaryColor":"#F3F7F8","primaryTextColor":"#0A2145","primaryBorderColor":"#087373","lineColor":"#087373","fontFamily":"Arial","fontSize":"18px"},"themeCSS":"path.dashed-line, path.relation.dashed-line, .edge-pattern-dashed {stroke-dasharray: 3 3 !important;}"}}%%
classDiagram
    direction LR
    class Conectare["Serviciu de conectare"]
    class Server["Server"]
    class Registru["Registrul cozii"] {
        depășiri, pe număr
        sosește(fel) număr|refuz
        admite() număr|refuz
        fixează regula(r)
    }
    class Tichet {
        număr
        fel
    }
    class Regula["Regulă de alegere"] {
        <<interface>>
        alege(numere și feluri) număr
    }
    class Sosire["În ordinea sosirii"]
    class Prioritari["Prioritarii întâi"]
    Conectare ..> Registru : apelează
    Server ..> Registru : apelează
    Server ..> Sosire : fixează
    Server ..> Prioritari : fixează
    Registru "1" -- "0..N" Tichet : ține în așteptare
    Registru ..> Regula : folosește
    Regula <|.. Sosire
    Regula <|.. Prioritari
```

**`alege`:** pre: listă nevidă, în ordinea sosirii; post: un număr din listă; lista rămâne neschimbată. **`admite()`:** succes: așteaptă cel puțin un tichet; post: cel mai vechi tichet, dacă a fost depășit de două ori, altfel cel ales; iese din coadă; tichetele mai vechi: depășiri\ +\ 1; refuz: fără modificări. **inv:** depășiri ≤ 2. Depășirile nu trec prin interfață.

::: notes
Comparăm diagrama corectată în plen cu referința, punct cu punct; colegii trimit în chat numărul punctului la care diagrama lor diferă. Pe slide, contractele sunt sub diagramă, ca să fie lizibile; în referința laboratorului sunt note legate de clase, cum cere specificația. Structura este șablonul de proiectare Strategie de la cursul 10, cu realizarea fixată o dată și păstrată de registru. Variante acceptabile: o componentă separată, „Studio”, care fixează regula; depășirile ca atribut al tichetului, dacă prin interfață trec numai copii cu număr și fel; `alege(tichete)`, cu o săgeată „folosește” de la interfață la Tichet, ca în exemplul livrărilor din specificație, dacă Tichet are numai număr și fel; relația de folosire desenată ca relație cu cardinalitatea 1. Dacă `alege` întoarce un număr care nu este în listă, contractul ei este încălcat; registrul poate verifica numărul primit, dar enunțul nu spune ce face registrul atunci. „Doi la rând” ca a treia realizare este acceptabilă numai dacă autorul arată de unde știe regula câți prioritari au fost admiși la rând: cu `alege(numere și feluri)` nu are de unde. Neacceptabile: registrul care depinde de realizări, limita în realizări, `alege(registru)`, tichete cu depășiri date realizărilor spre modificare, săgeata realizării inversată, interfețe pentru tichet sau pentru server. Varianta E, cu limita în fiecare regulă, este o proiectare posibilă, dar nu cea cerută; costul ei este reverificarea la fiecare regulă nouă. Justificarea completă este în referința laboratorului.

**Organizare:** 8 min; ajungem la minutul 95. []{.pace dur=8}
:::

---

# Ce putem explica acum?

Dați câte un exemplu din discuția voastră pentru fiecare întrebare:

- Ce a arătat scenariul S2 (un obișnuit) și ce a arătat explorarea cu N = 2?
- De ce a fost nevoie de un argument pentru varianta L (limita în registru), deși explorarea stabilise A3 (așteptare limitată) pentru N = 2–5?
- Ce variație a justificat interfața și ce nu trece prin ea?
- Ce greșeli a arătat lista de verificare, deși randarea nu le-a semnalat?
- Ce întrebări au rămas pentru beneficiar? De ce sunt de validare, nu de verificare?

**Repere:** un contraexemplu se verifică pas cu pas; o explorare stabilește proprietatea pentru modelul explorat; regula stabilă stă unde nicio realizare nu o poate încălca; interfața se plătește, deci cere o variație confirmată.

::: notes
Cereți două sau trei exemple scurte, în ștafetă, cu un coleg numit primul. O explicație bună numește proprietatea, modelul și ce rămâne în afara lui. Întrebări de validare rămase: este acceptabil ca „Prioritarii întâi” să nu fie respectată întotdeauna în varianta L? Ce face registrul când o realizare întoarce un număr greșit? Cine scrie regulile noi? Nu cereți predări, susțineri individuale sau un număr de defecte. Laboratorul 6 este deschis, pentru proiect: cine are în proiect o interfață poate pune aceleași întrebări.

**Organizare:** 5 min; încheiere la minutul 100. []{.pace dur=5}
:::
