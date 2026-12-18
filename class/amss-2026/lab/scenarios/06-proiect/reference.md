# Raționament de referință — Secret Santa pe Discord

Material de pregătire pentru [enunț](scenario.md), construit didactic; nu este o captură AI. Dosarul din enunț este scris de noi, cu omisiunile discutate mai jos; numerele vin din [modelul](model/tragere.py) rulat la 17 decembrie 2026 (Python 3.12.3) și sunt aceleași ca la 8 decembrie 2026; ieșirea este în [`model/rezultate.txt`](model/rezultate.txt).

## Ce afirmă sinteza

| Afirmația sintezei | Ce ar trebui să găsim în dosar | Ce găsim |
|---|---|---|
| „Cerințele R1–R5 sunt acoperite de deciziile D1–D3” | pentru fiecare cerință, o decizie care o aplică | R2–R4: D1; R5: D2, numai în parte, iar D3 o contrazice |
| „și verificate prin V1–V3” | pentru fiecare cerință, o verificare care o arată | R2: V1; R3 și R4: V2, pe o singură stare de pornire; R5: niciuna; V3 verifică D3 |
| „Tragerea se încheie întotdeauna” | un argument sau o verificare pentru orice participanți și excluderi permise de R1 și R4 | nimic; scenariul S1 o infirmă |
| „destinatarii rămân secreți” | o decizie despre unde stau perechile și cine le poate citi; un scenariu în care altcineva încearcă să afle un destinatar | D3 pune perechile la organizatoare; scenariul S2 o infirmă |

**Ce verificăm întâi.** Secretul costă cel mai mult dacă afirmația este greșită: este rostul jocului și nu se poate repara. Odată ce cineva a văzut perechile, tragerea trebuie refăcută, iar unele cadouri poate au fost cumpărate. O tragere care nu se încheie se vede imediat și se poate relua după o corecție. Cei trei pași de la cursul 12: sinteza lângă cerințe, un scenariu al nostru (S2, scris înainte de a vedea deciziile), o cerință urmărită peste tot; costul greșelii alege scenariul și cerința.

## Tabelul de trasabilitate

| Cerința | Decizia care o aplică | Verificarea care o arată | Constatare |
|---|---|---|---|
| R2 (un cadou) | D1: lista amestecată este o permutare a listei participanților, deci fiecare nume apare o dată ca destinatar | V1, pentru o tragere; argumentul despre permutare o stabilește pentru orice tragere întoarsă | susținută |
| R3 (nu sieși) | D1: un rezultat care o încalcă este aruncat, iar lista este amestecată din nou | V2, pentru o singură stare de pornire (cinci participanți, o excludere) | susținută pentru rezultatele întoarse; V2 arată mai puțin decât spune sinteza |
| R4 (excluderi) | D1, la fel | V2, cu o singură excludere | rezultatele întoarse o respectă; nimic nu arată că `trage()` întoarce întotdeauna un rezultat |
| R5 (secret) | D2 aplică numai prima parte, „botul îi spune fiecărui participant numai numele propriului destinatar” (V1 arată că mesajele au ajuns); **D3 o contrazice** | **niciuna** pentru secret | omisiune (partea a doua, secretul) și contradicție |
| **niciuna** | **D3 (foaia organizatoarei)** | V3 (întreabă din nou) | o propunere a echipei, prezentată ca decizie care acoperă cerințele |

Citit pe rânduri, tabelul arată cerințele fără decizie sau fără verificare. Citit pe coloane, arată deciziile și verificările care nu pornesc de la nicio cerință: D3 și V3. Pagina proiectului cere separarea cerințelor confirmate de propunerile echipei sau ale unui asistent AI; comoditatea celui care și-a pierdut mesajul poate fi o cerință bună, dar trebuie întrebată organizatoarea și cerința trebuie pusă lângă R5.

R1 (context) descrie cadrul și nu are un rând. Conține totuși un fapt de care depinde o afirmație a sintezei: participanții pot fi numai trei.

## Scenariile noastre

**S1 (trei participanți).** Participă Irina, Oana și Sara; Irina și Oana au declarat o excludere. Irina nu își poate dărui sieși (R3) și nici Oanei (R4): îi rămâne Sara. Oanei îi rămâne tot Sara. Sara ar primi două cadouri, iar cineva niciunul, deci R2 nu poate fi respectată: din cele 6 permutări, niciuna nu respectă R2–R4. D1 amestecă lista din nou „până când le respectă”, adică la nesfârșit; modelul se oprește după 100 000 de amestecări, ca să poată raporta. Afirmația „tragerea se încheie întotdeauna” este falsă pentru o stare de pornire pe care cerințele o permit. Cerințele nu spun ce trebuie să răspundă botul când nicio tragere nu este posibilă: este o întrebare pentru organizatoare.

V2 nu avea cum să arate acest lucru: cu cei cinci și excluderea (Irina, Oana), 24 de permutări din 120 respectă R2–R4, iar D1 reușește, în medie, din cinci amestecări (în rularea păstrată: 4,7 în medie, cel mult 35). O mie de trageri reușite dintr-o stare de pornire nu spun nimic despre celelalte (cursul 9: o verificare pe un model nu stabilește proprietatea pentru altul).

