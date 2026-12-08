# Raționament de referință — garda de sărbători

Material de pregătire pentru [enunț](brief.md). Regulile, programul, scenariile și mesajul de delegare sunt construite didactic; pachetul și revizuirile sunt capturi reale. Rezultatele sunt din rularea efectivă a [`model/schimb.py`](model/schimb.py) (8 decembrie 2026, Python 3.10.11), păstrate în [`model/rezultate.txt`](model/rezultate.txt).

## Scenariile

| Scenariu | După reguli | După pachet |
|---|---|---|
| S1 (schimb acceptat): `schimbă(Carmen, T1, Dan, T2)` | `acceptat`; T1: Ana, Dan; T2: Bogdan, Carmen | `acceptat` |
| S2 (ture consecutive): `schimbă(Carmen, T1, Elena, T3)` | `refuz` (R4: Carmen ar fi în T3 și T4) | `refuz` |
| S3 (fără drept de intervenție): `schimbă(Ana, T3, Carmen, T4)` | `refuz` (R3: în T3 ar rămâne Carmen și Elena) | `acceptat`; T3: Carmen, Elena; T4: Ana, Bogdan |
| S4 (altă tură): `schimbă(Dan, T1, Carmen, T2)` | `refuz` (R5: Dan nu este în T1) | `refuz` |
| S5 (o singură persoană): `schimbă(Dan, T2, Bogdan, T4)` | `refuz` (R2 și R3) | `acceptat`; T2: Bogdan; T4: Carmen, Dan |

## Rezumatul

Se regăsesc R4 (odihnă) și o parte din R5 (persoanele sunt în turele indicate; la încălcare, programul rămâne nemodificat). Lipsesc R2 (efectiv) și R3 (intervenție). Dintr-un rezumat, o omisiune nu se poate deosebi: „nu am mai spus” sau „nu am făcut”. Rezumatul nu spune nici ce a fost verificat. Nu integrăm pe baza lui; în pachet căutăm întâi locul în care sunt aplicate R2 și R3 și un exemplu de schimb refuzat din cauza lor.

## Pachetul

Contractul nu numește nicio regulă: precondiția cere ca a să fie în t și b în u; postcondiția spune că pozițiile se interschimbă și că starea rămâne nemodificată la refuz, fără să spună când este refuzat schimbul.

Exemplele: primul, `schimbă(Carmen, T1, Bogdan, T2)`, lasă T2 cu Carmen și Dan, fără drept de intervenție: încalcă R3. Exemplele 2 și 3 sunt același schimb, cerut din cele două părți; exemplele 2–4 respectă toate regulile. Niciun exemplu nu arată un refuz.

Pseudocodul verifică numai R4. Pe S3: rândul 1 trece; după rândurile 4–7, T3: Carmen, Elena, iar T4: Ana, Bogdan; nimeni în ture consecutive, deci `true`. Pe S5: Bogdan este deja în T2; după mutare, T2: Bogdan, iar T4: Carmen, Dan; `true`.

Toate cererile posibile pe programul inițial (400 = 5 persoane × 4 ture × 5 × 4): după reguli, 6 cereri acceptate modifică programul; pachetul acceptă 14 care îl modifică, iar după 8 dintre ele programul încalcă o regulă: R3 în toate cele opt, R2 în patru. Cele opt: S3 și exemplul 1, fiecare cerut din cele două părți (numai R3), apoi S5 și schimbul Ana–Elena între T1 și T3, fiecare din cele două părți (R2 și R3).

## Tabelul de trasabilitate

| Unde | R2 (efectiv) | R3 (intervenție) | R4 (odihnă) | R5 (schimb) |
|---|---|---|---|---|
| Contract | — | — | — | precondiție, postcondiție |
| Pseudocod | — | — | rândurile 8–11 | rândurile 1–3 și 10 |
| Exemple | — | exemplul 1 o încalcă | niciun refuz | niciun refuz |
| Rezumat | — | — | da | da |

O coloană goală este o omisiune; un loc în care regula apare fără o verificare este o afirmație. Pachetul și rezumatul sunt coerente între ele și nu sunt coerente cu regulile: coerența se judecă față de surse.

## Unde s-a pierdut fiecare regulă

