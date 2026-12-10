# Cursul 11 — ghid de predare

[Prezentarea](11-evolutie.md) are **24 de slide-uri cu copertă**, dintre care unul pentru studiu individual (transferul), și un parcurs planificat de **94 de minute din 100**. [Enunțul](scenarios/11-preturi/brief.md), [referința](scenarios/11-preturi/reference.md) și [programele](scenarios/11-preturi/model/) (sistemul existent, V1, V2) cu [ieșirile înregistrate](scenarios/11-preturi/model/rezultate.txt) fixează regulile și răspunsurile. Toate datele folosite la curs apar pe slide-uri; nu sunt necesare calculatoare sau fișe pentru studenți și nu se rulează nimic în timpul cursului. Cursurile 11 și 12 sunt ultimele dinaintea vacanței de iarnă; exemplul acestui curs îl constituie reducerile de iarnă ale unui magazin online de componente.

## Parcurs

| Minute | Activitate |
|---|---|
| 0–16 | Orientare, citatul, întrebarea deschisă „Nu l-am scris eu” (5), eticheta tastaturii K7 (5), cele patru întrebări ale evoluției unui sistem existent (4). |
| 16–38 | Regulile citite din cod (6), ce spun în plus datele, etichetele și coșul (6), regulile reconstruite și cerința C1 (4), scenariile de păstrare S1–S3, schimbarea cerută în S4 și construirea scenariului S8 pentru coș (6). |
| 38–72 | V1, urmărită pe S5 (9), V2 și contractul cerut de coș (6), varianta cu istoric și câmp păstrat, cu invariantul ei (6), două istorii compatibile cu același fișier și migrarea M1/M2 (8), dependențele celor cinci pași (5). |
| 72–94 | Lecția AI: cererea și predicția (4), funcția propusă, urmărită pe S3 și S4 (6), rulările pe scenarii și migrarea (4), cererea cu scenarii și eticheta din S3 în ziua 43 (5), decizia (3). |
| 94–100 | Rezervă. Dacă rămâne timp: întrebarea 3 a transferului. |

Cursul are 17 slide-uri de conținut în plan și 6 minute de rezervă. Dacă rămâneți în urmă, scurtați tabelul rulărilor AI la rularea 01 și una cu scenarii; păstrați întrebarea despre eticheta citită a doua zi. La contractul lui `preț curent`, acceptați o formulare orală în două propoziții. Nu eliminați urmărirea lui V1, exercițiul despre migrare sau dependențele dintre pași: ele susțin lecția despre evoluție, dincolo de calculul reducerii.

## Distincțiile importante

**Continuitatea:** cursul 5 a introdus responsabilitățile și dependențele; cursul 6, contractele și invarianții; cursurile 9–10 și Laboratorul 5, contraexemplele, limitele verificării și ce trece prin interfață. Azi adăugăm reconstruirea deciziilor, compatibilitatea cu apelanții și migrarea datelor. Nu afirmăm că toate cursurile anterioare au proiectat de la zero.

**Reconstruirea nu consacră orice comportament existent:** din cod deducem R1–R3 și pierderea informației, dar convenim cu proprietarul ce păstrăm. R2 descrie reprezentarea existentă; pierderea istoricului nu este o cerință de conservat. Precondițiile exemplului sunt pe slide-ul cu cod și în enunț. V1 și V2 sunt modele în memorie, nu implementări complete de migrare.

**Scenariile sunt concrete și au limite:** S1–S3 și S7 păstrează etichete pentru istorii cunoscute; S8 păstrează totalul coșului (620 lei în ziua 40, 480 lei în ziua 42). S4 și S5 verifică schimbarea intenționată. Trecerea lor nu demonstrează corectitudinea pe toate intrările. Pentru un produs migrat fără istoric, dispariția unei reduceri poate fi efectul convenit al referinței necunoscute; nu confundăm acel produs cu S3, care are istoric complet.

**Alegerea reprezentării:** S5 infirmă V1 deoarece prețul următor relevant a fost pierdut. V2 păstrează informația necesară, inclusiv prețurile stabilite înaintea ferestrei, dar aplicate în ea. Este posibil și istoricul alături de câmpul `pret`: invariantul cere egalitatea câmpului cu prețul aplicabil din istoric. Se păstrează temporar coșul, cu costul sincronizării și al dependenței sale de reprezentare. Alegem între variante corecte prin responsabilități și costuri; nu concluzionăm că orice revizuire costă mai mult sau că eliminarea câmpului este obligatorie. C2 rămâne o ipoteză, ca în cursul 10.

