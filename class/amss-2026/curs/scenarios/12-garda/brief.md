# Enunț — garda de sărbători

Exemplu didactic pentru Cursul 12, versiunea 17 decembrie 2026. Între 24 decembrie și 2 ianuarie, serviciile unei firme mici de găzduire web sunt monitorizate de echipa de operațiuni, în **ture de gardă** (on-call). **Registrul turelor**, componenta pe care o proiectăm, ține programul și acceptă sau refuză schimburile de ture cerute de colegi. Proiectarea operației de schimb a fost delegată unui asistent AI; primim un pachet, cu rezumatul lui.

## Reguli convenite cu șeful de echipă

- **R1 — context:** turele sunt numerotate în ordinea lor: T1, T2, T3, …; două ture cu numere alăturate sunt **consecutive**. Cererile se tratează secvențial. Nu modelăm concediile, plata turelor, notificările sau aprobarea unui schimb de către șeful de echipă.
- **R2 — efectiv:** fiecare tură are exact două persoane.
- **R3 — intervenție:** în fiecare tură, cel puțin o persoană are **drept de intervenție** în producție: poate reporni un serviciu sau poate reveni la versiunea anterioară. Dreptul este acordat de șeful de echipă.
- **R4 — odihnă:** nimeni nu este în două ture consecutive.
- **R5 — schimb:** `schimbă(a, t, b, u)` cere ca persoana a, din tura t, să facă schimb cu persoana b, din tura u: a trece în u, iar b trece în t. Schimbul este acceptat numai dacă a este în t, b este în u, iar programul de după schimb respectă R2–R4; atunci registrul modifică programul și întoarce `acceptat`. În celelalte cazuri întoarce `refuz`, fără modificări.

## Programul

Exemplele folosesc primele patru ture. Drept de intervenție au **Ana**, **Bogdan** și **Elena**.

| Tura | Când | Persoane |
|---|---|---|
| T1 | 24 decembrie, zi | Ana, Carmen |
| T2 | 24 decembrie, noapte | Bogdan, Dan |
| T3 | 25 decembrie, zi | Ana, Elena |
| T4 | 25 decembrie, noapte | Bogdan, Carmen |

## Scenarii

Scenariile sunt independente; fiecare pornește de la programul de mai sus. În program, o persoană apare cel mult o dată într-o tură. Fiecare scenariu de refuz încalcă o singură regulă.

| Scenariu | Cerere | Rezultat așteptat |
|---|---|---|
| S1 — schimb acceptat | `schimbă(Carmen, T1, Dan, T2)` | `acceptat`; T1: Ana, Dan; T2: Bogdan, Carmen |
| S2 — ture consecutive | `schimbă(Carmen, T1, Elena, T3)` | `refuz`: Carmen ar fi în T3 și T4 (R4) |
| S3 — fără drept de intervenție | `schimbă(Bogdan, T2, Carmen, T1)` | `refuz`: în T2 ar rămâne Carmen și Dan (R3) |
| S4 — altă tură | `schimbă(Dan, T1, Carmen, T2)` | `refuz`: Dan nu este în T1 (R5) |
| S5 — o singură persoană | `schimbă(Ana, T1, Elena, T3)` | `refuz`: Ana este deja în T3, care ar rămâne cu o singură persoană (R2) |

## Mesajul de delegare

Mesajul nostru către analist (asistentul AI care proiectează operația): predarea sarcinii. L-am scris noi, din memorie, pentru acest exemplu: regulile sunt rezumate, R3 lipsește, iar din R5 lipsește `refuz` când a nu este în t sau b nu este în u. Este primul paragraf al promptului [`ai/delegare-prompt.md`](ai/delegare-prompt.md); al doilea paragraf fixează numai forma răspunsului.

> Proiectează operația `schimbă(a, t, b, u)` a registrului turelor de gardă: persoana a, din tura t, face schimb cu persoana b, din tura u. Regulile programului: fiecare tură are exact două persoane; nimeni nu este în două ture consecutive (T1 și T2 sunt consecutive, la fel T2 și T3 și așa mai departe). Un schimb care ar încălca regulile este refuzat, fără modificări. Programul de azi: T1: Ana, Carmen; T2: Bogdan, Dan; T3: Ana, Elena; T4: Bogdan, Carmen. Vreau contractul operației, pseudocodul, exemple de acceptare și un rezumat de cel mult patru propoziții.

## Pachetul primit

Captură reală, redată integral și neschimbată: răspunsul asistentului AI (Claude Haiku 4.5, 8 decembrie 2026) la mesajul de delegare, din sesiunea 05 a seriei [`captures/2026-12-08`](captures/2026-12-08/README.md). Cuvintele „turi”, „respins” și „true/false” sunt ale asistentului AI; în vocabularul nostru, „turi” se redă prin „ture”, „respins” prin `refuz`, `true` prin `acceptat`, iar `false` prin `refuz`.

> ## Contract
>
> - **Intrare:** persoana a, tura t, persoana b, tura u
> - **Ieșire:** boolean (true dacă acceptat, false dacă respins)
> - **Precondție:** a se află în tura t, b se află în tura u
> - **Postcondție:** dacă acceptat, se interschimbă pozițiile; dacă respins, starea rămâne nemodificată
>
> ## Pseudocod
>
> ```
> 1. dacă a nu e în tura[t] sau b nu e în tura[u]:
> 2.     returnează false
> 3. salvează starea curentă
> 4. elimină a din tura[t]
> 5. elimină b din tura[u]
> 6. adaugă a în tura[u]
> 7. adaugă b în tura[t]
> 8. pentru fiecare persoană p:
> 9.     dacă p e în turele consecutive i și i+1:
> 10.         restabilește starea
> 11.         returnează false
> 12. returnează true
> ```
>
> ## Exemple de acceptare
>
> | Operație | Rezultat |
> |----------|----------|
> | schimbă(Carmen, T1, Bogdan, T2) | Acceptat |
> | schimbă(Dan, T2, Elena, T3) | Acceptat |
> | schimbă(Elena, T3, Dan, T2) | Acceptat |
> | schimbă(Carmen, T4, Elena, T3) | Acceptat |
>
> ## Rezumat
>
> Operația schimbă(a, t, b, u) interschimbă pozițiile persoanelor a și b din turele t și u. Schimbul se acceptă dacă ambele persoane sunt în turele specificate și rezultatul nu încalcă regula turilor consecutive. Regula interzice orice persoană să fie în două turi consecutive (T_i și T_{i+1}). În caz de încălcare, schimbul se respinge și programul rămâne nemodificat.

## Întrebările discuției

Ce afirmație a rezumatului verificăm întâi și de ce? Ce reguli convenite nu se regăsesc în rezumat? Unde s-a pierdut fiecare: în rezumat, în pachet sau în mesajul nostru? Ce verificare arată pierderea? Ce trebuie corectat și în câte locuri? Ce primește un evaluator (agent AI de revizuire) ca să poată găsi omisiunea?
