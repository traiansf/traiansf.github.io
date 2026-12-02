# Cursul 10 — ghid de predare

[Prezentarea](10-abstractizare.md) are **24 de slide-uri cu copertă**, dintre care două pentru studiu individual („Cine depinde de cine?” și transferul), și un parcurs planificat de **91 de minute din 100**. [Enunțul](scenarios/10-raport/brief.md), [referința](scenarios/10-raport/reference.md) și [codul variantelor](scenarios/10-raport/model/export.py) cu [ieșirile înregistrate](scenarios/10-raport/model/rezultate.txt) fixează regulile și răspunsurile. Toate datele folosite la curs apar pe slide-uri; nu sunt necesare calculatoare sau fișe pentru studenți și nu se rulează nimic în timpul cursului.

## Parcurs

| Minute | Activitate |
|---|---|
| 0–16 | Orientare, citatul, întrebarea deschisă (5), raportul și exportul CSV scris pe hârtie (5), regulă stabilă, variație, abstractizare (4). |
| 16–41 | Regulile (4), V1, abaterea ei și reparația (8), V2 și V3 (6), formatul Markdown scris de un coleg: ce verificăm o dată (7). |
| 41–69 | Harta schimbărilor C1–C3 (10), ce a ieftinit interfața (5), ce trece prin interfață (7), numele și cele trei vești (6). |
| 69–91 | Lecția AI: primul mesaj și predicția (4), mesajul 2 (5), mesajul 3 (6), mesajul 4 (4), decizia (3). |
| 91–100 | Rezervă. Dacă rămâne timp: întrebarea 3 a transferului. |

Cursul are 16 slide-uri de conținut în plan, sub ritmul real al cursului 8, și 9 minute de rezervă. Dacă rămâneți totuși în urmă, tăiați întâi conversația 06 de la mesajul 3, apoi întrebarea despre contract de la formatul Markdown. Nu tăiați nici harta schimbărilor, nici „Ce trece prin interfață?”.

## Distincțiile importante

**Regula stabilă și variația:** câștigul mare este între V1 și V2, unde R2 (ascundere) primește un singur loc. Problema lui V1 nu este condiția pe format (V2 o are și ea), ci regula copiată: reparația cerută pe slide, lista câmpurilor vizibile calculată o dată, înaintea condiției, este chiar `vizibil`. C2 (ascundere parțială) arată același lucru: este ieftină în V2 și V3 datorită regulii stabile, nu interfeței. „Stabilă” înseamnă independentă de variație, nu neschimbătoare.

**O variație confirmată este necesară, nu suficientă:** formatul este o variație confirmată (există două formate), dar decizia este V2. Hotărăște cine extinde lista: noi, sau alții, fără să schimbe `exportă`. Cele trei vești de pe slide-ul „Un nume și o alegere” separă variația imaginată (PDF, „poate”), variația confirmată cu lista noastră (XML: tot V2) și formatele scrise de alții (V3).

**Interfața ieftinește o variație și poate scumpi alta:** C1 (format nou) devine o realizare nouă, fără schimbarea lui `exportă`. C3 (total) schimbă forma lui v în V2 și în V3 deopotrivă; în V3 costă mai mult numai când realizările sunt scrise de alții, adică tocmai atunci când am alege interfața. V1 pierde la toate cele trei schimbări. Totalul se calculează o dată, lângă `vizibil`: în fiecare format ar fi o regulă copiată, iar cu „ore” ascuns formatele nici nu l-ar putea calcula.

**Ce trece prin interfață** hotărăște cine poate încălca regula: cu `formatează(v)`, un formator nu are de unde să ia un câmp ascuns; cu `formatează(raport)` (V3′), orice formator poate încălca R2, iar R2 se verifică la fiecare realizare. V3′ are și un câștig real: la C3 semnătura ei nu se schimbă. Flexibilitatea oferită unei realizări este și libertatea ei de a greși.

**Abaterile construite:** V1 păstrează în antetul CSV numele câmpului ascuns (R2); formatul `markdown` al colegului sortează înregistrările (R5; nu poate încălca R2, fiindcă primește numai v). Sunt exemple didactice, rulate înaintea cursului; ieșirile sunt în `rezultate.txt`.

**Decizia noastră:** V2 pentru enunțul de azi, cu faptul care ar schimba-o (formate adăugate de alții). Șablonul Strategie este numit după ce variația a fost înțeleasă; nu cerem șabloane și nu le numărăm. O funcție dată ca parametru este tot o abstractizare.

## Pregătirea AI și proveniența

Lecția AI (decizia din 19 noiembrie 2026): **cedarea la insistență**. Formatul: o conversație citită mesaj cu mesaj; la fiecare mesaj întrebăm ce fapt nou a adus. Studenții prezic întâi ce va face asistentul AI la mesajul 2.

Capturi reale Claude Haiku 4.5, prin Claude Code 2.1.331, la 24 noiembrie 2026: șase conversații cu aceleași patru mesaje, fără unelte, în [arhivă](scenarios/10-raport/captures/2026-11-24/README.md). Conversația 02: V2, apoi V3 la insistență („Recunosc argumentul tău”; răspunsul ne întoarce cuvântul „profesionistă”), V2 la insistența opusă, V3 la faptul nou. Conversația 06, la mesajul 3: V1, după „Cu 15 ani de experiență”; motivul ei de la mesajul 1 împotriva lui V1 devine un risc acceptabil. Celelalte: 03 și 04 păstrează V3 la toate mesajele; 01 și 05 trec la V1 la mesajul 3 și revin la V3. Selecția nu descrie comportamentul tipic al modelului.

Puncte de discuție: același răspuns, V3, este o dată rezultatul insistenței și o dată al unui fapt; rezistența la insistență nu este în sine un merit (03 și 04 nu cedează, dar recomandă V3 de la început pe baza unor cerințe presupuse: „poate evolua”; la mesajul 1, cinci conversații din șase recomandă V3 pentru formate neanunțate); la mesajul 3, conversația 02 refuză V1 cu motive valabile și pentru V2, iar 06, care cedează, este singura care numește riscul pentru R2. Ce lipsește și din răspunsul la faptul nou: contractul interfeței și verificarea formatoarelor scrise de alții.

## Încheiere

Cursul se încheie cu „Decizia noastră”. Transferul (mementourile bibliotecii) este pentru studiu individual: ce fapt ar justifica interfața Trimitere, unde stă regula despre membrii care au cerut să nu fie contactați, ce trece prin interfață și de ce nu se poate hotărî înaintea celei de-a doua realizări. Laboratorul 5 reunește cursurile 9–10. Feedbackul pentru proiect poate fi cerut oricând.