**S2 (organizatoarea).** După o tragere cu cei cinci, Sara deschide foaia de calcul în care botul a scris perechile (D3) și citește numele destinatarului oricărui alt participant: toate perechile sunt acolo. Sara este și ea participantă (R1): află și cine îi dăruiește ei. R5 este încălcată fără ca vreo verificare a dosarului să eșueze. R5 privește ce arată botul, nu ce pot deduce participanții: cu trei participanți, fiecare își deduce toată tragerea din propriul destinatar.

## Unde s-a pierdut fiecare lucru

- **Secretul (R5)** s-a pierdut între cerințe și decizii. D3 a fost adăugată pentru o nevoie pe care nimeni nu a exprimat-o și nu a fost pusă lângă R5. Sinteza nu a pierdut cerința: a repetat-o, ca afirmație, fără să aibă o verificare în spate. Este diferența dintre o cerință pomenită și o cerință urmărită.
- **Încheierea tragerii** nu a fost niciodată o cerință scrisă. D1 presupune, fără să o spună, că există o tragere care respectă R2–R4; V2 a fost aleasă cu o stare de pornire în care presupunerea este adevărată; sinteza a generalizat de la V2 la „întotdeauna”.
- **D3 și V3** arată o coerență internă: decizia are o verificare, iar verificarea trece. Coerența dintre părțile dosarului nu spune nimic despre cerințe (la cursul 12, pachetul era coerent cu rezumatul lui).

## O corecție, câte locuri?

**Pentru R5.** Dacă perechile nu mai ajung la organizatoare, se schimbă: D3 (perechile rămân în datele botului, pe care nu le citește niciun participant); contractul lui `destinatar(p)` (răspunde numai lui p, în privat); V3 (p își află din nou destinatarul, iar altcineva nu îl poate afla); o verificare nouă pentru R5 (scenariul S2); sinteza; datele și responsabilitatea lor (cine păstrează perechile, cine le poate citi). Șase locuri pentru o propoziție din cerințe. Rămâne o limită de scris în sinteză: cine administrează botul poate citi, tehnic, datele lui. Este acceptabil pentru organizatoare? Întrebarea i se pune ei, nu se rezolvă în dosar.

**Pentru încheiere.** Nu ajunge ca `trage()` să verifice întâi că există o tragere care respectă R2–R4: amestecarea repetată se încheie atunci cu probabilitatea 1, dar nu într-un număr mărginit de pași, iar o execuție care alege la nesfârșit rezultate respinse rămâne posibilă (cursul 9: finalizarea posibilă nu înseamnă progres). O propunere care se încheie întotdeauna: pentru un grup de cel mult zece participanți, `trage()` enumeră permutările participanților (120 la cinci participanți, 3 628 800 la zece), le păstrează pe cele care respectă R2–R4 și alege la întâmplare una dintre acestea. Dacă lista este goală, întoarce `refuz`, fără modificări, și numește excluderile. Ce urmează atunci (se renunță la o excludere, se amână tragerea) hotărăște organizatoarea. Pentru grupuri mai mari, enumerarea nu mai este practică: problema este un cuplaj perfect într-un graf bipartit (cine cui poate dărui), iar existența unei trageri se verifică fără enumerare. O variantă: excluderea care ar face tragerea imposibilă este refuzată la declarare, numai dacă lista participanților este deja închisă. Oricare ar fi alegerea, devine o cerință scrisă, cu scenariul S1 ca verificare.

## Schimbarea C1 — anul trecut

**Datele.** C1 cere tragerea de anul trecut, iar ea nu a fost notată. Singura sursă sunt amintirile participanților: fiecare știe cui i-a dăruit. Este o sursă din afara sistemului. Un participant nou nu are destinatar de anul trecut, deci C1 nu îl constrânge. Pentru cine nu își amintește, destinatarul de anul trecut este necunoscut: îl notăm ca necunoscut și spunem că pentru el C1 nu poate fi garantată; nu ghicim (cursul 11: ce nu a fost înregistrat nu poate fi inventat). Amintirile le strânge cineva, de obicei organizatoarea: dacă perechile de anul trecut mai sunt secrete după schimbul de cadouri este o ipoteză de confirmat cu organizatoarea: R5 nu spune până când ține secretul.

**Modificarea locală.** Perechile de anul trecut intră ca excluderi, peste deciziile existente: nu se schimbă nici D1, nici datele. Dar R4 interzice în ambele sensuri („cei doi nu își dăruiesc unul altuia”), iar C1 cere numai să nu se repete destinatarul. Cu amintirile din enunț (Irina i-a dăruit lui Matei, Matei Oanei, Oana lui Radu, Radu Sarei, Sara Irinei) și cu excluderea (Irina, Oana):

| Participant | Cui mai poate dărui, cu modificarea locală |
|---|---|
| Irina | Radu |
| Matei | Radu, Sara |
| Oana | Sara |
| Radu | Irina, Matei |
| Sara | Matei, Oana |

