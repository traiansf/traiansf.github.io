---
title: "AMSS 2026/2027 — Cursul 11: Evoluția unui sistem existent"
author: "Traian-Florin Șerbănuță"
lang: ro-RO
operation-names: [adaugă, "stabilește prețul", etichetă, total, "preț curent", "preț de referință", "scor nou"]
---

# Sistemul există deja {.transition}

Până acum am proiectat de la zero. Ce se schimbă când codul și datele există deja?

::: notes
În cursul 10 am probat schimbările pe hârtie, pe un cod scris de noi. Azi cerința nouă vine la un program pe care nu l-am scris, care este folosit și are date. Nu întrebăm „cum ar fi trebuit proiectat?”, ci „ce face azi, ce trebuie să rămână la fel și ce decizie anterioară trebuie revizuită?”.

**Organizare:** minutul 0 din 100; interval 0–16 (16 min), inclusiv coperta, citatul, întrebarea deschisă, problema și conceptele. 24 de slide-uri cu copertă, dintre care unul pentru studiu individual (transferul de la sfârșit); planul se încheie la minutul 92, cu 8 minute de rezervă. []{.pace at=0 of=100}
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

Un magazin online de componente și periferice își pregătește reducerile de iarnă, care încep la 12 decembrie. **Catalogul** lui ține prețurile și scrie eticheta fiecărui produs.

**Tastatura K7:** din septembrie a costat 400 lei; de la 1 decembrie, 500 lei; de la 12 decembrie va costa 360 lei. Numărăm zilele de la 1 noiembrie: 1 decembrie este ziua 31, iar 12 decembrie, ziua 42.

Eticheta pe care o va scrie catalogul la 12 decembrie:

> `Tastatură K7: 360 lei (redus de la 500 lei, -28%)`

Individual, apoi discutăm: **este adevărat ce scrie eticheta? Ce ar trebui să scrie? Ce ar trebui să știe catalogul ca să poată scrie asta?** *(Exemplu didactic.)*

::: notes
Litera este adevărată: ieri costa 500 lei. Cumpărătorul este însă indus în eroare: aproape trei luni prețul a fost 400 lei, iar 500 lei s-a aplicat 11 zile. Față de prețul din noiembrie, reducerea este de 10%. Studenții cunosc practica de la Black Friday. În Uniunea Europeană există o regulă: orice anunț de reducere indică prețul anterior, adică cel mai mic preț practicat în cel puțin ultimele 30 de zile dinaintea reducerii (articolul 6a din Directiva 98/6/CE, introdus prin Directiva (UE) 2019/2161); cerința noastră o simplifică. Ca să scrie „redus de la 400 lei, -10%”, catalogul ar trebui să știe prețurile ultimelor 30 de zile și ziua din care s-a aplicat fiecare. Le știe? Aflăm în etapa următoare.

**Organizare:** 5 min: 2 individual, 3 discuție. []{.pace dur=5}
:::

---

# Evoluția unui sistem existent

Catalogul este un **sistem existent**: este folosit și are date. A fost scris acum trei ani de un coleg care a plecat din echipă; nu are documentație. Deciziile lui de proiectare există, dar nu sunt scrise nicăieri.

Întrebările de azi:

1. **Ce face sistemul azi?** Îi reconstruim regulile din cod, din date și din comportamentul observat.
2. **Ce trebuie să rămână la fel?** Scriem **comportamentul de păstrat** ca scenarii, înainte să schimbăm ceva.
3. **Petic sau revizuire?** Un **petic** adaugă cerința nouă peste deciziile existente. O **revizuire** schimbă o **decizie anterioară** și tot ce depinde de ea.
4. **Ce facem cu datele care există deja?** Ce nu a fost înregistrat nu poate fi inventat.

Exemplul este de dimensiuni reduse: un program de câteva zeci de rânduri, un singur magazin, fără plăți și fără stocuri.

::: notes
Ordinea întrebărilor este ordinea de lucru. La un sistem nou porneam de la cerințe; aici pornim de la ce există, fiindcă cerința nouă se adaugă unor decizii pe care nu le-am luat noi. „Petic” (patch) nu este un cuvânt de ocară: multe cerințe încap în deciziile existente, iar atunci peticul este soluția potrivită. „Revizuire” are sensul din proiectele voastre: când o cerință arată că o decizie nu mai ține, revizuim decizia de la care pornește problema și lucrurile care depind de ea. Întrebarea 4 nu apare la un sistem nou: datele existente au fost scrise după regulile vechi.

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

