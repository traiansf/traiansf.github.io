# Raționament de referință — prețurile magazinului

Material de pregătire pentru [enunț](brief.md), construit didactic. Etichetele sunt din rularea efectivă a [`model/scenarii.py`](model/scenarii.py) (reluată la 11 decembrie 2026, Python 3.12.3, după adăugarea secțiunii despre prețul de referință după migrare; restul ieșirii a rămas identic), păstrate în [`model/rezultate.txt`](model/rezultate.txt).

## Ce face sistemul azi

Din cod: eticheta arată întotdeauna prețul curent; anunță o reducere numai dacă prețul curent este mai mic decât prețul vechi și arată atunci prețul vechi și procentul, rotunjit la întreg. La un preț nou, prețul înlocuit devine prețul vechi, iar prețul vechi de dinainte se pierde. Codul nu are nicio zi.

Din date și etichete: K7 a fost scumpită (500 lei, preț vechi 400 lei; eticheta `Tastatură K7: 500 lei`), deci prețul vechi se păstrează și la o scumpire; M2 nu a primit niciodată alt preț (`Mouse M2: 120 lei`); V5 a fost redusă (`Placă video V5: 2400 lei (redus de la 2600 lei, -8%)`). Coșul citește câmpul `pret` direct din datele catalogului (K7 și M2: 620 lei), fără o operație a catalogului.

Ce nu se poate afla nici din cod, nici din date, nici din etichete: ziua din care se aplică fiecare preț, prețurile de dinaintea prețului vechi, dacă mai citește cineva fișierul de date și de ce a ales autorul un singur preț vechi. Ultimele două sunt întrebări pentru proprietar; primele două nu au fost înregistrate.

Regulile reconstruite R1 (preț curent), R2 (preț vechi) și R3 (reducere) au în spate trei decizii anterioare: prețul este un câmp suprascris; se păstrează un singur preț vechi; timpul nu este înregistrat.

## Ce schimbă C1 și ce rămâne

C1 (preț de referință) schimbă comportamentul din R3 și cere revizuirea pierderii de informație descrise de R2: eticheta compară cu cel mai mic preț aplicat în cele 30 de zile dinaintea zilei din care se aplică prețul curent. R1 rămâne. Catalogului îi lipsesc zilele și prețurile mai vechi decât prețul vechi, adică ce aruncă R2.

| Scenariu | Sistemul existent | După C1 |
|---|---|---|
| S1 (un singur preț) | `Mouse M2: 120 lei` | aceeași |
| S2 (scumpire) | `Mouse M2: 320 lei` | aceeași |
| S3 (reducere) | `Tastatură K7: 400 lei (redus de la 500 lei, -20%)` | aceeași |
| S4 (scumpire, apoi reducere) | `… 360 lei (redus de la 500 lei, -28%)` | `… 360 lei (redus de la 400 lei, -10%)` |
| S5 (trei prețuri) | `… 360 lei (redus de la 450 lei, -20%)` | `… 360 lei (redus de la 400 lei, -10%)` |
| S7 (a doua zi): S3, citit în ziua 43 | ca S3 | aceeași |

S1–S3 și S7 sunt scenarii de păstrare cu istoric complet; pentru coș, S8 verifică 620 lei în ziua 40 și 480 lei după schimbarea prețului lui K7 în ziua 42. Aceste verificări nu demonstrează echivalența programelor pe toate intrările. În S4, în zilele 12–41 s-au aplicat 400 lei (zilele 12–30) și 500 lei (zilele 31–41). Atât forma etichetei, cât și totalul coșului sunt comportament de păstrat: nu știm cine le citește. Ce păstrăm hotărâm cu proprietarul: codul arată ce face sistemul, nu ce trebuie să facă. S7 a fost adăugat după rulările AI: scenariile noastre citeau eticheta numai în ziua 42, iar „eticheta nu se schimbă de la o zi la alta cât timp prețul rămâne același” era de la sine înțeles într-un sistem care nu știe ce zi este.

## Modificare locală sau revizuire

