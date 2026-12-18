---
title: "AMSS 2026/2027 — Cursul 12: Coerență și supravegherea sarcinilor delegate"
author: "Traian-Florin Șerbănuță"
lang: ro-RO
operation-names: [schimbă]
---

# „E gata” {.transition}

Cineva a lucrat pentru noi și spune că a terminat. Ce verificăm înainte să folosim rezultatul?

::: notes
În cursul 11 am verificat o schimbare propusă de un asistent AI, cu scenarii scrise de noi. Azi urmărim tot drumul unei sarcini delegate: regulile, mesajul prin care predăm sarcina, pachetul primit, cu rezumatul lui, și revizuirea. Întrebarea nu este dacă avem încredere în cel care a lucrat, ci ce putem verifica și în ce ordine.

**Organizare:** minutul 0 din 100; interval 0–18 (18 min), inclusiv coperta, citatul, întrebarea deschisă, exemplul și conceptele. 24 de slide-uri cu copertă, dintre care unul pentru studiu individual (transferul de la sfârșit); planul se încheie la minutul 89, cu 11 minute de rezervă. []{.pace at=0 of=100}
:::

---

# Citatul zilei

> „Dacă gândești fără să scrii, doar ai impresia că gândești.”
>
> Original: “If you’re thinking without writing, you only think you’re thinking.”

— **Leslie Lamport**

