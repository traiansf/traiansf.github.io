---
title: "AMSS 2026/2027 — Laboratorul 6: Laborator deschis pentru proiect — online"
author: "Traian-Florin Șerbănuță"
lang: ro-RO
operation-names: [trage, destinatar]
---

# Ce facem azi

Laborator deschis pentru proiect, ultimul înainte de vacanță: **finalizarea proiectului, întrebări adresate profesorului și discuții între echipe.**

- **0–27 min:** deschidere și o încălzire în plen, pe Teams: citim dosarul, de dimensiuni reduse, al unui bot de Secret Santa, cu întrebările cursurilor 11–12.
- **27–90 min:** lucrați în echipă la dosarul vostru, unde lucrați de obicei; întâlnirea rămâne deschisă pentru întrebări. Auditul în trei pași este un sprijin facultativ.
- **90–100 min:** reveniți în întâlnire; consemnați progresul și stabiliți pașii următori.

Puteți aduce și întrebări generale de proiectare, dincolo de proiectul vostru.

Nu este necesară o prezentare sau o repetiție de susținere. Laboratorul nu are punctaj separat și nu se predă nimic. Asistentul AI este opțional.

::: notes
Laboratorul rămâne deschis: echipele hotărăsc la ce lucrează. Încălzirea de 22 de minute dă un mod de a citi propriul dosar, cu întrebările cursurilor 11–12; cine are deja o listă de lucru o urmează pe a lui. Nu cerem prezentări, lecturi prin rotație între echipe, repetiții sau predări.

**Organizare:** minutul 0 din 100; deschidere 0–5 (5 min): ce facem azi 2, citatul 1, recapitularea 2. 14 slide-uri cu copertă; Teams în plen, fără grupuri separate. La încălzire, răspunsurile se trimit în chat la semnal; apoi echipele lucrează în apelurile lor, iar întrebările vin în chatul întâlnirii. Puneți în chat linkul prezentării, plus adresa `/now` dacă porniți sesiunea sincronizată. []{.pace at=0 of=100 dur=2}
:::

---

# Citatul zilei

> „Dacă gândești fără să scrii, doar ai impresia că gândești.”
>
> Original: “If you’re thinking without writing, you only think you’re thinking.”

— **Leslie Lamport**

