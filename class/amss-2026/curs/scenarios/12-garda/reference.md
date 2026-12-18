# Raționament de referință — garda de sărbători

Material de pregătire pentru [enunț](brief.md). Regulile, programul, scenariile și mesajul de delegare sunt construite didactic; pachetul și revizuirile sunt capturi reale. Rezultatele sunt din rularea efectivă a [`model/schimb.py`](model/schimb.py) (17 decembrie 2026, Python 3.10.11, după ce Elena a primit drept de intervenție), păstrate în [`model/rezultate.txt`](model/rezultate.txt).

## Scenariile

O persoană apare cel mult o dată într-o tură: este o proprietate a programului, presupusă de enunț. Fiecare scenariu de refuz încalcă o singură regulă. Cele 8 cereri acceptate care modifică programul sunt 4 schimburi, fiecare cerut din cele două părți: S1 (Carmen–Dan), exemplele 2–3 (Dan–Elena), exemplul 4 (Carmen–Elena) și Ana–Carmen între T3 și T4; Bogdan nu poate face niciun schimb.

| Scenariu | După reguli | După pachet |
|---|---|---|
| S1 (schimb acceptat): `schimbă(Carmen, T1, Dan, T2)` | `acceptat`; T1: Ana, Dan; T2: Bogdan, Carmen | `acceptat` |
| S2 (ture consecutive): `schimbă(Carmen, T1, Elena, T3)` | `refuz` (R4: Carmen ar fi în T3 și T4) | `refuz` |
| S3 (fără drept de intervenție): `schimbă(Bogdan, T2, Carmen, T1)` | `refuz` (R3: în T2 ar rămâne Carmen și Dan) | `acceptat`; T1: Ana, Bogdan; T2: Carmen, Dan |
| S4 (altă tură): `schimbă(Dan, T1, Carmen, T2)` | `refuz` (R5: Dan nu este în T1) | `refuz` |
| S5 (o singură persoană): `schimbă(Ana, T1, Elena, T3)` | `refuz` (R2: Ana este deja în T3) | `acceptat`; T1: Carmen, Elena; T3: Ana |

## Rezumatul

Se regăsesc R4 (odihnă) și o parte din R5 (persoanele sunt în turele indicate; la încălcare, programul rămâne nemodificat). Lipsesc R2 (efectiv) și R3 (intervenție). Numai din rezumat nu putem deosebi „nu am mai spus” de „nu am făcut”. Rezumatul nu spune nici ce a fost verificat. Nu integrăm pe baza lui; în pachet căutăm întâi locul în care sunt aplicate R2 și R3 și un exemplu de schimb refuzat din cauza lor.

## Pachetul

Contractul nu numește nicio regulă: precondiția cere ca a să fie în t și b în u; postcondiția spune că pozițiile se interschimbă și că starea rămâne nemodificată la refuz, fără să spună când este refuzat schimbul. Apartenența la ture este pusă în precondiție; după cursul 6, ea este o parte a condiției de succes, fiindcă R5 cere `refuz` când a nu este în t (S4). Un contract cu această precondiție nu promite nimic pentru S4; pseudocodul întoarce totuși `false`. „Precondție” și „Postcondție” sunt greșeli de scriere ale asistentului AI.

Exemplele: primul, `schimbă(Carmen, T1, Bogdan, T2)`, lasă T2 cu Carmen și Dan, fără drept de intervenție: încalcă R3; este S3, cerut din partea cealaltă. Exemplele 2 și 3 sunt același schimb, cerut din cele două părți; exemplele 2–4 respectă toate regulile. Niciun exemplu nu arată un refuz; la cursul 3, un exemplu de acceptare putea verifica și o respingere corectă. Mesajul nostru nu a cerut refuzuri: sesiunile 01 și 02 au dat totuși câte unul, 03–05 nu.

Pseudocodul verifică apartenența la ture, cerută de R5, și R4; nu verifică R2 și R3. Pe S5: rândul 1 trece; Ana este deja în T3, deci după rândurile 4–7, T1: Carmen, Elena, iar T3: Ana; nimeni în ture consecutive, deci `true`. Pe S2: după mutare, Carmen este în T3 și T4; rândurile 10–11 restabilesc starea și întorc `false`. Pe S3, ca la exemplul 1: `true`, iar T2 rămâne cu Carmen și Dan.

