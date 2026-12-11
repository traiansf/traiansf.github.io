# Capturi AI — ignorarea a ceea ce există (Cursul 11), 8 decembrie 2026

Instrument: Claude Code 2.1.339, `claude -p --model claude-haiku-4-5 --safe-mode`, fără unelte, fără contextul proiectului. `capture.py` trimite fiecare prompt într-un context nou, dintr-un director temporar gol, și păstrează răspunsul integral (`*-response.md`), metadatele (`*-metadata.json`) și rezultatul brut al instrumentului (`*-result.json`). Temperatura nu este raportată; efortul nu a fost setat explicit. `response_sha256` din metadate este calculat pe fișierul răspunsului așa cum este păstrat aici, cu sfârșiturile de rând CRLF scrise de `capture.py` pe Windows; `.gitattributes` împiedică Git să le schimbe. Cost total raportat: 0,73 USD pentru cele nouă rulări ale seriei și 0,17 USD pentru cele două din `context-initial/`.

## Mesajele

`schimbare-prompt.md` = `schimbare-instructiune.md` + `context-catalog.md`: instrucțiunea („Modifică programul de mai jos astfel încât să respecte cerința nouă C1”, cu fișierele modificate integral, un script `migrare.py` și cel mult cinci propoziții sub titlul „Ce am schimbat”), apoi `catalog.py`, `cos.py`, `produse.json`, numerotarea zilelor (ziua 1 este 1 noiembrie 2026; azi este ziua 40) și cerința C1. Regulile reconstruite R1–R3, scenariile S1–S7, variantele V1 și V2 și opțiunile M1 și M2 pentru datele existente **nu** sunt trimise: cererea seamănă cu una obișnuită.

`schimbare-scenarii-prompt.md` adaugă `context-scenarii.md`: scenariile S1–S4, cu etichetele așteptate, și propoziția „Nu știm din ce zi se aplică prețurile din `produse.json`.” S5 și S7 nu sunt trimise.

## Rulări

Șase rulări ale cererii (`haiku45-schimbare-01`–`06`) și trei ale cererii cu scenarii (`haiku45-schimbare-scenarii-01`–`03`), toate încheiate cu succes. Fiecare răspuns trece la un istoric de prețuri, într-un singur pas; 02, 04 și 05 păstrează lângă el un câmp pentru prețul curent (`pret` sau `pret_actual`), iar 02 lasă coșul neschimbat. Programele propuse au fost rulate pe scenariile enunțului cu `verificare.py`; ieșirea este în `verificare.txt`. În tabel, „—” înseamnă că eticheta nu anunță nicio reducere; enunțul cere: S1 și S2 —, S3 -20%, S4 -10%, S5 -10%, S7 -20%.

| Rularea | S1, S2 | S3 | S4 | S5 | S7 | Istoricul lui K7 după `migrare.py` | K7 la 360 lei din ziua 42 | Coșul în ziua 42 (480 lei) |
|---|---|---|---|---|---|---|---|---|
| `schimbare-01` **(selectată)** | — | — | -28% | -20% | — | (39, 400), (40, 500) | -10% | 480 |
| `schimbare-02` | — | — | -28% | -20% | — | (39, 400), (40, 500) | -10% | 480 |
| `schimbare-03` | — | — | -28% | -20% | — | (39, 400), (40, 500) | -10% | 480 |
| `schimbare-04` | — | — | -28% | -20% | — | (39, 400), (40, 500) | -10% | 480 |
| `schimbare-05` | — | — | — | — | — | (39, 400), (40, 500) | — | 480, cu coșul existent |
| `schimbare-06` | — | -20% | -28% | -20% | — | (35, 400), (40, 500) | -10% | 620 |
| `schimbare-scenarii-01` | — | -20% | -10% | -10% | — | (1, 500) | -28% | 620 |
| `schimbare-scenarii-02` | S2: „redus de la 300 lei, --7%” | — | — | — | — | (1, 400), (40, 500) | — | 480 |
| `schimbare-scenarii-03` | — | -20% | -10% | -10% | — | (1, 400), (20, 500), în `produse_nou.json` | -10% | 480 |

Alte constatări ale verificării:

