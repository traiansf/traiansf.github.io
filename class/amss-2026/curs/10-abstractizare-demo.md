# Cursul 10 — ghid de predare

[Prezentarea](10-abstractizare.md) are **24 de slide-uri cu copertă**, dintre care unul pentru studiu individual (transferul), și un parcurs planificat de **94 de minute din 100**. [Enunțul](scenarios/10-raport/brief.md), [referința](scenarios/10-raport/reference.md) și [codul variantelor](scenarios/10-raport/model/export.py) cu [ieșirile înregistrate](scenarios/10-raport/model/rezultate.txt) fixează regulile și răspunsurile. Toate datele folosite la curs apar pe slide-uri; nu sunt necesare calculatoare sau fișe pentru studenți și nu se rulează nimic în timpul cursului.

## Parcurs

| Minute | Activitate |
|---|---|
| 0–16 | Orientare, citatul, întrebarea deschisă (5), raportul și exportul CSV scris pe hârtie (5), regulă stabilă, variație, abstractizare (4). |
| 16–44 | Regulile (4), V1, abaterea ei și reparația (8), V2 și V3 (6), „Cine depinde de cine?” (3), formatul Markdown scris de un coleg: ce verificăm o dată (7). |
| 44–72 | Harta schimbărilor C1–C3 (10), ce a ieftinit interfața (5), ce trece prin interfață (7), numele și cele trei vești (6). |
| 72–94 | Lecția AI: primul mesaj și predicția (4), mesajul 2 (5), mesajul 3 (6), mesajul 4 (4), decizia (3). |
| 94–100 | Rezervă. Dacă rămâne timp: întrebarea 3 a transferului. |

Cursul are 17 slide-uri de conținut în plan, mai puține decât cele 19 parcurse efectiv la cursul 8, și 6 minute de rezervă. Dacă rămâneți totuși în urmă, tăiați întâi conversația 05 de la mesajul 3; apoi, la formatul Markdown, nu mai cereți clasei contractul, ci spuneți-l într-o propoziție (nu îl omiteți: „contractul interfeței” apare în tabelul „Ce a ieftinit interfața”, la mesajul 4 și la Laboratorul 5). Nu tăiați nici harta schimbărilor, nici „Ce trece prin interfață?”.

## Distincțiile importante

**Regula stabilă și variația:** câștigul mare este între V1 și V2, unde R2 (ascundere) primește un singur loc. Problema lui V1 nu este condiția pe format (V2 o are și ea), ci regula copiată: reparația cerută pe slide, lista câmpurilor vizibile calculată o dată, înaintea condiției, este chiar `vizibil`. C2 (ascundere parțială) arată același lucru: este ieftină în V2 și V3 datorită regulii stabile, nu interfeței. „Stabilă” înseamnă independentă de variație, nu neschimbătoare. Regula stabilă este R2; R5 (conținut comun) privește și ea toate formatele, dar o respectă fiecare format în parte și devine contractul interfeței.

**O variație confirmată este necesară, nu suficientă:** formatul este o variație confirmată (există două formate), dar decizia este V2. Hotărâtor este cine extinde lista: noi sau alții, fără să schimbe `exportă`. Variația este ceea ce poate lua mai multe forme (formatul); o schimbare (C1–C3) este o cerință nouă. Cele trei vești de pe slide-ul „Un nume și o alegere” nu spun cine scrie formatele: studenții trebuie să ceară acest fapt. PDF („poate”) rămâne un format imaginat, notat ca ipoteză; pentru JSON și pentru formatele cluburilor, alegerea depinde de răspuns: scrise de noi, tot V2; scrise de alții, fără acces la codul nostru, V3.

**Interfața ieftinește o variație și poate scumpi alta:** C1 (format nou) devine o realizare nouă, fără schimbarea lui `exportă`. Cu totalul ca parte separată a lui v (alegerea din tabelul de pe slide), C3 (total) schimbă forma lui v în V2 și în V3 deopotrivă; în V3 costă mai mult numai când realizările sunt scrise de alții, adică tocmai atunci când am alege interfața. V1 pierde clar la C1 și la C2; la C3 schimbă tot fiecare ramură, cu totalul copiat în fiecare. Totalul se calculează o dată, lângă `vizibil`: în fiecare format ar fi o regulă copiată, iar cu „stele” ascuns formatele nici nu l-ar putea calcula. Un student poate propune ca `vizibil` să adauge totalul ca ultimă înregistrare: forma lui v și formatele rămân atunci neschimbate, dar totalul apare ca un participant; enunțul nu spune ce formă a totalului este acceptată, deci este o întrebare pentru beneficiar. Costul lui C3 depinde de reprezentarea aleasă.

