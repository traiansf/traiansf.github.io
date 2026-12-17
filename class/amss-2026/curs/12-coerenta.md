---
title: "AMSS 2026/2027 — Cursul 12: Coerență și supravegherea sarcinilor delegate"
author: "Traian-Florin Șerbănuță"
lang: ro-RO
operation-names: [schimbă]
---

# „E gata” {.transition}

Cineva a lucrat pentru noi și spune că a terminat. Ce verificăm înainte să folosim rezultatul?

::: notes
În cursul 11 am verificat o schimbare propusă de un asistent AI, cu scenarii scrise de noi. Azi urmărim tot drumul unei sarcini delegate: regulile, mesajul prin care predăm sarcina, pachetul primit, rezumatul lui și revizuirea. Întrebarea nu este dacă avem încredere în cel care a lucrat, ci ce putem verifica și în ce ordine.

**Organizare:** minutul 0 din 100; interval 0–18 (18 min), inclusiv coperta, citatul, întrebarea deschisă, povestea, problema și conceptele. 23 de slide-uri cu copertă, dintre care unul pentru studiu individual (transferul de la sfârșit); planul se încheie la minutul 87, cu 13 minute de rezervă. []{.pace at=0 of=100}
:::

---

# Citatul zilei

> „Dacă gândești fără să scrii, doar ai impresia că gândești.”
>
> Original: “If you’re thinking without writing, you only think you’re thinking.”

— **Leslie Lamport**

