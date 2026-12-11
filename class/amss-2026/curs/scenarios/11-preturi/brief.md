# Enunț — prețurile magazinului

Exemplu didactic pentru Cursul 11, revizuit la 10 și 11 decembrie 2026. Un magazin online vinde componente și periferice: tastaturi, mouse-uri, plăci video. **Catalogul** lui, un program scris acum trei ani de un coleg care nu mai lucrează în echipă, păstrează prețurile și produce eticheta fiecărui produs. Programul este în folosință și nu are documentație. Înaintea reducerilor de iarnă, care încep la 12 decembrie, proprietarul cere o schimbare.

## Sursele

Tot ce știm despre sistemul existent vine din trei surse: codul ([`catalog.py`](model/catalog.py) și [`cos.py`](model/cos.py)), datele de azi ([`produse.json`](model/produse.json)) și etichetele pe care le scrie programul.

```python
produse = {}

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

`catalog.py` mai are două funcții, `incarca` și `salveaza`, care citesc și scriu `produse.json`. Coșul citește prețul direct din datele catalogului:

```python
def total(coduri):
    return sum(catalog.produse[cod]['pret'] for cod in coduri)
```

Datele de azi:

| cod | nume | pret | pret_vechi |
|---|---|---|---|
| K7 | Tastatură K7 | 500 | 400 |
| M2 | Mouse M2 | 120 | — |
| V5 | Placă video V5 | 2400 | 2600 |

## Regulile reconstruite

Nu le-a scris nimeni; le citim din cod și le verificăm pe date și pe etichete.

- **R1 — preț curent:** fiecare produs are un preț curent. Eticheta îl arată întotdeauna, iar coșul adună prețurile curente.
- **R2 — preț vechi:** când se stabilește un preț nou, prețul înlocuit devine prețul vechi al produsului, iar prețul vechi de dinainte se pierde. Un produs căruia nu i s-a stabilit alt preț nu are preț vechi.
- **R3 — reducere:** eticheta anunță o reducere numai dacă prețul curent este mai mic decât prețul vechi: arată prețul vechi și procentul reducerii față de el, rotunjit la întreg.

Sistemul nu înregistrează ziua din care se aplică un preț și nici prețurile de dinaintea prețului vechi.

## Zilele

Numărăm zilele de la 1 noiembrie 2026: ziua 1 este 1 noiembrie, ziua 31 este 1 decembrie, ziua 40 este 10 decembrie, ziua 42 este 12 decembrie (încep reducerile de iarnă), iar ziua 56 este 26 decembrie. Numărul zilei este o simplificare a exemplului: un program real ar păstra data, iar diferența a două date dă același număr de zile (de la 1 la 12 decembrie, 11 zile, ca 42 − 31); cu numere, fereastra de 30 de zile se calculează printr-o scădere, fără aritmetică de calendar. Un produs primește cel mult un preț nou pe zi.

## Limitele modelului

Operațiile au apeluri secvențiale. `adaugă(cod, nume, preț)` primește codul unui produs care nu este încă în catalog; celelalte operații primesc codul unui produs din catalog. Prețurile sunt numere întregi pozitive, iar fiecare preț nou diferă de cel înlocuit. Acestea sunt precondiții ale exemplului, nu verificări implementate de codul existent. Nu modelăm stocuri, plăți, reduceri individuale, corecții retroactive sau actualizări concurente. Pentru C1, schimbările se înregistrează în ordinea aplicării, în ziua aplicării; C2 este discutată separat. Citim un preț curent numai după prima observație cunoscută a produsului.

## Schimbări

- **C1 — preț de referință** (cerută de proprietar): **prețul de referință** al unui produs este cel mai mic preț aplicat în cele 30 de zile dinaintea zilei din care se aplică prețul curent. Eticheta anunță o reducere numai dacă prețul curent este mai mic decât prețul de referință; în locul prețului vechi arată prețul de referință, iar procentul se calculează față de el.
- **C2 — preț programat** (pomenită de proprietar, necerută): un preț poate fi stabilit dinainte, pentru o zi viitoare; până în acea zi, eticheta și coșul folosesc prețul curent.

Dacă prețul curent se aplică din ziua z, cele 30 de zile sunt zilele z−30, …, z−1, indiferent de ziua citirii etichetei. Dacă nu cunoaștem prețul aplicat în fiecare zi a ferestrei, referința rămâne necunoscută; în varianta de referință, eticheta afișează numai prețul curent. Acceptarea acestei reguli pentru datele migrate trebuie convenită cu proprietarul. Un produs fără preț anterior nu anunță o reducere.

C1 este o regulă didactică inspirată din articolul 6a al Directivei 98/6/CE: prețul anterior folosit la anunțarea unei reduceri se raportează la minimul unei perioade de cel puțin 30 de zile. Enunțul fixează exact 30 de zile și nu tratează excepțiile sau reducerile progresive. [Textul consolidat, articolul 6a](https://eur-lex.europa.eu/legal-content/RO/TXT/?uri=celex%3A01998L0006-20220528), verificat la 10 decembrie 2026; exemplul nu specifică un sistem complet de conformitate juridică.

## Scenarii

Fiecare scenariu pornește de la un produs care are primul preț din septembrie; eticheta este citită în ziua 42, dacă scenariul nu spune altfel.

| Scenariu | Prețuri | Eticheta sistemului existent | Eticheta cerută după schimbare |
|---|---|---|---|
| S1 — un singur preț | 120 lei | `Mouse M2: 120 lei` | aceeași |
| S2 — scumpire | 300 lei; din ziua 20, 320 lei | `Mouse M2: 320 lei` | aceeași |
| S3 — reducere | 500 lei; din ziua 42, 400 lei | `Tastatură K7: 400 lei (redus de la 500 lei, -20%)` | aceeași |
| S4 — scumpire, apoi reducere | 400 lei; din ziua 31, 500 lei; din ziua 42, 360 lei | `Tastatură K7: 360 lei (redus de la 500 lei, -28%)` | `Tastatură K7: 360 lei (redus de la 400 lei, -10%)` |
| S5 — trei prețuri | 300 lei; din ziua 10, 400 lei; din ziua 20, 450 lei; din ziua 42, 360 lei | `Tastatură K7: 360 lei (redus de la 450 lei, -20%)` | `Tastatură K7: 360 lei (redus de la 400 lei, -10%)` |
| S6 — preț programat (C2) | 500 lei; în ziua 40 se stabilește: din ziua 56, 400 lei | în ziua 42: `Tastatură K7: 400 lei (redus de la 500 lei, -20%)` | în ziua 42: `Tastatură K7: 500 lei`; din ziua 56: `Tastatură K7: 400 lei (redus de la 500 lei, -20%)` |
| S7 — a doua zi | ca în S3, dar eticheta este citită în ziua 43 | `Tastatură K7: 400 lei (redus de la 500 lei, -20%)` | aceeași |

S1–S3 și S7 sunt **scenarii de păstrare** pentru istorii cunoscute complet: rezultatele lor trebuie să rămână aceleași. S4 și S5 sunt scenariile pe care C1 le schimbă intenționat; S6 privește numai ipoteza C2. Pentru date migrate incomplete, pierderea unui anunț de reducere poate fi efectul acceptat al regulii despre referința necunoscută, nu o regresie. S7 spune un lucru atât de firesc în sistemul existent, care nu știe ce zi este, încât nu l-am scris de la început: fără un preț nou, eticheta nu se schimbă de la o zi la alta. L-am adăugat la 8 decembrie 2026, după ce am rulat programele propuse de asistentul AI (vezi [capturile](captures/2026-12-08/README.md)).

**S8 — coș actualizat:** K7 are 500 lei și M2 are 120 lei. În ziua 40 citim totalul coșului cu câte un exemplar: 620 lei. Stabilim 360 lei pentru K7 în ziua 42 și citim din nou totalul: 480 lei. Ambele rezultate trebuie păstrate. Scenariul a fost explicitat la 10 decembrie; verificarea capturilor AI includea deja aceleași totaluri. Scenariile sunt verificări de regresie și ale schimbării cerute, nu o demonstrație a corectitudinii pe toate intrările.

## Variante

- **V1 — câmp în plus** (modificare locală): produsul primește câmpurile `pret_minim` și `ziua_minim`: cel mai mic preț înlocuit și ziua în care a fost înlocuit. Când minimul păstrat a ieșit din cele 30 de zile, îi ia locul prețul înlocuit acum. Eticheta compară prețul curent cu `pret_minim`. Deciziile existente rămân: un preț curent și un preț vechi, suprascrise.
- **V2 — istoric** (revizuire): produsul are un **istoric** de **înregistrări de preț**, fiecare cu prețul și ziua din care se aplică. Prețul curent, prețul vechi și prețul de referință se calculează din istoric. Decizia revizuită: prețul nu mai este un câmp suprascris.

V2 este o alegere de reprezentare. Informația necesară poate fi păstrată și într-un istoric alături de câmpul `pret`, cu invariantul că acest câmp este egal cu prețul aplicabil din istoric. Comparăm costul sincronizării și dependențele apelanților. Modelele V1 și V2 sunt în memorie; încărcarea, salvarea și migrarea fișierului trebuie proiectate separat.

## Datele existente

Fișierul păstrează pentru K7 prețul curent (500 lei) și prețul vechi (400 lei), fără zile. Proprietarul relatează că au fost 400 lei din septembrie și 500 lei din ziua 31; folosim relatarea în scenariul complet S4, dar migrarea nu o poate deduce din fișier. În ziua 42, K7 primește prețul de 360 lei. Ce punem în istoricul lui V2?

- **M1:** numai prețul curent, din ziua migrării: (40, 500).
- **M2:** și prețul vechi, cu o zi aleasă de noi: (10, 400), (40, 500).

M1 înregistrează observația din ziua 40; nu afirmă că produsul a fost introdus atunci. Perioada anterioară rămâne necunoscută, iar minimul calculat numai din zilele cunoscute nu satisface C1. M2 atribuie date neverificate.

Exercițiu: construiți două istorii compatibile cu fișierul care cer etichete diferite. Relatarea inițială și o istorie cu 380 lei până în ziua 24, 400 lei din ziua 25 și 500 lei din ziua 31 sunt compatibile cu același fișier, dar nu pot fi ambele adevărate. Alte surse posibile: comenzi, copii de siguranță, mesaje; verificăm dacă acoperă întreaga fereastră. Câteva prețuri plătite nu stabilesc singure toate prețurile aplicate. În lipsa datelor, propunem proprietarului recuperarea lor ori amânarea anunțului reducerii, cu referința marcată ca necunoscută.