Irina îi dăruiește lui Radu, Oana Sarei; lui Matei nu îi mai rămâne niciun destinatar liber. Nicio permutare din 120 nu respectă cerințele, iar D1 amestecă la nesfârșit: modificarea locală scoate la iveală presupunerea ascunsă a lui D1, de data aceasta cu cinci participanți. Fără excluderea (Irina, Oana), modificarea locală lasă 2 trageri din 120.

**C1 ca o condiție proprie,** tot o modificare locală, în D1. Dacă este interzis numai destinatarul de anul trecut, 5 trageri din 120 respectă R2–R4 și C1 (13, fără excluderea Irinei și a Oanei). De exemplu: Irina → Radu, Matei → Irina, Oana → Sara, Radu → Matei, Sara → Oana. În această tragere Matei îi dăruiește Irinei, cadou pe care modificarea locală îl interzice, deși C1 îl permite. Greșeala nu este că prima modificare este locală, ci că refolosește o cerință care seamănă cu cea nouă, dar spune altceva. Cu numai 5 trageri posibile, în fiecare dintre ele cel puțin un participant care cunoaște regulile și tragerea de anul trecut poate deduce toată tragerea; R5 privește ce arată botul, deci nu este încălcată, dar merită spus organizatoarei.

**Revizuirea.** O modificare locală ajunge numai când informația de care are nevoie schimbarea există deja (cursul 11). Decizia anterioară de revizuit este D3 (ca la anul botul să cunoască tragerea de acum, ea trebuie păstrată: de cine și cine o poate citi?). În D1, condiția pentru C1 rămâne o modificare locală; oprirea când nicio tragere nu este posibilă este corecția cerută de S1, făcută separat (pasul 1 de mai jos). Cu foaia organizatoarei, R5 este încălcată; fără nimic păstrat, C1 nu va avea date nici la anul. De aici o întrebare pentru organizatoare, pe care C1 o face inevitabilă: secretul ține până la schimbul de cadouri sau și după? Se adaugă o dată nouă (destinatarul de anul trecut al fiecărui participant sau „necunoscut”) și un responsabil pentru ea.

**Scenarii de păstrare.** Cât timp nu există date de anul trecut, sunt permise aceleași trageri, iar V1 și V2 trec ca înainte de schimbare (tragerea este la întâmplare: se păstrează proprietatea, nu perechile); dacă `destinatar(p)` rămâne, V3 la fel. S1 și S2 nu sunt scenarii de păstrare: verifică dosarul corectat.

**În pași,** ca la cursul 11, fiecare cu ce schimbă și ce păstrează: (1) `trage()` se oprește cu `refuz` când nicio tragere nu este posibilă: o schimbare de comportament numai acolo unde azi nu există niciun rezultat; (2) perechile se mută din foaia organizatoarei în datele botului: o schimbare de comportament pentru organizatoare (S2 dă rezultatul așteptat), în timp ce V3 dă același rezultat; (3) tragerea de acum este păstrată pentru anul viitor, fără să schimbe ce se vede; (4) D1 verifică și C1: o schimbare de comportament, care exclude unele trageri permise azi. Spre deosebire de planul cursului 11, aici sunt trei schimbări de comportament, fiecare numită și făcută separat. După fiecare pas se rulează V1–V3 (V1 și V2 trec ca înainte cât timp nu există date de anul trecut).

## Rezultatele modelului

| Participanți și reguli | Trageri care respectă cerințele |
|---|---|
| trei participanți, fără excluderi | 2 din 6 |
| trei participanți, excluderea (Irina, Oana) — S1 | 0 din 6 |
| cinci participanți, fără excluderi | 44 din 120 |
| cinci participanți, excluderea (Irina, Oana) — V2 | 24 din 120 |
| C1 ca o condiție proprie, fără excluderi | 13 din 120 |
| C1 ca o condiție proprie, cu excluderea (Irina, Oana) | 5 din 120 |
| modificarea locală, fără excluderea (Irina, Oana) | 2 din 120 |
| modificarea locală, cu excluderea (Irina, Oana) | 0 din 120 |

V2, refăcută în model: 1000 de trageri cu D1, nicio încălcare a lui R3 sau R4. Modelul numără prin enumerarea permutărilor; D1 este rulată cu un generator de numere aleatoare pornit de la o valoare fixă, deci ieșirea este aceeași la fiecare rulare.

## Ce transferăm în dosarul echipei

Aceleași patru constatări se pot căuta în orice dosar: o cerință repetată în sinteză fără verificare; o afirmație generală („întotdeauna”, „toate”) sprijinită pe o verificare cu o singură stare de pornire; o decizie care nu pornește de la nicio cerință; o verificare care trece și arată altceva decât cerința lângă care stă. [Fișa auditului](worksheet.md) le caută în trei pași. Niciuna nu cere volum în plus: se rezolvă scriind decizia sau verificarea care lipsește, corectând sinteza ori notând o întrebare deschisă pentru beneficiar.