Individual, apoi discutăm: **scrieți regulile catalogului, în propoziții. Ce uită catalogul?**

::: notes
Exemplu didactic. Ajutați cu întrebări: ce arată eticheta? Când anunță o reducere? Ce ține minte catalogul despre prețuri? Eticheta arată întotdeauna prețul curent. Anunță o reducere numai dacă prețul curent este mai mic decât prețul vechi; arată atunci prețul vechi și procentul, rotunjit la întreg. Catalogul ține minte două prețuri: cel curent și cel pe care l-a înlocuit. Uită tot ce a fost înainte: la al treilea preț, primul se pierde. Nu ține minte când a fost stabilit un preț: codul nu are nicio zi. Cereți propoziții, nu parafraza codului rând cu rând: „la un preț nou, prețul înlocuit devine prețul vechi”. `produse` este un dicționar al catalogului, salvat într-un fișier JSON.

**Sursă:** `curs/scenarios/11-preturi/model/catalog.py`.

**Organizare:** 6 min: 2 individual, 4 discuție. []{.pace dur=6}
:::

---

# Ce spun datele și etichetele

**Din cod:** prețul înlocuit devine `pret_vechi`; reducerea se anunță numai dacă `pret` este mai mic.

| cod | pret | pret_vechi | Eticheta de azi |
|:---|-----:|-----------:|:----------------------------------------------------------------|
| K7 | 500 | 400 | `Tastatură K7: 500 lei` |
| M2 | 120 | — | `Mouse M2: 120 lei` |
| V5 | 2400 | 2600 | `Placă video V5: 2400 lei (redus de la 2600 lei, -8%)` |

**Coșul,** alt fișier al aceluiași program:

```python
def total(coduri):
    return sum(catalog.produse[cod]['pret'] for cod in coduri)
```

Individual, apoi discutăm: **cine mai citește prețul? Ce nu puteți afla din nicio sursă?**

::: notes
Întrebați ce s-a întâmplat cu prețul lui K7. A fost scumpit: prețul vechi, 400 lei, este mai mic decât cel curent, iar eticheta nu anunță nimic. Prețul vechi se păstrează deci și la o scumpire. M2 nu a primit niciodată alt preț. V5 a fost redusă. În plus față de cod: coșul citește câmpul `pret` direct din datele catalogului, fără o operație a catalogului; depinde de reprezentare (cursurile 5 și 10). Ce nu putem afla: când a fost stabilit fiecare preț, ce prețuri au fost înaintea celui vechi, dacă mai citește cineva fișierul (site-ul? un raport?) și de ce a ales autorul un singur preț vechi. Pentru ultimele două întrebăm proprietarul; primele două nu au fost înregistrate nicăieri în sistem.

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

**C1 (preț de referință),** cerută de proprietar: **prețul de referință** este cel mai mic preț aplicat în cele 30 de zile dinaintea zilei din care se aplică prețul curent. Eticheta anunță o reducere numai dacă prețul curent este mai mic decât prețul de referință; arată prețul de referință și procentul față de el.

**Ce regulă schimbă C1? Ce îi lipsește catalogului ca să o poată respecta?**

::: notes
R1–R3 nu le-a scris nimeni: le-am reconstruit și le-am verificat pe date și pe etichete. În spatele lor stau trei decizii anterioare: prețul este un câmp suprascris; se păstrează un singur preț vechi; timpul nu este înregistrat. C1 schimbă R3: eticheta compară cu prețul de referință, nu cu prețul vechi. R1 rămâne. Catalogului îi lipsesc zilele și prețurile mai vechi decât prețul vechi: exact informația pe care R2 o aruncă. Proprietarul a pomenit și o a doua dorință, pe care nu a cerut-o: prețuri programate dinainte (C2); o folosim mai târziu, ca verificare. C1 urmează regula europeană despre anunțurile de reducere și o simplifică.

**Organizare:** 4 min. []{.pace dur=4}
:::

---

# Ce trebuie să rămână la fel?

**C1 (preț de referință):** eticheta compară prețul curent cu cel mai mic preț aplicat în cele 30 de zile dinaintea zilei din care se aplică prețul curent, nu cu prețul vechi.

Primul preț este din septembrie; eticheta, fără numele produsului, este din ziua 42.

