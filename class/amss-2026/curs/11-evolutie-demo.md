# Cursul 11 — ghid de predare

[Prezentarea](11-evolutie.md) are **24 de slide-uri cu copertă**, dintre care unul pentru studiu individual (transferul), și un parcurs planificat de **94 de minute din 100**. [Enunțul](scenarios/11-preturi/brief.md), [referința](scenarios/11-preturi/reference.md) și [programele](scenarios/11-preturi/model/) (sistemul existent, V1, V2) cu [ieșirile înregistrate](scenarios/11-preturi/model/rezultate.txt) fixează regulile și răspunsurile. Toate datele folosite la curs apar pe slide-uri; nu sunt necesare calculatoare sau fișe pentru studenți și nu se rulează nimic în timpul cursului. Cursurile 11 și 12 sunt ultimele dinaintea vacanței de iarnă; exemplul acestui curs sunt reducerile de iarnă ale unui magazin online de componente.

## Parcurs

| Minute | Activitate |
|---|---|
| 0–16 | Orientare, citatul, întrebarea deschisă „Nu l-am scris eu” (5), eticheta tastaturii K7 (5), cele patru întrebări ale evoluției unui sistem existent (4). |
| 16–38 | Regulile citite din cod (6), ce spun în plus datele, etichetele și coșul (6), regulile reconstruite și cerința C1 (4), scenariile de păstrare S1–S3 și scenariul S4, pe care C1 îl schimbă (6). |
| 38–72 | V1, urmărită pe S5 (9), V2 și ce se schimbă în afara catalogului (6), comparația petic–revizuire (6), datele care există deja, M1 și M2 (8), ordinea celor cinci pași ai schimbării (5). |
| 72–94 | Lecția AI: cererea și predicția (4), funcția propusă, urmărită pe S3 și S4 (6), rulările pe scenarii și migrarea (4), cererea cu scenarii și eticheta din S3 în ziua 43 (5), decizia (3). |
| 94–100 | Rezervă. Dacă rămâne timp: întrebarea 3 a transferului. |

Cursul are 17 slide-uri de conținut în plan și 6 minute de rezervă. Dacă rămâneți în urmă, tăiați întâi „Cu scenariile în cerere” (spuneți rezultatul într-o propoziție, la decizie), apoi „Schimbarea, în pași” (rămâne ca întrebare pentru acasă). Nu tăiați nici urmărirea lui V1 pe S5, nici „Datele care există deja”: sunt cele două locuri în care studenții văd de ce nu ajunge un petic și de ce nu se poate inventa istoria.

## Distincțiile importante

**Reconstruim înainte să schimbăm:** regulile R1–R3 nu le-a scris nimeni. Le scriem din cod, le verificăm pe date și pe etichete și numim deciziile din spatele lor: prețul este un câmp suprascris; se păstrează un singur preț vechi; timpul nu este înregistrat. Coșul, care citește câmpul `pret` direct, se vede numai dacă ne uităm și în afara catalogului.

**Comportamentul de păstrat se scrie ca scenarii, înaintea schimbării:** S1–S3 dau aceleași etichete înainte și după C1; dintre primele patru, S4 este singurul pe care cerința îl schimbă intenționat. Atât forma etichetei, cât și totalul coșului sunt comportament de păstrat. Ce păstrăm hotărâm cu proprietarul: codul arată ce face sistemul, nu ce trebuie să facă. Scenariile se scriu din cerință, nu din soluție: „cel mai mic preț din 30 de zile” cere un scenariu în care minimul iese din fereastră, iar în ea rămân alte prețuri; este S5, cu trei prețuri înaintea celui curent.

**Petic și revizuire:** „petic” nu este un cuvânt de ocară. V1 trece S1–S4 și greșește S5, fiindcă C1 cere o informație pe care o decizie anterioară o aruncă: cu un preț nou pe zi, fereastra poate avea până la 30 de prețuri, iar două câmpuri nu le pot ține. Atunci revizuim decizia (V2) și tot ce depinde de ea: coșul, apelanții, fișierul de date. O revizuire costă mai mult tocmai fiindcă ajunge la tot ce depinde de decizie. C2 (preț programat) nu este cerută: este o ipoteză despre viitor și arată numai că istoricul nu închide drumul.