Pseudocodul pare să nu aibă nevoie de o verificare pentru R2, fiindcă schimbul este simetric: din fiecare tură iese o persoană și intră una. S5 infirmă părerea: persoana care intră este deja acolo.

Toate cererile posibile pe programul inițial (400 = 5 persoane × 4 ture × 5 × 4): după reguli, 8 cereri acceptate modifică programul; pachetul acceptă 14 care îl modifică, iar după 6 dintre ele programul încalcă o regulă. Fiecare schimb apare cerut din cele două părți: S3 (același schimb ca exemplul 1) încalcă numai R3, S5 numai R2, iar schimbul Bogdan–Dan între T2 și T4, amândouă.

## Tabelul de trasabilitate

| Regula | Decizia care o aplică | Verificarea care o arată | În rezumat |
|---|---|---|---|
| R2 (efectiv) | — | — | — |
| R3 (intervenție) | — | exemplul 1 o încalcă | — |
| R4 (odihnă) | pseudocod, rândurile 8–11 | niciun refuz | da |
| R5 (schimb) | pseudocod, rândurile 1–2 (apartenența) și 3, 10 (fără modificări); în contract, apartenența ca precondiție și refuzul fără modificări în postcondiție | niciun refuz | da |

O regulă neaplicată de nicio decizie este o omisiune (R2, R3); una pomenită fără o verificare care o arată rămâne o afirmație (R4, R5), chiar dacă este adevărată: S2, urmărit de noi, o confirmă pe R4. Pachetul și rezumatul lui tratează aceleași reguli, R4 și apartenența la ture din R5, dar omit R2 și R3 dintre regulile convenite: coerența se judecă față de surse. Nici între ele, părțile pachetului nu sunt pe deplin coerente: contractul nu promite nimic când a nu este în t, pseudocodul întoarce `false`.

## Unde s-a pierdut fiecare regulă

R3 lipsește din mesajul nostru de delegare, împreună cu lista celor cu drept de intervenție: omisiunea este a noastră. R2 era în mesaj; analistul (agentul AI căruia i-am delegat proiectarea) nu a verificat-o și nu a pomenit-o în rezumat: omisiunea este a lui. Același simptom, o regulă care nu apare în rezumat, cu două origini. Din R5, mesajul spune numai „persoana a, din tura t”, fără `refuz` când a nu este în t: precondiția din contract citește corect mesajul. Lipsa refuzurilor din exemple pornește și ea din mesaj. Mesajul ar fi trebuit să conțină regulile originale R1–R5, datele necesare (cine are drept de intervenție), scenariile S1–S3 cu rezultatele așteptate, cererea unui refuz pentru fiecare regulă și ce vrem înapoi.

## Corecția

| Unde | Ce se schimbă |
|---|---|
| Mesajul de delegare | regulile originale, cu R3 și cu lista celor cu drept de intervenție |
| Contractul | după un schimb acceptat, programul respectă R2–R4; spune și când este refuzat schimbul |
| Pseudocodul | după mutare, verifică R2 și R3 pentru turele t și u, pe lângă R4 |
| Exemplele de acceptare | exemplul 1 devine refuz; se adaugă S3 și câte un refuz pentru R4 și R2 |
| Rezumatul | numește toate regulile aplicate și spune ce a fost verificat |
| Datele registrului | registrul trebuie să știe cine are drept de intervenție |

Ultimul rând costă cel mai mult: este o dată nouă și o responsabilitate nouă. Cine o ține la zi și ce se întâmplă cu programul când cineva pierde dreptul sunt întrebări pentru șeful de echipă; regulile nu spun. Dacă reparăm numai pseudocodul, următoarea delegare cu același mesaj pierde din nou R3; de aceea corectăm mesajul și delegăm din nou, deși noul pachet trebuie verificat de la început.

## Ce verificăm întâi