| Scenariu | Prețuri | Eticheta sistemului existent |
|:--------------------|:---------------------------------|:----------------------------------|
| S1 (un singur preț) | 120 lei | `120 lei` |
| S2 (scumpire) | 300 lei; din ziua 20, 320 lei | `320 lei` |
| S3 (reducere) | 500 lei; din ziua 42, 400 lei | `400 lei (redus de la 500 lei, -20%)` |
| S4 (scumpire, apoi reducere) | 400 lei; din ziua 31, 500 lei; din ziua 42, 360 lei | `360 lei (redus de la 500 lei, -28%)` |

Individual, apoi discutăm: **după C1, unde rămâne eticheta aceeași? Ce scrie în S4?**

::: notes
Ziua 1 este 1 noiembrie, deci S4 este povestea lui K7. S1–S3 rămân la fel: sunt **scenariile de păstrare**. În S2, prețul de referință este 300 lei, prețul curent este mai mare, deci nicio reducere. În S3, în toate cele 30 de zile s-a aplicat 500 lei. S4 este scenariul pe care C1 îl schimbă intenționat: în zilele 12–41 s-au aplicat 400 lei (zilele 12–30) și 500 lei (zilele 31–41); prețul de referință este 400 lei, iar eticheta devine `360 lei (redus de la 400 lei, -10%)`. Scenariile de păstrare se scriu acum, înaintea oricărei schimbări, din regulile reconstruite; le rulăm din nou după fiecare pas. Și forma etichetei este comportament de păstrat („lei”, „redus de la”, procentul întreg): nu știm cine o citește. La fel totalul coșului.

**Sursă:** `model/scenarii.py`, rulat la 8 decembrie 2026, Python 3.10.11; `rezultate.txt`.

**Organizare:** 6 min: 3 individual, 3 discuție; ajungem la minutul 38. []{.pace dur=6}
:::

---

# Petic sau revizuire? {.transition}

Cerința nouă încape în deciziile existente?

::: notes
Două variante pentru C1: un petic (V1), care păstrează deciziile existente și adaugă câmpuri, și o revizuire (V2), care schimbă decizia despre preț. Le judecăm cu scenariile, apoi cu datele existente; la sfârșit ordonăm pașii schimbării.

**Organizare:** minutul 38 din 100; interval 38–72 (34 min): V1 9, V2 6, comparația 6, datele existente 8, pașii 5. []{.pace at=38}
:::

---

# V1 (câmp în plus)

**C1 (preț de referință)** cere cel mai mic preț aplicat în cele 30 de zile dinaintea prețului curent.

Păstrăm deciziile existente și adăugăm două câmpuri: cel mai mic preț înlocuit și ziua înlocuirii. Eticheta compară `pret` cu `pret_minim`.

```python
def stabileste_pretul(cod, pret, azi):
    p = produse[cod]
    expirat = p['ziua_minim'] is None or azi - p['ziua_minim'] >= 30
    if expirat or p['pret'] < p['pret_minim']:
        p['pret_minim'], p['ziua_minim'] = p['pret'], azi
    p['pret_vechi'], p['pret'] = p['pret'], pret
```

**Scenariul S5 (trei prețuri):** 300 lei; din ziua 10, 400 lei; din ziua 20, 450 lei; din ziua 42, 360 lei.

Individual, apoi discutăm: **urmăriți câmpurile, preț cu preț. Ce scrie eticheta în ziua 42?**

::: notes
Exemplu didactic. Ziua 10: `pret` 400, `pret_minim` 300, `ziua_minim` 10. Ziua 20: `pret` 450; minimul rămâne 300 (400 nu este mai mic, iar 300 nu a expirat). Ziua 42: minimul 300 a expirat (42 − 10 = 32 de zile), deci îi ia locul prețul înlocuit acum, 450. Eticheta: `Tastatură K7: 360 lei (redus de la 450 lei, -20%)`. Întrebați ce cere C1. Cere 400 lei: în zilele 12–41 s-au aplicat 400 și 450 lei, deci reducerea este de 10%. Întrebați ce ar fi trebuit să țină minte V1. A uitat prețul de 400 lei: când minimul a expirat, următorul cel mai mic preț nu mai era nicăieri. Reparăm cu al doilea minim? Un scenariu cu patru prețuri îl strică la fel. Niciun număr fix de câmpuri nu ajunge: trebuie prețurile ultimelor 30 de zile, adică un istoric. V1 trece S1–S4; S5 a fost scris uitându-ne la ce uită V1.