**Ce nu a fost înregistrat nu se inventează:** M1 și M2 dau etichete diferite pentru același produs și niciuna nu este sigur adevărată. Variantele cinstite (alte surse; preț de referință necunoscut cât timp fereastra lui începe înaintea istoricului: pentru K7 la 360 lei, oricât am aștepta) costă, iar costul îl hotărăște proprietarul, nu programatorul.

**Refactorizare și schimbare de comportament, pe rând:** studenții ordonează cinci pași dați amestecat. Ordinea de lucru (coșul, scrierea în istoric, datele existente, eticheta, ștergerea câmpurilor) nu este unică, dar are dependențe: câmpurile dispar ultimele, iar eticheta trece la prețul de referință după ce istoricul are date. Coșul și ștergerea câmpurilor sunt refactorizări, în sensul citatului; eticheta este singura schimbare de comportament. După fiecare pas rulăm aceleași scenarii; dacă o etichetă diferă după alt pas, știm unde am greșit.

**Exemple didactice:** catalogul, V1 și V2 sunt scrise de noi și rulate înaintea cursului. C1 simplifică regula europeană despre anunțurile de reducere (articolul 6a din Directiva 98/6/CE, introdus prin Directiva (UE) 2019/2161); nu o prezentați ca text de lege.

## Pregătirea AI și proveniența

Lecția AI (decizia din 19 noiembrie 2026): **ignorarea a ceea ce există**. Formatul: revizuim o schimbare propusă față de sistemul existent și față de scenariile de păstrare, întâi de mână (S3 și S4 pe funcția propusă), apoi cu rulările făcute înaintea cursului. Studenții prezic întâi: petic sau revizuire, ce va pune migrarea în istoricul lui K7 și care scenariu de păstrare este cel mai expus.

Capturi reale Claude Haiku 4.5, prin Claude Code 2.1.339, la 8 decembrie 2026, fără unelte: șase rulări ale cererii de schimbare și trei ale cererii cu scenariile S1–S4, în [arhivă](scenarios/11-preturi/captures/2026-12-08/README.md), împreună cu `verificare.py`, care rulează fiecare program propus pe scenariile noastre, și cu ieșirea lui. Toate cele șase rulări trec la un istoric într-un singur pas; 02, 04 și 05 păstrează lângă el un câmp pentru prețul curent. S3, scenariu de păstrare, se pierde în cinci din șase; S4, motivul schimbării, nu este respectat în niciuna. Toate scripturile de migrare dau prețului vechi o zi care nu este în enunț (39 în cinci rulări, 35 într-una); numai două răspunsuri spun că au presupus-o. Cu ziua 39, K7 la 360 lei primește eticheta dorită: două greșeli care se ascund una pe alta. Cu scenariile în cerere, două rulări din trei trec S1–S5, a treia inversează comparația; toate trei inventează în continuare zile. Selecția nu descrie comportamentul tipic al modelului AI.

Puncte de discuție: direcția propusă este cea bună (istoric, ca V2), ceea ce face rezultatul mai greu de judecat; „conform cererii C1” este o afirmație, nu o verificare (cursul 9); cine ar fi încercat programul numai pe K7 ar fi spus „merge”; scenariile din cerere ajută, dar nu le rulează nimeni în locul nostru. Rulările ne-au arătat și un scenariu de păstrare pe care nu îl scrisesem: în nicio rulare reducerea din S3 nu mai este anunțată a doua zi. Pe slide, studenții îl găsesc singuri: urmăresc eticheta din S3 în ziua 43 cu fereastra rulării 01 (zilele 13–42), care cuprinde deja prețul de 400 lei. L-am adăugat enunțului ca S7; spuneți-o deschis: și scenariile noastre se revizuiesc.

## Încheiere

Cursul se încheie cu „Decizia noastră”. Transferul (clasamentul săptămânii al unui joc) este pentru studiu individual: regulile reconstruite, scenariul pe care îl greșește propunerea cu două câmpuri și ce punem în istoricul jucătorilor existenți. Cursul 12 urmărește o sarcină delegată de la reguli până la revizuire; Laboratorul 6 este laboratorul deschis pentru proiect. Feedbackul pentru proiect poate fi cerut oricând.