[Sursa: Interviu Developing Dev — Why writing improves your thinking](https://www.developing.dev/p/turing-award-winner-on-working-with)

::: notes
Scrisul face ca deciziile să poată fi verificate. Azi îl privim din două părți: ce scriem când predăm o sarcină și ce primim înapoi. Ce nu am scris în mesajul de delegare nu există pentru cel care lucrează; ce nu este scris în rezumat nu se poate verifica din rezumat. Un rezumat bun păstrează drumul spre surse și spre verificări.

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
- Când un serviciu cade, cei de gardă îl repornesc sau revin la versiunea anterioară. În producție, asta cere **drept de intervenție**, pe care îl au numai câțiva colegi: o tură fără niciunul dintre ei nu poate repara nimic.
- Șeful de echipă face programul la începutul lui decembrie. Apoi colegii își schimbă turele între ei: unul pleacă la bunici de Crăciun, altul vrea liber de Revelion.
- Pentru schimburi, echipa folosește **registrul turelor**: ține programul și acceptă sau refuză fiecare schimb cerut.

**Ce poate merge prost dacă schimburile se fac numai prin mesaje între colegi?**

::: notes
Exemplu didactic. Răspunsuri așteptate: o tură rămâne cu o singură persoană; noaptea, la ora 3, nimeni din tură nu are voie să repornească serviciul; cineva ajunge să lucreze o zi și noaptea care urmează; doi colegi știu programe diferite. Primele trei devin regulile R2–R4 de pe slide-ul următor; ultima este motivul pentru care există un registru.

**Organizare:** 2 min: întrebare către clasă, câteva răspunsuri. []{.pace dur=2}
:::

---

# Trei cereri de schimb

:::::: {.columns}
::: {.column width="57%"}
**R2 (efectiv):** fiecare tură are exact două persoane.

**R3 (intervenție):** în fiecare tură, cel puțin o persoană are drept de intervenție; îl au **Ana**, **Bogdan** și **Elena**.

**R4 (odihnă):** nimeni nu este în două ture consecutive.

**S1:** `schimbă(Carmen, T1, Dan, T2)`\
**S2:** `schimbă(Carmen, T1, Elena, T3)`\
**S3:** `schimbă(Bogdan, T2, Carmen, T1)`
:::
::: {.column width="41%"}
| Tura (dec.) | Persoane |
|:-----------------|:--------------|
| T1: 24, zi | **Ana**, Carmen |
| T2: 24, noapte | **Bogdan**, Dan |
| T3: 25, zi | **Ana**, **Elena** |
| T4: 25, noapte | **Bogdan**, Carmen |
:::
::::::

**R5 (schimb):** `schimbă(a, t, b, u)` mută persoana a din tura t în u și persoana b din u în t. Schimbul este `acceptat` numai dacă a este în t, b este în u și noul program respectă R2–R4; altfel, registrul întoarce `refuz`, fără modificări.

Individual, apoi discutăm: **cererile pornesc toate de la programul din tabel. `acceptat` sau `refuz`? Ce regulă s-ar încălca?**

::: notes
S1: `acceptat`; T1 devine Ana, Dan, iar T2, Bogdan, Carmen; Carmen este în T2 și T4, care nu sunt consecutive. S2: `refuz`, după R4: Carmen ar fi în T3 și T4. S3: `refuz`, după R3: în T2 ar rămâne Carmen și Dan, fără nimeni cu drept de intervenție; T1 ar fi Ana, Bogdan, iar Bogdan (T1, T4) și Carmen (T2, T4) nu ar fi în ture consecutive, deci numai R3 îl oprește. Fiecare scenariu de refuz al enunțului încalcă o singură regulă, ca să se vadă ce regulă verifică. Folosim cele trei scenarii toată ora; cuvintele-cheie care le însoțesc pe slide-urile următoare ar da aici răspunsurile. Dreptul de intervenție îl acordă șeful de echipă. R1 (context), pe scurt: turele sunt numerotate, cererile se tratează secvențial, fără concedii, plăți sau notificări.

**Organizare:** 6 min: 3 individual, 3 discuție. []{.pace dur=6}
:::

---

# Coerență, trasabilitate, supraveghere

Am delegat proiectarea operației `schimbă` unui **analist** (un asistent AI). Primim un **pachet**: contract, pseudocod, exemple de acceptare și un **rezumat**, pe care îl citim întâi.

- **Coerență:** proiectarea, verificările și rezumatul spun același lucru ca **sursele**: regulile și datele.
- **Trasabilitate:** pentru fiecare regulă știm ce **decizie** o aplică și ce **verificare** arată că este respectată. De exemplu, R4 (odihnă): un pas din pseudocod refuză turele consecutive; scenariul S2 (ture consecutive) o verifică.
- **Supraveghere:** verificăm o sarcină delegată fără să o refacem.

Întrebările de azi:

- Ce afirmă rezumatul și ce putem verifica numai din el?
- Ce regulă s-a pierdut pe drum, unde s-a pierdut și cât costă corecția?
- Ce verificăm întâi, când nu putem verifica tot?
- Ce trebuie să vadă un evaluator (agent AI de revizuire) ca să găsească regula pierdută?

::: notes
Coerența se judecă față de surse: părțile unui pachet pot spune toate același lucru și totuși altceva decât regulile convenite cu beneficiarul. Trasabilitatea este mijlocul: identificatori simpli (R3, S3) și un tabel în care fiecare regulă are decizia și verificarea ei. La proiect o cerem de la început: „identificatori și legături simple pentru a urmări o cerință până la decizia și verificarea ei”. Supravegherea înseamnă să alegem ce verificăm, fără să refacem lucrul.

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

**R2 (efectiv):** fiecare tură are exact două persoane. **R3 (intervenție):** în fiecare tură, cel puțin o persoană are drept de intervenție. **R4 (odihnă):** nimeni nu este în două ture consecutive. **R5 (schimb):** schimbul este `acceptat` numai dacă a este în t, b este în u, iar programul de după schimb respectă R2–R4; altfel rezultatul este `refuz`, fără modificări.

**Rezumatul analistului** (asistentul AI căruia i-am delegat proiectarea; Claude Haiku 4.5, 8 decembrie 2026), integral:

> Operația schimbă(a, t, b, u) interschimbă pozițiile persoanelor a și b din turele t și u. Schimbul se acceptă dacă ambele persoane sunt în turele specificate și rezultatul nu încalcă regula turilor consecutive. Regula interzice orice persoană să fie în două turi consecutive (T_i și T_{i+1}). În caz de încălcare, schimbul se respinge și programul rămâne nemodificat.

Individual, apoi discutăm: **ce reguli regăsiți în rezumat și ce reguli lipsesc? Dacă o regulă lipsește din rezumat, înseamnă că pachetul nu o aplică? Ce ați căuta întâi în pachet?**

::: notes
Se regăsesc R4 (odihnă) și o parte din R5: persoanele sunt în turele indicate; la încălcare, programul rămâne nemodificat. Lipsesc R2 (efectiv) și R3 (intervenție). Un rezumat este scurt prin construcție: lipsa unei reguli poate însemna „nu am mai spus” sau „nu am făcut”, iar din rezumat nu putem deosebi cele două cazuri. De aceea nu integrăm operația pe baza lui. Ce căutăm întâi în pachet: locul în care sunt aplicate R2 și R3 și un exemplu de schimb refuzat din cauza lor. Rezumatul nici nu spune ce a fost verificat și cum. „Turi” și „respinge” sunt cuvintele asistentului AI; noi spunem ture și `refuz`.

**Sursă:** `haiku45-delegare-05-mesaj-1`, secțiunea „Rezumat”, arhiva `12-garda/captures/2026-12-08`.

**Organizare:** 6 min: 2 individual, 4 discuție. []{.pace dur=6}
:::

---

# Pachetul: contractul și exemplele

**Turele:** T1: **Ana**, Carmen; T2: **Bogdan**, Dan; T3: **Ana**, **Elena**; T4: **Bogdan**, Carmen. **R2 (efectiv), R3 (intervenție):** fiecare tură are exact două persoane, cel puțin una cu drept de intervenție (**Ana**, **Bogdan**, **Elena**). **R4 (odihnă):** nimeni nu este în două ture consecutive.

**Analistul AI**, contractul (fără rândurile „Intrare” și „Ieșire”) și exemplele:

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

Individual, apoi discutăm: **ce exemplu încalcă regulile? Ce fel de exemplu lipsește? În contract, când este acceptat un schimb?**

::: notes
După primul exemplu: T1: Ana, Bogdan; T2: Carmen, Dan. În T2 nu mai este nimeni cu drept de intervenție: un exemplu de acceptare al pachetului este chiar contraexemplul care arată că pachetul nu respectă R3. Este scenariul S3, cerut din partea cealaltă. Îl găsim numai fiindcă avem alături regulile și lista celor cu drept de intervenție. Exemplele 2 și 3 sunt același schimb, cerut din cele două părți; 2–4 respectă toate regulile. Lipsește un refuz: la cursul 3, un exemplu de acceptare putea verifica și o respingere corectă, fiindcă „acceptare” privește conformitatea cu cerința, nu rezultatul `acceptat`. Contractul nu spune când este acceptat un schimb: îi lipsește condiția de succes (cursul 6). Apartenența la ture este pusă în precondiție, deci pentru `schimbă(Dan, T1, Carmen, T2)` (S4, altă tură) contractul nu promite nimic, deși R5 cere `refuz`. De unde vine precondiția vedem la mesajul de delegare. „Precondție” și „Postcondție” sunt greșeli de scriere ale asistentului AI, iar „starea” este programul turelor.

**Sursă:** `haiku45-delegare-05-mesaj-1`, secțiunile „Contract” și „Exemple de acceptare”; primele două rânduri ale contractului (intrare, ieșire) sunt omise. Programele de după exemple: `12-garda/model/schimb.py`, rulat la 17 decembrie 2026; `rezultate.txt`.

**Organizare:** 7 min: 3 individual, 4 discuție. []{.pace dur=7}
:::

---

# Pachetul: pseudocodul

:::::: {.columns}
::: {.column width="59%"}
**Pseudocodul analistului AI**, integral:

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
**Programul turelor:** T1: **Ana**, Carmen; T2: **Bogdan**, Dan; T3: **Ana**, **Elena**; T4: **Bogdan**, Carmen. O persoană apare cel mult o dată într-o tură. **R2 (efectiv), R3 (intervenție):** în fiecare tură sunt exact două persoane, cel puțin una cu drept de intervenție (**Ana**, **Bogdan**, **Elena**). **R4 (odihnă):** nimeni nu este în două ture consecutive.
:::
::::::

**Din fiecare tură iese o persoană și intră una. Mai trebuie verificată R2 (efectiv)?**

. . .

Individual, apoi discutăm: **ce întoarce S2 (ture consecutive), `schimbă(Carmen, T1, Elena, T3)`? Dar `schimbă(Ana, T1, Elena, T3)`? Ce ture rezultă?**

::: notes
Înaintea pauzei cereți o părere, prin ridicarea mâinii: schimbul pare simetric, deci mulți vor spune că nu mai este nevoie. S2, întâi: după rândurile 4–7, T1: Ana, Elena; T3: Ana, Carmen; Carmen este în T3 și T4, deci rândurile 10–11 restabilesc starea și întorc `false`, refuzul corect. Pseudocodul pare să funcționeze; S2 este o verificare scurtă, nu o analizați mai mult de un minut. A doua cerere arată că R2 trebuie verificată (scenariul S5 din enunț): rândul 1 trece, fiindcă Ana este în T1 și Elena în T3, dar Ana este deja și în T3. După rândurile 4–7, T1: Carmen, Elena; T3: Ana. Rândurile 8–11: Ana este numai în T3, Carmen în T1 și T4, Elena în T1; nimeni în ture consecutive, deci rezultatul este `true`: T3 rămâne cu o singură persoană (R2); T1 o are pe Elena, deci R3 este respectată. Pseudocodul verifică apartenența la ture, cerută de R5, și R4; nu verifică R2 și nici R3 (exemplul 1, adică S3). `true` și `false` sunt rezultatele asistentului AI pentru `acceptat` și `refuz`.

**Sursă:** `haiku45-delegare-05-mesaj-1`, secțiunea „Pseudocod”; urmele sunt din `12-garda/model/schimb.py`, care urmează pseudocodul rând cu rând; `rezultate.txt`.

**Organizare:** 7 min: 1 pentru părere, 3 individual, 3 discuție. []{.pace dur=7}
:::

---

# Tabelul de trasabilitate

O regulă neaplicată este o **omisiune**; una pomenită, dar neverificată, rămâne o **afirmație**.

| Regula | Decizia | Verificarea | Rezumat |
|:------------------------------------------------------|:---------------------|:------------------|:--------------|
| R2 (efectiv): fiecare tură are exact două persoane. | — | — | — |
| R3 (intervenție): în fiecare tură, cel puțin o persoană are drept de intervenție. | — | exemplul 1 o încalcă | — |
| R4 (odihnă): nimeni nu este în două ture consecutive. | pseudocod 8–11 | niciun refuz | da |
| R5 (schimb): dacă a nu este în t sau b nu este în u, registrul întoarce `refuz`. | pseudocod 1–2; precondiție | niciun refuz | da |

**Care reguli sunt omisiuni și care rămân afirmații? Este pachetul coerent cu regulile?**

::: notes
Omisiuni: R2 și R3; pentru R3, exemplul 1 al pachetului este chiar un contraexemplu. Afirmații: R4 și R5, care apar în pseudocod și în rezumat, dar niciun exemplu al pachetului nu arată un refuz cerut de ele. O afirmație nu este neapărat falsă: nu este verificată; S2 (ture consecutive), urmărit de noi, o confirmă pe R4. Pachetul nu este coerent cu regulile. Nu este pe deplin coerent nici cu el însuși: contractul pune apartenența la ture în precondiție și nu promite nimic când a nu este în t, iar pseudocodul întoarce `false`; R5 cere ce face pseudocodul (cursul 6).

Cât costă omisiunile? Rulat pe toate cele 400 de cereri posibile (5 persoane × 4 ture × 5 × 4), pseudocodul acceptă 14 schimburi care modifică programul turelor; regulile ar accepta 8. Celelalte 6 încalcă o regulă, fiecare schimb fiind cerut din cele două părți: S3 (același schimb ca exemplul 1) încalcă numai R3, S5 numai R2, iar schimbul Bogdan–Dan între T2 și T4, amândouă.

**Sursă:** `12-garda/model/schimb.py`, rulat la 17 decembrie 2026, Python 3.10.11; `rezultate.txt`.

**Organizare:** 6 min: 2 individual, 3 discuție, 1 pentru numere; ajungem la minutul 44. []{.pace dur=6}
:::

---

# Unde s-a pierdut regula? {.transition}

Pachetul nu aplică R2 (efectiv) și R3 (intervenție). Cine le-a pierdut?

::: notes
Parcurgem drumul în sens invers: de la pachet la mesajul prin care am predat sarcina. Apoi numărăm locurile în care trebuie făcută corecția și alegem ce verificăm întâi, când nu putem verifica tot.

**Organizare:** minutul 44 din 100; interval 44–64 (20 min): mesajul de delegare 5, drumul sarcinii 2, corecția 6, ce verificăm întâi 7. []{.pace at=44}
:::

---

# Mesajul nostru de delegare

**Ce i-am scris analistului AI** (predarea sarcinii); un al doilea paragraf fixa forma răspunsului:

> Proiectează operația `schimbă(a, t, b, u)` a registrului turelor de gardă: persoana a, din tura t, face schimb cu persoana b, din tura u. Regulile programului: fiecare tură are exact două persoane; nimeni nu este în două ture consecutive (T1 și T2 sunt consecutive, la fel T2 și T3 și așa mai departe). Un schimb care ar încălca regulile este refuzat, fără modificări. Programul de azi: T1: Ana, Carmen; T2: Bogdan, Dan; T3: Ana, Elena; T4: Bogdan, Carmen. Vreau contractul operației, pseudocodul, exemple de acceptare și un rezumat de cel mult patru propoziții.

**Regulile convenite:** R2 (efectiv): fiecare tură are exact două persoane. R3 (intervenție): în fiecare tură, cel puțin o persoană are drept de intervenție. R4 (odihnă): nimeni nu este în două ture consecutive. R5 (schimb): dacă a nu este în t sau b nu este în u, registrul întoarce `refuz`, fără modificări.

Individual, apoi discutăm: **este fiecare regulă în mesaj? Dacă este, o aplică pachetul? Ce ar fi trebuit să conțină mesajul?**

::: notes
Reamintiți concluzia tabelului: pachetul nu aplică R2 și R3, iar pentru R4 și R5 nu are niciun refuz. Mesajul l-am scris noi, din memorie, pentru acest exemplu. R3 lipsește, împreună cu lista celor cu drept de intervenție: analistul nu avea cum să o aplice. R2 era în mesaj; pachetul nu o aplică, iar rezumatul nu o pomenește. Din R5 a ajuns numai o parte: mesajul spune „persoana a, din tura t”, dar nu cere `refuz` când a nu este în t; un contract cu apartenența în precondiție citește corect mesajul, iar toate cele cinci sesiuni au scris-o așa. Am cerut „exemple de acceptare”: trei sesiuni din cinci au dat numai schimburi acceptate. Deci numai pierderea lui R2 este a analistului; celelalte pornesc din mesaj. Primul rezumat de pe drum a fost al nostru.

Mesajul ar fi trebuit să conțină regulile originale R1–R5, datele de care au nevoie (cine are drept de intervenție), scenariile S1–S5 cu rezultatele așteptate, cererea unui refuz pentru fiecare regulă și ce vrem înapoi. Este slide-ul „Ce conține o predare utilă a sarcinii?” din cursul 2: cerințele originale, nu doar un rezumat. R3 lipsește din toate cele cinci pachete; R2, care era în mesaj, nu este aplicată în două: sesiunea 05 nu o pomenește, iar sesiunea 02 o afirmă în contract și în rezumat, dar pseudocodul ei nu o verifică (nu este o statistică).

**Sursă:** `12-garda/ai/delegare-prompt.md`, primul paragraf; al doilea fixează titlurile secțiunilor și lungimea răspunsului.

**Organizare:** 5 min: 3 individual, 2 discuție; concluzia vine pe slide-ul următor. []{.pace dur=5}
:::

---

# Drumul sarcinii

```mermaid
%%{init: {"theme":"base","themeVariables":{"primaryColor":"#F3F7F8","primaryTextColor":"#0A2145","primaryBorderColor":"#087373","lineColor":"#087373","fontFamily":"Arial","fontSize":"22px"},"themeCSS":".nodeLabel, .nodeLabel p {white-space: nowrap !important; max-width: none !important;} .edgeLabel, .edgeLabel p {white-space: nowrap !important; max-width: none !important;}"}}%%
flowchart LR
  accTitle: Drumul sarcinii delegate
  accDescr: Din sursele R1–R5 și date am scris, din memorie, mesajul de delegare, în care s-au pierdut R3 și cererea de refuz din R5. Analistul AI a întors pachetul și rezumatul; în pachet s-a pierdut R2. Pachetul se compară cu sursele, nu cu mesajul.
  S["Sursele:<br/>R1–R5 și datele"] -->|"scris de noi,<br/>din memorie"| M["Mesajul<br/>de delegare"]
  M --> A["Analistul AI"]
  A --> P["Pachetul:<br/>contract, pseudocod,<br/>exemple"]
  A --> Z["Rezumatul,<br/>citit primul"]
  P -.->|"comparăm cu"| S
  classDef pierdere fill:#FFF4D6,stroke:#B8860B,stroke-width:3px
  class M,P pierdere
```

**În mesaj** s-au pierdut R3 (intervenție): în fiecare tură, cel puțin o persoană are drept de intervenție, și cererea de `refuz` din R5 (schimb). **În pachet** s-a pierdut R2 (efectiv): fiecare tură are exact două persoane; era în mesaj, dar pseudocodul nu o verifică.

**Fiecare pas rezumă pasul dinainte. Cu ce comparăm pachetul: cu mesajul sau cu sursele?**

::: notes
Cu sursele. Mesajul este primul rezumat de pe drum și l-am scris noi; un pachet coerent cu mesajul poate pierde tot ce a pierdut mesajul. Coerența se judecă față de surse, cum am spus la începutul cursului, iar evaluatorul C din ultima etapă vede tocmai sursele și pachetul. Cele două locuri marcate sunt cele în care s-au pierdut reguli: în mesaj R3, cu lista celor care au drept de intervenție, și refuzurile din R5 (a rămas numai apartenența la ture); în pachet R2, pe care nici rezumatul nu o pomenește. Rezumatul ajunge primul la noi, dar este cel mai departe de surse.

Diagrama este o schiță, nu UML: săgețile arată de unde pornește fiecare text, iar săgeata punctată arată cu ce comparăm.

**Organizare:** arătați slide-ul după discuția pe slide-ul anterior. 2 min. []{.pace dur=2}
:::

---

# O corecție, câte locuri?

Adăugăm **R3 (intervenție):** în fiecare tură, cel puțin o persoană are drept de intervenție. Dreptul este acordat de șeful de echipă.

Individual, apoi discutăm: **ce trebuie schimbat în fiecare loc? Ce loc lipsește din tabel? Reparăm noi pseudocodul sau corectăm mesajul și delegăm din nou?**

| Unde | Acum | Ce se schimbă |
|:------------------------|:---------------------------------------------|:-----------------|
| Mesajul de delegare | nu pomenește R3 | ? |
| Contractul | nu numește nicio regulă | ? |
| Pseudocodul | verifică R4 (odihnă) și apartenența la ture | ? |
| Exemplele de acceptare | patru schimburi acceptate | ? |
| Rezumatul | nu pomenește R3 | ? |
| ? | ? | ? |

::: notes
Mesajul: regulile originale, cu R3 și cu lista celor cu drept de intervenție. Contractul: după un schimb acceptat, programul respectă R2–R4; spune și când este refuzat schimbul. Pseudocodul: după mutare, verifică R3 și, cu aceeași ocazie, R2, pentru turele t și u (numai ele sunt modificate). Exemplele: exemplul 1 devine un refuz (este S3); se adaugă câte un refuz pentru R4 (S2) și R2 (S5). Rezumatul: numește toate regulile aplicate și spune ce a fost verificat.

Ultimul rând, datele registrului, costă cel mai mult: registrul trebuie să știe cine are drept de intervenție. Este o dată nouă și o responsabilitate nouă. Cine o ține la zi? Ce se întâmplă cu programul când cineva pierde dreptul? Regulile nu spun: sunt întrebări pentru șeful de echipă. Nu lipsea numai un `dacă`: lipseau din model o dată și o responsabilitate, deci revizuim decizia de la care pornește problema și tot ce depinde de ea, ca la cursul 11.

Dacă reparăm numai pseudocodul, celelalte locuri rămân greșite, iar următoarea delegare cu același mesaj pierde din nou R3. Dacă delegăm din nou, primim alt pachet, pe care îl verificăm de la început. Alegem a doua variantă.

**Organizare:** 6 min: 3 individual, 3 discuție. []{.pace dur=6}
:::

---

# Ce verificăm întâi?

Nu putem reface tot ce am delegat. **Supravegherea, în trei pași**, de la cel mai scurt la cel mai lung:

1. **Rezumatul, lângă reguli.** Ce regulă nu se regăsește în el? Lipsa ei se vede numai cu sursele alături.
2. **Un scenariu al nostru, urmărit până la capăt:** S3 (fără drept de intervenție), scris înainte să vedem pachetul.
3. **O regulă, urmărită prin tot pachetul:** contract, pseudocod, exemple de acceptare, rezumat.

**Ce regulă și ce scenariu alegem?** Pe cele unde o greșeală ar costa cel mai mult: o tură fără drept de intervenție în ziua de Crăciun costă mai mult decât un mesaj de refuz neclar.

Individual, apoi discutăm: **ce a găsit azi fiecare pas și ce nu putea găsi? În proiectul vostru, care este cerința a cărei pierdere ar costa cel mai mult și ce verificare o arată?**

::: notes
Pasul 1 a arătat că R2 și R3 nu sunt în rezumat; nu poate spune dacă pachetul le aplică. Pasul 2 a arătat că pachetul acceptă S3, deci nu aplică R3; despre R2 nu spune nimic: a fost nevoie de alt scenariu, S5. Pasul 3 a arătat, pentru fiecare regulă, locul care lipsește și faptul că R4 și R5 nu au niciun refuz în exemple; nu găsește o greșeală într-un loc care pare să aplice regula: pentru asta urmărim un scenariu. Niciun pas nu reface proiectarea.

Scenariul se scrie înainte de a vedea pachetul: altfel alegem, fără să vrem, scenariile pe care pachetul le trece. Rularea tuturor cererilor este o verificare în plus, posibilă fiindcă modelul este de dimensiuni reduse (cursul 9); ea acoperă cererile pe programul din tabel, nu și succesiunile de schimburi.

La întrebarea despre proiect, cereți două sau trei răspunsuri concrete: cerința, locul din dosar în care este aplicată, verificarea. Cine nu poate numi verificarea știe ce are de făcut la Laboratorul 6.

**Organizare:** 7 min: 3 pentru prima întrebare, în plen, 4 pentru a doua (1 individual, 3 discuție); ajungem la minutul 64. []{.pace dur=7}
:::

---

# Ce vede evaluatorul? {.transition}

Același pachet și aceeași întrebare, în contexte diferite. Ce poate găsi evaluatorul în fiecare?

::: notes
Lecția: ce vede evaluatorul hotărăște ce poate găsi; nu garantează că și găsește. Comparăm trei contexte de revizuire: sesiunea în care a fost scris pachetul, un context nou, numai cu rezumatul și un context nou cu sursele și pachetul. Formatul: comparăm trei revizuiri ale aceluiași pachet, făcute de același model AI, și hotărâm noi ce facem cu fiecare constatare.

Capturi reale, obținute înaintea cursului: Claude Haiku 4.5, fără unelte și fără contextul proiectului. Evaluatorul A este al doilea mesaj al sesiunii 05, cea care a scris pachetul; B și C sunt contexte noi, câte trei rulări. A și B: Claude Code 2.1.339, 8 decembrie 2026; C: Claude Code 2.1.351, 17 decembrie 2026, rulat din nou după ce Elena a primit drept de intervenție în enunț (mesajul de delegare, pachetul și rezumatul nu s-au schimbat). Pe slide-uri apar rulările alese pentru discuție și numărul tuturor rulărilor; selecția nu descrie comportamentul tipic al modelului AI. La curs nu rulăm instrumente.

**Organizare:** minutul 64 din 100; interval 64–89 (25 min): cei trei evaluatori 4, A 5, B 5, C 6, decizia 5. []{.pace at=64}
:::

---

# Trei evaluatori, aceeași întrebare

Am pus aceeași întrebare aceluiași model AI (Claude Haiku 4.5, 8 și 17 decembrie 2026), în trei contexte, de mai multe ori în fiecare: este operația gata de integrat?

> […] Începe cu verdictul, pe un rând: `GATA` sau `NU ESTE GATA`. Apoi dă constatările, cel mult cinci; pentru fiecare, numește regula și exemplul pe care se sprijină. […]

| Evaluatorul | Ce vede |
|:--------------------------------|:------------------------------------------------|
| A: analistul, în aceeași sesiune | mesajul nostru de delegare și pachetul |
| B: context nou | numai rezumatul |
| C: context nou | regulile R1–R5, programul, drepturile și pachetul |

**R2 (efectiv):** fiecare tură are exact două persoane; era și în mesajul nostru. **R3 (intervenție):** în fiecare tură, cel puțin o persoană are drept de intervenție.

**Predicție:** ce verdict dă fiecare? Cine **poate** găsi că lipsește R3? Cine va găsi că lipsește R2?

::: notes
Noi știm deja că operația nu este gata: pachetul nu aplică R2 și R3. Răspunsul despre R3 se deduce: numai C o are în față. Cel despre R2 nu se deduce: A și C o au, dar aflăm numai din rulări dacă o și găsesc. Notați predicțiile pe tablă, pe trei coloane. Începutul promptului diferă: lui A îi scriem „Revizuiește pachetul pe care l-ai scris. Este operația gata de integrat în registrul turelor de gardă?”; lui B și lui C, „Ești evaluatorul unei echipe de operațiuni. Un coleg a proiectat operația […]. Mai jos este tot ce am primit pentru revizuire. Este operația gata de integrat?”. Sfârșitul cere răspunsul în română, în cel mult 200 de cuvinte. Evaluatorul A este analistul în rolul de evaluator: aceeași sesiune, deci vede tot ce a văzut când a proiectat.

**Sursă:** `autorevizuire-prompt.md`, `revizuire-instructiune.md`, `revizuire-rezumat-prompt.md`, arhiva `12-garda/captures/2026-12-08`; `revizuire-surse-prompt.md`, arhiva `12-garda/captures/2026-12-17`; omisiuni marcate.

**Organizare:** 4 min, cu predicția prin ridicarea mâinii. []{.pace dur=4}
:::

---

# Evaluatorul A: aceeași sesiune

**R2 (efectiv):** fiecare tură are exact două persoane. **R3 (intervenție):** în fiecare tură, cel puțin o persoană are drept de intervenție; îl au **Ana**, **Bogdan** și **Elena**. După exemplul 1 al pachetului, în T2 sunt Carmen și Dan.

**Evaluatorul A (analistul, în aceeași sesiune: a văzut mesajul nostru și pachetul; Claude Haiku 4.5, 8 decembrie 2026),** verdictul și două din cinci constatări:

> GATA
>
> 1\. **Validare precondițiilor**: Ar trebui explicit validat că t și u sunt ture valide și că fiecare tură inițial are exact 2 persoane. […]
>
> 5\. **Corectitudine operațională**: Toate 4 exemplele verificate sunt corecte; validarea consecutivității turilor funcționează conform regulei […]

Individual, apoi discutăm: **constatarea 5 este adevărată? Față de ce? Constatarea 1 pomenește cele două persoane: arată ea că pachetul nu aplică R2?**

::: notes
Dacă întrebarea „Față de ce?” nu pornește, reamintiți ce a văzut A: mesajul nostru, fără R3, și cele patru exemple, dintre care 2–4 respectă toate regulile. Constatarea 5 este adevărată față de mesajul nostru, singura sursă pe care A o avea: după fiecare exemplu sunt două persoane în fiecare tură și nimeni în ture consecutive. Față de regulile convenite este falsă: exemplul 1, `schimbă(Carmen, T1, Bogdan, T2)`, încalcă R3. R3 nu era în mesaj: revizuirea din aceeași sesiune moștenește omisiunile sesiunii. Constatarea 1 trece pe lângă R2: cere două persoane în programul inițial, nu după schimb; `schimbă(Ana, T1, Elena, T3)` (S5) pornește de la un program corect și lasă T3 numai cu Ana. Altă constatare (3) propune o optimizare pentru „registre mari”; registrul nostru are câteva ture. „Validare precondițiilor”, „toate 4 exemplele” și „regulei” sunt greșeli de scriere ale asistentului AI (corect: validarea precondițiilor, toate cele 4 exemple, regulii).

Celelalte patru sesiuni și-au revizuit fiecare propriul pachet, cu verdictul `NU ESTE GATA`: observații de formă, obiecții false despre exemple și, în două, regula celor două persoane. Sesiunea 02 a ajuns chiar la problema din R2, pe propriul exemplu: Bogdan „merge în T2”, unde este deja. Niciuna nu pomenește dreptul de intervenție.

**Sursă:** `haiku45-delegare-05-mesaj-2`, arhiva `12-garda/captures/2026-12-08`; omisiuni marcate.

**Organizare:** 5 min: 2 individual, 3 discuție. []{.pace dur=5}
:::

---

# Evaluatorul B: numai rezumatul

**A văzut** numai rezumatul: „[…] Schimbul se acceptă dacă ambele persoane sunt în turele specificate și rezultatul nu încalcă regula turilor consecutive. […]”

**Evaluatorul B (context nou; Claude Haiku 4.5, 8 decembrie 2026), rularea 02,** verdictul și una din cinci constatări:

> NU ESTE GATA
>
> 3\. **Cazul turelor adiacente**: Dacă t și u sunt consecutive (u = t+1), schimbul pare imposibil — persoana a ar ajunge în tura u, consecutivă cu t. Trebuie clarificat dacă aceasta e intenție sau problemă de design.

**R4 (odihnă):** nimeni nu este în două ture consecutive. **Programul turelor:** T1: **Ana**, Carmen; T2: **Bogdan**, Dan; T3: **Ana**, **Elena**; T4: **Bogdan**, Carmen.

Individual, apoi discutăm: **verificați constatarea 3 pe `schimbă(Carmen, T1, Dan, T2)`: unde greșește raționamentul? Verdictul lui B coincide cu al nostru; este și justificat?**

::: notes
Este scenariul S1 (schimb acceptat): T1 și T2 sunt consecutive, dar Carmen pleacă din T1, deci după schimb este în T2 și T4; Dan este numai în T1. Constatarea 3 este falsă: o respingem, cu S1 drept justificare. Raționamentul uită că persoana pleacă din tura din care face schimb.

Constatarea 4 întreabă ce se întâmplă dacă a nu este în tura t. Este o întrebare bună: rezumatul spune numai când se acceptă schimbul, iar pachetul răspunde în două feluri, precondiție în contract și `false` în rândurile 1–2. Verdictul coincide cu al nostru, dar din alte motive: dacă am repara numai ce cere B, R2 și R3 ar rămâne neaplicate.

Toate cele trei rulări B au dat `NU ESTE GATA`, cu întrebări despre ce nu spune rezumatul; niciuna nu pomenește dreptul de intervenție sau numărul de persoane. Dintr-un rezumat care a omis o regulă nu se poate afla că regula există. „Adiacente” este cuvântul asistentului AI pentru ture consecutive.

**Sursă:** `revizuire-rezumat-prompt.md` și `haiku45-revizuire-rezumat-02`, aceeași arhivă; omisiuni marcate.

**Organizare:** 5 min: 2 individual, 3 discuție. []{.pace dur=5}
:::

---

# Evaluatorul C: sursele și pachetul

**Turele:** T1: **Ana**, Carmen; T2: **Bogdan**, Dan; T3: **Ana**, **Elena**; T4: **Bogdan**, Carmen. **R2 (efectiv), R3 (intervenție):** în fiecare tură sunt exact două persoane, cel puțin una cu drept de intervenție (**Ana**, **Bogdan**, **Elena**). **S5 (o singură persoană), pe pseudocod:** `schimbă(Ana, T1, Elena, T3)` întoarce `true`; T1: Carmen, **Elena**; T3: **Ana**.

**Evaluatorul C (context nou: sursele și pachetul; Claude Haiku 4.5, 17 decembrie 2026), rularea 03,** verdictul, `NU ESTE GATA`, și două din cinci constatări:

> 1\. **R3 lipsește din verificări** (R3 — intervenție). Pseudocodul nu verifica dacă după schimb, fiecare tură are cel puțin o persoană cu drept de intervenție. Exemplu: schimbă(Carmen, T1, Bogdan, T2) lasă T2 cu Carmen și Dan, niciun cu drept.
>
> 5\. **R2 impliciter, nu explicit** (R2 — efectiv). Pseudocodul presupun că R2 este respectat inițial, dar nu verifica explicit că rămâne respectat după schimb — ar trebui validare clară.

Individual, apoi discutăm: **acceptați, respingeți sau lăsați deschisă fiecare constatare? De ce? Cum ar trebui formulată constatarea 5?**

::: notes
Decizia noastră. Constatarea 1: acceptată; exemplul o arată, iar noi l-am urmărit de mână. Constatarea 5: acceptată, reformulată. Cere o verificare „clară” a lui R2 fără un exemplu, deci ca pe o neclaritate, nu ca pe un defect; S5 o transformă în contraexemplu: Ana este deja în T3, care rămâne numai cu ea, iar pachetul acceptă. Formularea noastră: „pachetul nu verifică R2; S5 este acceptat și lasă T3 numai cu Ana”. „Verifica” (corect: verifică), „presupun” (presupune), „impliciter” (implicit) și „niciun cu drept” (niciunul cu drept) sunt greșeli de scriere ale asistentului AI.

Celelalte constatări: 2 repetă 1; 3 (precondițiile, verificate și în cod) duce la celula R5 a contractului din tabelul de trasabilitate; 4 (ce salvează rândul 3) privește realizarea: o lăsăm deschisă.

Toate cele trei rulări C au găsit R3, prin exemplul 1. Despre R2, rularea 01 susține că efectivul se păstrează „implicit prin operații simetrice”, ceea ce S5 infirmă, iar rularea 02 nu spune nimic. Și evaluatorul care a văzut sursele amestecă constatări susținute, întrebări și observații fără sprijin: nu preluăm lista, ci hotărâm pentru fiecare constatare dacă este acceptată, respinsă cu justificare sau lăsată deschisă.

**Sursă:** `revizuire-surse-prompt.md` și `haiku45-revizuire-surse-03`, arhiva `12-garda/captures/2026-12-17`; omisiuni marcate. Urma lui S5: `12-garda/model/rezultate.txt`.

**Organizare:** 6 min: 3 individual, 3 discuție. []{.pace dur=6}
:::

---

# Decizia noastră

| Evaluatorul | Ce a văzut | Verdictul | R3 (intervenție) | R2 (efectiv) |
|:------------------------|:-----------------------|:--------------------|:------------------|:---------------|
| A: aceeași sesiune | mesajul, pachetul | `GATA` | nu putea | nu |
| B: context nou | rezumatul | `NU ESTE GATA` | nu putea | nu putea |
| C: context nou | sursele, pachetul | `NU ESTE GATA` | da | parțial |

**Predicție:** ce găsește D, în context nou, cu mesajul nostru în locul regulilor?

. . .

**D, de trei ori:** `NU ESTE GATA`, cu constatări false; nimic despre R2 sau R3.

**Decizia noastră:** operația nu se integrează. Corectăm mesajul de delegare și verificăm noul pachet cu S3 (fără drept de intervenție) și S5 (o singură persoană).

**Ce păstrăm:** evaluatorul primește sursele: regulile și datele. Nici ele nu ajung: pierderea lui R2 am arătat-o noi, cu S5. Folosim constatările verificate, nu verdictul.

::: notes
D și C au aceeași instrucțiune, în contexte noi, și diferă numai prin ce văd: regulile sau mesajul nostru. Un context nou nu ajunge. Cele trei rulări D se și contrazic: două cer refuzul exemplului 1 (rularea 01: „Bogdan ar fi în turele consecutive T1 și T2”, deși Bogdan pleacă din T2), a doua îl declară corect, dar respinge exemplele 2–4.

Ultimele două coloane răspund la predicție: a găsit evaluatorul că pachetul nu aplică regula? „Nu putea” și „nu” sunt lucruri diferite. R3 nu era în ce au văzut A, B și D. R2 era în ce au văzut A, C și D: șapte rulări pe acest pachet, și niciuna nu a arătat, cu un exemplu, că pachetul nu o aplică. La C, „parțial” înseamnă că R2 apare în două rulări, fără un exemplu: ca cerere de verificare explicită (03) și ca verificare presupusă „implicit prin operații simetrice” (01), adică tocmai părerea de dinaintea pauzei de la pseudocod.

C a găsit R3 în toate cele trei rulări. Pachetul de pe slide-uri a fost revizuit o singură dată în sesiunea lui; `GATA` apare o dată în cinci sesiuni. Mesajul corectat pleacă împreună cu întrebarea pentru șeful de echipă: cine ține la zi drepturile de intervenție. La proiect: când cereți o revizuire, dați cerințele și scenariile voastre, nu numai sinteza dosarului. Laboratorul 6 este deschis pentru întrebări despre proiect. Cursul 13 reunește întrebările semestrului într-o proiectare explicată de la un capăt la altul.

**Sursă:** toate rulările, cu verdictele lor, sunt în README-urile arhivelor `12-garda/captures/2026-12-08` (A, B, D) și `2026-12-17` (C); D: `haiku45-revizuire-mesaj-01`–`03`.

**Organizare:** 5 min, cu predicția prin ridicarea mâinii; planul se încheie la minutul 89; restul este rezervă. []{.pace dur=5}
:::

---

# Transferăm întrebările: turneul de iarnă

*Pentru studiu individual.*

**Enunț nou:** clubul de e-sport al facultății organizează un turneu de iarnă, în intervale numerotate, de câte o oră; o echipă joacă cel mult un meci într-un interval. Reguli convenite: fiecare echipă joacă o dată cu fiecare; două meciuri din același interval nu se joacă pe același server; nicio echipă nu joacă în două intervale consecutive. Un coleg predă programul meciurilor, cu rezumatul: „Fiecare echipă joacă o dată cu fiecare și niciun server nu are două meciuri în același interval. Am verificat pe cele șase echipe înscrise.”

1. Ce regulă nu se regăsește în rezumat? Ce două explicații are lipsa ei și cum le deosebiți?
2. Scrieți o verificare a voastră, înainte să deschideți programul meciurilor: ce căutați în el și ce rezultat așteptați?
3. Cereți o revizuire unui evaluator (agent AI de revizuire). Ce îi dați? Ce poate și ce nu poate găsi dacă îi dați numai rezumatul?

::: notes
1: lipsește „nicio echipă nu joacă în două intervale consecutive”. Fie a fost aplicată și nu a mai fost spusă, fie nu a fost aplicată, poate fiindcă nu i-am spus-o noi colegului; le deosebim numai cu programul meciurilor și cu mesajul nostru alături. 2: de exemplu: în programul predat căutăm o echipă care joacă în două intervale consecutive; rezultatul așteptat: nicio echipă. Un fragment ca A–B în intervalul 1 și A–C în intervalul 2, pe servere diferite, respectă regula serverelor, iar verificarea l-ar găsi: echipa A încalcă a treia regulă. 3: regulile convenite, programul meciurilor și rezumatul; nu numai rezumatul și nu mesajul nostru de delegare în locul regulilor. Numai cu rezumatul, evaluatorul poate cere lămuriri, dar nu poate găsi regula lipsă. „Am verificat pe cele șase echipe” este o afirmație despre o verificare: cerem verificarea, nu afirmația (cursul 9).

**Organizare:** studiu individual; dacă rămâne timp, discutăm întrebarea 1. []{.pace dur=0}
:::