**Sursă:** `model/v1.py` și `model/scenarii.py`, rulate la 8 decembrie 2026; urma câmpurilor este în `rezultate.txt`.

**Organizare:** 9 min: 4 individual, 5 discuție. []{.pace dur=9}
:::

---

# V2 (istoric)

Revizuim o decizie anterioară: prețul nu mai este un câmp suprascris. Produsul are un **istoric** de **înregistrări de preț**, fiecare cu prețul și ziua din care se aplică.

| | Sistemul existent | V2 (istoric) |
|:----------------|:------------------|:--------------------------------------|
| `stabilește prețul` | suprascrie prețul | adaugă o înregistrare de preț |
| Prețul curent | un câmp | ultima înregistrare cu ziua cel mult azi |
| Prețul de referință | — | cel mai mic preț aplicat în cele 30 de zile dinaintea zilei din care se aplică prețul curent |

**Scenariul S5 (trei prețuri):** 300 lei; din ziua 10, 400 lei; din ziua 20, 450 lei; din ziua 42, 360 lei. În zilele 12–41 s-au aplicat 400 și 450 lei: eticheta scrie „redus de la 400 lei, -10%”.

Individual, apoi discutăm: **ce se schimbă în afara catalogului? Cine trebuie să afle?**

::: notes
Decizia revizuită: „prețul este un câmp suprascris” (R2, „se pierde”). Tot ce depindea de ea se schimbă. În afara catalogului: coșul citea câmpul `pret`, care nu mai există; trebuie să ceară catalogului `preț curent(cod)`. Apare o interfață acolo unde era acces direct la date (cursul 10: ce trece prin interfață). Cine apelează `stabilește prețul` trebuie să dea ziua. Forma fișierului de date se schimbă: dacă îl mai citește cineva, trebuie anunțat. Datele existente trebuie aduse la forma nouă; le discutăm peste două slide-uri. Prețul vechi nu mai este o dată păstrată: se poate calcula din istoric, dacă îl mai cere cineva. O revizuire costă mai mult decât un petic tocmai fiindcă ajunge la tot ce depinde de decizie; de aceea o alegem numai când peticul nu poate respecta cerința.

**Sursă:** `model/v2.py` și `model/scenarii.py`, rulate la 8 decembrie 2026; `rezultate.txt`.

**Organizare:** 6 min: 2 individual, 4 discuție. []{.pace dur=6}
:::

---

# Petic sau revizuire: comparația

**C1 (preț de referință)** cere cel mai mic preț aplicat în cele 30 de zile dinaintea prețului curent. **C2 (preț programat),** necerută, ar permite prețuri stabilite dinainte.

| | V1 (câmp în plus) | V2 (istoric) |
|:----------------------|:------------------------------|:------------------------------|
| Decizii anterioare | păstrate | una revizuită: prețul suprascris |
| Ce se schimbă | două operații ale catalogului | datele, două operații, coșul |
| S1–S4 (cel mult două prețuri) | ca în enunț | ca în enunț |
| S5 (trei prețuri) | -20%, greșit | -10%, cum cere C1 |
| C2 (preț programat) | alte câmpuri, altă regulă | o înregistrare cu ziua în viitor |

Individual, apoi discutăm: **ce ne-ar fi făcut să acceptăm V1? Când ajunge un petic?**

::: notes
Comparația noastră: V1 costă mai puțin și greșește; V2 costă mai mult și respectă C1. Cele două operații sunt `stabilește prețul` și `etichetă`. V1 ar fi fost acceptată dacă ne opream la scenariile pe care le aveam: S1–S4 au cel mult două prețuri în 30 de zile, exact cât ține minte V1. Scenariile se scriu din cerință („cel mai mic preț din 30 de zile” cere cel puțin trei prețuri), nu din soluție. Întrebați pentru ce cerință nouă ar fi fost de ajuns un petic. Un petic este de ajuns când cerința se poate calcula din ce înregistrează deja deciziile existente: „nu anunța reducerile sub 5%”, „arată procentul cu o zecimală”, „arată și economia în lei”. C1 cere o informație pe care o decizie anterioară o aruncă; de aceea revizuim decizia. C2 nu este cerută și nu justifică singură revizuirea (cursul 10: variație imaginată); arată doar că istoricul nu închide drumul. La C2, `preț curent` nu mai este „ultima înregistrare”, ci ultima cu ziua cel mult azi: de aceea am scris-o așa.