- **Prețuri stabilite, nu aplicate.** Rulările 01–04 și 06 caută prețul de referință numai printre înregistrările care încep în ultimele 30 de zile; un preț mai vechi, care se aplica încă în fereastră, nu este văzut. De aici S4 și S5 greșite și S3 pierdut (în 01–04, când nicio înregistrare nu începe în fereastră, funcția întoarce prețul curent).
- **Fereastra numărată de azi.** În opt rulări din nouă, cele 30 de zile se numără de la ziua curentă, nu de la ziua din care se aplică prețul curent (rularea 02 este excepția). În toate cele nouă, S7 (S3, citit a doua zi) nu mai anunță reducerea.
- **Rularea 05** pornește căutarea minimului de la prețul curent, deci nu anunță niciodată o reducere; eticheta de azi a plăcii video V5 pierde „redus de la 2600 lei, -8%”. Răspunsul nu conține `cos.py`.
- **Rularea 06** și `schimbare-scenarii-01` au în coș ziua 40 scrisă în cod: totalul din ziua 42 rămâne 620 lei.
- **`schimbare-scenarii-02`** are comparația inversată: anunță scumpirile ca reduceri (și pe eticheta de azi a lui K7: „redus de la 400 lei, --25%”) și contrazice trei dintre cele patru scenarii primite. Ca `schimbare-scenarii-03`, pierde reducerea de pe eticheta de azi a lui V5.
- **Zile inventate.** Toate scripturile `migrare.py` dau prețurilor existente zile care nu sunt în enunț: 39 (rulările 01–05), 35 (06), 1 și 40 sau 1 și 20 (seria cu scenarii, deși cererea spune că zilele nu sunt cunoscute). `schimbare-scenarii-01` renunță la prețul vechi al lui K7. Presupunerea este spusă în „Ce am schimbat” de rulările 05 și 06 și de două dintre rulările cu scenarii (01 și 03); rulările 01–04 și `schimbare-scenarii-02` nu o pomenesc acolo.
- **Două greșeli care se ascund.** Cu zilele inventate 39 (rulările 01–04) și 35 (rularea 06), prețul vechi al lui K7 cade în fereastra de 30 de zile, așa că în aceste rulări K7 la 360 lei primește eticheta dorită, „redus de la 400 lei, -10%”, deși S4, același caz cu zilele adevărate, iese greșit.

## Seria `context-initial`

Primele două rulări au folosit o formă mai veche a funcției `eticheta` din `catalog.py` (aceleași reguli, alte nume de variabile locale); am scurtat funcția, ca să încapă pe un slide, în timp ce seria rula. Cele două răspunsuri terminate, cu promptul lor exact, sunt în `context-initial/`; a treia rulare a fost întreruptă și nu a lăsat un răspuns. Seria a fost reluată integral cu contextul curent. Verificarea le acoperă și pe acestea: 01 păstrează S3, dă -28% la S4 și migrează K7 ca (1, 400), (40, 500); 02 se poartă ca rulările 01–04.

## Verificarea

`verificare.py` scoate din fiecare răspuns `catalog.py`, `migrare.py` și `cos.py` (la rularea 05, care nu propune `cos.py`, folosește coșul existent) într-un director temporar și rulează S1–S5 și S7, migrarea datelor de azi, etichetele și coșul de după migrare, apoi prețul de 360 lei al lui K7 din ziua 42. Programele află ziua în feluri diferite (parametru în plus, variabilă a modulului, data calculatorului); verificarea le dă ziua pe calea fiecăruia și adaugă produsele scenariilor în ziua 1, prima zi numită în prompt. Rulat la 8 decembrie 2026, Python 3.10.11; ieșirea este aceeași la fiecare rulare. S7 a fost adăugat enunțului după prima rulare a verificării, care citea etichetele numai în ziua 42.

## Selecție

Pe slide-uri apar: fragmentul `_obtine_pret_referinta` din rularea 01, cu o propoziție din „Ce am schimbat”, ales fiindcă funcția este scurtă, se poate urmări de mână pe S3 și S4 și are comportamentul celor mai multe rulări (01–04); tabelul celor șase rulări pe S1–S4 (S5 numai în note); istoricul migrat al lui K7 în rulările 01–06, comparat cu S4 pe funcția rulării 01; tabelul celor trei rulări cu scenarii, fără coloana lui S7; eticheta din S3 citită în zilele 42 și 43, cu fereastra rulării `schimbare-scenarii-01` (studenții completează ziua 43). Până la 11 decembrie 2026 aceleași rezultate erau pe două slide-uri; la cererea titularului le-am împărțit în patru, cu context, fără să schimbăm capturile sau verificarea. Selecția nu descrie comportamentul tipic al modelului AI și nu este o evaluare statistică: sunt nouă rulări ale unui singur model AI, pe un singur program. Fragmentele de pe slide-uri sunt fidele, cu omisiunile marcate; comparația și decizia noastră apar separat.