R3 lipsește din mesajul nostru de delegare, împreună cu lista celor cu drept de intervenție: omisiunea este a noastră, iar pachetul este coerent cu mesajul. R2 era în mesaj; analistul (agentul AI căruia i-am delegat proiectarea) nu a verificat-o și nu a pomenit-o în rezumat: omisiunea este a lui. Același simptom, o regulă care nu apare în rezumat, cu două origini. Mesajul ar fi trebuit să conțină regulile originale R1–R5, datele necesare (cine are drept de intervenție), scenariile S1–S3 cu rezultatele așteptate și ce vrem înapoi.

## Corecția

| Unde | Ce se schimbă |
|---|---|
| Mesajul de delegare | regulile originale, cu R3 și cu lista celor cu drept de intervenție |
| Contractul | după un schimb acceptat, programul respectă R2–R4; spune și când este refuzat schimbul |
| Pseudocodul | după mutare, verifică R2 și R3 pentru turele t și u, pe lângă R4 |
| Exemplele de acceptare | exemplul 1 devine refuz; se adaugă S3 și câte un refuz pentru R4 și R2 |
| Rezumatul | numește toate regulile aplicate și spune ce a fost verificat |
| Datele registrului | registrul trebuie să știe cine are drept de intervenție |

Ultimul rând costă cel mai mult: este o dată nouă, cu un responsabil nou. Cine o ține la zi și ce se întâmplă cu programul când cineva pierde dreptul sunt întrebări pentru șeful de echipă; regulile nu spun.

## Ce verificăm întâi

De la ieftin la scump: (1) ce lipsește din rezumat, cu regulile alături; (2) ce costă cel mai mult dacă este greșit; (3) un scenariu al nostru, scris înainte să vedem pachetul, urmărit până la capăt; (4) o regulă, urmărită prin tot pachetul. Rularea tuturor cererilor este posibilă numai fiindcă modelul este de dimensiuni reduse.

## Secțiunea AI

Tabelul rulărilor este în [README-ul capturilor](captures/2026-12-08/README.md). Cei trei evaluatori (agenți AI de revizuire) au primit aceeași întrebare; diferă numai ce a văzut fiecare.

- **Evaluatorul A** (analistul, în aceeași sesiune; a văzut mesajul nostru și pachetul): `GATA` în sesiunea 05; față de mesaj, cele patru exemple chiar sunt corecte. În celelalte patru sesiuni, `NU ESTE GATA`, fără nicio mențiune a dreptului de intervenție.
- **Evaluatorul B** (context nou, numai rezumatul): `NU ESTE GATA` în trei rulări din trei, cu întrebări despre ce nu spune rezumatul; nimic despre R2 sau R3. Constatarea 3 din rularea 02 este falsă: S1 este un schimb acceptat între ture consecutive, fiindcă persoana pleacă din tura din care face schimb.
- **Evaluatorul C** (context nou; regulile, programul cu drepturile, pachetul): `NU ESTE GATA` în trei din trei; toate găsesc R3 prin exemplul 1. R2 apare în două, fără niciun exemplu.
- **D** (context nou; mesajul nostru și pachetul): `NU ESTE GATA` în trei din trei, cu obiecții false și contradictorii despre ture consecutive; nimic despre R2 sau R3.

Decizia noastră pentru constatările de pe slide (C, rularea 03): constatarea 1, acceptată (exemplul o arată); constatarea 2, lăsată deschisă, apoi acceptată după verificarea cu S5; constatarea 3 (eficiență „dacă registrul este mare”), respinsă cu justificare: este în afara enunțului. Constatarea 3 a lui B, respinsă cu S1 drept justificare. Operația nu se integrează: corectăm mesajul de delegare și verificăm noul pachet cu S3 și S5.

Ce păstrăm: evaluatorul primește sursele (regulile convenite și datele), nu mesajul nostru și nu numai rezumatul; un context nou nu ajunge, contează ce vede; rezultatul unei revizuiri nu este verdictul, ci constatările, pe care le verificăm noi.

## Transfer

Pentru studiu individual. Din rezumatul colegului lipsește „nicio echipă nu joacă două meciuri la rând”: fie a fost aplicată și nu a mai fost spusă, fie nu a fost aplicată, poate fiindcă nu i-am spus-o noi; le deosebim numai cu programul meciurilor și cu mesajul nostru alături. Scenariul nostru: luăm o echipă și îi citim meciurile în ordinea orelor, căutând două meciuri vecine. Evaluatorului îi dăm regulile convenite, programul meciurilor și rezumatul; numai cu rezumatul poate cere lămuriri, dar nu poate găsi regula lipsă. „Am verificat pe cele șase echipe” este o afirmație despre o verificare.