**Organizare:** 6 min: 2 individual, 4 discuție. []{.pace dur=6}
:::

---

# Datele care există deja

**Știm despre K7:** prețul curent, 500 lei, și prețul vechi, 400 lei; nu știm din ce zi se aplică. Azi este ziua 40; în ziua 42, K7 primește prețul de 360 lei. **C1 (preț de referință)** cere cel mai mic preț aplicat în zilele 12–41. Ce punem în istoricul lui K7, la trecerea la V2 (istoric)?

| Varianta | Istoricul lui K7 | Eticheta din ziua 42 |
|:--------------------------|:------------------|:-----------------------------------|
| M1: numai prețul curent, din ziua 40 | (40, 500) | `360 lei (redus de la 500 lei, -28%)` |
| M2: și prețul vechi, cu o zi aleasă de noi | (10, 400), (40, 500) | `360 lei (redus de la 400 lei, -10%)` |

Individual, apoi discutăm: **care etichetă este adevărată? Ce am inventat în fiecare variantă? Cine hotărăște?**

::: notes
Niciuna nu este sigur adevărată. M1 pretinde că înainte de ziua 40 nu a existat niciun preț și dă chiar eticheta de care voia să scape proprietarul. M2 arată bine, dar ziua 10 este inventată, la fel și presupunerea că înainte de 400 lei nu a fost un preț mai mic: dacă prețul a fost 380 lei până în ziua 24, eticheta adevărată este „redus de la 380 lei, -5%”. Ce nu a fost înregistrat nu se poate reconstrui din sistem. Variante cinstite: căutăm alte surse (comenzile ultimelor 30 de zile au prețul plătit; copiile de siguranță ale fișierului; mesajele proprietarului) sau marcăm prețul de referință ca necunoscut până când istoricul acoperă 30 de zile, adică până în ziua 70, și nu anunțăm reduceri pentru produsele vechi. A doua costă tocmai reducerile de iarnă: hotărăște proprietarul, nu programatorul. Pe slide, etichetele sunt fără numele produsului.

**Sursă:** `model/scenarii.py`, rulat la 8 decembrie 2026; `rezultate.txt`, secțiunea despre K7.

**Organizare:** 8 min: 3 individual, 5 discuție. []{.pace dur=8}
:::

---

# Schimbarea, în pași

După fiecare pas rulăm scenariile de păstrare **S1–S3** (un singur preț, scumpire, reducere) și **S4** (scumpire, apoi reducere).

| Pas | Ce facem | Etichetele și coșul |
|:----|:--------------------------------------------|:------------------------|
| 1 | Coșul cere catalogului `preț curent(cod)`. | neschimbate |
| 2 | `stabilește prețul` scrie și în istoric. | neschimbate |
| 3 | Datele existente intră în istoric; ce nu știm rămâne marcat. | neschimbate |
| 4 | `etichetă` compară cu prețul de referință. | **S4: -10%, cum cere C1** |
| 5 | Câmpurile `pret` și `pret_vechi` dispar. | neschimbate |

Individual, apoi discutăm: **care pași sunt refactorizări, în sensul citatului? După care pas ne-am putea opri? De ce nu toți deodată?**

::: notes
Refactorizări: pașii 1 și 5 schimbă structura și păstrează comportamentul. Pașii 2 și 3 adaugă date fără să schimbe ce se vede. Pasul 4 este singura schimbare de comportament și singurul loc în care o etichetă are voie să difere; dacă diferă altundeva, știm în ce pas am greșit. Ne putem opri după oricare pas: sistemul rămâne în folosință. După pasul 2, istoricul începe să se adune; dacă pașii 1–2 ar fi fost făcuți acum o lună, pasul 3 nu ar mai fi avut ce inventa. Toți deodată: dacă S3 dă altă etichetă, nu mai știm de ce. Ordinea nu este unică; contează ca fiecare pas să fie mic și verificat cu aceleași scenarii. Este „disciplina” din citat, plus o singură schimbare de comportament, numită.

**Organizare:** 5 min: 2 individual, 3 discuție; ajungem la minutul 72. []{.pace dur=5}
:::

---

# Ce a păstrat asistentul AI? {.transition}

