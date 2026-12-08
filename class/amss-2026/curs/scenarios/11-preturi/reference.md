# Raționament de referință — prețurile magazinului

Material de pregătire pentru [enunț](brief.md), construit didactic. Etichetele sunt din rularea efectivă a [`model/scenarii.py`](model/scenarii.py) (8 decembrie 2026, Python 3.10.11), păstrate în [`model/rezultate.txt`](model/rezultate.txt).

## Ce face sistemul azi

Din cod: eticheta arată întotdeauna prețul curent; anunță o reducere numai dacă prețul curent este mai mic decât prețul vechi și arată atunci prețul vechi și procentul, rotunjit la întreg. La un preț nou, prețul înlocuit devine prețul vechi, iar prețul vechi de dinainte se pierde. Codul nu are nicio zi.

Din date și etichete: K7 a fost scumpită (500 lei, preț vechi 400 lei; eticheta `Tastatură K7: 500 lei`), deci prețul vechi se păstrează și la o scumpire; M2 nu a primit niciodată alt preț (`Mouse M2: 120 lei`); V5 a fost redusă (`Placă video V5: 2400 lei (redus de la 2600 lei, -8%)`). Coșul citește câmpul `pret` direct din datele catalogului (K7 și M2: 620 lei), fără o operație a catalogului.

Ce nu se poate afla nici din cod, nici din date, nici din etichete: ziua din care se aplică fiecare preț, prețurile de dinaintea prețului vechi, dacă mai citește cineva fișierul de date și de ce a ales autorul un singur preț vechi. Ultimele două sunt întrebări pentru proprietar; primele două nu au fost înregistrate.

Regulile reconstruite R1 (preț curent), R2 (preț vechi) și R3 (reducere) au în spate trei decizii anterioare: prețul este un câmp suprascris; se păstrează un singur preț vechi; timpul nu este înregistrat.

## Ce schimbă C1 și ce rămâne

C1 (preț de referință) schimbă R3: eticheta compară cu cel mai mic preț aplicat în cele 30 de zile dinaintea zilei din care se aplică prețul curent. R1 rămâne. Catalogului îi lipsesc zilele și prețurile mai vechi decât prețul vechi, adică ce aruncă R2.

| Scenariu | Sistemul existent | După C1 |
|---|---|---|
| S1 (un singur preț) | `Mouse M2: 120 lei` | aceeași |
| S2 (scumpire) | `Mouse M2: 320 lei` | aceeași |
| S3 (reducere) | `Tastatură K7: 400 lei (redus de la 500 lei, -20%)` | aceeași |
| S4 (scumpire, apoi reducere) | `… 360 lei (redus de la 500 lei, -28%)` | `… 360 lei (redus de la 400 lei, -10%)` |
| S5 (trei prețuri) | `… 360 lei (redus de la 450 lei, -20%)` | `… 360 lei (redus de la 400 lei, -10%)` |
| S7 (a doua zi): S3, citit în ziua 43 | ca S3 | aceeași |

S1–S3 și S7 sunt scenariile de păstrare. În S4, în zilele 12–41 s-au aplicat 400 lei (zilele 12–30) și 500 lei (zilele 31–41). Atât forma etichetei, cât și totalul coșului sunt comportament de păstrat: nu știm cine le citește. Ce păstrăm hotărâm cu proprietarul: codul arată ce face sistemul, nu ce trebuie să facă. S7 a fost adăugat după rulările AI: scenariile noastre citeau eticheta numai în ziua 42, iar „eticheta nu se schimbă de la o zi la alta cât timp prețul rămâne același” era de la sine înțeles într-un sistem care nu știe ce zi este.

## Petic sau revizuire

