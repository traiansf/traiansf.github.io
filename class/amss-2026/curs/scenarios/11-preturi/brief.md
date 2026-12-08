# Enunț — prețurile magazinului

Exemplu didactic pentru Cursul 11, versiunea 8 decembrie 2026. Un magazin online mic vinde componente și periferice: tastaturi, mouse-uri, plăci video. **Catalogul** lui, un program scris acum trei ani de un coleg care nu mai lucrează în echipă, ține prețurile și scrie eticheta fiecărui produs. Programul este în folosință și nu are documentație. Înaintea reducerilor de iarnă, care încep la 12 decembrie, proprietarul cere o schimbare.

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

Numărăm zilele de la 1 noiembrie 2026: ziua 1 este 1 noiembrie, ziua 31 este 1 decembrie, ziua 40 este 10 decembrie, ziua 42 este 12 decembrie (încep reducerile de iarnă), iar ziua 56 este 26 decembrie. Un produs primește cel mult un preț nou pe zi.

## Schimbări

- **C1 — preț de referință** (cerută de proprietar): **prețul de referință** al unui produs este cel mai mic preț aplicat în cele 30 de zile dinaintea zilei din care se aplică prețul curent. Eticheta anunță o reducere numai dacă prețul curent este mai mic decât prețul de referință; în locul prețului vechi arată prețul de referință, iar procentul se calculează față de el.
- **C2 — preț programat** (pomenită de proprietar, necerută): un preț poate fi stabilit dinainte, pentru o zi viitoare; până în acea zi, eticheta și coșul folosesc prețul curent.

Dacă prețul curent se aplică din ziua z, cele 30 de zile sunt zilele z−30, …, z−1. C1 urmează o regulă reală: în Uniunea Europeană, orice anunț de reducere trebuie să indice prețul anterior, adică cel mai mic preț practicat în cel puțin ultimele 30 de zile dinaintea reducerii (articolul 6a din Directiva 98/6/CE, introdus prin Directiva (UE) 2019/2161). Enunțul o simplifică; nu este o prezentare a legislației.

## Scenarii

Fiecare scenariu pornește de la un produs care are primul preț din septembrie; eticheta este citită în ziua 42, dacă scenariul nu spune altfel.

| Scenariu | Prețuri | Eticheta de azi | Eticheta cerută de C1 |
|---|---|---|---|
| S1 — un singur preț | 120 lei | `Mouse M2: 120 lei` | aceeași |
| S2 — scumpire | 300 lei; din ziua 20, 320 lei | `Mouse M2: 320 lei` | aceeași |
| S3 — reducere | 500 lei; din ziua 42, 400 lei | `Tastatură K7: 400 lei (redus de la 500 lei, -20%)` | aceeași |
| S4 — scumpire, apoi reducere | 400 lei; din ziua 31, 500 lei; din ziua 42, 360 lei | `Tastatură K7: 360 lei (redus de la 500 lei, -28%)` | `Tastatură K7: 360 lei (redus de la 400 lei, -10%)` |
| S5 — trei prețuri | 300 lei; din ziua 10, 400 lei; din ziua 20, 450 lei; din ziua 42, 360 lei | `Tastatură K7: 360 lei (redus de la 450 lei, -20%)` | `Tastatură K7: 360 lei (redus de la 400 lei, -10%)` |
| S6 — preț programat (C2) | 500 lei; în ziua 40 se stabilește: din ziua 56, 400 lei | în ziua 42: `Tastatură K7: 400 lei (redus de la 500 lei, -20%)` | în ziua 42: `Tastatură K7: 500 lei`; din ziua 56: `Tastatură K7: 400 lei (redus de la 500 lei, -20%)` |
| S7 — a doua zi | ca în S3, dar eticheta este citită în ziua 43 | `Tastatură K7: 400 lei (redus de la 500 lei, -20%)` | aceeași |

S1–S3 și S7 sunt **scenarii de păstrare**: comportamentul de azi, pe care schimbarea nu are voie să îl atingă. S4 și S5 sunt scenariile pe care C1 le schimbă intenționat. S7 spune un lucru atât de firesc în sistemul existent, care nu știe ce zi este, încât nu l-am scris de la început: eticheta nu se schimbă de la o zi la alta cât timp prețul rămâne același. L-am adăugat la 8 decembrie 2026, după ce am rulat programele propuse de asistentul AI (vezi [capturile](captures/2026-12-08/README.md)).

## Variante

- **V1 — câmp în plus** (petic): produsul primește câmpurile `pret_minim` și `ziua_minim`: cel mai mic preț înlocuit și ziua în care a fost înlocuit. Când minimul păstrat a ieșit din cele 30 de zile, îi ia locul prețul înlocuit acum. Eticheta compară prețul curent cu `pret_minim`. Deciziile existente rămân: un preț curent și un preț vechi, suprascrise.
- **V2 — istoric** (revizuire): produsul are un **istoric** de **înregistrări de preț**, fiecare cu prețul și ziua din care se aplică. Prețul curent, prețul vechi și prețul de referință se calculează din istoric. Decizia revizuită: prețul nu mai este un câmp suprascris.

## Datele existente

Pentru K7 știm prețul curent (500 lei) și prețul vechi (400 lei), fără zile. În ziua 42, K7 primește prețul de 360 lei. Ce punem în istoricul lui V2?

- **M1:** numai prețul curent, din ziua migrării: (40, 500).
- **M2:** și prețul vechi, cu o zi aleasă de noi: (10, 400), (40, 500).

Ce ar fi trebuit înregistrat și nu a fost nu se poate reconstrui din sistem. Alte surse posibile: comenzile ultimelor 30 de zile (au prețul plătit), copiile de siguranță ale lui `produse.json`, mesajele proprietarului.