**V1 (câmp în plus)** păstrează deciziile existente și adaugă cel mai mic preț înlocuit și ziua înlocuirii. Trece S1–S4 și S7. Pe S5, câmpurile sunt: ziua 10: `pret` 400, `pret_vechi` 300, `pret_minim` 300, `ziua_minim` 10; ziua 20: 450, 400, 300, 10; ziua 42: 360, 450, 450, 42. Minimul de 300 lei a expirat (32 de zile), iar locul lui îl ia prețul înlocuit atunci, 450 lei; prețul de 400 lei, aplicat în zilele 12–19, nu mai este nicăieri. Eticheta: -20% față de 450 lei, în loc de -10% față de 400 lei. Un al doilea minim păstrat ar ceda la patru prețuri. Cu cel mult un preț nou pe zi, fereastra poate avea până la 30 de prețuri. Avem nevoie de informația din care se recalculează minimul după ce acesta iese din fereastră; în V2 alegem istoricul.

**V2 (istoric).** Revizuim pierderea prețurilor și a zilelor de aplicare, nu doar alegerea unui câmp. În V2 eliminăm câmpul suprascris; păstrarea lui alături de istoric este o altă proiectare posibilă. Contractul cerut: precondiție — cod cunoscut, `azi` este ziua curentă a scenariului și prețul aplicabil este cunoscut; postcondiție — întoarce acel preț, fără modificarea datelor. Nu întoarce istoricul: apelantul nu are nevoie de reprezentarea lui. Cursul 6 fixează promisiunea, cursul 10 explică dependența de interfață. Apelantul furnizează ziua; într-un sistem real, stabilim explicit și sursa ei. Apelanții lui `stabilește prețul` furnizează ziua de aplicare. Se schimbă și citirea/scrierea fișierului, precum și orice alt consumator al lui; exemplele V1 și V2 izolează modelul în memorie, nu implementează întreaga migrare. Un preț vechi poate fi dedus numai dintr-un istoric suficient de complet. Costul revizuirii se compară cu efectele și costurile variantelor corecte; nu presupunem că orice revizuire este mai scumpă decât orice modificare locală.

S5 infirmă V1; trecerea S1–S5 nu demonstrează singură corectitudinea lui V2 (cursul 9 și Laboratorul 5). Argumentul pentru V2 este că istoricul complet permite aflarea prețului din fiecare zi a ferestrei, inclusiv a celui stabilit înaintea ei. Sunt posibile și alte reprezentări care păstrează această informație.

Propunerea colegului poate respecta C1. Invariantul: după fiecare operație, câmpul `pret` este egal cu prețul aplicabil azi din istoric. Catalogul răspunde de menținerea lui, inclusiv la încărcarea datelor și la schimbarea prețului. Câștig: coșul poate rămâne neschimbat în această etapă. Cost: două reprezentări de sincronizat, iar coșul depinde în continuare de un câmp; nu a dispărut dependența. Decizia esențială revizuită este să nu mai pierdem informația necesară, nu să interzicem câmpul `pret`. Rulările AI 02, 04 și 05 ilustrează această structură, fără a garanta corectitudinea ei.

C2 rămâne o ipoteză, ca în cursul 10; nu o implementăm pentru că ar fi posibilă. Dacă se confirmă, un preț viitor nu trebuie să intre în coș înainte de termen; în varianta cu două reprezentări, `pret` trebuie actualizat și la sosirea zilei respective. V2 poate reprezenta prețul viitor, dar mai trebuie precizate anularea și înlocuirea lui. O modificare locală este suficientă, de exemplu, pentru afișarea economiei în lei: informațiile necesare există deja. Aceasta nu este însă o condiție suficientă universală; verificăm și responsabilitățile, dependențele și costurile.

## Datele care există deja

La migrare avem numai fișierul: K7 are 500 lei și prețul vechi 400 lei, fără zile. Îl observăm în ziua 40 și aplicăm 360 lei din ziua 42. Fereastra lui C1 este 12–41.

| Variantă | Istoric inițial | Etichetă în ziua 42 |
|---|---|---|
| M1: numai observația curentă | (40, 500) | Numai 360 lei cu referință necunoscută; -28% dacă luăm nejustificat minimul zilelor cunoscute. |
| M2: zi presupusă pentru prețul vechi | (10, 400), (40, 500) | -10%, dar valoarea depinde de datele inventate. |