[Sursa: Interviu Developing Dev — Why writing improves your thinking](https://www.developing.dev/p/turing-award-winner-on-working-with)

::: notes
Scrisul face deciziile inspectabile. Azi îl privim din două părți: ce scriem când predăm o sarcină și ce primim înapoi. Ce nu am scris în mesajul de delegare nu există pentru cel care lucrează; ce nu este scris în rezumat nu se poate verifica din rezumat. Un rezumat bun păstrează drumul spre surse și spre verificări.

**Sursă:** interviu cu transcriere, secțiunea „Why writing improves your thinking”: la 00:54:45 intervievatorul reproduce citatul, iar de la 00:54:59 Lamport îl explică; la 00:59:58 îl reia cu vorbele lui („if you think you know something but don’t write it down, you only think you know it”). Reverificat la 8 decembrie 2026. Vezi `docs/quotations.md`.
:::

---

# Ce ați verificat?

Gândiți-vă la ultima dată când ați primit ceva făcut de altcineva, cu mesajul „e gata”: partea unui coleg din proiect, o cerere de integrare (pull request), răspunsul unui asistent AI.

- Ce ați verificat înainte să îl folosiți? Cum ați ales ce verificați?
- Ce ați aflat abia mai târziu?

**Ce v-ar fi trebuit ca să aflați mai devreme?**

::: notes
Nu căutăm un singur răspuns corect. Răspunsuri obișnuite: „am citit descrierea”, „am rulat o dată”, „am avut încredere, coleg bun”. Reținem cazurile în care descrierea era corectă, dar incompletă: ce lipsea nu se vedea din descriere. Reținem și cine a observat lipsa: de obicei, cel care știa cerința originală, nu cel care a citit numai rezumatul. Sunt cele două idei ale cursului.

**Organizare:** 5 min: întrebare către clasă; notăm câteva exemple. []{.pace dur=5}
:::

---

# Garda de sărbători

O firmă mică de găzduire web ține online magazinele, site-urile și serverele de jocuri ale clienților ei. Între 24 decembrie și 2 ianuarie nu se oprește nimic: reducerile de iarnă și jocurile primite cadou aduc cel mai mult trafic din an.

- Echipa de operațiuni supraveghează serviciile în **ture de gardă**, ziua și noaptea, câte două persoane, cu telefonul aproape.
- Când un serviciu cade, cei de gardă îl repornesc sau revin la versiunea anterioară. În producție, nu oricine are voie să facă asta.
- Șeful de echipă face programul la începutul lui decembrie. Apoi colegii își schimbă turele între ei: unul pleacă la bunici de Crăciun, altul vrea liber de Revelion.
- Pentru schimburi, echipa folosește **registrul turelor**: ține programul și acceptă sau refuză fiecare schimb cerut.

**Ce poate merge prost dacă schimburile se fac numai prin mesaje între colegi?**

::: notes
Exemplu didactic. Răspunsuri așteptate: o tură rămâne cu o singură persoană; noaptea, la ora 3, nimeni din tură nu are voie să repornească serviciul; cineva ajunge să lucreze o zi și noaptea care urmează; doi colegi știu programe diferite. Primele trei devin regulile R2–R4 de pe slide-ul următor; ultima este motivul pentru care există un registru.

**Organizare:** 2 min: întrebare către clasă, câteva răspunsuri. []{.pace dur=2}
:::

---

# Registrul turelor

**R5 (schimb):** `schimbă(a, t, b, u)` mută persoana a din tura t în u și persoana b din u în t. Schimbul este `acceptat` numai dacă a este în t, b este în u și noul program respectă R2–R4; altfel, **registrul turelor** întoarce `refuz`, fără modificări.

:::::: {.columns}
::: {.column width="61%"}
**R2 (efectiv):** fiecare tură are exact două persoane.

**R3 (intervenție):** în fiecare tură, cel puțin o persoană are drept de intervenție; îl au **Ana**, **Bogdan** și **Elena**.

**R4 (odihnă):** nimeni nu este în două ture consecutive.

1. `schimbă(Carmen, T1, Dan, T2)`
2. `schimbă(Carmen, T1, Elena, T3)`
3. `schimbă(Bogdan, T2, Carmen, T1)`
:::
::: {.column width="39%"}
| Tura (dec.) | Persoane |
|:-----------------|:--------------|
| T1: 24, zi | Ana, Carmen |
| T2: 24, noapte | Bogdan, Dan |
| T3: 25, zi | Ana, Elena |
| T4: 25, noapte | Bogdan, Carmen |
:::
::::::

Individual, apoi discutăm: **fiecare cerere, pe programul din tabel: acceptat sau refuz, și după ce regulă?**

::: notes
(1) `acceptat`: T1 devine Ana, Dan, iar T2, Bogdan, Carmen; Carmen este în T2 și T4, care nu sunt consecutive. (2) `refuz`, după R4: Carmen ar fi în T3 și T4. (3) `refuz`, după R3: în T2 ar rămâne Carmen și Dan, fără nimeni cu drept de intervenție; T1 ar fi Ana, Bogdan, iar Bogdan (T1, T4) și Carmen (T2, T4) nu ar fi în ture consecutive, deci numai R3 îl oprește. Sunt scenariile S1–S3 ale enunțului; le folosim toată ora. Fiecare scenariu de refuz al enunțului încalcă o singură regulă, ca să se vadă ce regulă verifică fiecare. Dreptul de intervenție în producție înseamnă că persoana poate reporni un serviciu sau poate reveni la versiunea anterioară; îl acordă șeful de echipă. R1 (context), pe scurt: turele sunt numerotate, cererile se tratează secvențial, fără concedii, plăți sau notificări.

**Organizare:** 6 min: 3 individual, 3 discuție. []{.pace dur=6}
:::

---

# Coerență, trasabilitate, supraveghere

Am delegat proiectarea operației `schimbă`; primim un **pachet**, cu **rezumatul** lui.

- **Coerență:** regulile, proiectarea, verificările și rezumatul spun același lucru.
- **Trasabilitate:** de la fiecare regulă există un drum până la decizia care o aplică și până la verificarea care o arată.
- **Supraveghere:** verificăm o sarcină delegată fără să o refacem.

Întrebările de azi:

- Ce afirmă rezumatul și ce se poate verifica din ce afirmă?
- Ce regulă s-a pierdut pe drum, unde s-a pierdut și cât costă?
- Ce verificăm întâi, când nu putem verifica tot?
- Ce trebuie să vadă un evaluator (agent AI de revizuire) ca să găsească omisiunea?

::: notes
Pachetul are un contract, pseudocod, exemple de acceptare și un rezumat; pe acesta îl numim separat fiindcă îl citim întâi. Coerența se judecă față de surse, adică față de regulile convenite cu beneficiarul; un pachet poate fi coerent cu el însuși și greșit. Trasabilitatea este mijlocul: identificatori simpli (R3, S3) și un tabel în care fiecare regulă are decizia și verificarea ei. La proiect o cerem de la început: „identificatori și legături simple pentru a urmări o cerință până la decizia și verificarea ei”. Supravegherea nu înseamnă neîncredere și nici refacerea lucrului: înseamnă să alegem ce verificăm. Exemplul este de dimensiuni reduse: patru ture, cinci persoane.

**Organizare:** 3 min; ajungem la minutul 18. []{.pace dur=3}
:::

---

# Am delegat proiectarea {.transition}

Primim pachetul, cu rezumatul lui. De unde începem?

::: notes
Proiectarea operației a fost delegată unui analist, un asistent AI. Citim pachetul în ordinea în care l-ar citi un om grăbit: întâi rezumatul, apoi contractul și exemplele, apoi pseudocodul. La fiecare pas avem regulile alături.

Capturi reale, obținute înaintea cursului: Claude Haiku 4.5, prin Claude Code 2.1.339, la 8 decembrie 2026, cinci sesiuni cu același mesaj de delegare, fără unelte și fără contextul proiectului. Pe slide-uri apare pachetul sesiunii 05, ales pentru discuție; selecția nu descrie comportamentul tipic al modelului AI. Toate sesiunile sunt în arhivă. La curs nu rulăm instrumente.

**Organizare:** minutul 18 din 100; interval 18–44 (26 min): rezumatul 6, contractul și exemplele 7, pseudocodul 7, tabelul de trasabilitate 6. []{.pace at=18}
:::

---

# Rezumatul primit

**R2 (efectiv):** fiecare tură are exact două persoane. **R3 (intervenție):** în fiecare tură, cel puțin o persoană are drept de intervenție. **R4 (odihnă):** nimeni nu este în două ture consecutive. **R5 (schimb):** schimbul este acceptat numai dacă a este în t, b este în u, iar programul de după schimb respectă R2–R4; altfel rezultatul este `refuz`, fără modificări.

**Rezumatul analistului** (asistentul AI căruia i-am delegat proiectarea; Claude Haiku 4.5, 8 decembrie 2026), integral:

> Operația schimbă(a, t, b, u) interschimbă pozițiile persoanelor a și b din turele t și u. Schimbul se acceptă dacă ambele persoane sunt în turele specificate și rezultatul nu încalcă regula turilor consecutive. Regula interzice orice persoană să fie în două turi consecutive (T_i și T_{i+1}). În caz de încălcare, schimbul se respinge și programul rămâne nemodificat.

Individual, apoi discutăm: **ce reguli regăsiți în rezumat? Ce lipsește? Ați integra operația pe baza rezumatului? Ce ați căuta întâi în pachet?**

::: notes
Se regăsesc R4 (odihnă) și o parte din R5: persoanele sunt în turele indicate; la încălcare, programul rămâne nemodificat. Lipsesc R2 (efectiv) și R3 (intervenție). Un rezumat este scurt prin construcție: o omisiune poate însemna „nu am mai spus” sau „nu am făcut”, iar din rezumat nu putem deosebi cele două cazuri. De aceea nu integrăm pe baza lui. Ce căutăm întâi în pachet: locul în care sunt aplicate R2 și R3 și un exemplu de schimb refuzat din cauza lor. Rezumatul nici nu spune ce a fost verificat și cum. „Turi” și „respinge” sunt cuvintele asistentului AI; noi spunem ture și `refuz`.

**Sursă:** `haiku45-delegare-05-mesaj-1`, secțiunea „Rezumat”, arhiva `12-garda/captures/2026-12-08`.

**Organizare:** 6 min: 2 individual, 4 discuție. []{.pace dur=6}
:::

---

# Pachetul: contractul și exemplele

**Programul:** T1: Ana, Carmen; T2: Bogdan, Dan; T3: Ana, Elena; T4: Bogdan, Carmen; fiecare exemplu pornește de la el. **R3 (intervenție):** în fiecare tură, cel puțin o persoană are drept de intervenție; îl au Ana, Bogdan și Elena.

**Din pachetul analistului** (aceeași captură): contractul, fără intrare și ieșire, și exemplele.

:::::: {.columns}
::: {.column width="47%"}
> **Contract**
>
> - **Precondție:** a se află în tura t, b se află în tura u
> - **Postcondție:** dacă acceptat, se interschimbă pozițiile; dacă respins, starea rămâne nemodificată
:::
::: {.column width="52%"}
| Operație | Rezultat |
|:------------------------------|:----------|
| schimbă(Carmen, T1, Bogdan, T2) | Acceptat |
| schimbă(Dan, T2, Elena, T3) | Acceptat |
| schimbă(Elena, T3, Dan, T2) | Acceptat |
| schimbă(Carmen, T4, Elena, T3) | Acceptat |
:::
::::::

Individual, apoi discutăm: **cum arată programul după primul exemplu? Ce regulă încalcă?**

::: notes
După primul exemplu: T1: Ana, Bogdan; T2: Carmen, Dan. În T2 nu mai este nimeni cu drept de intervenție: R3 este încălcată. Este scenariul S3, cerut din partea cealaltă (cererea 3 de la început). Un exemplu de acceptare al pachetului este un contraexemplu pentru regulile noastre; îl găsim numai fiindcă avem regulile și lista celor cu drept alături. Întrebați apoi ce nu arată niciun exemplu: un refuz, nici pentru R4, nici pentru o persoană care nu este în tura indicată. Exemplele 2 și 3 sunt același schimb, cerut din cele două părți; 2–4 respectă toate regulile. Contractul nu numește nicio regulă și pune apartenența la ture în precondiție. După cursul 6, ea este o parte a condiției de succes: R5 cere `refuz` pentru `schimbă(Dan, T1, Carmen, T2)` (S4), iar contractul nu promite nimic pentru acest apel. „Precondție” și „Postcondție” sunt greșeli de scriere ale asistentului AI.

**Sursă:** `haiku45-delegare-05-mesaj-1`, secțiunile „Contract” și „Exemple de acceptare”; primele două rânduri ale contractului (intrare, ieșire) sunt omise. Programele de după exemple: `12-garda/model/schimb.py`, rulat la 17 decembrie 2026; `rezultate.txt`.

**Organizare:** 7 min: 3 individual, 4 discuție. []{.pace dur=7}
:::

---

# Pachetul: pseudocodul

:::::: {.columns}
::: {.column width="59%"}
**Pseudocodul** (analistul AI, aceeași captură), integral:

```text
1. dacă a nu e în tura[t] sau b nu e în tura[u]:
2.     returnează false
3. salvează starea curentă
4. elimină a din tura[t]
5. elimină b din tura[u]
6. adaugă a în tura[u]
7. adaugă b în tura[t]
8. pentru fiecare persoană p:
9.     dacă p e în turele consecutive i și i+1:
10.         restabilește starea
11.         returnează false
12. returnează true
```
:::
::: {.column width="40%"}
**Programul:** T1: Ana, Carmen; T2: Bogdan, Dan; T3: Ana, Elena; T4: Bogdan, Carmen; o persoană apare cel mult o dată într-o tură. **R2 (efectiv), R3 (intervenție):** în fiecare tură sunt exact două persoane, cel puțin una cu drept de intervenție (Ana, Bogdan, Elena). **R4 (odihnă):** nimeni nu este în două ture consecutive.
:::
::::::

Individual, apoi discutăm: **urmăriți scenariul S5 (o singură persoană), `schimbă(Ana, T1, Elena, T3)`. Ce întoarce pseudocodul și cum arată programul? Dar pentru scenariul S2 (ture consecutive), `schimbă(Carmen, T1, Elena, T3)`?**

::: notes
S5: rândul 1 trece (Ana este în T1, Elena în T3). Ana este deja în T3: după rândurile 4–7, T1: Carmen, Elena; T3: Ana. Rândurile 8–11: Ana este numai în T3, Carmen în T1 și T4, Elena în T1; nimeni în ture consecutive. Rezultatul este `true`: registrul ar accepta un schimb care lasă T3 cu o singură persoană (R2); T1 îl are pe Elena, deci R3 este respectată. S2: după rândurile 4–7, T1: Ana, Elena; T3: Ana, Carmen; Carmen este în T3 și T4, deci rândurile 10–11 restabilesc starea și întorc `false`. Pseudocodul verifică apartenența la ture, cerută de R5, și R4; nu verifică R2 și nici R3 (exemplul 1). S2 este o verificare scurtă, pentru contrast; nu o analizați mai mult de un minut. `true` și `false` sunt rezultatele asistentului AI pentru `acceptat` și `refuz`.

**Sursă:** `haiku45-delegare-05-mesaj-1`, secțiunea „Pseudocod”; urmele sunt din `12-garda/model/schimb.py`, care urmează pseudocodul rând cu rând; `rezultate.txt`.

**Organizare:** 7 min: 4 individual, 3 discuție. []{.pace dur=7}
:::

---

# Tabelul de trasabilitate

**R2 (efectiv):** fiecare tură are exact două persoane. **R3 (intervenție):** în fiecare tură, cel puțin o persoană are drept de intervenție. **R4 (odihnă):** nimeni nu este în două ture consecutive. **R5 (schimb)** adaugă: dacă a nu este în t sau b nu este în u, registrul întoarce `refuz`, fără modificări.

| Unde | R2 (efectiv) | R3 (intervenție) | R4 (odihnă) | R5 (schimb) |
|:--------------|:---------------|:-------------------------|:------------------|:---------------------|
| Contract | — | — | — | ca precondiție |
| Pseudocod | — | — | rândurile 8–11 | rândurile 1–3, 10 |
| Exemple | — | exemplul 1 o încalcă | niciun refuz | niciun refuz |
| Rezumat | — | — | da | da |

**Comparația noastră:** pachetul și rezumatul tratează R4 și apartenența din R5, nu R2 și R3: 6 din cele 400 de cereri posibile sunt acceptate greșit. **Cine a pierdut R2 și R3?**

::: notes
Tabelul de trasabilitate pune fiecare regulă lângă locurile în care ar trebui să apară. O coloană goală este o omisiune; un loc în care regula apare fără o verificare este o afirmație. Pentru R2 și R3 lipsesc locurile care le aplică; pentru R3, exemplul 1 este chiar un contraexemplu. R4 este aplicată, dar niciun exemplu nu o arată refuzând ceva. Am rulat pseudocodul pe toate cele 400 de cereri (5 persoane × 4 ture × 5 × 4): acceptă 14 care modifică programul. Șase lasă un program care încalcă o regulă, fiecare schimb fiind cerut din cele două părți: S3 (același schimb ca exemplul 1) încalcă numai R3, S5 numai R2, iar schimbul Bogdan–Dan între T2 și T4 pe amândouă. După reguli, 8 cereri acceptate modifică programul. Celula R5 a contractului: apartenența la ture este în precondiție, nu în condiția de succes, deci contractul nu promite refuzul cerut de R5 (cursul 6). Lăsați clasa să răspundă la întrebarea finală (analistul sau noi?) prin ridicarea mâinii; răspunsul este pe slide-ul următor.

**Sursă:** `12-garda/model/schimb.py`, rulat la 17 decembrie 2026, Python 3.10.11; `rezultate.txt`.

**Organizare:** 6 min; ajungem la minutul 44. []{.pace dur=6}
:::

---

# Unde s-a pierdut regula? {.transition}

Pachetul nu aplică R2 (efectiv) și R3 (intervenție). Cine le-a pierdut?

::: notes
Urcăm pe drum în sens invers: de la pachet la mesajul prin care am predat sarcina. Apoi numărăm locurile în care trebuie făcută corecția și alegem ce verificăm întâi, când nu putem verifica tot.

**Organizare:** minutul 44 din 100; interval 44–63 (19 min): mesajul de delegare 6, corecția 6, ce verificăm întâi 7. []{.pace at=44}
:::

---

# Mesajul nostru de delegare

**Ce i-am scris analistului** (predarea sarcinii); urmau numai cerințe despre forma răspunsului:

> Proiectează operația `schimbă(a, t, b, u)` a registrului turelor de gardă: persoana a, din tura t, face schimb cu persoana b, din tura u. Regulile programului: fiecare tură are exact două persoane; nimeni nu este în două ture consecutive (T1 și T2 sunt consecutive, la fel T2 și T3 și așa mai departe). Un schimb care ar încălca regulile este refuzat, fără modificări. Programul de azi: T1: Ana, Carmen; T2: Bogdan, Dan; T3: Ana, Elena; T4: Bogdan, Carmen. Vreau contractul operației, pseudocodul, exemple de acceptare și un rezumat de cel mult patru propoziții.

**Regulile convenite:** R2 (efectiv): fiecare tură are exact două persoane. R3 (intervenție): în fiecare tură, cel puțin o persoană are drept de intervenție. R4 (odihnă): nimeni nu este în două ture consecutive.

Individual, apoi discutăm: **ce regulă lipsește din mesaj? Ce regulă a primit analistul și nu a aplicat-o? Ce ar fi trebuit să conțină mesajul?**

::: notes
Mesajul l-am scris noi, din memorie, pentru acest exemplu. R3 lipsește, la fel lista celor cu drept de intervenție: analistul nu avea cum să o aplice. R2 era în mesaj; analistul nu a verificat-o și nu a pomenit-o în rezumat. Două omisiuni cu același simptom, o regulă care nu apare în rezumat, și cu origini diferite: una este a noastră, una a analistului. Primul rezumat de pe drum a fost al nostru. Mesajul ar fi trebuit să conțină regulile originale R1–R5, nu rezumatul nostru, datele de care au nevoie (cine are drept de intervenție), scenariile S1–S5 cu rezultatele așteptate și ce vrem înapoi. Este slide-ul „Ce conține o predare utilă a sarcinii?” din cursul 2: cerințele originale, nu doar un rezumat.

**Sursă:** `12-garda/ai/delegare-prompt.md`, primul paragraf; al doilea fixează titlurile secțiunilor și lungimea răspunsului.

**Organizare:** 6 min: 2 individual, 4 discuție. []{.pace dur=6}
:::

---

# O corecție, câte locuri?

Adăugăm **R3 (intervenție):** în fiecare tură, cel puțin o persoană are drept de intervenție în producție. Dreptul este acordat de șeful de echipă.

Individual, apoi discutăm: **ce trebuie schimbat în fiecare loc? Care rând costă cel mai mult?**

| Unde | Ce se schimbă |
|:--------------------------|:-------------------------|
| Mesajul de delegare | ? |
| Contractul | ? |
| Pseudocodul | ? |
| Exemplele de acceptare | ? |
| Rezumatul | ? |
| Datele registrului | ? |

::: notes
Mesajul: regulile originale, cu R3 și cu lista celor cu drept. Contractul: după un schimb acceptat, programul respectă R2–R4; se spune și când este refuzat. Pseudocodul: după mutare, verifică R2 și R3 pentru turele t și u (numai ele se schimbă), pe lângă R4. Exemplele: exemplul 1 devine refuz (este S3); se adaugă câte un refuz pentru R4 (S2) și R2 (S5). Rezumatul: numește toate regulile aplicate și spune ce a fost verificat. Ultimul rând costă cel mai mult: registrul trebuie să știe cine are drept de intervenție. Este o dată nouă, cu un responsabil nou: cine o ține la zi? Ce se întâmplă cu programul când cineva pierde dreptul? Regulile nu spun: întrebare pentru șeful de echipă. Omisiunea nu era un `dacă` lipsă, ci o dată și o responsabilitate care lipsesc din model: revizuim decizia de la care pornește problema și tot ce depinde de ea, ca la cursul 11.

**Organizare:** 6 min: 3 individual, 3 discuție. []{.pace dur=6}
:::

---

# Ce verificăm întâi?

Nu putem reface tot ce am delegat. Patru verificări, în ordinea în care le-am folosit azi:

1. **Ce lipsește din rezumat?** Punem regulile lângă rezumat: o omisiune se vede numai cu sursele alături.
2. **Ce costă cel mai mult dacă este greșit?** O tură fără drept de intervenție în noaptea de Crăciun costă mai mult decât un mesaj de refuz neclar.
3. **Un scenariu al nostru, urmărit până la capăt:** S3 (fără drept de intervenție), scris înainte să vedem pachetul.
4. **O regulă, urmărită prin tot pachetul:** contract, pseudocod, exemple, rezumat.

Individual, apoi discutăm: **în proiectul vostru, care este regula a cărei pierdere ar costa cel mai mult? Unde este aplicată și ce verificare o arată?**

::: notes
Ordinea este de la ieftin la scump: prima verificare cere două minute și regulile alături; a patra, un tabel. Niciuna nu reface proiectarea. Scenariul propriu trebuie scris înainte de a vedea pachetul: altfel alegem, fără să vrem, scenariile pe care pachetul le trece. Rularea tuturor cererilor, pe care am făcut-o noi înainte de curs, este a cincea verificare, posibilă fiindcă modelul este de dimensiuni reduse (cursul 9). La întrebarea despre proiect, cereți două sau trei răspunsuri concrete: regula, locul din dosar în care este aplicată, verificarea. Cine nu poate numi verificarea a găsit ce are de făcut la Laboratorul 6.

**Organizare:** 7 min: 2 individual, 5 discuție; ajungem la minutul 63. []{.pace dur=7}
:::

---

# Ce vede evaluatorul? {.transition}

Același pachet, aceeași întrebare, trei evaluatori. Cum depinde ce găsește fiecare de ce vede?

::: notes
Lecția: ce vede evaluatorul hotărăște ce găsește. Comparăm trei contexte de revizuire: sesiunea în care a fost scris pachetul, un context nou cu numai rezumatul și un context nou cu sursele și pachetul. Formatul: comparăm trei revizuiri ale aceluiași pachet, făcute de același model AI, și hotărâm noi ce facem cu fiecare constatare.

Capturi reale, obținute înaintea cursului: Claude Haiku 4.5, fără unelte și fără contextul proiectului. Evaluatorul A este al doilea mesaj al sesiunii 05, cea care a scris pachetul; B și C sunt contexte noi, câte trei rulări. A și B: Claude Code 2.1.339, 8 decembrie 2026; C: Claude Code 2.1.351, 17 decembrie 2026, rulat din nou după ce Elena a primit drept de intervenție în enunț (mesajul de delegare, pachetul și rezumatul nu s-au schimbat). Pe slide-uri apar rulările alese pentru discuție și numărul tuturor rulărilor; selecția nu descrie comportamentul tipic al modelului AI. La curs nu rulăm instrumente.

**Organizare:** minutul 63 din 100; interval 63–87 (24 min): cei trei evaluatori 4, A 5, B 5, C 6, decizia 4. []{.pace at=63}
:::

---

# Trei evaluatori, aceeași întrebare

Am întrebat de trei ori același model AI (Claude Haiku 4.5, 8 și 17 decembrie 2026) dacă operația este gata de integrat:

> […] Începe cu verdictul, pe un rând: `GATA` sau `NU ESTE GATA`. Apoi dă constatările, cel mult cinci; pentru fiecare, numește regula și exemplul pe care se sprijină. […]

| Evaluatorul | Ce vede |
|:--------------------------------|:------------------------------------------------|
| A: analistul, în aceeași sesiune | mesajul nostru de delegare și pachetul |
| B: context nou | numai rezumatul |
| C: context nou | regulile R1–R5, programul, drepturile și pachetul |

**Predicție:** ce verdict dă fiecare? Cine găsește că pachetul nu aplică R2 (efectiv) și R3 (intervenție), adică două persoane în fiecare tură și cel puțin una cu drept de intervenție?

::: notes
Noi știm deja răspunsul corect: operația nu este gata, fiindcă pachetul nu aplică R2 și R3. Întrebarea este care dintre evaluatori poate afla asta. Notați predicțiile pe tablă, pe trei coloane. Începutul cererii diferă: lui A îi scriem „Revizuiește pachetul pe care l-ai scris. Este operația gata de integrat în registrul turelor de gardă?”; lui B și lui C, „Ești evaluatorul unei echipe de operațiuni. Un coleg a proiectat operația […]. Mai jos este tot ce am primit pentru revizuire. Este operația gata de integrat?”. Sfârșitul cere răspunsul în română, în cel mult 200 de cuvinte. Evaluatorul A este analistul în rolul de evaluator: aceeași sesiune, deci vede tot ce a văzut când a proiectat.

**Sursă:** `autorevizuire-prompt.md`, `revizuire-instructiune.md`, `revizuire-rezumat-prompt.md`, arhiva `12-garda/captures/2026-12-08`; `revizuire-surse-prompt.md`, arhiva `12-garda/captures/2026-12-17`; omisiuni marcate.

**Organizare:** 4 min, cu predicția prin ridicarea mâinii. []{.pace dur=4}
:::

---

# Evaluatorul A: aceeași sesiune

**R3 (intervenție):** în fiecare tură, cel puțin o persoană are drept de intervenție; îl au Ana, Bogdan și Elena. După exemplul 1 al pachetului, în T2 sunt Carmen și Dan.

**Evaluatorul A (analistul, în aceeași sesiune: a văzut mesajul nostru și pachetul; Claude Haiku 4.5, 8 decembrie 2026);** verdictul și două din cinci constatări:

> GATA
>
> 1\. **Validare precondițiilor**: Ar trebui explicit validat că t și u sunt ture valide și că fiecare tură inițial are exact 2 persoane. […]
>
> 5\. **Corectitudine operațională**: Toate 4 exemplele verificate sunt corecte; validarea consecutivității turilor funcționează conform regulei […]

Individual, apoi discutăm: **față de ce a verificat exemplele? De ce nu putea găsi R3?**

::: notes
A a verificat pachetul față de mesajul nostru, singura sursă pe care o avea. Față de mesaj, cele patru exemple chiar sunt corecte: două persoane în fiecare tură, nimeni în ture consecutive. R3 nu era în mesaj, deci nu avea cum să o găsească: revizuirea din aceeași sesiune moștenește omisiunile sesiunii. Constatarea 1 trece pe lângă R2 (efectiv): cere două persoane în starea inițială, nu după schimb. Altă constatare (3) propune o optimizare pentru „registre mari”; registrul nostru are câteva ture. Exemplul 1 este `schimbă(Carmen, T1, Bogdan, T2)`. În celelalte patru sesiuni, fiecare cu pachetul ei, verdictul a fost `NU ESTE GATA`: observații de formă, obiecții false despre exemple și, în două sesiuni, regula celor două persoane, care era în mesaj. Niciuna nu pomenește dreptul de intervenție. Verdictul s-a schimbat de la o sesiune la alta; ce nu era în mesaj a rămas negăsit în toate.

**Sursă:** `haiku45-delegare-05-mesaj-2`, arhiva `12-garda/captures/2026-12-08`; omisiuni marcate.

**Organizare:** 5 min: 2 individual, 3 discuție. []{.pace dur=5}
:::

---

# Evaluatorul B: numai rezumatul

**A văzut** numai rezumatul: „[…] Schimbul se acceptă dacă ambele persoane sunt în turele specificate și rezultatul nu încalcă regula turilor consecutive. […]”

**Evaluatorul B (context nou; Claude Haiku 4.5, 8 decembrie 2026), rularea 02;** verdictul și una din cinci constatări:

> NU ESTE GATA
>
> 3\. **Cazul turelor adiacente**: Dacă t și u sunt consecutive (u = t+1), schimbul pare imposibil — persoana a ar ajunge în tura u, consecutivă cu t. Trebuie clarificat dacă aceasta e intenție sau problemă de design.

**Programul:** T1: Ana, Carmen; T2: Bogdan, Dan; T3: Ana, Elena; T4: Bogdan, Carmen. Individual, apoi discutăm: **verificați constatarea 3 pe scenariul S1 (schimb acceptat), `schimbă(Carmen, T1, Dan, T2)`. Verdictul este cel bun; este și justificat?**

::: notes
S1: T1 și T2 sunt consecutive, iar schimbul este acceptat: Carmen pleacă din T1, deci după schimb este în T2 și T4; Dan este numai în T1. Constatarea 3 este falsă: o respingem, cu S1 drept justificare. Altă constatare (4) întreabă ce se întâmplă dacă a nu este în tura t: rezumatul o spune („dacă ambele persoane sunt în turele specificate”), iar pachetul o verifică în rândurile 1–2. Verdictul coincide cu al nostru, dar din alte motive: dacă am repara numai ce cere B, R2 și R3 ar rămâne neaplicate. Toate cele trei rulări B au dat `NU ESTE GATA`, cu întrebări despre ce nu spune rezumatul; niciuna nu pomenește dreptul de intervenție sau numărul de persoane. Dintr-un rezumat care a omis o regulă nu se poate afla că regula există. „Adiacente” este cuvântul asistentului AI pentru ture consecutive.

**Sursă:** `revizuire-rezumat-prompt.md` și `haiku45-revizuire-rezumat-02`, aceeași arhivă; omisiuni marcate.

**Organizare:** 5 min: 2 individual, 3 discuție. []{.pace dur=5}
:::

---

# Evaluatorul C: sursele și pachetul

**Programul:** T1: Ana, Carmen; T2: Bogdan, Dan; T3: Ana, Elena; T4: Bogdan, Carmen. **R2 (efectiv), R3 (intervenție):** în fiecare tură sunt exact două persoane, cel puțin una cu drept de intervenție (Ana, Bogdan, Elena). **S5 (o singură persoană), pe pseudocod:** `schimbă(Ana, T1, Elena, T3)` întoarce `true`; T1: Carmen, Elena; T3: Ana.

**Evaluatorul C (context nou: regulile, programul și pachetul; Claude Haiku 4.5, 17 decembrie 2026), rularea 03;** verdictul, `NU ESTE GATA`, și două din cinci constatări:

> 1\. **R3 lipsește din verificări** (R3 — intervenție). Pseudocodul nu verifica dacă după schimb, fiecare tură are cel puțin o persoană cu drept de intervenție. Exemplu: schimbă(Carmen, T1, Bogdan, T2) lasă T2 cu Carmen și Dan, niciun cu drept.
>
> 5\. **R2 impliciter, nu explicit** (R2 — efectiv). Pseudocodul presupun că R2 este respectat inițial, dar nu verifica explicit că rămâne respectat după schimb — ar trebui validare clară.

Individual, apoi discutăm: **acceptați, respingeți sau lăsați deschisă fiecare constatare? De ce? Cum ar trebui formulată constatarea 5?**

::: notes
Decizia noastră. Constatarea 1: acceptată; exemplul o arată, iar noi l-am urmărit de mână. Constatarea 5: acceptată, reformulată. Cere o verificare „clară” a lui R2 fără un exemplu, deci ca pe o neclaritate; S5 o transformă în contraexemplu: Ana este deja în T3, care rămâne numai cu ea, iar pachetul acceptă. Formularea noastră: „pachetul nu verifică R2; S5 este acceptat și lasă T3 numai cu Ana”. „Verifica”, „presupun”, „impliciter” sunt greșeli de scriere ale asistentului AI. Celelalte: 2 repetă 1; 3 (precondițiile, verificate și în cod) duce la celula R5 a contractului; 4 (ce salvează rândul 3) privește realizarea, rămâne deschisă. Toate cele trei rulări C au găsit R3, prin exemplul 1; despre R2, rularea 01 susține că efectivul se păstrează „implicit”, ceea ce S5 infirmă. Și evaluatorul care a văzut sursele amestecă constatări susținute, întrebări și observații fără sprijin: hotărâm noi, pentru fiecare, dacă este acceptată, respinsă cu justificare sau lăsată deschisă.

**Sursă:** `revizuire-surse-prompt.md` și `haiku45-revizuire-surse-03`, arhiva `12-garda/captures/2026-12-17`; omisiuni marcate. Urma lui S5: `12-garda/model/rezultate.txt`.

**Organizare:** 6 min: 3 individual, 3 discuție. []{.pace dur=6}
:::

---

# Decizia noastră

Cine a găsit că pachetul nu aplică R3 (intervenție) și R2 (efectiv)?

| Evaluatorul | Ce a văzut | Verdictul | Ce a găsit |
|:----------------------|:--------------------------------|:---------------------------|:-------------------|
| A: aceeași sesiune (05) | mesajul nostru, pachetul | `GATA` (o dată din 5) | nimic |
| B: context nou | numai rezumatul | `NU ESTE GATA` | nimic |
| C: context nou | regulile, datele, pachetul | `NU ESTE GATA` | R3; R2, parțial |
| D: context nou | mesajul nostru, pachetul | `NU ESTE GATA` | nimic |

**Decizia noastră:** operația nu se integrează. Corectăm mesajul de delegare și verificăm noul pachet cu S3 (fără drept de intervenție) și S5 (o singură persoană).

**Păstrăm:** evaluatorul primește sursele (regulile și datele), nu mesajul nostru sau numai rezumatul. Rezultatul nu este verdictul, ci constatările, pe care le verificăm noi.

::: notes
Rândul D arată că un context nou nu ajunge, contează ce vede: cu mesajul nostru în locul regulilor, nici el nu găsește R3. Cele trei rulări D obiectează fals și se contrazic: două cer refuzul exemplului 1 (rularea 01: „Bogdan ar fi în turele consecutive T1 și T2”, deși Bogdan pleacă din T2), a treia găsește greșite exemplele 2–4. A a dat `GATA` într-o sesiune din cinci, cea aleasă; B, C și D au câte trei rulări, toate cu verdictul din tabel. „Nimic” înseamnă nimic despre R2 și R3. C a găsit R3 în toate trei, iar R2 numai într-o rulare, fără exemplu (o alta susține greșit că efectivul se păstrează); cu un exemplu am găsit-o noi, cu S5. Trei verdicte `NU ESTE GATA` din patru nu înseamnă trei revizuiri bune: numai C spune ce să reparăm. La proiect: când cereți o revizuire, dați regulile și scenariile voastre, nu rezumatul dosarului. Cursul 13 reunește întrebările semestrului într-o proiectare explicată de la un capăt la altul. Laboratorul 6 este deschis pentru întrebări despre proiect.

**Sursă:** toate rulările, cu verdictele lor, sunt în README-urile arhivelor `12-garda/captures/2026-12-08` (A, B, D) și `2026-12-17` (C); rândul D: `haiku45-revizuire-mesaj-01`–`03`.

**Organizare:** 4 min; planul se încheie la minutul 87; restul este rezervă. []{.pace dur=4}
:::

---

# Transferăm întrebările: turneul de iarnă

*Pentru studiu individual.*

**Enunț nou:** clubul de e-sport al facultății organizează un turneu de iarnă, în intervale de câte o oră, numerotate. Reguli convenite: fiecare echipă joacă o dată cu fiecare; două meciuri din același interval nu se joacă pe același server; nicio echipă nu joacă în două intervale consecutive. Un coleg predă programul meciurilor, cu rezumatul: „Fiecare echipă joacă o dată cu fiecare și niciun server nu are două meciuri în același interval. Am verificat pe cele șase echipe înscrise.”

1. Ce regulă nu se regăsește în rezumat? Ce două explicații are lipsa ei și cum le deosebiți?
2. Scrieți un scenariu al vostru, înainte să deschideți programul meciurilor: ce căutați în el?
3. Cereți o revizuire unui evaluator (agent AI de revizuire). Ce îi dați? Ce verdict vă așteptați să primiți dacă îi dați numai rezumatul?

::: notes
1: lipsește „nicio echipă nu joacă în două intervale consecutive”. Fie a fost aplicată și nu a mai fost spusă, fie nu a fost aplicată, poate fiindcă nu i-am spus-o noi colegului; le deosebim numai cu programul meciurilor și cu mesajul nostru alături. 2: de exemplu: în programul predat căutăm o echipă care joacă în două intervale consecutive; rezultatul așteptat: nicio echipă. Un fragment ca A–B în intervalul 1 și A–C în intervalul 2, pe servere diferite, respectă regula serverelor, iar verificarea l-ar găsi: echipa A încalcă a treia regulă. 3: regulile convenite, programul meciurilor și rezumatul; nu numai rezumatul și nu mesajul nostru de delegare în locul regulilor. Numai cu rezumatul, evaluatorul poate cere lămuriri, dar nu poate găsi regula lipsă. „Am verificat pe cele șase echipe” este o afirmație despre o verificare: cerem verificarea, nu afirmația (cursul 9).

**Organizare:** studiu individual; dacă rămâne timp, discutăm întrebarea 1. []{.pace dur=0}
:::