**Migrarea distinge observația de presupunere:** M1 observă corect 500 lei în ziua 40; eroarea este calcularea referinței ca și cum acele date ar acoperi întreaga fereastră. M2 inventează date. Studenții construiesc două istorii compatibile cu fișierul (-10% și -5%), fără a pretinde că ambele sunt compatibile cu relatarea inițială a proprietarului. Alte surse trebuie verificate pentru acoperire; câteva comenzi nu descriu toate prețurile aplicate. Proprietarul hotărăște recuperarea datelor ori amânarea anunțului reducerii, nu adevărul unor zile presupuse. Pentru prețul de 360 lei, fereastra 12–41 rămâne necunoscută; cu observații continue din ziua 40, un preț nou din ziua 70 are fereastra completă.

**Pașii au dependențe și verificări proprii:** o ordine este C, E, D, B, A; C înainte de A, E și D înainte de B, B înainte de A. E actualizează atât adăugarea produselor, cât și schimbarea prețului; D păstrează datele deja înregistrate. Migrarea se face între apeluri, fără concurență. Înainte de A verificăm egalitatea reprezentărilor și toți cititorii/scriitorii, inclusiv persistența. C și A sunt refactorizări; B schimbă comportamentul și aplică regula despre necunoscut. Nu cerem rezultatul final al lui S4 înainte de B. Detaliile și răspunsurile sunt în referință și în notele slide-urilor.

**Exemple didactice:** programele sunt scrise de noi, cu rezultate reproduse la revizuirea din 10 decembrie 2026. C1 fixează o regulă simplificată inspirată din articolul 6a al Directivei 98/6/CE; sursa și limitele sunt în enunț. Capturile AI și prompturile din 8 decembrie rămân neschimbate.

## Pregătirea AI și proveniența

Lecția AI (decizia din 19 noiembrie 2026): **ignorarea a ceea ce există**. Formatul: revizuim o schimbare propusă față de sistemul existent și față de scenariile de păstrare, întâi de mână (S3 și S4 pe funcția propusă), apoi cu rulările făcute înaintea cursului. Studenții prezic întâi: modificare locală sau revizuire, ce va pune migrarea în istoricul lui K7 și care scenariu de păstrare este cel mai expus.

Capturi reale Claude Haiku 4.5, prin Claude Code 2.1.339, la 8 decembrie 2026, fără unelte: șase rulări ale cererii de schimbare și trei ale cererii cu scenariile S1–S4, în [arhivă](scenarios/11-preturi/captures/2026-12-08/README.md), împreună cu `verificare.py`, care rulează fiecare program propus pe scenariile noastre, și cu ieșirea lui. Toate cele șase rulări trec la un istoric într-un singur pas; 02, 04 și 05 păstrează lângă el un câmp pentru prețul curent. S3, scenariu de păstrare, se pierde în cinci din șase; S4, motivul schimbării, nu este respectat în niciuna. Toate scripturile de migrare dau prețului vechi o zi care nu este în enunț (39 în cinci rulări, 35 într-una); numai două răspunsuri spun că au presupus-o. Cu ziua 39, K7 la 360 lei primește eticheta dorită: două greșeli care se ascund una pe alta. Cu scenariile în cerere, două rulări din trei trec S1–S5, a treia inversează comparația; toate trei inventează în continuare zile. Selecția nu descrie comportamentul tipic al modelului AI.

Puncte de discuție: direcția propusă este cea bună (istoric, ca V2), ceea ce face rezultatul mai greu de judecat; „conform cererii C1” este o afirmație, nu o verificare (cursul 9); cine ar fi încercat programul numai pe K7 ar fi spus „merge”; scenariile din cerere ajută, dar nu le rulează nimeni în locul nostru. Rulările ne-au arătat și un scenariu de păstrare pe care nu îl scrisesem: în nicio rulare reducerea din S3 nu mai este anunțată a doua zi. Pe slide, studenții îl găsesc singuri: urmăresc eticheta din S3 în ziua 43 cu fereastra rulării 01 (zilele 13–42), care cuprinde deja prețul de 400 lei. L-am adăugat enunțului ca S7; spuneți-o deschis: și scenariile noastre se revizuiesc.

## Încheiere

Cursul se încheie cu „Decizia noastră”. Transferul (clasamentul săptămânii al unui joc) este pentru studiu individual: un scenariu care păstrează clasamentul general, contraexemple cu și fără scoruri noi, apoi regula tranzitorie pentru jucătorii existenți. Fereastra acestui clasament se deplasează zilnic, spre deosebire de C1; nu transferăm mecanic păstrarea etichetei din S7. Cursul 12 urmărește o sarcină delegată de la reguli până la revizuire; Laboratorul 6 este laboratorul deschis pentru proiect. Feedbackul pentru proiect poate fi cerut oricând.