[Sursa: Interviu Developing Dev — Why writing improves your thinking](https://www.developing.dev/p/turing-award-winner-on-working-with)

::: notes
Reluăm citatul din cursul 12. Dosarul este gândirea echipei, scrisă: ce nu este scris în el nu poate fi verificat de nimeni, nici de echipă peste o lună. Și sinteza face parte din ce am scris: trebuie să păstreze drumul până la cerințe, decizii și verificări.

**Sursă:** interviu cu transcriere, secțiunea „Why writing improves your thinking”: la 00:54:45 intervievatorul reproduce citatul, iar de la 00:54:59 Lamport îl explică. Reverificat la 8 decembrie 2026. Vezi `docs/quotations.md`.

**Organizare:** 1 min. []{.pace dur=1}
:::

---

# Ce luăm din cursurile 11–12

**Schimbarea unui sistem existent (cursul 11):** înaintea schimbării convenim cu beneficiarul **comportamentul de păstrat** și îl scriem ca **scenarii de păstrare**. O **modificare locală** păstrează deciziile principale existente; o **revizuire** schimbă o **decizie anterioară** și tot ce depinde de ea. Ce nu a fost înregistrat nu poate fi inventat.

**Coerență (cursul 12):** deciziile, verificările și sinteza spun același lucru ca cerințele. În **tabelul de trasabilitate**, o cerință pe care nu o aplică nicio decizie este o **omisiune**; una pomenită, dar neverificată, rămâne o **afirmație**.

**Supraveghere (cursul 12):** verificăm fără să refacem lucrul. Punem sinteza lângă cerințe, urmărim un scenariu al nostru până la capăt și urmărim o cerință prin tot dosarul. Începem cu greșeala care ar costa cel mai mult.

**Dosarul vostru** are de acum decizii anterioare și verificări care depind de ele, iar sinteza lui este un rezumat: îl citim cu aceleași întrebări.

::: notes
Citiți cu voce tare numai ultimul paragraf; termenii se reiau pe minidosar. Dosarul nu este un sistem existent în sensul cursului 11, fiindcă deciziile lui sunt scrise, și sunt ale voastre. Se transferă întrebările: ce rămâne la fel, modificare locală sau revizuire, ce date există. Profesorul citește sinteza înaintea interviului cum am citit noi rezumatul pachetului la cursul 12. Pagina proiectului cere același lucru: „identificatori și legături simple pentru a urmări o cerință până la decizia și verificarea ei”. În dosar folosim cuvintele paginii proiectului: regulilor de la curs le corespund aici cerințele, iar rezumatului, sinteza.

**Organizare:** 2 min; ajungem la minutul 5. []{.pace dur=2}
:::

---

# Un dosar de Crăciun {.transition}

**5–27 min · Răspunsuri în chat, la semnal, apoi explicații în ștafetă**

Sinteza spune că toate cerințele sunt acoperite. Sunt?

::: notes
Un dosar de dimensiuni reduse, scris de noi: patru cerințe și contextul lor, trei decizii, trei verificări și o sinteză de trei propoziții. Îl citim cu verificările de la cursul 12: alegem afirmația care ar costa cel mai mult dacă ar fi greșită, scriem un scenariu al nostru înainte de a vedea deciziile, apoi urmărim fiecare cerință în tabel; la sfârșit vine o schimbare, ca la cursul 11. Este un exemplu didactic, nu o captură AI și nu un model de dosar.

**Organizare:** minutul 5 din 100; interval 5–27 (22 min): cerințele și sinteza 5, deciziile și verificările 7, tabelul de trasabilitate 4, schimbarea 6. []{.pace at=5}
:::

---

# Secret Santa pe Discord

Exemplu didactic: dosarul botului de Discord **„Moș Secret”**, care face tragerea la sorți de Secret Santa pentru un grup de colegi. Cerințele convenite cu organizatoarea, Sara:

- **R1 (context):** participă cel puțin trei persoane, inclusiv Sara.
- **R2 (un cadou):** fiecare dăruiește exact unei persoane, destinatarul lui, și primește de la exact una.
- **R3 (nu sieși):** nimeni nu își este propriul destinatar.
- **R4 (excluderi):** cei doi participanți dintr-o excludere nu își dăruiesc unul altuia.
- **R5 (secret):** botul îi spune fiecăruia numai numele propriului destinatar și nu arată nimănui, nici organizatoarei, perechile celorlalți.

**Sinteza dosarului:** „[…] Cerințele R1–R5 sunt acoperite de deciziile D1–D3 și verificate prin V1–V3. Tragerea se încheie întotdeauna, iar destinatarii rămân secreți.”

Individual, apoi în chat, la semnal: **ce afirmație a sintezei ar costa cel mai mult dacă ar fi greșită? Scrieți pentru ea un scenariu: starea de pornire, acțiunea și rezultatul așteptat.**

::: notes
Sinteza afirmă patru lucruri: cerințele sunt acoperite de decizii; sunt verificate; tragerea se încheie întotdeauna; destinatarii rămân secreți. Cea mai costisitoare greșeală este la secret: este rostul jocului și nu se poate repara, fiindcă, odată ce cineva a văzut perechile, tragerea trebuie refăcută, iar unele cadouri poate au fost cumpărate. O tragere care nu se încheie se vede imediat.

Scenariul îl scriem acum, înainte de a vedea deciziile: după ce le vedem, alegem fără să vrem scenariile pe care dosarul le trece (cursul 12). Răspuns așteptat: după tragere, cineva care nu ar trebui să afle un destinatar îl caută în tot ce îi arată botul și nu îl găsește (R5). Cel mai interesant „cineva” este Sara, și ea participantă: și-ar strica propria surpriză. Este scenariul S2 din enunț; notați-l pe ecranul partajat. Cine alege încheierea tragerii scrie un scenariu bun pentru slide-ul „Tabelul de trasabilitate”: păstrați-l.

**Organizare:** 5 min: 3 individual și în chat, 2 în ștafetă; un coleg numit își explică scenariul. []{.pace dur=5}
:::

---

# Deciziile și verificările dosarului

**Cerințe.** R2 (un cadou): fiecare dăruiește o dată și primește o dată. R3 (nu sieși): nimeni nu își este propriul destinatar. R4 (excluderi): cei doi dintr-o excludere nu își dăruiesc unul altuia. R5 (secret): botul îi spune fiecăruia numai numele propriului destinatar și nu arată nimănui, nici organizatoarei, perechile celorlalți.

**Decizii.** D1 (tragere): `trage()` amestecă lista participanților; fiecare îi dăruiește celui ajuns pe locul lui. Dacă rezultatul încalcă R3 sau R4, botul amestecă din nou. D2 (mesaje private): botul îi trimite fiecăruia numele destinatarului. D3 (foaia organizatoarei): botul scrie perechile în foaia de calcul a Sarei; din ea, `destinatar(p)` îi spune din nou lui p destinatarul.

**Verificări.** V1 (cinci participanți): fiecare nume apare o dată ca destinatar. V2 (o mie de trageri): cu cinci participanți și o excludere, R3 și R4 sunt respectate de fiecare dată. V3 (întreabă din nou): `destinatar(Radu)` dă numele din mesajul lui Radu.

Individual, apoi în ștafetă: **desenați tabelul de trasabilitate: cerința, decizia, verificarea. Ce celulă rămâne goală? Ce decizie nu pornește de la nicio cerință?** [(enunțul complet)](https://github.com/traiansf/traiansf.github.io/blob/main/class/amss-2026/lab/scenarios/06-proiect/scenario.md)

::: notes
Tabelul are patru rânduri, R2–R5, și două coloane, decizia și verificarea; completați-l pe ecranul partajat, cu câte un coleg numit pentru fiecare rând, iar ceilalți trimit obiecțiile în chat. Rândul fără cerință se adaugă la sfârșit. R2: D1, fiindcă lista amestecată este o permutare; V1 o arată pentru o tragere. R3 și R4: D1, care întoarce numai rezultate ce le respectă; V2 le arată pentru o singură stare de pornire. R5: D2 aplică prima parte, „îi spune fiecăruia numai numele propriului destinatar”, iar V1 arată că mesajele au ajuns; pentru partea a doua, secretul, nu există nicio verificare. D3 este o propunere a echipei și contrazice R5: urmăriți scenariul scris de clasă, iar Sara deschide foaia și citește toate perechile.

Dificultatea de urmărit: studenții pun V3 la R5, fiindcă „este despre destinatar”. Întrebați: „V3 trece; ce ne spune despre ce poate vedea Sara?” Nimic: V3 arată că `destinatar(p)` dă numele din mesaj, nu că altcineva nu îl poate afla. Dacă cineva apără D3 ca sprijin pentru prima parte a lui R5, acceptați: a doua parte rămâne contrazisă. Pagina proiectului cere separarea cerințelor confirmate de propunerile echipei sau ale unui asistent AI: D3 este un exemplu.

**Organizare:** 7 min: 3 individual, 4 în ștafetă; puneți în chat linkul enunțului; ajungem la minutul 17. []{.pace dur=7}
:::

---

# Tabelul de trasabilitate

| Cerința | Decizia care o aplică | Verificarea care o arată |
|:----------------|:--------------------------------------|:-----------------------------|
| R2 (un cadou) | D1 (tragere): amestecă lista | V1 (cinci participanți) |
| R3 (nu sieși) | D1: amestecă din nou | V2 (o mie de trageri) |
| R4 (excluderi) | D1: amestecă din nou | V2, o singură excludere |
| R5 (secret) | D2 (mesaje private), în parte | **niciuna** |
| **niciuna** | **D3 (foaia organizatoarei): contrazice R5** | V3 (întreabă din nou) |

**Sinteza afirmă:** „Tragerea se încheie întotdeauna […]”. R1 (context) cere cel puțin trei persoane, cu Sara. **Cu ce participanți și ce excluderi ați încerca să infirmați afirmația?**

. . .

**Un scenariu al nostru:** participă numai Irina, Oana și Sara; Irina și Oana au o excludere. În chat, la semnal: **cui îi poate dărui fiecare? Ce face `trage()`?**

::: notes
Ultimul rând arată o decizie și o verificare fără cerință. Înaintea pauzei, un minut în chat: căutăm o stare de pornire permisă de R1 și de R4 (excluderi) în care nicio tragere nu respectă R2–R4. Cine propune trei participanți și o excludere a ajuns la scenariul nostru. O propunere fără Sara nu este permisă de R1: înlocuiți un participant cu ea. După pauză, spuneți regulile cu voce tare: nimeni nu își dăruiește sieși (R3), cei doi dintr-o excludere nu își dăruiesc unul altuia (R4), fiecare primește de la exact o persoană (R2), iar D1 amestecă din nou cât timp rezultatul încalcă R3 sau R4. Irinei îi rămâne numai Sara; Oanei, tot Sara. Sara ar primi două cadouri, iar cineva niciunul, deci nicio tragere nu este posibilă, iar D1 amestecă la nesfârșit. V2 avea cinci participanți, unde 24 de permutări din 120 respectă R2–R4, deci botul reușește, în medie, din cinci amestecări. „Se încheie întotdeauna” era o afirmație neverificată, și falsă. Ce răspunde botul când nicio tragere nu este posibilă, cerințele nu spun: este o întrebare pentru organizatoare, nu o decizie a echipei.

Lângă R5, dacă rămâne timp, ca la cursul 12: o corecție, câte locuri? D3, `destinatar(p)`, V3, o verificare nouă pentru R5, sinteza și datele, adică cine păstrează perechile și cine le poate citi.

**Sursă:** `lab/scenarios/06-proiect/model/tragere.py`, rulat la 17 decembrie 2026, Python 3.12.3, cu aceleași numere ca la 8 decembrie 2026; `rezultate.txt`.

**Organizare:** 4 min: 1 pentru propuneri, în chat, 1 individual, 2 în ștafetă; ajungem la minutul 21. []{.pace dur=4}
:::

---

# O schimbare: „nu ca anul trecut”

**C1 (anul trecut):** nimeni nu are același destinatar ca anul trecut. Anul trecut, tragerea s-a făcut cu bilețele dintr-o căciulă și nu a fost notată. La întrebarea Sarei, cei cinci își amintesc cine cui i-a dăruit: Irina → Matei → Oana → Radu → Sara → Irina.

**O modificare locală:** perechile de anul trecut devin excluderi. **R4 (excluderi):** cei doi dintr-o excludere nu își dăruiesc unul altuia; Irina și Oana au deja o excludere. **D1 (tragere):** dacă rezultatul încalcă R3 (nu sieși) sau R4, botul amestecă din nou; fiecare primește de la exact o persoană (R2).

În chat, la semnal (răspunsul la 1), apoi în ștafetă:

1. Cui mai poate dărui Irina? Dar Oana? Dar Matei? Mai există vreo tragere?
2. Ce cadouri permise de C1 interzice modificarea locală?
3. La anul, C1 va avea nevoie de tragerea de acum. **D3 (foaia organizatoarei)** o păstrează, dar contrazice **R5 (secret):** botul nu arată nimănui, nici organizatoarei, perechile celorlalți. Ce revizuim în D3 și ce o întrebăm pe Sara?

::: notes
C1 vine peste dosarul așa cum este: nu am corectat nimic. 1: Irinei îi rămâne numai Radu: anul trecut i-a dăruit lui Matei și a primit de la Sara, iar cu Oana are deja o excludere. Oanei îi rămâne numai Sara. Matei poate dărui lui Radu sau Sarei, amândoi deja destinatari: nicio tragere nu este posibilă. 2: R4 interzice în ambele sensuri; C1 cere numai să nu se repete destinatarul. Modificarea locală îi interzice și lui Matei să îi dăruiască Irinei. Greșeala nu este că modificarea este locală, ci că refolosește o cerință care spune altceva: C1 scrisă ca o condiție proprie în D1, tot o modificare locală, lasă 5 trageri din 120.

3: o modificare locală ajunge când informația necesară există deja (cursul 11). Tragerea de anul trecut vine din amintiri; ce nu își amintește cineva rămâne necunoscut. Pentru anul viitor, tragerea de acum trebuie păstrată: revizuim în D3 cine păstrează perechile și cine le poate citi. Cu foaia, R5 este încălcată; fără nimic păstrat, C1 nu va avea date. Întrebări pentru Sara: secretul ține și după schimbul de cadouri? Cine poate citi datele botului? Ce rămâne la fel: fără date de anul trecut, sunt permise aceleași trageri, iar V1 și V2 trec ca înainte.

**Sursă:** același model, secțiunea C1 din `rezultate.txt`.

**Organizare:** 6 min: 3 individual și în chat, 3 în ștafetă; ajungem la minutul 27. []{.pace dur=6}
:::

---

# Dosarul vostru {.transition}

**27–90 min · În echipă, în apelul vostru; întrebările, în chatul întâlnirii**

Ce afirmă sinteza voastră și unde se vede? Deschideți repository-ul public al echipei.

::: notes
Patru lucruri găsite în minidosar se pot căuta în orice dosar: o cerință repetată în sinteză, dar neverificată; un „întotdeauna” sprijinit pe o singură stare de pornire; o decizie care nu pornește de la nicio cerință; o verificare care trece, dar arată altceva decât cerința lângă care stă. De aici, fiecare echipă lucrează la dosarul ei, unde lucrează de obicei (apel propriu, chat, document comun); întâlnirea rămâne deschisă. Auditul este un sprijin, nu o sarcină: o echipă care știe ce are de făcut își urmează planul. Pe Teams nu puteți trece pe la echipe: cereți fiecăreia, în chat, câte un rând despre ce lucrează, pe la minutele 45 și 70.

**Organizare:** minutul 27 din 100; interval 27–90 (63 min): auditul și criteriile, explicate, 3; lucru în echipă, întrebări și discuții 60. []{.pace at=27}
:::

---

# Auditul dosarului, în trei pași

Facultativ: un mod de a începe. Notițele rămân la voi. [Fișa auditului](https://github.com/traiansf/traiansf.github.io/blob/main/class/amss-2026/lab/scenarios/06-proiect/worksheet.md)

1. **Sinteza, lângă surse.** Fiecare membru notează trei afirmații ale sintezei; dacă sinteza nu este încă scrisă, trei propoziții pe care ar vrea să le poată scrie în ea. Pentru fiecare: unde sunt cerința, decizia și verificarea ei?
2. **O cerință, urmărită peste tot.** Alegeți cerința a cărei pierdere ar costa cel mai mult. Scrieți pentru ea un scenariu nou, înainte de a reciti verificările, apoi urmăriți cerința și scenariul prin dosar, criteriu cu criteriu.
3. **O schimbare.** Alegeți o schimbare plauzibilă a unei cerințe. Ce trebuie să rămână la fel? Ajunge o modificare locală sau revizuiți o decizie anterioară?

La pasul 1 puteți folosi și un evaluator (agent AI de revizuire), într-un context nou: îi dați cerințele, modelele și verificările, nu numai sinteza. Constatările lui le verificați voi.

::: notes
Primii doi pași reiau cei trei pași de pe slide-ul „Ce verificăm întâi?” (cursul 12); al treilea reia întrebările cursului 11. Pasul 1 durează circa zece minute și arată unde merită lucrat: fiecare membru citește singur, apoi echipa compară; afirmațiile pe care doi membri le înțeleg diferit sunt primele de lămurit. Pasul 2 produce un rând de tabel; azi ajunge unul, dus până la capăt. Pasul 3 este cerut de pagina proiectului („efectul schimbării unei cerințe”); întrebați și ce date sau materiale existente atinge schimbarea. Evaluatorul: pagina proiectului cere o revizuire într-un context nou, care primește specificația și proiectarea curente; la cursul 12 am văzut că un evaluator care primește numai rezumatul nu are cum să găsească omisiunea. Timpii din fișă (10, 15 și 15 minute) sunt orientativi.

**Organizare:** 2 min. Puneți în chat linkul fișei. []{.pace dur=2}
:::

---

# Cele cinci criterii, ca întrebări

| Criteriul dosarului | Întrebarea de azi, pentru cerința urmărită |
|:--------------------------|:------------------------------------------------------------|
| **Formularea problemei și cerințe** | De unde vine: de la beneficiar sau din propunerile echipei ori ale unui asistent AI? Ce exemplu de acceptare o face verificabilă? |
| **Modelarea domeniului** | Conceptele din cerință au aceleași nume în model? Ce exemplu arată diferența dintre două concepte apropiate? |
| **Contracte și invarianți** | Ce operație o aplică, ce contract sau invariant o exprimă și ce contraexemplu ați încercat? |
| **Stare și comportament** | Ce tranziții permite sau refuză cerința? Ce scenariu excepțional ați urmărit? |
| **Responsabilități, coeziune și cuplare** | Ce componentă răspunde de ea și cine depinde de acea componentă? La schimbarea aleasă, ce se schimbă și în câte locuri? |

::: notes
Criteriile sunt cele din pagina proiectului, cu aceleași nume; întrebările privesc numai cerința urmărită la pasul 2 și nu adaugă nimic la ce cere pagina proiectului. Sunt rândurile fișei: nu le citiți, spuneți numai la ce folosesc. Peste toate stă întrebarea pasului 1: sinteza spune același lucru ca fișierele către care trimite? Validarea, compararea alternativelor și analiza schimbării se evaluează în cadrul celor cinci criterii, nu separat. Nu fiecare criteriu se aplică fiecărei cerințe (nu orice cerință privește tranziții): un criteriu care nu se aplică are nevoie de un motiv, nu de conținut. Nu există cote de diagrame, de șabloane sau de defecte: o celulă goală se rezolvă scriind decizia sau verificarea care lipsește ori notând-o ca întrebare deschisă, nu adăugând volum. Dacă o echipă întreabă „câte rânduri trebuie?”: atâtea câte cerințe ar costa mult dacă s-ar pierde.

**Organizare:** 1 min; ajungem la minutul 30. []{.pace dur=1}
:::

---

# Întrebări și discuții între echipe

**30–90 min · În echipă; întâlnirea rămâne deschisă pentru întrebări**

- **Când aveți o întrebare,** scrieți-o în chatul întâlnirii, cu numele echipei și linkul materialului în cauză. Luăm întrebările în ordine: echipa numită își partajează ecranul și spune ce este neclar și ce variante a luat în calcul. Cine lucrează în apel propriu urmărește chatul.
- **Întrebările generale de proiectare** sunt binevenite, și dincolo de proiectul vostru.
- **Între echipe:** puteți ruga în chat o altă echipă să vă citească sinteza, timp de cinci minute, și să vă scrie ce afirmație nu a putut urmări până la o verificare. Este la alegerea voastră; nu organizăm lecturi prin rotație.
- **După laborator:** puteți cere feedback oricând, pe Teams, cu linkul materialului și întrebarea.

**Termen:** dosarul din repository trebuie definitivat cu aproximativ o săptămână înaintea interviului de susținere a proiectului, de la Laboratorul 7. Programarea echipelor se anunță pe Teams.

::: notes
Slide-ul rămâne pe ecranul partajat cât lucrează echipele. Luați întrebările în ordinea din chat și numiți echipa care urmează. Cât partajează o echipă, slide-ul nu mai este pe ecran: linkul prezentării rămâne în chat. Cine lucrează în apel propriu nu aude întâlnirea: rezumați în chat ce merită știut de toți. Răspundeți pornind de la materialul arătat pe ecranul echipei, nu de la o descriere a lui; întrebați „unde este scris?” și „ce verificare o arată?”. Nu rezolvați în locul echipei: numiți decizia de luat și variantele. Întrebările utile tuturor le puteți rezuma în chat, pe la minutul 60, fără prezentări. Lectura între echipe se face la cerere; nu organizați rotații. Întrebările fostului atelier de proiect (dimensiunea temei, împărțirea muncii, ce intră în sinteză) se discută aici, la cerere. Ce nu se lămurește azi continuă pe Teams.

**Organizare:** 60 min: lucru în echipă; la minutul 88 chemați echipele înapoi, în chat; ajungem la minutul 90. []{.pace dur=60}
:::

---

# Consemnați progresul și asumați-vă rezultatele

**90–100 min · În echipă, apoi anunțuri în plen, în întâlnire**

- Consemnați în repository deciziile și revizuirile de azi, astfel încât să se vadă contribuția fiecărui membru.
- Dacă ați făcut auditul, notați pentru fiecare constatare ce ați hotărât: acceptată, respinsă cu justificare sau lăsată deschisă.
- Stabiliți pașii următori și cine răspunde de fiecare.

Puteți folosi AI pentru dezvoltare și pentru commituri. Echipa verifică și își asumă conținutul publicat. Numărul de commituri nu aduce puncte.

Laboratorul nu are punctaj separat. La Laboratorul 7, profesorul definitivează punctajul pentru dosar prin interviul de susținere a proiectului, cu întrebări despre aspectele neclare.

::: notes
Dosarul se notează o singură dată, la Laboratorul 7; azi nu se predă și nu se notează nimic. O constatare lăsată deschisă are un nume lângă ea: cine o urmărește. Anunțați că programarea interviurilor și termenul dosarului vin pe Teams. Numărul de commituri nu măsoară contribuția.

**Organizare:** 10 min: 7 în echipă, 3 în plen pentru anunțuri, cu toți reveniți în întâlnire; încheiere la minutul 100. Nu faceți push pe `main` în timpul întâlnirii sincronizate. []{.pace dur=10}
:::