Aceeași cerere de schimbare, dată unui asistent AI. Revizuim ce propune, cu scenariile noastre.

::: notes
Lecția: un asistent AI căruia îi cerem o schimbare într-un sistem existent tinde să ignore ce există: rescrie, pierde comportamentul de păstrat și completează istoria care nu a fost înregistrată. Formatul: revizuim schimbarea propusă față de sistemul existent și față de scenariile de păstrare, întâi de mână, apoi cu rulările făcute înainte de curs.

Capturi reale, obținute înaintea cursului: Claude Haiku 4.5, prin Claude Code 2.1.339, la 8 decembrie 2026, fără unelte și fără contextul proiectului: șase rulări ale cererii și trei ale cererii cu scenariile adăugate. Pe slide-uri apar rularea 01, aleasă pentru discuție, și rezultatele tuturor rulărilor; selecția nu descrie comportamentul tipic al modelului AI. Programele propuse le-am rulat noi pe scenarii, cu `verificare.py`. La curs nu rulăm instrumente.

**Organizare:** minutul 72 din 100; interval 72–92 (20 min): cererea 4, schimbarea propusă 6, rulările 4, cererea cu scenarii 3, decizia 3. []{.pace at=72}
:::

---

# Cererea de schimbare

**Instrucțiunea exactă,** urmată de `catalog.py`, de `cos.py`, de datele de azi și de C1 (preț de referință):

> Modifică programul de mai jos astfel încât să respecte cerința nouă C1. Dă, în această ordine: (1) fiecare fișier modificat, integral, într-un bloc de cod precedat de numele fișierului; (2) un script `migrare.py`, care aduce datele din `produse.json` la forma de care are nevoie programul modificat; (3) sub titlul „Ce am schimbat”, cel mult cinci propoziții. Răspunde în română.

Contextul mai spune: „Zilele sunt numere întregi: ziua 1 este 1 noiembrie 2026. Azi este ziua 40 (10 decembrie) […]”. **Scenariile S1–S5 nu sunt în cerere.**

**Predicție:** petic sau revizuire? Ce va pune `migrare.py` în istoricul lui K7, care are prețul 500 lei și prețul vechi 400 lei, fără zile? Care scenariu de păstrare este cel mai expus: S1 (un singur preț), S2 (scumpire) sau S3 (reducere)?

::: notes
Cererea seamănă cu una obișnuită: programul, cerința nouă, „modifică”. Nu spune ce trebuie să rămână la fel și nu spune ce nu știm despre datele existente; sunt exact întrebările 2 și 4 ale cursului. Notați predicțiile pe tablă. Ce urmează: toate cele șase rulări trec la un istoric (revizuire); toate dau prețului vechi o zi pe care nu o știe nimeni; S3 este pierdut în cinci din șase. Fișierele integrale le-am cerut noi, ca să putem rula programele; ordinea pașilor nu am cerut-o și nu am primit-o: fiecare răspuns schimbă deodată datele, trei operații, coșul și fișierul.

**Sursă:** `schimbare-instructiune.md` și `context-catalog.md`, arhiva `11-preturi/captures/2026-12-08`; omisiune marcată.

**Organizare:** 4 min, cu predicția prin ridicarea mâinii. []{.pace dur=4}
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

Individual, apoi discutăm: **în ziua 42, ce întoarce funcția în S3 (reducere), cu istoricul (1, 500), (42, 400)? Dar în S4 (scumpire, apoi reducere): (1, 400), (31, 500), (42, 360)?**

::: notes
Spuneți înainte: eticheta anunță o reducere dacă prețul curent este mai mic decât rezultatul funcției. S3: fereastra este 12–41; nicio înregistrare nu începe în ea, deci funcția întoarce ultimul preț, 400 lei. Prețul curent nu este mai mic: eticheta scrie `Tastatură K7: 400 lei`. Reducerea din scenariul de păstrare S3 nu mai este anunțată. S4: în fereastră începe numai (31, 500); prețul de referință iese 500 lei, iar eticheta rămâne „redus de la 500 lei, -28%”, exact eticheta pe care C1 trebuia să o schimbe. Funcția caută înregistrările stabilite în ultimele 30 de zile, nu prețurile aplicate în ele: 400 lei s-a aplicat în zilele 12–30, dar înregistrarea lui este din ziua 1. C1 spune „aplicat”; propoziția din „Ce am schimbat” („Funcția `eticheta()` calculează prețul de referință ca cel mai mic preț din ultimele 30 de zile, conform cererii C1.”) este o afirmație, nu o verificare. Câmpurile `zi` și `pret` și numele funcțiilor sunt ale asistentului AI. În scenarii, primul preț este înregistrat în ziua 1.