Două istorii compatibile cu fișierul: relatarea inițială (400 lei din septembrie, 500 lei din ziua 31) cere -10%; 380 lei până în ziua 24, 400 lei din ziua 25 și 500 lei din ziua 31 cere -5%. A doua nu este compatibilă cu relatarea inițială luată drept fapt complet: exercițiul privește ce putem deduce numai din fișier. Astfel, aceeași intrare a migrării poate ascunde rezultate corecte diferite.

M1 înregistrează corect observația din ziua 40; greșeala este tratarea istoricului parțial drept istoric complet când calculăm minimul. M2 inventează ziua 10 și presupune că nu lipsește niciun preț relevant. Alte surse pot completa datele, dar comenzile arată prețuri plătite doar în anumite momente, iar copiile de siguranță pot omite schimbări: verificăm acoperirea întregii ferestre, nu doar existența unor documente.

Fără istoric verificat, propunem preț de referință necunoscut și numai prețul curent pe etichetă. Proprietarul hotărăște dacă amână anunțul reducerii sau investește în recuperarea datelor; nu poate transforma o zi presupusă într-un fapt. Pentru K7 la 360 lei, fereastra 12–41 rămâne neacoperită oricât am aștepta. Cu înregistrare continuă din ziua 40, un preț nou aplicat din ziua 70 are fereastra completă (40–69). După migrarea M1, K7 la 360 lei din ziua 42 și V5 fără preț nou au referința necunoscută și etichete fără reducere (V5 pierde eticheta `redus de la 2600 lei, -8%`), iar mouse-ul M2 la 100 lei din ziua 70 are `redus de la 120 lei, -17%`. Minimul zilelor cunoscute ar da pentru K7 `redus de la 500 lei, -28%`, mai mult decât reducerea față de minimul real din relatarea proprietarului: o încălcare a regulii prin omisiune. Pe slide, etichetele omit numele produsului.

## Schimbarea, în pași

1. C: introducem `preț curent(cod, azi)`, care citește câmpul `pret`, și trecem coșul la această operație.
2. E: `adaugă` și `stabilește prețul` scriu și în istoric, și în câmpurile vechi.
3. D: inițializăm istoricul produselor existente cu prețul observat la migrare și marcăm perioada necunoscută (E și D împreună, fără prețuri noi între ele).
4. B: `etichetă` compară cu prețul de referință, cu regula convenită pentru istoricul incomplet.
5. A: `preț curent` citește istoricul; eliminăm câmpurile vechi și scrierile în ele.

O ordine posibilă: C; E și D împreună; B; A (C trebuie doar să preceadă A). Dependențe: C înainte de A, ca să nu se defecteze coșul; E și D înainte de B, ca istoricul folosit de etichetă să fie alimentat; E și D împreună, fără prețuri noi între ele (cu D întâi, un preț nou stabilit înaintea lui E ar lipsi din istoric, o greșeală; cu E întâi, istoricul produsului ar începe cu noul preț, fără prețul observat la migrare, iar referința ar rămâne necunoscută mai mult timp); B înainte de A, ca eticheta să nu mai citească `pret_vechi`. E scrie în istoric cu ziua reală a schimbării; D nu atribuie o zi prețului înlocuit. Migrarea se face între apeluri, fără actualizări concurente. Nu demonstrăm aici o migrare fără întreruperi într-un sistem distribuit.

La A verificăm atât egalitatea prețului din câmp cu cel aplicabil din istoric, cât și absența altor cititori sau scriitori ai câmpurilor vechi, inclusiv încărcarea/salvarea fișierului. Eliminăm și scrierea dublă din E. C și A sunt refactorizări raportate la comportamentul convenit; E și D pregătesc datele. B schimbă comportamentul: S4 (scumpire, apoi reducere) trece de la -28% la -10% cu istoric complet; pentru date migrate incomplete nu mai anunțăm o reducere nejustificată. Aceasta poate elimina și eticheta veche a plăcii video V5, deci trebuie convenită explicit cu proprietarul. S3 (reducere, istoric complet) rămâne la -20%, iar S8 (coș actualizat) la 620 lei înaintea schimbării de preț și 480 lei după ea. Verificăm rezultatele așteptate pentru etapa curentă; nu cerem lui S4 rezultatul final înainte de B.

