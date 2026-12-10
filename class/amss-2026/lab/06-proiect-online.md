---
title: "AMSS 2026/2027 — Laboratorul 6: Laborator deschis pentru proiect — online"
author: "Traian-Florin Șerbănuță"
lang: ro-RO
operation-names: [trage, destinatar]
---

# Ce facem azi

Laborator deschis pentru proiect, ultimul înainte de vacanță: **finalizarea proiectului, întrebări adresate profesorului și discuții între echipe.**

- **0–25 min:** deschidere și o încălzire în plen, pe Teams: citim dosarul de dimensiuni reduse al unui bot de Secret Santa, cu întrebările cursurilor 11–12.
- **25–90 min:** lucrați în echipă la dosarul vostru, pe canalul vostru obișnuit; întâlnirea rămâne deschisă pentru întrebări. Auditul în trei pași este un sprijin facultativ.
- **90–100 min:** reveniți în întâlnire; consemnați progresul și stabiliți pașii următori.

Deschideți repository-ul public al echipei, cel anunțat pe Teams. Puteți aduce și întrebări generale de proiectare, dincolo de proiectul vostru.

Nu este necesară o prezentare sau o repetiție de susținere. Laboratorul nu are punctaj separat și nu se predă nimic. Asistentul AI este opțional.

::: notes
Laboratorul rămâne deschis: echipele hotărăsc la ce lucrează. Încălzirea de 20 de minute dă un mod de a citi propriul dosar, cu întrebările cursurilor 11–12; cine are deja o listă de lucru o urmează pe a lui. Nu cerem prezentări, revizuiri prin rotație între echipe, repetiții sau predări.

**Organizare:** minutul 0 din 100; deschidere 0–5 (5 min): ce facem azi 2, citatul 1, recapitularea 2. 14 slide-uri cu copertă; Teams în plen, fără grupuri separate. La încălzire, răspunsurile se trimit în chat la semnal; apoi echipele lucrează pe canalele lor, iar întrebările vin în chatul întâlnirii. Puneți în chat linkul prezentării, plus adresa `/now` dacă porniți sesiunea sincronizată. []{.pace at=0 of=100 dur=2}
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

**Sistem existent:** înaintea unei schimbări scriem **comportamentul de păstrat**, ca scenarii. O **modificare locală** adaugă cerința nouă peste deciziile existente; o **revizuire** schimbă o **decizie anterioară** și tot ce depinde de ea. Ce nu a fost înregistrat nu poate fi inventat.

**Coerență:** cerințele, deciziile, verificările și sinteza spun același lucru. **Trasabilitate:** de la fiecare cerință există un drum până la decizia care o aplică și până la verificarea care o arată. În **tabelul de trasabilitate**, o cerință pe care nu o aplică nicio decizie este o **omisiune**; una pomenită fără verificare este o **afirmație**.

**Supraveghere:** verificăm fără să refacem. Ce lipsește din sinteză? Ce costă cel mai mult dacă este greșit? Un scenariu al nostru, urmărit până la capăt; o cerință, urmărită peste tot.

**Dosarul vostru** este de acum un sistem existent, iar sinteza lui este un rezumat: le citim cu aceleași întrebări.

::: notes
Recapitulăm fără exemplele cursurilor (catalogul de prețuri, garda de sărbători). Legătura cu proiectul: dosarul scris până azi are decizii anterioare și verificări care trebuie să rămână adevărate după fiecare corecție; sinteza lui este un rezumat, iar profesorul o citește înaintea interviului cum am citit noi rezumatul pachetului la cursul 12. Pagina proiectului cere același lucru: „identificatori și legături simple pentru a urmări o cerință până la decizia și verificarea ei”. Regulile de la curs sunt cerințele exemplelor; un dosar are și alte feluri de cerințe (cursul 3). Rezumatului de la curs îi corespunde sinteza dosarului. În dosar folosim cuvintele paginii proiectului: „cerințe” și „sinteză”.

**Organizare:** 2 min; ajungem la minutul 5. []{.pace dur=2}
:::

---

# Un dosar de Crăciun {.transition}

**5–25 min · Răspunsuri în chat, la semnal, apoi explicații în ștafetă**

Sinteza spune că totul este acoperit. Ce se poate verifica din ce afirmă?

::: notes
Un dosar de dimensiuni reduse, scris de noi: patru cerințe și contextul lor, trei decizii, trei verificări și o sinteză de trei propoziții. Îl citim în ordinea de la cursul 12: ce afirmă sinteza, ce costă cel mai mult, o cerință urmărită peste tot, un scenariu al nostru; apoi o schimbare, ca la cursul 11. Este un exemplu didactic, nu o captură AI și nu un model de dosar.

