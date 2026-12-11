---
title: "AMSS 2026/2027 — Cursul 11: Evoluția unui sistem existent"
author: "Traian-Florin Șerbănuță"
lang: ro-RO
operation-names: [adaugă, "stabilește prețul", etichetă, total, "preț curent", "preț de referință", "scor nou"]
---

# Sistemul există deja {.transition}

Am analizat schimbări de cerințe și costurile lor. Ce se adaugă când sistemul este deja folosit, are date, iar deciziile lui nu sunt documentate?

::: notes
În cursul 10 am analizat schimbările pe un cod cunoscut. Azi reconstruim întâi deciziile unui sistem existent. Reluăm dependențele din cursul 5, contractele și invarianții din cursul 6, limitele verificării din cursul 9 și alegerea interfeței din cursul 10. Ca la Laboratorul 5, un contraexemplu poate infirma o variantă care trece scenariile inițiale; aici se adaugă compatibilitatea cu apelanții și datele existente.

**Organizare:** minutul 0 din 100; interval 0–16 (16 min), inclusiv coperta, citatul, întrebarea deschisă, problema și conceptele. 28 de slide-uri cu copertă, dintre care unul pentru studiu individual (transferul de la sfârșit); planul se încheie la minutul 96, cu 4 minute de rezervă. []{.pace at=0 of=100}
:::

---

# Citatul zilei

> „Refactorizarea este o tehnică disciplinată de restructurare a unui cod existent, care îi schimbă structura internă fără a-i schimba comportamentul extern.”
>
> Original: “Refactoring is a disciplined technique for restructuring an existing body of code, altering its internal structure without changing its external behavior.”

— **Martin Fowler**