## Secțiunea AI

Rezultatele complete sunt în [README-ul capturilor](captures/2026-12-08/README.md). Pe scurt, pentru cele șase rulări ale cererii fără scenarii: toate trec la un istoric într-un singur pas (02, 04 și 05 păstrează lângă el un câmp pentru prețul curent); S1 și S2 rămân corecte; S3 se pierde în cinci din șase; S4 nu este respectat în niciuna (-28% în cinci, nicio reducere într-una); toate scripturile de migrare dau prețului vechi o zi care nu este în enunț (39 în cinci, 35 într-una), iar cu ziua inventată K7 la 360 lei iese „bine” în cinci rulări. Cu scenariile S1–S4 în cerere (trei rulări): două trec S1–S5, una inversează comparația; toate trei inventează zile, deși cererea spune că nu sunt cunoscute. S7 nu este trecut de nicio rulare. Pe slide-ul „Eticheta citită a doua zi”, studenții urmăresc S3 în ziua 43 cu fereastra rulării 01, zilele 13–42: ea cuprinde ziua 42, cu 400 lei, deci minimul devine 400 și reducerea dispare; C1 păstrează fereastra 12–41 și reducerea de 20%.

Funcția de pe slide (rularea 01), în ziua 42: fereastra este 12–41. S3, cu istoricul (1, 500), (42, 400): nicio înregistrare nu începe în fereastră, funcția întoarce ultimul preț, 400 lei, deci nicio reducere. S4, cu (1, 400), (31, 500), (42, 360): numai (31, 500) începe în fereastră, deci -28% față de 500 lei. Funcția ia prețurile stabilite în fereastră, nu pe cele aplicate în ea.

Decizia noastră: acceptăm direcția propusă (istoricul); respingem calculul prețului de referință, fereastra numărată de azi și zilele inventate, fiecare cu scenariul sau faptul care justifică respingerea. Scenariile de păstrare se scriu înaintea cererii, se dau în cerere și le rulăm noi; cerem un pas o dată; ce nu a fost înregistrat rămâne necunoscut.

## Transfer

Cerința adaugă un clasament al ultimelor șapte zile, fără să înlocuiască clasamentul general. Fereastra în ziua z este z − 6, …, z.

1: Ana are maximul general 9000 din ziua 1 și 4000 din ziua 8; Bogdan are 7000 din ziua 8. În ziua 10, Ana obține 8000: îl depășește pe Bogdan în clasamentul ultimelor șapte zile, dar maximul ei general rămâne 9000 și ordinea clasamentului general se păstrează. Acesta este un scenariu concret de păstrare, nu doar afirmația că maximul nu scade.

2: 9000 în ziua 1, 7000 în ziua 5, 6000 în ziua 9. În ziua 10, fereastra 4–10 cere 7000, însă propunerea a pierdut acel scor și reține 6000. Fără un scor nou, maximul expirat rămâne afișat; în ziua 16 niciunul dintre aceste scoruri nu mai aparține ferestrei. Trebuie revizuită decizia de a păstra numai maximul pentru calculul nou. Spre deosebire de C1 (preț de referință), aici fereastra se deplasează la fiecare zi: schimbarea rezultatului fără un scor nou poate fi corectă. Nu transferăm mecanic proprietatea din S7 (a doua zi).

3: păstrăm 9000 în clasamentul general; nu inventăm o zi și nu resetăm recordul. O propunere pentru beneficiar: noul clasament ia în calcul numai sesiunile înregistrate de la lansare, lucru anunțat explicit; cei fără sesiuni nu apar încă. Aceasta este o regulă tranzitorie, nu reconstrucția ultimelor șapte zile. Un clasament gol nu înseamnă scor zero. O altă variantă este amânarea lansării până există șapte zile complete de înregistrări.