Trei pași, de la cel mai scurt la cel mai lung: (1) rezumatul, lângă reguli; (2) un scenariu al nostru, scris înainte să vedem pachetul, urmărit până la capăt; (3) o regulă, urmărită prin tot pachetul. Alegem regula și scenariul unde o greșeală ar costa cel mai mult. Azi: pasul 1 a arătat că R2 și R3 nu sunt în rezumat, nu și dacă sunt aplicate; pasul 2, cu S3, că R3 nu este aplicată, dar nimic despre R2; pasul 3, locul care lipsește pentru fiecare regulă, nu și o greșeală într-un loc care pare să aplice regula. Rularea tuturor cererilor este posibilă numai fiindcă modelul este de dimensiuni reduse.

## Secțiunea AI

Tabelul rulărilor este în README-urile capturilor: [8 decembrie 2026](captures/2026-12-08/README.md) (A, B, D) și [17 decembrie 2026](captures/2026-12-17/README.md) (C, reluat după ce Elena a primit drept de intervenție). Cei trei evaluatori (agenți AI de revizuire) au primit aceeași întrebare; diferă numai ce a văzut fiecare.

- **Evaluatorul A** (analistul, în aceeași sesiune; a văzut mesajul nostru și pachetul): `GATA` în sesiunea 05; față de mesaj, cele patru exemple chiar sunt corecte. În celelalte patru sesiuni, `NU ESTE GATA`, fără nicio mențiune a dreptului de intervenție; fiecare sesiune și-a revizuit propriul pachet, iar sesiunea 02 observă că Bogdan este deja în T2 (R2).
- **Evaluatorul B** (context nou, numai rezumatul): `NU ESTE GATA` în trei rulări din trei, cu întrebări despre ce nu spune rezumatul; nimic despre R2 sau R3. Constatarea 3 din rularea 02 este falsă: S1 este un schimb acceptat între ture consecutive, fiindcă persoana pleacă din tura din care face schimb.
- **Evaluatorul C** (context nou; regulile, programul cu drepturile, pachetul): `NU ESTE GATA` în trei din trei; toate găsesc R3 prin exemplul 1. Despre R2: rularea 03 cere o verificare explicită, fără un exemplu; rularea 01 susține că efectivul se păstrează „implicit prin operații simetrice”, ceea ce S5 infirmă; rularea 02 nu spune nimic. Rulările 01 și 02 conțin și câte o obiecție falsă despre un exemplu.
- **D** (context nou; mesajul nostru și pachetul): `NU ESTE GATA` în trei din trei, cu obiecții false și contradictorii despre ture consecutive; nimic despre R2 sau R3.

Decizia noastră pentru constatările de pe slide (C, rularea 03): constatarea 1, acceptată (exemplul o arată); constatarea 5, acceptată și reformulată pe baza rezultatului lui S5, urmărit pe pseudocod („pachetul nu verifică R2; S5 este acceptat și lasă T3 numai cu Ana”); constatarea 2 repetă constatarea 1; constatarea 3 (precondițiile, verificate și în cod) duce la celula R5 a contractului: apartenența ține de condiția de succes; constatarea 4 (ce salvează rândul 3) privește realizarea: lăsată deschisă. Constatarea 3 a lui B, respinsă cu S1 drept justificare. Operația nu se integrează: corectăm mesajul de delegare și verificăm noul pachet cu S3 și S5.

Ce păstrăm: evaluatorul primește sursele (regulile convenite și datele), nu mesajul nostru și nu numai rezumatul; un context nou nu ajunge, contează ce vede evaluatorul; rezultatul unei revizuiri nu este verdictul, ci constatările, pe care le verificăm noi.

## Transfer

Pentru studiu individual. O echipă joacă cel mult un meci într-un interval. Din rezumatul colegului lipsește „nicio echipă nu joacă în două intervale consecutive”: fie a fost aplicată și nu a mai fost spusă, fie nu a fost aplicată, poate fiindcă nu i-am spus-o noi; le deosebim numai cu programul meciurilor și cu mesajul nostru alături. Verificarea noastră: în programul predat căutăm o echipă care joacă în două intervale consecutive; rezultatul așteptat: nicio echipă. Un fragment ca A–B în intervalul 1 și A–C în intervalul 2, pe servere diferite, respectă regula serverelor, iar verificarea noastră l-ar găsi (echipa A). Evaluatorului îi dăm regulile convenite, programul meciurilor și rezumatul; numai cu rezumatul poate cere lămuriri, dar nu poate găsi regula lipsă. „Am verificat pe cele șase echipe” este o afirmație despre o verificare.