**Sursă:** `haiku45-schimbare-01`, arhiva `11-preturi/captures/2026-12-08`; etichetele sunt din `verificare.txt`.

**Organizare:** 6 min: 3 individual, 3 discuție. []{.pace dur=6}
:::

---

# Ce am rulat înainte de curs

Reducerea anunțată de etichetă, în enunț și în cele șase rulări („—”: nicio reducere):

| Scenariu | Enunț | 01–04 | 05 | 06 |
|:----------------------------------------|:---------|:---------|:---------|:---------|
| S1 (un singur preț), S2 (scumpire) | — | — | — | — |
| S3 (reducere) | -20% | — | — | -20% |
| S4 (scumpire, apoi reducere) | -10% | -28% | — | -28% |
| S5 (trei prețuri) | -10% | -20% | — | -20% |

**Datele existente:** toate cele șase `migrare.py` dau prețului vechi al lui K7 o zi: 39 (cinci rulări) sau 35. Cu aceste date, K7 la 360 lei primește în cinci rulări eticheta dorită, -10%.

Individual, apoi discutăm: **de ce iese bine K7 pe datele migrate, dacă S4 iese greșit?**

::: notes
Ziua inventată, 39, pune înregistrarea de 400 lei în fereastra de 30 de zile, unde funcția o găsește; în S4, aceeași înregistrare este mai veche. Două greșeli se ascund una pe alta: pe produsul real, programul pare să respecte C1. Întrebați ce ar fi văzut cine încerca programul numai pe K7: ar fi spus „am testat, merge” (cursul 9). Scenariile scrise înainte îl contrazic: S3, comportament de păstrat, este pierdut în cinci rulări din șase, iar S4, motivul schimbării, nu este respectat în niciuna. Rularea 05 nu mai anunță nicio reducere, niciodată: caută minimul pornind de la prețul curent. Rularea 06 păstrează S3, dar coșul ei adună prețurile din ziua 40, oricând ar fi întrebat. Zilele 39 și 35 nu sunt în enunț; numai rulările 05 și 06 spun că le-au presupus.

**Sursă:** `verificare.py` și `verificare.txt`, arhiva `11-preturi/captures/2026-12-08`, rulate la 8 decembrie 2026, Python 3.10.11.

**Organizare:** 4 min: 1 individual, 3 discuție. []{.pace dur=4}
:::

---

# Cu scenariile în cerere

Am repetat cererea, adăugând S1–S4, cu etichetele așteptate, și propoziția „Nu știm din ce zi se aplică prețurile din `produse.json`.” Trei rulări:

| Rularea | S1–S4, date în cerere | S5 (trei prețuri), nedat | S3 (reducere), citit a doua zi | Istoricul lui K7 după migrare |
|:-----|:--------------------|:-------------|:---------------|:------------------|
| 01 | ca în enunț | ca în enunț | fără reducere | (1, 500) |
| 02 | S2 (scumpire): „redus de la 300 lei, --7%”; S3, S4: fără reducere | fără reducere | fără reducere | (1, 400), (40, 500) |
| 03 | ca în enunț | ca în enunț | fără reducere | (1, 400), (20, 500) |

Individual, apoi discutăm: **ce au schimbat scenariile din cerere? Ce nu au schimbat? Ce scenariu de păstrare ne lipsea nouă?**

::: notes
Au schimbat calculul: rulările 01 și 03 caută acum prețurile aplicate în fereastră și trec inclusiv S5, pe care nu l-au primit. Rularea 02 are comparația inversată și contrazice trei dintre cele patru scenarii pe care le-a primit: scenariile din cerere nu le rulează nimeni în locul nostru. Nu au schimbat istoria inventată: toate trei aleg zile, deși cererea spune că nu le știm; rularea 01 renunță la prețul vechi al lui K7 și scrie că a costat 500 lei din ziua 1. Ce ne lipsea: în niciuna dintre cele nouă rulări S3 nu mai anunță reducerea a doua zi. În opt dintre ele, fereastra se numără de azi, nu din ziua prețului curent, deci o reducere ține cel mult o zi. Scenariile noastre citeau eticheta numai în ziua 42. „Eticheta nu se schimbă de la o zi la alta cât timp prețul rămâne același” era atât de firesc în sistemul existent, care nu știe ce zi este, încât nu l-am scris. L-am adăugat în enunț ca S7 (a doua zi). Și scenariile se revizuiesc.