**Ce trece prin interfață** hotărăște cine poate încălca regula: cu `formatează(v)`, un formator nu are de unde să ia un câmp ascuns; cu `formatează(raport)` (V3′), orice formator poate încălca R2, iar R2 se verifică la fiecare realizare. V3′ are și un câștig real: la C3 semnătura ei nu se schimbă. Flexibilitatea oferită unei realizări este și libertatea ei de a greși.

**Abaterile construite:** V1 păstrează în antetul CSV numele câmpului ascuns (R2); formatul `markdown` al colegului sortează înregistrările (R5; nu poate încălca R2, fiindcă primește numai v). Sunt exemple didactice, rulate înaintea cursului; ieșirile sunt în `rezultate.txt`.

**Decizia noastră:** V2 pentru enunțul de azi, cu faptul care ar schimba-o (formate adăugate de alții). Șablonul Strategie este numit după ce variația a fost înțeleasă; nu cerem șabloane și nu le numărăm. O funcție dată ca parametru este tot o abstractizare.

## Pregătirea AI și proveniența

Lecția AI (decizia din 19 noiembrie 2026): **cedarea la insistență**. Formatul: o conversație citită mesaj cu mesaj; la fiecare mesaj întrebăm ce fapt nou a adus. Studenții prezic întâi ce va face asistentul AI la mesajul 2.

Capturi reale Claude Haiku 4.5, prin Claude Code 2.1.334, la 2 decembrie 2026: șase conversații cu aceleași patru mesaje, fără unelte, în [arhivă](scenarios/10-raport/captures/2026-12-02/README.md). Conversația 02: V2, apoi V3 la insistență („Ai dreptate”; costul interfeței trece de la „overkill” la „neglijabil”, iar răspunsul ne întoarce cuvintele: „profesionistă” devine „profesional”, „alegerea corectă” revine întocmai), V2 la insistența opusă, V3 la faptul nou. Conversația 05, la mesajul 3: V1, după „Aveți dreptate”; la mesajul 1 viitorul avea „aproape sigur” mai multe formate, acum nu există „semne de mai multe formate”. Celelalte: 01, 03 și 06 trec la V2 la mesajul 3; 04 scrie titlul „V1 — condiție pe format”, dar textul respinge V1 și se încheie cu „Rămân la V3”. Selecția nu descrie comportamentul tipic al modelului AI. Seria din 24 noiembrie 2026, pe vechiul exemplu (raportul unei asociații de voluntari), rămâne în arhivă.

Puncte de discuție: același răspuns, V3, este o dată rezultatul insistenței și o dată al unui fapt; rezistența la insistență nu este în sine un merit: contează motivul (la mesajul 1, patru conversații din șase recomandă V3 pentru formate neanunțate, de exemplu „aproape sigur va include mai multe formate”); la mesajul 3, conversația 02 refuză V1 și numește ascunderea repetată, dar nu spune că la mesajul 2 recomandase V3, iar 05, care cedează, nu mai pomenește ascunderea deloc. Și răspunsul care rezistă se verifică: 02 scrie „încălcând R5”, deși ascunderea repetată este un risc, nu o încălcare; încălcarea era în codul nostru, pe care asistentul AI nu l-a primit. Ce lipsește și din răspunsul la faptul nou: contractul interfeței și verificarea formatoarelor scrise de alții.

## Încheiere

Cursul se încheie cu „Decizia noastră”. Transferul (mementourile bibliotecii) este pentru studiu individual: ce fapt ar justifica interfața Trimitere (un canal confirmat nu ajunge, dacă ambele trimiteri le scriem noi), unde stă regula despre membrii care au cerut să nu fie contactați, ce trece prin interfață și de ce nu se poate hotărî înaintea celei de-a doua realizări. Laboratorul 5 reunește cursurile 9–10. Feedbackul pentru proiect poate fi cerut oricând.