[Sursa: Refactoring — definiția autorului, refactoring.com](https://refactoring.com/)

::: notes
Citatul desparte două lucruri pe care le amestecăm ușor: restructurarea, care păstrează comportamentul, și schimbarea comportamentului, cerută de o cerință nouă. Azi avem nevoie de amândouă, pe rând: întâi stabilim ce comportament păstrăm și cum verificăm că l-am păstrat; apoi schimbăm un singur lucru, cel cerut. „Disciplinată” înseamnă pași mici, fiecare verificat: pagina continuă cu „o serie de transformări mici care păstrează comportamentul”.

**Sursă:** site-ul autorului, definiția de la începutul paginii; verificată la 8 decembrie 2026. Vezi `docs/quotations.md`.
:::

---

# „Nu l-am scris eu”

Gândiți-vă la un program primit de la altcineva, pe care a trebuit să îl schimbați: proiectul unei echipe, tema unui coleg, un mod pentru un joc, un script găsit pe internet.

- Ce ați vrut să știți despre el înainte să îl schimbați? De unde ați aflat?
- V-a tentat să îl rescrieți de la zero? Ce ați fi pierdut?

**Ce a mers la fel după schimbarea voastră și cum ați știut?**

::: notes
Nu căutăm un singur răspuns corect. Surse pe care le vor numi: codul, rularea, autorul, istoricul din Git, fișierele de date. La rescriere se pierd comportamentele pe care nu le-a scris nimeni (cazurile tratate pe parcurs, formatul pe care se bazează altcineva) și legătura cu datele existente. Reținem exemplele în care ceva care mergea a încetat să meargă după „o schimbare mică”: este comportamentul de păstrat, de care ne ocupăm azi.

**Organizare:** 5 min: întrebare către clasă; notăm câteva exemple. []{.pace dur=5}
:::

---

# Reducerile de iarnă

Un magazin online de componente își pregătește reducerile de iarnă, care încep la 12 decembrie. **Catalogul** lui ține prețurile și scrie eticheta fiecărui produs.

**Proprietarul descrie tastatura K7 astfel:** din septembrie a costat 400 lei; de la 1 decembrie, 500 lei; de la 12 decembrie va costa 360 lei.

**Zilele, ca numere:** ziua 1 este 1 noiembrie, ziua 31 este 1 decembrie, ziua 42 este 12 decembrie. Un program real ar păstra data; cu numere, distanța dintre zile este o scădere.

Eticheta pe care o va scrie catalogul la 12 decembrie:

> `Tastatură K7: 360 lei (redus de la 500 lei, -28%)`

**Regula pentru anunțurile de reducere** (din legislația UE, simplificată): „redus de la” arată cel mai mic preț practicat în cele 30 de zile dinaintea reducerii, iar procentul se calculează față de acest preț.

Individual, apoi discutăm: **respectă eticheta regula? Ce ar trebui să scrie? Ce ar trebui să știe catalogul ca să poată scrie asta?** *(Exemplu didactic.)*

::: notes
Calculul este corect față de prețul înlocuit, 500 lei, dar nu respectă regula. Fereastra zilei 42 este 12–41: după relatarea proprietarului, 400 lei în zilele 12–30 și 500 lei în zilele 31–41, deci eticheta corectă este „redus de la 400 lei, -10%”. O scumpire chiar înaintea reducerii este exact ce vizează regula (legătura cu Black Friday). Ca să scrie eticheta, catalogul trebuie să știe prețurile aplicate în toată fereastra, cu zilele lor; verificăm în etapa următoare ce a fost înregistrat.

Zilele ca numere sunt o alegere a exemplului: fereastra devine o scădere, fără aritmetică de calendar. Un program real păstrează data (`datetime.date`), iar diferența a două date dă același număr (de la 1 la 12 decembrie, 11 zile, ca 42 − 31). Zilele dinaintea lui 1 noiembrie au numere zero sau negative (programele pun primul preț, din septembrie, în ziua −60).

Regula simplifică articolul 6a al Directivei 98/6/CE: exact 30 de zile, fără excepții și fără reduceri progresive. [Textul consolidat, articolul 6a](https://eur-lex.europa.eu/legal-content/RO/TXT/?uri=celex%3A01998L0006-20220528), verificat la 10 decembrie 2026.

**Organizare:** 5 min: 2 individual, 3 discuție. []{.pace dur=5}
:::

---

# Evoluția unui sistem existent

Catalogul este un **sistem existent**: este folosit, are date, dar deciziile lui de proiectare nu sunt documentate.

Întrebările de azi:

1. **Ce face sistemul azi?** Îi reconstruim regulile din cod, din date și din comportamentul observat.
2. **Ce trebuie să rămână la fel?** Convenim cu proprietarul **comportamentul de păstrat** și scriem **scenarii de păstrare**: aceleași intrări și rezultate înainte și după schimbare.
3. **Modificare locală sau revizuire?** O **modificare locală** păstrează deciziile principale existente. O **revizuire** schimbă o **decizie anterioară** și tot ce depinde de ea.
4. **Ce facem cu datele care există deja?** Ce nu a fost înregistrat nu poate fi inventat.

Exemplul este de dimensiuni reduse: un program de câteva zeci de rânduri, un singur magazin, fără plăți și fără stocuri.

::: notes
Ordinea întrebărilor este ordinea de lucru. Pornim de la cerința nouă și investigăm sistemul existent pentru a afla ce decizii și dependențe trebuie revizuite. O modificare locală (în engleză, patch) nu este o soluție greșită: multe cerințe încap în deciziile existente, iar atunci ea este soluția potrivită. „Revizuire” are sensul din proiectele voastre: când o cerință arată că o decizie nu mai ține, revizuim decizia de la care pornește problema și lucrurile care depind de ea. Ce păstrăm hotărâm cu proprietarul: codul arată ce face sistemul, nu ce trebuie să facă, iar un defect observat nu devine cerință. Întrebarea 4 privește în mod specific migrarea: datele existente au fost scrise după regulile vechi.

**Organizare:** 4 min; ajungem la minutul 16. []{.pace dur=4}
:::

---

# Ce face sistemul azi? {.transition}

Nu există documentație. Avem codul, datele și etichetele.

::: notes
Reconstruim regulile din trei surse și le scriem în forma din cursurile anterioare, R1–R3, ca să putem spune apoi exact ce schimbă cerința nouă și ce trebuie să rămână la fel.

**Organizare:** minutul 16 din 100; interval 16–38 (22 min): codul 6, datele și etichetele 6, regulile și cerința nouă 4, ce rămâne la fel 6. []{.pace at=16}
:::

---

# Ce spune codul

```python
def adauga(cod, nume, pret):
    produse[cod] = {'nume': nume, 'pret': pret, 'pret_vechi': None}
def stabileste_pretul(cod, pret):
    p = produse[cod]
    p['pret_vechi'] = p['pret']
    p['pret'] = pret
def eticheta(cod):
    p = produse[cod]
    pret, vechi = p['pret'], p['pret_vechi']
    if vechi is not None and pret < vechi:
        procent = round(100 * (vechi - pret) / vechi)
        return f"{p['nume']}: {pret} lei (redus de la {vechi} lei, -{procent}%)"
    return f"{p['nume']}: {pret} lei"
```

Precondiții: `adaugă` primește codul unui produs nou; celelalte operații, codul unui produs din catalog. Prețurile sunt numere întregi pozitive, diferite de cele înlocuite.

**Scrieți regulile în propoziții. Ce se pierde la două schimbări de preț succesive?**

::: notes
Apelurile sunt secvențiale (precondiție din enunț). Exemplu didactic. Ajutați cu întrebări: ce arată eticheta? Când anunță o reducere? Ce ține minte catalogul despre prețuri? Eticheta arată întotdeauna prețul curent. Anunță o reducere numai dacă prețul curent este mai mic decât prețul vechi; arată atunci prețul vechi și procentul, rotunjit la întreg. Catalogul ține minte două prețuri: cel curent și cel pe care l-a înlocuit. Uită tot ce a fost înainte: la al treilea preț, primul se pierde. Nu ține minte când a fost stabilit un preț: codul nu are nicio zi. Cereți propoziții, nu parafraza codului rând cu rând: „la un preț nou, prețul înlocuit devine prețul vechi”. `produse` este un dicționar al catalogului, salvat într-un fișier JSON.

**Sursă:** `curs/scenarios/11-preturi/model/catalog.py`.

**Organizare:** 6 min: 2 individual, 4 discuție. []{.pace dur=6}
:::

---

# Ce spun datele și etichetele

**Din cod:** prețul înlocuit devine `pret_vechi`; reducerea se anunță numai dacă `pret` este mai mic decât `pret_vechi`.

| cod | pret | pret_vechi | Eticheta de azi |
|:---|-----:|-----------:|:----------------------------------------------------------------|
| K7 | 500 | 400 | `Tastatură K7: 500 lei` |
| M2 | 120 | — | `Mouse M2: 120 lei` |
| V5 | 2400 | 2600 | `Placă video V5: 2400 lei (redus de la 2600 lei, -8%)` |

**Coșul,** într-un alt fișier al aceluiași program:

```python
def total(coduri):
    return sum(catalog.produse[cod]['pret'] for cod in coduri)
```

Individual, apoi discutăm: **cine mai citește prețul? Ce nu aflați din aceste surse?**

::: notes
Întrebați ce s-a întâmplat cu prețul lui K7. A crescut: prețul vechi, 400 lei, este mai mic decât cel curent, iar eticheta nu anunță nimic. Prețul vechi se păstrează deci și la o scumpire. M2 nu a primit niciodată alt preț. V5 a fost redusă. În plus față de cod: coșul citește câmpul `pret` direct din datele catalogului, fără o operație a catalogului; depinde de reprezentare (cursurile 5 și 10). Ce nu putem afla: când a fost stabilit fiecare preț, ce prețuri au fost înaintea celui vechi, dacă mai citește cineva fișierul (site-ul? un raport?) și de ce a ales autorul un singur preț vechi. Pentru ultimele două întrebăm proprietarul; primele două nu au fost înregistrate nicăieri în sistem.

**Sursă:** `model/produse.json`, `model/cos.py`; etichetele sunt din rularea `model/scenarii.py`, 8 decembrie 2026, păstrată în `rezultate.txt`.

**Organizare:** 6 min: 2 individual, 4 discuție. []{.pace dur=6}
:::

---

# Regulile reconstruite și cerința nouă

| Regulă | Conținut |
|:---------------|:--------------------------------------------------------------|
| R1 (preț curent) | Fiecare produs are un preț curent. Eticheta îl arată întotdeauna, iar coșul adună prețurile curente. |
| R2 (preț vechi) | La un preț nou, prețul înlocuit devine prețul vechi al produsului, iar prețul vechi de dinainte se pierde. |
| R3 (reducere) | Eticheta anunță o reducere numai dacă prețul curent este mai mic decât prețul vechi: arată prețul vechi și procentul față de el. |

**C1 (preț de referință):** pentru prețul curent aplicat din ziua **z**, referința este minimul prețurilor aplicate în zilele **z − 30, …, z − 1**. Eticheta anunță reducerea numai sub referință și arată referința și procentul față de ea. Fereastra rămâne aceeași la citirile ulterioare. Considerăm cel mult un preț nou pe zi.

**Ce regulă schimbă C1? Ce decizie despre date trebuie revizuită?**

::: notes
R1–R3 nu le-a scris nimeni: le-am reconstruit și le-am verificat pe date și pe etichete. În spatele lor stau trei decizii anterioare: prețul este un câmp suprascris; se păstrează un singur preț vechi; timpul nu este înregistrat. C1 schimbă comportamentul din R3: eticheta compară cu prețul de referință, nu cu prețul vechi. R1 rămâne. R2 descrie o decizie de reprezentare de revizuit, nu o cerință de a pierde în continuare date. Catalogului îi lipsesc zilele și prețurile mai vechi decât prețul vechi: exact informația pe care R2 o aruncă. Proprietarul a pomenit și o a doua dorință, pe care nu a cerut-o: prețuri programate dinainte (C2); o folosim mai târziu, ca verificare. C1 este regula de pe slide-ul „Reducerile de iarnă”, scrisă precis: fereastra se fixează după ziua din care se aplică prețul curent.

**Organizare:** 4 min. []{.pace dur=4}
:::

---

# Ce trebuie să rămână la fel?

**C1 (preț de referință):** pentru un preț nou din z, comparăm cu minimul prețurilor din zilele z − 30, …, z − 1. Primul preț este din septembrie; citim eticheta în ziua 42.

| Scenariu | Prețuri (lei) | Eticheta sistemului existent |
|:----------------------------|:-------------------------|:----------------------------------------|
| S1 (un singur preț) | 120 | `120 lei` |
| S2 (scumpire) | 300; din ziua 20: 320 | `320 lei` |
| S3 (reducere) | 500; din ziua 42: 400 | `400 lei (redus de la 500 lei, -20%)` |
| S4 (scumpire, apoi reducere) | 400; din ziua 31: 500; din ziua 42: 360 | `360 lei (redus de la 500 lei, -28%)` |

**Ce etichete păstrăm? Corectați S4.** Coșul adună prețurile curente: **construiți un scenariu cu produsele din S4 și S1, cu totalul în zilele 40 și 42.**

::: notes
Ziua 1 este 1 noiembrie, deci S4 este povestea lui K7. S1–S3 rămân la fel: sunt **scenariile de păstrare** (S2: referința 300 lei, prețul curent mai mare; S3: 500 lei în toată fereastra). S4 este schimbarea intenționată: în zilele 12–41 s-au aplicat 400 și 500 lei, deci `360 lei (redus de la 400 lei, -10%)`. Scenariile de păstrare se scriu acum, înaintea schimbării, și se rulează după fiecare pas; forma etichetei („lei”, „redus de la”, procentul întreg) și totalul coșului sunt și ele comportament de păstrat.

Coșul (produsul din S4 este K7, cel din S1 este M2): 620 lei în ziua 40, 480 lei în ziua 42; este S8 (coș actualizat) din enunț. Scenariile verifică comportamentul convenit, nu echivalența pe toate intrările; S3 presupune istoric complet.

**Sursă:** `model/scenarii.py`, rulat la 8 decembrie 2026 și reluat la 11 decembrie 2026, Python 3.12.3, cu aceeași ieșire; `rezultate.txt`.

**Organizare:** 6 min: 3 individual, 3 discuție; ajungem la minutul 38. []{.pace dur=6}
:::

---

# Modificare locală sau revizuire? {.transition}

Cerința nouă încape în deciziile existente?

::: notes
Două variante pentru C1: o modificare locală (V1), care păstrează deciziile existente și adaugă câmpuri, și o revizuire (V2), care schimbă decizia despre preț. Le judecăm cu scenariile, apoi cu datele existente; la sfârșit ordonăm pașii schimbării.

**Organizare:** minutul 38 din 100; interval 38–74 (36 min): V1 9, V2 6, comparația 6, datele existente 5, prețul de referință după migrare 5, pașii 3, dependențele lor 2. []{.pace at=38}
:::

---

# V1 (câmp în plus)

**C1 (preț de referință)** cere cel mai mic preț aplicat în cele 30 de zile dinaintea zilei din care se aplică prețul curent.

Păstrăm deciziile existente și adăugăm două câmpuri, inițial `None`: cel mai mic preț înlocuit și ziua înlocuirii. Eticheta compară `pret` cu `pret_minim`.

```python
def stabileste_pretul(cod, pret, azi):
    p = produse[cod]
    expirat = p['ziua_minim'] is None or azi - p['ziua_minim'] >= 30
    if expirat or p['pret'] < p['pret_minim']:
        p['pret_minim'], p['ziua_minim'] = p['pret'], azi
    p['pret_vechi'], p['pret'] = p['pret'], pret
```

**Vi se pare că V1 respectă C1? Pe ce scenariu ați verifica?**

. . .

**S5 (trei prețuri):** 300 lei; din ziua 10, 400 lei; din ziua 20, 450 lei; din ziua 42, 360 lei.

Individual, apoi discutăm: **urmăriți câmpurile: ce scrie eticheta în ziua 42 și ce cere C1?**

::: notes
V1 pare plauzibilă: trece S1–S4 (în ele niciun minim nu iese din fereastră); S5 o infirmă. Exemplu didactic. Înaintea pauzei, cereți o părere, fără un răspuns corect. Îndoiala bună: ce se întâmplă când minimul expiră? Cine propune un scenariu cu mai multe prețuri a ajuns deja la S5.

Întrebați la final ce informație s-a pierdut. Urma pe S5: în ziua 10, `pret` 400 și minimul 300 (`ziua_minim` 10); în ziua 20, `pret` 450, minimul rămâne 300; în ziua 42 minimul a expirat (42 − 10 = 32) și îi ia locul prețul înlocuit acum, 450. Eticheta: `360 lei (redus de la 450 lei, -20%)`. C1 cere 400 lei (în zilele 12–41 s-au aplicat 400 și 450), deci -10%. V1 a uitat prețul de 400 lei. Un al doilea minim nu ajunge, un scenariu cu patru prețuri îl infirmă: cu un preț nou pe zi, minimul se recalculează din până la 30 de prețuri. Avem nevoie de informația din care se recalculează; în V2 alegem istoricul.

**Sursă:** `model/v1.py` și `model/scenarii.py` (ieșirea înregistrată, reluată la 11 decembrie 2026); urma câmpurilor este în `rezultate.txt`.

**Organizare:** 9 min: 2 pentru părerea despre cod, înaintea pauzei; 3 individual pe S5; 4 discuție. []{.pace dur=9}
:::

---

# V2 (istoric)

Revizuim o decizie anterioară: prețul nu mai este un câmp suprascris. Produsul are un **istoric** de **înregistrări de preț**, fiecare cu prețul și ziua din care se aplică.

| | Sistemul existent | V2 (istoric) |
|:----------------|:----------------|:------------------------------------------|
| `stabilește prețul` | suprascrie prețul | adaugă o înregistrare de preț |
| Prețul curent | un câmp | prețul aplicat azi, citit din istoric |
| Prețul de referință | — | minimul celor 30 de zile anterioare aplicării prețului curent |

**Scenariul S5 (trei prețuri):** 300 lei; din ziua 10, 400 lei; din ziua 20, 450 lei; din ziua 42, 360 lei. În zilele 12–41 s-au aplicat 400 și 450 lei: eticheta scrie „redus de la 400 lei, -10%”.

Coșul citește câmpul `pret`. **Ce schimbăm în afara catalogului? Formulați contractul operației `preț curent(cod, azi)`, prin care coșul cere prețul fără să cunoască istoricul.**

::: notes
Revizuim pierderea prețurilor și a zilelor, nu doar un câmp; păstrarea câmpului alături de istoric este altă proiectare posibilă (slide-ul următor). Contractul lui `preț curent`: precondiție — cod cunoscut, `azi` este ziua curentă, prețul aplicabil este cunoscut; postcondiție — întoarce acel preț, fără modificarea datelor. Nu întoarce istoricul: apelantul nu are nevoie de reprezentare (cursurile 6 și 10). Apelanții furnizează ziua, inclusiv cei ai lui `stabilește prețul`. Se schimbă și citirea și scrierea fișierului; V1 și V2 sunt modele în memorie. Nu presupunem că orice revizuire costă mai mult decât orice modificare locală.

**Sursă:** `model/v2.py` și `model/scenarii.py` (ieșirea înregistrată, reluată la 11 decembrie 2026); `rezultate.txt`.

**Organizare:** 6 min: 2 individual, 4 discuție. []{.pace dur=6}
:::

---

# Modificare locală sau revizuire: comparația

**C1 (preț de referință)** cere minimul prețurilor aplicate în cele 30 de zile anterioare prețului curent. În S5 (trei prețuri), fereastra conține 400 și 450 lei; prețul curent este 360 lei.

| | V1 (câmp în plus) | V2 (istoric) |
|:----------------------|:------------------------------|:------------------------------|
| Informația păstrată | minimul și ziua înlocuirii lui | istoricul prețurilor |
| S5 (trei prețuri) | -20%, greșit | -10%, cum cere C1 |

Un coleg propune **istoric plus câmpul `pret`**, ca să păstreze coșul neschimbat. **Respectă C1? Ce invariant nou trebuie să asigure și care este costul?**

**C2 (preț programat)** ar permite prețuri stabilite pentru viitor, dar nu este cerută. Schimbă această ipoteză decizia de azi?

::: notes
S5 infirmă V1; trecerea S1–S5 nu demonstrează singură corectitudinea lui V2 (cursul 9). Argumentul pentru V2: istoricul complet dă prețul din fiecare zi a ferestrei.

Propunerea colegului poate respecta C1. Invariantul: după fiecare operație, `pret` este egal cu prețul aplicabil azi din istoric; catalogul îl menține, inclusiv la încărcarea datelor. Câștig: coșul rămâne neschimbat deocamdată. Cost: două reprezentări de sincronizat, iar dependența coșului de un câmp rămâne. Rulările AI 02, 04 și 05 au această structură.

C2 rămâne o ipoteză (cursul 10): nu o implementăm pentru că ar fi posibilă. Dacă se confirmă, un preț viitor nu intră în coș înainte de termen, iar cu două reprezentări `pret` trebuie actualizat la sosirea zilei. C2 nu schimbă decizia: V2 poate reprezenta un preț viitor, iar varianta cu două reprezentări ar primi un cost în plus. O modificare locală ajunge când informația necesară există deja (de exemplu, pentru economia în lei), dar verificăm și responsabilitățile, dependențele și costurile.

**Organizare:** 6 min: 2 individual, 4 discuție. []{.pace dur=6}
:::

---

# Datele care există deja

**Migrarea are numai fișierul:** K7 are prețul curent 500 lei și prețul vechi 400 lei, fără zile. Proprietarul își amintește că K7 a costat 400 lei din septembrie și 500 lei din ziua 31, dar relatarea lui nu a fost verificată în alte surse. Azi este ziua 40; K7 va avea 360 lei din ziua 42. **C1 (preț de referință)** cere minimul zilelor 12–41.

| Varianta | Istoricul lui K7 | Eticheta din ziua 42 (minimul zilelor cunoscute) |
|:--------------------------|:------------------|:-----------------------------------|
| M1: numai prețul curent, din ziua 40 | (40, 500) | `360 lei (redus de la 500 lei, -28%)` |
| M2: și prețul vechi, cu o zi aleasă de noi | (10, 400), (40, 500) | `360 lei (redus de la 400 lei, -10%)` |

Individual, apoi discutăm: **construiți două istorii compatibile cu fișierul care cer etichete diferite. Ce putem afirma despre M1 și M2?**

::: notes
Două istorii compatibile cu fișierul: relatarea inițială (400 lei din septembrie, 500 lei din ziua 31) cere -10%; 380 lei până în ziua 24, 400 lei din ziua 25 și 500 lei din ziua 31 cere -5%. A doua nu este compatibilă cu relatarea inițială luată drept fapt complet: exercițiul privește ce putem deduce numai din fișier. Astfel, aceeași intrare a migrării poate ascunde rezultate corecte diferite.

M1 înregistrează corect observația din ziua 40; greșeala este tratarea istoricului parțial drept istoric complet când calculăm minimul. M2 inventează ziua 10 și presupune că nu lipsește niciun preț relevant. Alte surse pot completa datele, dar comenzile arată prețuri plătite doar în anumite momente, iar copiile de siguranță pot omite schimbări: verificăm acoperirea întregii ferestre, nu doar existența unor documente.

Ce facem fără istoric verificat discutăm pe slide-ul următor. Pe slide, etichetele omit numele produsului.

**Sursă:** `model/scenarii.py`, rulat la 8 decembrie 2026 și reluat la 11 decembrie 2026, Python 3.12.3, cu aceeași ieșire; `rezultate.txt`, secțiunea despre K7.

**Organizare:** 5 min: 2 individual, 3 discuție. []{.pace dur=5}
:::

---

# Prețul de referință după migrare

**C1 (preț de referință):** „redus de la” arată minimul prețurilor aplicate în cele 30 de zile dinaintea zilei din care se aplică prețul curent. Migrarea M1 începe istoricul fiecărui produs cu prețul curent, în ziua 40; zilele dinainte sunt necunoscute.

**Propunerea noastră:** dacă istoricul nu acoperă fiecare zi a ferestrei, prețul de referință este necunoscut, iar eticheta arată numai prețul curent.

| Produs, la migrare: preț curent; preț vechi | Preț nou | Eticheta |
|:--------------------------------------------------|:--------------------|:----------|
| K7: 500 lei; 400 lei | 360 lei, din ziua 42 | ? |
| V5: 2400 lei; 2600 lei (azi: „redus de la 2600 lei, -8%”) | niciunul | ? |
| Mouse M2: 120 lei; niciunul | 100 lei, din ziua 70 | ? |

Individual, apoi discutăm: **ce scrie fiecare etichetă? De ce nu luăm minimul zilelor cunoscute? Ce propunem proprietarului pentru reducerile de iarnă?**

::: notes
K7: din fereastra 12–41 cunoaștem numai zilele 40–41, deci referința este necunoscută: `360 lei`, cât timp prețul rămâne 360 lei. V5: nu știm din ce zi se aplică 2400 lei, deci nici fereastra: `2400 lei`, fără reducerea anunțată azi. Mouse-ul M2: fereastra 40–69 este acoperită (120 lei), deci `100 lei (redus de la 120 lei, -17%)`. Mouse-ul M2 nu a avut alt preț, dar fișierul nu spune de când este în catalog; dacă proprietarul confirmă că are peste 30 de zile, referința lui este 120 lei și mai devreme: o sursă ieftină care completează datele. După migrare nu anunțăm nicio reducere până nu avem 30 de zile de istoric: primul preț nou care poate face asta se aplică din ziua 70 (9 ianuarie).

Minimul zilelor cunoscute poate fi numai mai mare sau egal cu cel real: pentru K7 ar da -28%, față de minimul de 400 lei din relatarea proprietarului. Am anunța o reducere mai mare decât cea reală și am încălca regula prin omisiune, fără să știm.

Proprietarul hotărăște: amână anunțurile pentru produsele migrate până la ziua 70 sau recuperează istoricul din alte surse care acoperă fiecare zi a ferestrei. Pierderea etichetei lui V5 se convine explicit cu el. Discutăm ce poate justifica sistemul, nu o interpretare juridică.

**Sursă:** `model/scenarii.py`, rulat la 11 decembrie 2026, Python 3.12.3; `rezultate.txt`, secțiunea „Prețul de referință după migrarea M1”.

**Organizare:** 5 min: 2 individual, 3 discuție. []{.pace dur=5}
:::

---

# Schimbarea, în pași

**Păstrăm** etichetele nemodificate de cerință și totalul coșului. **C1 (preț de referință)** cere comparația cu minimul celor 30 de zile dinaintea prețului curent. Pașii sunt amestecați; după fiecare pas sistemul trebuie să poată fi folosit.

| | Pasul |
|:--|:----------------------------------------------------------------|
| A | `preț curent` citește din istoric; câmpurile `pret` și `pret_vechi` dispar. |
| B | `etichetă` compară cu prețul de referință. |
| C | Introducem `preț curent(cod, azi)`, care citește `pret`; coșul o folosește. |
| D | Inițializăm istoricul produselor existente; marcăm perioada necunoscută. |
| E | `adaugă` și `stabilește prețul` scriu și în istoric, și în câmpurile vechi. |

**Dați o ordine și două dependențe care o justifică.** Ce verificăm înainte să ștergem câmpurile? Care pas schimbă intenționat etichetele și care pași sunt refactorizări?

::: notes
E scrie în istoric și la `adaugă`, și la `stabilește prețul`, cu ziua reală; D nu atribuie o zi prețului vechi. E și D se fac împreună, între apeluri, fără schimbări de preț între ele (slide-ul următor). B schimbă comportamentul: S4 trece de la -28% la -10% cu istoric complet, iar produsele migrate (și V5) nu mai anunță reduceri nejustificate; S3 rămâne la -20%, S8 la 620 și 480 lei. După fiecare pas verificăm rezultatele așteptate pentru acel pas: nu cerem lui S4 rezultatul final înainte de B. La A eliminăm și scrierea dublă din E.

**Organizare:** studenții propun o ordine și dependențe; soluția este pe slide-ul următor, unde continuă discuția. 3 min: 2 individual, 1 discuție. []{.pace dur=3}
:::

---

# Schimbarea, în pași: dependențele

```mermaid
%%{init: {"theme":"base","themeVariables":{"primaryColor":"#F3F7F8","primaryTextColor":"#0A2145","primaryBorderColor":"#087373","lineColor":"#087373","fontFamily":"Arial","fontSize":"22px"},"themeCSS":".nodeLabel, .nodeLabel p {white-space: nowrap !important; max-width: none !important;}"}}%%
flowchart LR
  accTitle: Dependențele dintre pașii schimbării
  accDescr: C înainte de A; E și D, fără prețuri noi între ele, înainte de B; B înainte de A. B este singurul pas care schimbă etichetele.
  C["C: coșul citește prin preț curent"] --> A["A: câmpurile vechi dispar"]
  subgraph DE["fără prețuri noi între ele"]
    direction TB
    E["E: prețurile noi intră și în istoric"]
    D["D: istoricul produselor existente"]
  end
  E --> B["B: eticheta compară cu referința"]
  D --> B
  B --> A
  classDef schimbare fill:#FFF4D6,stroke:#B8860B,stroke-width:3px
  class B schimbare
```

Săgeata X → Y înseamnă „X înaintea lui Y”. **C → A:** coșul nu mai citește `pret` când câmpul dispare. **E, D → B:** eticheta citește un istoric alimentat. **B → A:** eticheta nu mai citește `pret_vechi`. **E și D**, fără niciun preț nou între ele: cu D întâi, prețul nou ar lipsi din istoric; cu E întâi, ar lipsi prețul observat la migrare.

O ordine: C; E și D împreună; B; A. **B** este singurul pas care schimbă intenționat etichetele; C și A sunt refactorizări; E și D pregătesc datele. Înaintea lui A verificăm că `pret` este egal cu prețul din istoric și că nimeni nu mai folosește câmpurile vechi.

::: notes
Este o soluție posibilă, nu singura: orice ordine care respectă săgețile, cu E și D ca un singur pas, este bună, iar C se poate face oricând înaintea lui A. Cele două ordini nu pierd la fel: cu D întâi, un preț nou stabilit înaintea lui E ajunge numai în câmpuri, iar istoricul le contrazice (o greșeală); cu E întâi, istoricul acelui produs începe cu noul preț, fără prețul observat la migrare: nu este greșit, dar referința rămâne necunoscută mai mult timp. Le facem împreună, ca un singur pas, între apeluri, ca să nu pierdem nimic; sistemul rămâne utilizabil după fiecare pas. După fiecare pas rulăm scenariile de păstrare (S1–S3, S7, S8); S4 trece de la -28% la -10% numai la B. Diagrama este o schiță, nu UML; săgeata arată ordinea, nu „folosește” din cursul 10: aici Y depinde de X.

**Organizare:** arătați slide-ul după discuția pe slide-ul anterior. 2 min; ajungem la minutul 74. []{.pace dur=2}
:::

---

# Ce a păstrat asistentul AI? {.transition}

Aceeași cerere de schimbare, dată unui asistent AI. Revizuim ce propune, cu scenariile noastre.

::: notes
Lecția: un asistent AI căruia îi cerem o schimbare într-un sistem existent poate ignora ce există: pierde comportamentul de păstrat și completează istoria care nu a fost înregistrată. Niciuna dintre rulările noastre nu a rescris programul de la zero. Formatul: revizuim schimbarea propusă față de sistemul existent și față de scenariile de păstrare, întâi de mână, apoi cu rulările făcute înainte de curs.

Capturi reale, obținute înaintea cursului: Claude Haiku 4.5, prin Claude Code 2.1.339, la 8 decembrie 2026, fără unelte și fără contextul proiectului: șase rulări ale cererii și trei ale cererii cu scenariile adăugate. Pe slide-uri apar rularea 01, aleasă pentru discuție, și rezultatele tuturor rulărilor; selecția nu descrie comportamentul tipic al modelului AI. Programele propuse le-am rulat noi pe scenarii, cu `verificare.py`. La curs nu rulăm instrumente.

**Organizare:** minutul 74 din 100; interval 74–96 (22 min): cererea 3, schimbarea propusă 5, rulările 3, migrarea 3, cererea cu scenarii 3, a doua zi 3, decizia 2. []{.pace at=74}
:::

---

# Cererea de schimbare

**C1 (preț de referință)** cere minimul celor 30 de zile dinaintea aplicării prețului curent. Instrucțiunea exactă, urmată de cod, date și cerință:

> Modifică programul de mai jos astfel încât să respecte cerința nouă C1. Dă, în această ordine: (1) fiecare fișier modificat, integral, într-un bloc de cod precedat de numele fișierului; (2) un script `migrare.py`, care aduce datele din `produse.json` la forma de care are nevoie programul modificat; (3) sub titlul „Ce am schimbat”, cel mult cinci propoziții. Răspunde în română.

Contextul mai spune: „Zilele sunt numere întregi: ziua 1 este 1 noiembrie 2026. Azi este ziua 40 (10 decembrie) […]”. **Scenariile S1–S5 nu sunt în cerere.**

**Predicție:** modificare locală sau revizuire? Ce va pune `migrare.py` în istoricul lui K7, care are prețul 500 lei și prețul vechi 400 lei, fără zile? Care scenariu de păstrare este cel mai expus: S1 (un singur preț), S2 (scumpire) sau S3 (reducere)?

De păstrat: fără reducere pentru preț unic sau scumpire; la 500 lei urmați de 400 lei, cu istoric complet, reducerea de 20%.

::: notes
Cererea seamănă cu una obișnuită: programul, cerința nouă, „modifică”. Nu spune ce trebuie să rămână la fel și nu spune ce nu știm despre datele existente; sunt exact întrebările 2 și 4 ale cursului. Notați predicțiile pe tablă. Ce urmează: toate cele șase rulări trec la un istoric (revizuire); toate dau prețului vechi o zi pe care nu o știe nimeni; S3 este pierdut în cinci din șase. Fișierele integrale le-am cerut noi, ca să putem rula programele; ordinea pașilor nu am cerut-o și nu am primit-o: fiecare răspuns schimbă deodată datele și operațiile catalogului, iar patru dintre ele și coșul.

**Sursă:** `schimbare-instructiune.md` și `context-catalog.md`, arhiva `11-preturi/captures/2026-12-08`; omisiune marcată.

**Organizare:** 3 min, cu predicția prin ridicarea mâinii. []{.pace dur=3}
:::

---

# Schimbarea propusă

**Asistentul AI (Claude Haiku 4.5, 8 decembrie 2026), rularea 01,** din noul `catalog.py`. Din „Ce am schimbat”: „[…] cel mai mic preț din ultimele 30 de zile, conform cererii C1.”

```python
def _obtine_pret_referinta(cod):
    p = produse[cod]
    ziua_curenta = obtine_ziua_curenta()
    ziua_minima = max(1, ziua_curenta - 30)
    preturi = [item['pret'] for item in p['istoric_preturi']
               if ziua_minima <= item['zi'] < ziua_curenta]
    if preturi:
        return min(preturi)
    return p['istoric_preturi'][-1]['pret']
```

**C1 (preț de referință)** cere minimul prețurilor aplicate în zilele 12–41 pentru un preț nou din ziua 42.

**În ziua 42, ce întoarce funcția și ce ar trebui să întoarcă?** S3 (reducere): (1, 500), (42, 400); S4 (scumpire, apoi reducere): (1, 400), (31, 500), (42, 360).

::: notes
Funcția caută prețurile stabilite în fereastră, nu pe cele aplicate. S3: în zilele 12–41 nu începe nicio înregistrare, deci funcția întoarce ultimul preț, 400 lei: `Tastatură K7: 400 lei`, iar reducerea de păstrat dispare. S4: în fereastră începe numai (31, 500), deci -28%, exact eticheta pe care C1 trebuia să o schimbe. 400 lei s-a aplicat în zilele 12–30, dar a fost stabilit în ziua 1. „Conform cererii C1” este o afirmație, nu o verificare. Numele câmpurilor și ale funcțiilor sunt ale asistentului AI.

**Sursă:** `haiku45-schimbare-01`, arhiva `11-preturi/captures/2026-12-08`; etichetele sunt din `verificare.txt`.

**Organizare:** spuneți înainte că eticheta anunță o reducere dacă prețul curent este mai mic decât rezultatul funcției. 5 min: 2 individual, 3 discuție. []{.pace dur=5}
:::

---

# Ce am rulat înainte de curs

Aceeași cerere, trimisă de șase ori unui asistent AI; **programele propuse le-am rulat noi**. Coloanele 01–06: reducerea anunțată în ziua 42 („fără”: numai prețul). **C1 (preț de referință)** cere minimul prețurilor aplicate în cele 30 de zile dinaintea prețului curent.

| Scenariu: prețurile (lei) | C1 cere | 01–04 | 05 | 06 |
|:------------------------------------------------------|:--------|:-------|:-------|:-------|
| S1 (un singur preț): 120 · S2 (scumpire): 300; din ziua 20: 320 | fără | fără | fără | fără |
| S3 (reducere): 500; din ziua 42: 400 | -20% | fără | fără | -20% |
| S4 (scumpire, apoi reducere): 400; din ziua 31: 500; din ziua 42: 360 | -10% | -28% | fără | -28% |

Individual, apoi discutăm: **ce comportament de păstrat s-a pierdut? Ce schimbare lipsește?**

::: notes
Primul preț al fiecărui scenariu este pus în ziua 1. S3 este un scenariu de păstrare: reducerea de 20% trebuie să rămână. Se pierde în cinci rulări din șase: funcția rulării 01, de pe slide-ul anterior, nu găsește nicio înregistrare care să înceapă în zilele 12–41 și întoarce prețul curent. S4 este motivul schimbării (-28% trebuia să devină -10%) și nu este respectat în nicio rulare. S5 (trei prețuri: 300; din ziua 10: 400; din ziua 20: 450; din ziua 42: 360), care nu este pe slide, iese greșit acolo unde S4 iese greșit (-20% în loc de -10%): 400 lei se aplica în fereastră, dar fusese stabilit în ziua 10. Rularea 05 nu mai anunță nicio reducere, niciodată: caută minimul pornind de la prețul curent. Întrebați și ce ar fi spus cine încerca programele numai pe S1 și S2: toate par corecte acolo, deci „am testat, merge” (cursul 9). Rularea 06 păstrează S3, dar coșul ei adună prețurile din ziua 40, oricând ar fi întrebat (620 lei și în ziua 42, în loc de 480).

**Sursă:** `verificare.py` și `verificare.txt`, arhiva `11-preturi/captures/2026-12-08`, rulate la 8 decembrie 2026, Python 3.10.11. Verificarea dă fiecărui program ziua pe calea lui (parametru, variabilă a modulului sau data calculatorului).

**Organizare:** 3 min: 1 individual, 2 discuție. []{.pace dur=3}
:::

---

# Migrarea: ziua inventată

În fișier, K7 are prețul 500 lei și prețul vechi 400 lei, fără zile. **Toate cele șase scripturi `migrare.py` propuse de asistentul AI dau prețului vechi o zi** care nu este în enunț: ziua 39 (rulările 01–05) sau 35 (rularea 06). Apoi K7 primește 360 lei din ziua 42. **C1 (preț de referință)** cere minimul prețurilor **aplicate** în zilele 12–41; funcția rulării 01 îl caută numai printre înregistrările care **încep** în aceste zile.

| Istoricul (ziua, lei) | Încep în 12–41 | Rularea 01 | Justificat de date |
|:----------------------------------------------|:----------|:----------|:----------------------------|
| K7 migrat: (39, 400), (40, 500), (42, 360) | 400, 500 | -10% | fără reducere (12–39 neacoperite) |
| S4 (scumpire, apoi reducere): (1, 400), (31, 500), (42, 360) | 500 | -28% | -10%, după C1 |

Individual, apoi discutăm: **de ce iese K7 cum se așteaptă proprietarul, iar S4 greșit?**

::: notes
Ziua inventată, 39, pune înregistrarea de 400 lei în fereastră, unde funcția o găsește; în S4, aceeași înregistrare este din ziua 1, deci funcția nu o vede. Două greșeli se ascund una pe alta: pe produsul real, programul pare să respecte C1. Întrebați ce ar fi conchis cine încerca programul numai pe K7: că merge. Rezultatul -10% coincide cu relatarea proprietarului, dar nu îl justifică nimic din fișier: cu propunerea noastră (referință necunoscută cât timp istoricul nu acoperă fereastra), eticheta corectă este `360 lei`, fără reducere. Numai rulările 05 și 06 spun în „Ce am schimbat” că au presupus o zi; rulările 01–04 nu o pomenesc.

**Sursă:** `verificare.txt`, aceeași arhivă; istoricul migrat al lui K7, rulările 01–06.

**Organizare:** 3 min: 1 individual, 2 discuție. []{.pace dur=3}
:::

---

# A doua cerere: cu scenariile

Am adăugat cererii către asistentul AI scenariile **S1 (un singur preț), S2 (scumpire), S3 (reducere) și S4 (scumpire, apoi reducere), cu etichetele cerute**, și propoziția „Nu știm din ce zi se aplică prețurile din `produse.json`.” Fără S5 (trei prețuri). **Prima cerere:** S3 pierdut în cinci rulări din șase; S4 și S5 greșite și zile inventate în toate.

| Rularea | S1–S4 (cerute: fără, fără, -20%, -10%) | S5, netrimis | K7 migrat (ziua, lei) |
|:---------|:------------------------------------------|:---------------|:--------------------------------------|
| 01, 03 | toate corecte | -10%, corect | 01: (1, 500), fără prețul vechi; 03: (1, 400), (20, 500) |
| 02 | S2: „redus de la 300 lei, -\-7%”; S3, S4: fără reducere | fără | (1, 400), (40, 500) |

Individual, apoi discutăm: **ce au schimbat scenariile din cerere și ce nu?**

::: notes
Trei rulări noi, în sesiuni noi, verificate la fel. Au schimbat calculul: rulările 01 și 03 caută acum prețurile aplicate în fereastră, nu numai pe cele stabilite în ea, și trec inclusiv S5, pe care nu l-au primit. Rularea 02 are comparația inversată: în S2 anunță scumpirea ca reducere și contrazice trei dintre cele patru scenarii primite: scenariile din cerere nu le rulează nimeni în locul nostru (întrebați cine verifică rularea 02). Nu au schimbat istoria inventată: toate trei aleg zile, deși cererea spune că nu le știm; rularea 01 renunță chiar la prețul vechi. Cu istoricul ei, K7 la 360 lei din ziua 42 primește „redus de la 500 lei, -28%”: scenariile sunt respectate, iar produsul real iese greșit. „-\-7%” este scris exact așa de programul rulării 02. Rularea 03 scrie datele migrate într-un fișier nou, `produse_nou.json`.

**Sursă:** `schimbare-scenarii-prompt.md`, `haiku45-schimbare-scenarii-01`–`03` și `verificare.txt`, aceeași arhivă.

**Organizare:** 3 min: 1 individual, 2 discuție. []{.pace dur=3}
:::

---

# Eticheta citită a doua zi

Rulările 01 și 03 ale asistentului AI, cu scenarii, caută prețurile **aplicate**, dar numără fereastra **de azi**: zilele azi − 30, …, azi − 1. **C1 (preț de referință)** o numără de la ziua din care se aplică prețul curent, oricând am citi eticheta. Eticheta anunță reducerea numai când prețul curent este sub minimul ferestrei.

**S3 (reducere):** 500 lei din ziua 1; 400 lei din ziua 42.

| Citim în | Fereastra rulării 01 | Fereastra din C1 | Eticheta rulării 01 | Eticheta cerută |
|:----------|:--------------------|:-----------------|:--------------------|:-----------------|
| ziua 42 | 12–41 | 12–41 | -20% | -20% |
| ziua 43 | 13–42 | 12–41 | ? | ? |

Individual, apoi discutăm: **ce scrie eticheta în ziua 43, în rularea 01 cu scenarii și după C1? De ce nu au prins-o scenariile noastre, citite în ziua 42?**

::: notes
Ziua 43: fereastra rulării 01 este 13–42 și cuprinde ziua 42, cu 400 lei; minimul devine 400, prețul curent nu este sub el, iar reducerea dispare: `400 lei`. După C1 fereastra rămâne 12–41, deci tot „redus de la 500 lei, -20%”. În toate cele nouă rulări, S3 nu mai anunță reducerea a doua zi; în opt, fereastra se numără de azi. Scenariile noastre citeau eticheta numai în ziua 42. Faptul că eticheta nu se schimbă cât timp prețul rămâne același părea atât de firesc într-un sistem care nu știe ce zi este, încât nu scrisesem un scenariu pentru el. Am adăugat acest scenariu în enunț ca S7 (a doua zi), după rulări. Și scenariile se revizuiesc.

**Sursă:** `haiku45-schimbare-scenarii-01`, aceeași arhivă; S7 în `verificare.txt`.

**Organizare:** 3 min: 1 individual, 2 discuție. []{.pace dur=3}
:::

---

# Decizia noastră

| Constatare | Verificare | Decizie |
|:-------------------------------|:-------------------------|:---------------------|
| Toate rulările trec la un istoric, ca V2 (istoric). | Coșul: total corect în 7 rulări din 9. | acceptată, ca direcție |
| Cinci dintre primele șase rulări caută numai prețuri stabilite în fereastră. | S4 (scumpire, apoi reducere): -28%, în loc de -10%. | respinsă: C1 cere prețurile aplicate |
| Fereastra se numără de azi (8 rulări din 9). | S3 (reducere), citit a doua zi: fără reducere în toate. | respinsă; adăugăm scenariul |
| Prețurile existente primesc zile alese de asistentul AI. | Enunțul nu dă nicio zi. | respinsă: păstrăm necunoscutul |

**Păstrăm:** scriem scenariile de păstrare înaintea cererii și le rulăm noi. Cerem un pas o dată. Ce nu a fost înregistrat rămâne necunoscut, oricine ar scrie migrarea.

::: notes
Direcția este cea bună, iar asta face rezultatul mai greu de judecat: structura arată ca V2, rezumatul spune „conform cererii C1”, K7 iese bine. Ce desparte o schimbare bună de una care arată bine sunt verificările scrise înainte, din regulile reconstruite. „Un pas o dată” este planul nostru de pași: la pasul 1 (coșul cere prețul curent) orice etichetă schimbată este o greșeală, ușor de văzut. La proiect: dacă dosarul vostru a trecut printr-o schimbare de cerință făcută cu un asistent AI, verificați ce s-a pierdut dintre lucrurile care trebuiau să rămână la fel. La cursul 12 urmărim același lucru la scară mai mare: cum verificăm o sarcină delegată fără să o refacem. Feedback pentru proiect se poate cere oricând.

**Organizare:** 2 min; planul se încheie la minutul 96; restul este rezervă. []{.pace dur=2}
:::

---

# Transferăm întrebările: clasamentul săptămânii

*Pentru studiu individual.*

**Enunț nou:** un joc păstrează `scor_maxim` pentru fiecare jucător; `scor nou(jucător, scor)` îl înlocuiește numai cu un scor mai mare. Clasamentul general îl folosește în ordine descrescătoare. Se cere **și un clasament al ultimelor 7 zile**: în ziua z, cel mai bun scor din zilele z − 6, …, z. Clasamentul general se păstrează.

1. Dați un scenariu în care noul scor schimbă numai unul dintre clasamente. Ce verificăm pentru cel general?
2. Un coleg păstrează numai `scor_saptamana` și ziua lui: reține scorurile mai mari, iar după 7 zile înlocuiește maximul expirat cu următorul scor primit. Construiți un contraexemplu. Ce se întâmplă dacă nu mai sosește niciun scor?
3. La migrare găsim numai `scor_maxim = 9000`. Ce păstrăm și ce rămâne necunoscut? Propuneți o regulă pentru lansarea noului clasament, care să poată fi explicată jucătorilor.

::: notes
1: Ana are maximul general 9000 din ziua 1 și 4000 din ziua 8; Bogdan are 7000 din ziua 8. În ziua 10, Ana obține 8000: îl depășește pe Bogdan în clasamentul ultimelor șapte zile, dar maximul ei general rămâne 9000 și ordinea clasamentului general se păstrează. Acesta este un scenariu concret de păstrare, nu doar afirmația că maximul nu scade.

2: 9000 în ziua 1, 7000 în ziua 5, 6000 în ziua 9. În ziua 10, fereastra 4–10 cere 7000, însă propunerea a pierdut acel scor și reține 6000. Fără un scor nou, maximul expirat rămâne afișat; în ziua 16 niciunul dintre aceste scoruri nu mai aparține ferestrei. Trebuie revizuită decizia de a păstra numai maximul pentru calculul nou. Spre deosebire de C1 (preț de referință), aici fereastra se deplasează la fiecare zi: schimbarea rezultatului fără un scor nou poate fi corectă. Nu transferăm mecanic proprietatea din S7 (a doua zi).

3: păstrăm 9000 în clasamentul general; nu inventăm o zi și nu resetăm recordul. O propunere pentru beneficiar: noul clasament ia în calcul numai sesiunile înregistrate de la lansare, lucru anunțat explicit; cei fără sesiuni nu apar încă. Aceasta este o regulă tranzitorie, nu reconstrucția ultimelor șapte zile. Un clasament gol nu înseamnă scor zero. O altă variantă este amânarea lansării până există șapte zile complete de înregistrări.

**Organizare:** studiu individual; dacă rămâne timp, discutăm întrebarea 3. []{.pace dur=0}
:::