**Sursă:** `schimbare-scenarii-prompt.md`, `haiku45-schimbare-scenarii-01`–`03` și `verificare.txt`, aceeași arhivă.

**Organizare:** 3 min, discuție. []{.pace dur=3}
:::

---

# Decizia noastră

| Constatare | Verificare | Decizie |
|:-------------------------------|:-------------------------|:---------------------|
| Toate rulările trec la un istoric, ca V2 (istoric). | Coșul: total corect în 7 rulări din 9. | acceptată, ca direcție |
| Prețul de referință ia numai prețurile stabilite în ultimele 30 de zile. | S3 (reducere), S4 (scumpire, apoi reducere), S5 (trei prețuri) | respinsă: încalcă C1 |
| Fereastra se numără de azi (8 rulări din 9). | S3 citit a doua zi: fără reducere în toate | respinsă; adăugăm scenariul |
| Prețurile existente primesc zile alese de asistentul AI. | Enunțul nu dă nicio zi. | respinsă: hotărăște proprietarul |

**Păstrăm:** scriem scenariile de păstrare înaintea cererii și le rulăm noi. Cerem un pas o dată. Ce nu a fost înregistrat rămâne necunoscut, oricine ar scrie migrarea.

::: notes
Direcția este cea bună, iar asta face rezultatul mai greu de judecat: structura arată ca V2, rezumatul spune „conform cererii C1”, K7 iese bine. Ce desparte o schimbare bună de una care arată bine sunt verificările scrise înainte, din regulile reconstruite. „Un pas o dată” este planul nostru în cinci pași: la pasul 1 (coșul cere prețul curent) orice etichetă schimbată este o greșeală, ușor de văzut. La proiect: dacă dosarul vostru a trecut printr-o schimbare de cerință făcută cu un asistent AI, verificați ce s-a pierdut dintre lucrurile care trebuiau să rămână la fel. La cursul 12 urmărim același lucru la scară mai mare: cum verificăm o sarcină delegată fără să o refacem. Feedback pentru proiect se poate cere oricând.

**Organizare:** 3 min; planul se încheie la minutul 92; restul este rezervă. []{.pace dur=3}
:::

---

# Transferăm întrebările: clasamentul săptămânii

*Pentru studiu individual.*

**Enunț nou:** un joc ține pentru fiecare jucător un singur câmp, `scor_maxim`; operația `scor nou(jucător, scor)` îl suprascrie dacă scorul este mai mare. Clasamentul arată jucătorii după `scor_maxim`. Cerință nouă: un **clasament al săptămânii**, după cel mai bun scor al fiecărui jucător din ultimele 7 zile.

1. Ce reguli reconstruiți și ce scenarii de păstrare scrieți înainte de orice schimbare?
2. Un coleg propune două câmpuri: `scor_saptamana` și ziua lui. Scrieți un scenariu pe care propunerea îl greșește. Ce decizie anterioară trebuie revizuită?
3. Ce puneți în istoricul unui jucător care are azi `scor_maxim` 9000? Ce arată clasamentul săptămânii în prima zi?

::: notes
1: scorul maxim nu scade niciodată; un scor mai mic nu schimbă nimic; clasamentul general rămâne același după schimbare (scenariu de păstrare). 2: scoruri de 9000 (ziua 1), 7000 (ziua 5), 6000 (ziua 9): în ziua 10, cel mai bun scor din ultimele 7 zile este 7000; cu un singur câmp, când 9000 expiră rămâne numai ultimul scor. Este S5 în alt domeniu. Decizia de revizuit: „păstrăm numai maximul”. 3: nu știm când a fost obținut scorul; dacă îl punem în ziua de azi, toți jucătorii vechi conduc clasamentul săptămânii cu scoruri care pot fi de acum doi ani. Variante cinstite: istoricul începe gol și clasamentul săptămânii pornește de la zero, anunțat jucătorilor; hotărăște cine răspunde de joc.

**Organizare:** studiu individual; dacă rămâne timp, discutăm întrebarea 3. []{.pace dur=0}
:::