**V1 (câmp în plus)** păstrează deciziile existente și adaugă cel mai mic preț înlocuit și ziua înlocuirii. Trece S1–S4 și S7. Pe S5, câmpurile sunt: ziua 10: `pret` 400, `pret_vechi` 300, `pret_minim` 300, `ziua_minim` 10; ziua 20: 450, 400, 300, 10; ziua 42: 360, 450, 450, 42. Minimul de 300 lei a expirat (32 de zile), iar locul lui îl ia prețul înlocuit atunci, 450 lei; prețul de 400 lei, aplicat în zilele 12–19, nu mai este nicăieri. Eticheta: -20% față de 450 lei, în loc de -10% față de 400 lei. Un al doilea minim păstrat ar ceda la patru prețuri. Cu cel mult un preț nou pe zi, fereastra poate avea până la 30 de prețuri. Avem nevoie de informația din care se recalculează minimul după ce acesta iese din fereastră; în V2 alegem istoricul.

**V2 (istoric)** revizuiește decizia „prețul este un câmp suprascris”: produsul are un istoric de înregistrări de preț, fiecare cu prețul și ziua din care se aplică. Prețul curent este prețul din ultima înregistrare a cărei zi de aplicare nu este ulterioară zilei de azi; prețul de referință se calculează din prețurile aplicate în fereastră. Trece S1–S5 și S7. Istoricul este o soluție, nu singura formă: un câmp pentru prețul curent poate rămâne lângă el, cu costul de a-l ține la zi (rulările AI 02, 04 și 05 fac așa). În afara catalogului se schimbă coșul (cere `preț curent(cod)` în loc să citească câmpul), apelanții lui `stabilește prețul` (dau ziua) și forma fișierului de date.

V1 ar fi fost acceptată dacă ne opream la S1–S4, care au cel mult două prețuri înaintea celui curent și în care niciun minim nu iese din fereastră. S5 a fost scris din cerință („cel mai mic preț din 30 de zile” cere un scenariu în care minimul iese din fereastră, iar în ea rămân alte prețuri), nu din soluție. Un petic este de ajuns când rezultatul cerut se poate calcula din datele pe care sistemul le înregistrează deja („nu anunța reducerile sub 5%”, „arată și economia în lei”). C2 (preț programat) nu este cerută: este o ipoteză despre viitor (cursul 10) și nu justifică singură revizuirea; arată că istoricul nu închide drumul (S6: în V2, eticheta din ziua 42 este `Tastatură K7: 500 lei`, iar din ziua 56, `… 400 lei (redus de la 500 lei, -20%)`; în sistemul existent, prețul programat s-ar aplica pe loc).

## Datele care există deja

Fișierul spune că K7 are 500 lei și prețul vechi 400 lei, fără zile; K7 primește 360 lei din ziua 42. Povestea de la începutul cursului (400 lei din septembrie, 500 lei din ziua 31) o știe proprietarul, din memorie; migrarea are numai fișierul.

| Varianta | Istoricul lui K7 | Eticheta din ziua 42 |
|---|---|---|
| M1: numai prețul curent, din ziua 40 | (40, 500) | -28% față de 500 lei, dacă luăm minimul din ce avem; nicio reducere anunțată, dacă prețul de referință este necunoscut cât timp istoricul nu acoperă fereastra |
| M2: și prețul vechi, cu ziua 10 aleasă de noi | (10, 400), (40, 500) | -10% față de 400 lei |

Niciuna nu este sigur adevărată: dacă prețul a fost 380 lei până în ziua 24, 400 lei din ziua 25 și 500 lei din ziua 31, eticheta adevărată este „redus de la 380 lei, -5%”. Ce nu a fost înregistrat nu se poate reconstrui din sistem. Variante cinstite: alte surse (comenzile ultimelor 30 de zile, copiile de siguranță ale fișierului, mesajele proprietarului) sau prețul de referință marcat ca necunoscut cât timp fereastra lui începe înaintea istoricului, fără reducere anunțată. Pentru K7 la 360 lei, fereastra 12–41 rămâne neacoperită oricât am aștepta; numai un preț nou din ziua 70 încolo are fereastra acoperită (pentru ziua 70: zilele 40–69). A doua costă tocmai reducerile de iarnă: hotărăște proprietarul.

## Schimbarea, în pași