**Organizare:** minutul 5 din 100; interval 5–25 (20 min): cerințele și sinteza 4, deciziile și verificările 6, tabelul de trasabilitate 4, schimbarea 6. []{.pace at=5}
:::

---

# Secret Santa al echipei

Exemplu didactic: dosarul botului de Discord **„Moș Secret”**, care face tragerea la sorți de Secret Santa. Cerințele convenite cu organizatorul ([enunțul complet](https://github.com/traiansf/traiansf.github.io/blob/main/class/amss-2026/lab/scenarios/06-proiect/scenario.md)):

- **R1 (context):** participă cel puțin trei persoane, între ele și organizatorul.
- **R2 (un cadou):** fiecare dăruiește exact unei persoane, destinatarul lui, și primește de la exact una.
- **R3 (nu sieși):** nimeni nu își este propriul destinatar.
- **R4 (excluderi):** cei doi participanți dintr-o excludere nu își dăruiesc unul altuia.
- **R5 (secret):** botul îi spune fiecăruia, inclusiv organizatorului, numai numele propriului destinatar.

**Sinteza dosarului:** „Cerințele R1–R5 sunt acoperite de deciziile D1–D3 și verificate prin V1–V3. Tragerea se încheie întotdeauna, iar destinatarii rămân secreți.”

În chat, la semnal: **ce afirmă sinteza? Care afirmație ar costa cel mai mult dacă este greșită?**

::: notes
Sinteza face patru afirmații: cerințele sunt acoperite de decizii; sunt verificate; tragerea se încheie întotdeauna; destinatarii rămân secreți. Primele două sunt despre dosar și se verifică cu tabelul de trasabilitate; ultimele două sunt despre bot. Cea mai costisitoare: secretul. Este rostul jocului și nu se poate repara: odată ce cineva a văzut perechile, tragerea trebuie refăcută, iar cadourile poate au fost cumpărate. O tragere care nu se încheie se vede imediat și se poate relua. Întrebați apoi ce ar trebui să găsim în dosar pentru secret: o decizie care spune unde stau perechile și cine le poate citi și o verificare în care organizatorul încearcă să afle un destinatar și nu reușește. Nu arătați încă deciziile. R1 (context) descrie cadrul și nu o urmărim în tabel, dar „cel puțin trei” contează peste două slide-uri. Cu trei participanți, fiecare își deduce toată tragerea din propriul destinatar: R5 privește ce arată botul, nu ce pot deduce participanții.

**Organizare:** 4 min: 2 individual și în chat, 2 în ștafetă. Puneți în chat linkul enunțului. []{.pace dur=4}
:::

---

# Deciziile și verificările dosarului

**Cerințe.** R2 (un cadou): fiecare dăruiește o dată și primește o dată. R3 (nu sieși): nimeni nu își este propriul destinatar. R4 (excluderi): cei doi dintr-o excludere nu își dăruiesc unul altuia. R5 (secret): botul îi spune fiecăruia numai numele propriului destinatar.

**Decizii.** D1 (tragere): `trage()` amestecă lista participanților; dacă rezultatul încalcă R3 sau R4, o amestecă din nou. D2 (mesaje private): botul îi trimite fiecăruia numele destinatarului. D3 (foaia organizatorului): botul scrie perechile în foaia de calcul a organizatorului, pentru `destinatar(p)`.

**Verificări.** V1 (cinci participanți): fiecare nume apare o dată ca destinatar. V2 (o mie de trageri), cu cinci participanți și o excludere: R3 și R4, respectate de fiecare dată. V3 (întreabă din nou): `destinatar(Radu)` dă numele din mesajul lui Radu.

Individual, apoi în ștafetă: **desenați tabelul de trasabilitate: lângă fiecare cerință, decizia care o aplică și verificarea care o arată. Ce celulă rămâne goală? Ce decizie nu pornește de la nicio cerință?**

::: notes
Tabelul are patru rânduri, R2–R5, și două coloane; completați-l pe ecranul partajat, cu câte un coleg numit pentru fiecare rând, iar ceilalți trimit obiecțiile în chat. R2: D1, fiindcă lista amestecată este o permutare; V1 o arată pentru o tragere. R3 și R4: D1, care nu întoarce decât rezultate ce le respectă; V2 le arată pentru o singură stare de pornire. R5: D2 aplică numai prima parte, „îi spune fiecăruia numele propriului destinatar”; nicio verificare. D3 nu pornește de la nicio cerință: este o propunere a echipei (comoditatea celui care și-a pierdut mesajul), iar V3 verifică o decizie, nu o cerință. Mai mult, D3 contrazice R5. Dificultatea de urmărit: studenții pun V3 la R5, fiindcă „este despre destinatar”; întrebați ce ar vedea altfel organizatorul dacă V3 ar eșua. Pagina proiectului cere separarea cerințelor confirmate de propunerile echipei sau ale unui asistent AI: D3 este un exemplu.

**Organizare:** 6 min: 3 individual, 3 în ștafetă; ajungem la minutul 15. []{.pace dur=6}
:::

---

# Tabelul de trasabilitate

| Cerința | Decizia care o aplică | Verificarea care o arată |
|:----------------|:--------------------------------------|:-----------------------------|
| R2 (un cadou) | D1 (tragere): amestecă lista | V1 (cinci participanți) |
| R3 (nu sieși) | D1: amestecă din nou | V2 (o mie de trageri) |
| R4 (excluderi) | D1: amestecă din nou | V2, o singură excludere |
| R5 (secret) | D2 (mesaje private), în parte | **niciuna** |
| **niciuna** | **D3 (foaia organizatorului): contrazice R5** | V3 (întreabă din nou) |

**Un scenariu al nostru:** participă numai Irina, Matei și Oana; Irina și Oana au o excludere, deci nu își dăruiesc una alteia (R4). D1 amestecă lista din nou cât timp rezultatul încalcă R3 sau R4; fiecare primește de la exact o persoană (R2).

În chat, la semnal: **ce face `trage()`? Ce spunea sinteza?**

::: notes
Ultimul rând arată o decizie și o verificare fără cerință; sinteza spunea „destinatarii rămân secreți”, dar organizatorul, și el participant, citește toate perechile. Scenariul: Irina nu își poate dărui sieși și nici Oanei: îi rămâne Matei. Oanei îi rămâne tot Matei. Matei ar primi două cadouri, iar cineva niciunul, deci nicio tragere nu respectă R2–R4, iar D1 amestecă la nesfârșit. R1 (context) permite trei participanți; V2 avea cinci, unde 24 de permutări din 120 sunt bune și botul reușește, în medie, din cinci amestecări. Sinteza spunea „tragerea se încheie întotdeauna”: o afirmație fără verificare, și falsă. Ce răspunde botul când nicio tragere nu este posibilă, cerințele nu spun: este o întrebare pentru organizator, nu o decizie a echipei. Întrebați, ca la cursul 12: o corecție, câte locuri? Dacă perechile nu mai ajung la organizator, se schimbă D3, `destinatar(p)`, V3, sinteza și datele: cine păstrează perechile și cine le poate citi.

**Sursă:** `lab/scenarios/06-proiect/model/tragere.py`, rulat la 8 decembrie 2026, Python 3.10.11; `rezultate.txt`.

**Organizare:** 4 min: 2 individual și în chat, 2 în ștafetă; ajungem la minutul 19. []{.pace dur=4}
:::

---

# O schimbare: „nu ca anul trecut”

**C1 (anul trecut):** nimeni nu are același destinatar ca anul trecut. Tragerea de anul trecut s-a făcut cu bilețele dintr-o căciulă și nu a fost notată. Întrebați, participanții își amintesc: Irina i-a dăruit lui Matei, Matei Oanei, Oana lui Radu, Radu Sarei, iar Sara Irinei.

**O modificare locală:** perechile de anul trecut devin excluderi. **R4 (excluderi):** cei doi dintr-o excludere nu își dăruiesc unul altuia; Irina și Oana au deja o excludere. **D1 (tragere):** dacă rezultatul încalcă R3 (nu sieși) sau R4, botul amestecă lista din nou; fiecare primește de la exact o persoană (R2).

În chat, la semnal (răspunsul la 1), apoi în ștafetă:

1. Cu modificarea locală, cui mai poate dărui Irina? Dar Oana? Dar Matei? Ce face `trage()`?
2. Ce interzice modificarea locală fără ca C1 să o ceară?
3. **R5 (secret):** botul nu arată nimănui perechile celorlalți. Ce decizie anterioară revizuim ca, la anul, botul să cunoască tragerea de acum?

::: notes
1: Irinei îi rămâne numai Radu: anul trecut i-a dăruit lui Matei și a primit de la Sara, iar cu Oana are deja o excludere. Oanei îi rămâne numai Sara. Matei poate dărui lui Radu sau Sarei, amândoi deja destinatari: nicio tragere, iar D1 amestecă la nesfârșit. 2: R4 interzice în ambele sensuri; C1 cere numai să nu se repete destinatarul. Modificarea locală îi interzice și lui Matei să îi dăruiască Irinei. Scrisă ca regulă proprie, C1 lasă 5 trageri din 120; modificarea locală, niciuna. 3: anul acesta datele vin din amintiri, o sursă din afara sistemului; un participant nou nu are destinatar de anul trecut, iar al celui care nu își amintește rămâne necunoscut: nu ghicim. La anul, tragerea de acum trebuie să existe undeva: revizuim D3 (foaia organizatorului), adică cine păstrează perechile și cine le poate citi. Cu foaia, R5 este încălcată; fără nimic păstrat, C1 nu are date. Întrebare pentru organizator: secretul ține și după schimbul de cadouri? Scenarii de păstrare: V1 și V2 dau aceleași rezultate când nu există date de anul trecut.

**Sursă:** același model, secțiunea C1 din `rezultate.txt`.

**Organizare:** 6 min: 3 individual și în chat, 3 în ștafetă; ajungem la minutul 25. []{.pace dur=6}
:::

---

# Dosarul vostru {.transition}

**25–90 min · În echipă, pe canalul vostru; întrebările, în chatul întâlnirii**

Ce afirmă sinteza voastră și unde se vede?

::: notes
De aici, fiecare echipă lucrează la dosarul ei, pe canalul pe care lucrează de obicei (apel propriu, chat, document comun); întâlnirea rămâne deschisă. Auditul este un sprijin, nu o sarcină: o echipă care știe ce are de făcut își urmează planul. Pe Teams nu puteți trece pe la echipe: cereți fiecăreia, în chat, câte un rând despre ce lucrează, pe la minutele 45 și 70.

**Organizare:** minutul 25 din 100; interval 25–90 (65 min): auditul și criteriile, explicate, 5; lucru în echipă, întrebări și discuții 60. []{.pace at=25}
:::

---

# Auditul dosarului, în trei pași

Facultativ: un mod de a începe. Notițele rămân la voi. [Fișa auditului](https://github.com/traiansf/traiansf.github.io/blob/main/class/amss-2026/lab/scenarios/06-proiect/worksheet.md)

1. **Sinteza, lângă surse.** Fiecare membru notează trei afirmații ale sintezei. Pentru fiecare: unde sunt cerința, decizia și verificarea ei? O afirmație fără drum până la o verificare rămâne o afirmație.
2. **O cerință, urmărită peste tot.** Alegeți cerința a cărei pierdere ar costa cel mai mult și urmăriți-o prin dosar: modelul domeniului, contract sau invariant, stare și comportament, responsabil, verificare, sinteză. Unde un loc nu se aplică, spuneți de ce; unde se aplică și lipsește decizia, este o omisiune.
3. **O schimbare.** Alegeți o schimbare plauzibilă a unei cerințe. Ce trebuie să rămână la fel? Este de ajuns o modificare locală sau revizuiți o decizie anterioară?

La pasul 1 puteți folosi și un evaluator (agent AI de revizuire), într-un context nou: îi dați cerințele, modelele și verificările, nu numai sinteza. Constatările lui le verificați voi.

::: notes
Cei trei pași sunt verificările de pe slide-ul „Ce verificăm întâi?” (cursul 12) și întrebările cursului 11, mutate pe dosarul echipei. Pasul 1 costă zece minute și arată unde merită lucrat: fiecare membru citește singur, apoi echipa compară; afirmațiile pe care doi membri le înțeleg diferit sunt primele de lămurit. Pasul 2 produce un rând de tabel; azi ajunge unul, dus până la capăt. Pasul 3 este cerut de pagina proiectului („efectul schimbării unei cerințe”); întrebați și ce date sau materiale existente atinge schimbarea. Evaluatorul: pagina proiectului cere o revizuire într-un context nou, care primește specificația și proiectarea curente; la cursul 12 am văzut că un evaluator care primește numai rezumatul nu are cum să găsească omisiunea. Timpii din fișă (10, 15 și 15 minute) sunt orientativi.

**Organizare:** 3 min. Puneți în chat linkul fișei. []{.pace dur=3}
:::

---

# Cele cinci criterii, ca întrebări

| Criteriul dosarului | Întrebarea de azi |
|:--------------------------|:------------------------------------------------------------|
| **Formularea problemei și cerințe** | Fiecare cerință are un identificator, o sursă și un exemplu de acceptare? Care sunt doar propuneri ale echipei sau ale unui asistent AI? |
| **Modelarea domeniului** | Conceptele din cerințe au aceleași nume în model? Ce exemplu le distinge? |
| **Contracte și invarianți** | Cerința de la pasul 2: ce operație o aplică, ce contract sau invariant o păstrează, ce contraexemplu ați încercat? |
| **Stare și comportament** | Tranzițiile respectă regulile domeniului? Pe ce scenariu excepțional? |
| **Responsabilități, coeziune și cuplare** | Cine răspunde de fiecare regulă? La schimbarea aleasă, ce se schimbă și în câte locuri? |

::: notes
Criteriile sunt cele din pagina proiectului, cu aceleași nume; întrebările le citesc prin trasabilitate, fără să adauge cerințe. Peste toate stă întrebarea pasului 1: sinteza spune același lucru ca fișierele către care trimite? Validarea, compararea alternativelor și analiza schimbării se evaluează în cadrul celor cinci criterii, nu separat. Nu fiecare criteriu se aplică fiecărei cerințe (nu orice cerință privește tranziții): un loc care nu se aplică are nevoie de un motiv, nu de conținut. Nu există cote de diagrame, de șabloane sau de defecte: o celulă goală se rezolvă scriind decizia sau verificarea care lipsește ori notând-o ca întrebare deschisă, nu adăugând volum. Dacă o echipă întreabă „câte rânduri trebuie?”: atâtea câte cerințe ar costa mult dacă s-ar pierde.

**Organizare:** 2 min; ajungem la minutul 30. []{.pace dur=2}
:::

---

# Întrebări și discuții între echipe

**30–90 min · În echipă; întâlnirea rămâne deschisă pentru întrebări**

- **Când aveți o întrebare,** scrieți-o în chatul întâlnirii, cu numele echipei și linkul cerinței, deciziei sau verificării în cauză. Le luăm în ordine: echipa numită își partajează ecranul și spune ce este neclar și ce variante a luat în calcul.
- **Întrebările generale de proiectare** sunt binevenite, și dincolo de proiectul vostru.
- **Între echipe:** puteți ruga în chat o altă echipă să vă citească sinteza cinci minute și să vă scrie ce afirmație nu a putut urmări până la o verificare. Este la alegerea voastră; nu facem revizuiri prin rotație.
- **După laborator:** puteți cere feedback oricând, pe Teams, cu linkul materialului și întrebarea.

**Termen:** dosarul din repository trebuie definitivat cu aproximativ o săptămână înaintea interviului de susținere a proiectului, de la Laboratorul 7. Programarea echipelor se anunță pe Teams.

::: notes
Slide-ul rămâne pe ecranul partajat cât lucrează echipele. Luați întrebările în ordinea din chat și numiți echipa care urmează; celelalte echipe pot asculta. Răspundeți pornind de la materialul arătat pe ecranul echipei, nu de la o descriere a lui; întrebați „unde este scris?” și „ce verificare o arată?”. Nu rezolvați în locul echipei: numiți decizia de luat și variantele. Întrebările utile tuturor le puteți rezuma în chat, pe la minutul 60, fără prezentări. Lectura între echipe se face la cerere; nu organizați rotații. Întrebările fostului atelier de proiect (dimensiunea temei, împărțirea muncii, ce intră în sinteză) se discută aici, la cerere. Ce nu se lămurește azi continuă pe Teams.

**Organizare:** 60 min: lucru în echipă; la minutul 88 chemați echipele înapoi, în chat; ajungem la minutul 90. []{.pace dur=60}
:::

---

# Consemnați progresul și asumați-vă rezultatele

**90–100 min · În echipă, apoi anunțuri în plen, în întâlnire**

- Consemnați în repository deciziile și revizuirile de azi, astfel încât să se vadă contribuția fiecărui membru.
- Pentru fiecare constatare a auditului, notați ce faceți: acceptată, respinsă cu justificare sau lăsată deschisă.
- Stabiliți pașii următori și cine răspunde de fiecare.

Puteți folosi AI pentru dezvoltare și pentru commituri. Echipa verifică și își asumă conținutul publicat. Numărul de commituri nu aduce puncte.

Laboratorul nu are punctaj separat. La Laboratorul 7, profesorul definitivează punctajul pentru dosar prin interviul de susținere a proiectului, cu întrebări despre aspectele neclare.

::: notes
Dosarul se notează o singură dată, la Laboratorul 7; azi nu se predă și nu se notează nimic. O constatare lăsată deschisă are un nume lângă ea: cine o urmărește. Anunțați că programarea interviurilor și termenul dosarului vin pe Teams. Numărul de commituri nu măsoară contribuția.

**Organizare:** 10 min: 7 în echipă, 3 în plen pentru anunțuri, cu toți reveniți în întâlnire; încheiere la minutul 100. Nu faceți push pe `main` în timpul întâlnirii sincronizate. []{.pace dur=10}
:::