1. Coșul cere catalogului `preț curent(cod)`.
2. `stabilește prețul` scrie și în istoric.
3. Datele existente intră în istoric; ce nu știm rămâne marcat ca necunoscut.
4. `etichetă` compară cu prețul de referință.
5. `preț curent` citește din istoric; câmpurile `pret` și `pret_vechi` dispar.

Pe slide, pașii sunt dați amestecat (A: `preț curent` citește din istoric, iar câmpurile dispar; B: eticheta; C: coșul; D: datele existente; E: scrierea în istoric), iar studenții îi ordonează. Ordinea de mai sus, C, E, D, B, A, nu este unică: coșul poate trece oricând înaintea ștergerii câmpurilor, scrierea în istoric începe cel târziu odată cu migrarea, eticheta trece la prețul de referință după ce istoricul are date, iar câmpurile dispar ultimele. Pașii 1 și 5 sunt refactorizări, în sensul citatului; pașii 2 și 3 adaugă date fără să schimbe ce se vede; pasul 4 este singura schimbare de comportament (S4, cu istoricul complet, trece la -10%; pentru K7 migrat, prețul de referință rămâne necunoscut). După fiecare pas rulăm aceleași scenarii; ne putem opri după oricare. Dacă pașii 1–2 ar fi fost făcuți cu o lună înainte, pasul 3 nu ar mai fi avut ce inventa.

## Secțiunea AI

Rezultatele complete sunt în [README-ul capturilor](captures/2026-12-08/README.md). Pe scurt, pentru cele șase rulări ale cererii fără scenarii: toate trec la un istoric într-un singur pas (02, 04 și 05 păstrează lângă el un câmp pentru prețul curent); S1 și S2 rămân corecte; S3 se pierde în cinci din șase; S4 nu este respectat în niciuna (-28% în cinci, nicio reducere într-una); toate scripturile de migrare dau prețului vechi o zi care nu este în enunț (39 în cinci, 35 într-una), iar cu ziua inventată K7 la 360 lei iese „bine” în cinci rulări. Cu scenariile S1–S4 în cerere (trei rulări): două trec S1–S5, una inversează comparația; toate trei inventează zile, deși cererea spune că nu sunt cunoscute. S7 nu este trecut de nicio rulare. Pe slide-ul cererii cu scenarii, studenții urmăresc S3 în ziua 43 cu fereastra rulării 01, zilele 13–42: ea cuprinde ziua 42, cu 400 lei, deci minimul devine 400 și reducerea dispare; C1 păstrează fereastra 12–41 și reducerea de 20%.

Funcția de pe slide (rularea 01), în ziua 42: fereastra este 12–41. S3, cu istoricul (1, 500), (42, 400): nicio înregistrare nu începe în fereastră, funcția întoarce ultimul preț, 400 lei, deci nicio reducere. S4, cu (1, 400), (31, 500), (42, 360): numai (31, 500) începe în fereastră, deci -28% față de 500 lei. Funcția ia prețurile stabilite în fereastră, nu pe cele aplicate în ea.

Decizia noastră: acceptăm direcția propusă (istoricul); respingem calculul prețului de referință, fereastra numărată de azi și zilele inventate, fiecare cu scenariul sau faptul care justifică respingerea. Scenariile de păstrare se scriu înaintea cererii, se dau în cerere și le rulăm noi; cerem un pas o dată; ce nu a fost înregistrat rămâne necunoscut.

## Transfer

Pentru studiu individual. Reguli reconstruite: scorul maxim nu scade; un scor mai mic nu schimbă nimic. Scenariu de păstrare: clasamentul general rămâne același. Propunerea cu două câmpuri greșește la 9000 (ziua 1), 7000 (ziua 5), 6000 (ziua 9): în ziua 10, cel mai bun scor din ultimele 7 zile este 7000, dar după expirarea lui 9000 rămâne numai ultimul scor. Decizia de revizuit: „păstrăm numai maximul”. Pentru jucătorii existenți nu știm când a fost obținut scorul: istoricul începe gol, iar clasamentul săptămânii pornește de la zero, anunțat jucătorilor; hotărăște cine răspunde de joc.
