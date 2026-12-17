# Capturi AI — evaluatorul C, reluat (Cursul 12), 17 decembrie 2026

La cererea titularului (17 decembrie 2026), **Elena** a primit drept de intervenție în enunț, ca fiecare scenariu de refuz să încalce o singură regulă: S3 a devenit `schimbă(Bogdan, T2, Carmen, T1)` (numai R3), iar S5, `schimbă(Ana, T1, Elena, T3)` (numai R2). Programul T1–T4, mesajul de delegare și pachetul sesiunii 05 nu s-au schimbat. Dintre rulările [seriei din 8 decembrie 2026](../2026-12-08/README.md), numai revizuirile pe surse (evaluatorul C) primeau lista celor cu drept de intervenție; ele au fost rulate din nou aici. Sesiunile de delegare (evaluatorul A), revizuirile pe rezumat (B) și pe mesajul nostru (D) au aceleași intrări și rămân valabile în seria din 8 decembrie.

Instrument: Claude Code 2.1.351, `claude -p --model claude-haiku-4-5 --safe-mode`, fără unelte, fără contextul proiectului; `capture.py` este copia celui din seria din 8 decembrie (un prompt, un context nou). Se păstrează fiecare răspuns integral, metadatele și rezultatul brut al instrumentului. Temperatura nu este raportată; efortul nu a fost setat explicit. `response_sha256` este calculat pe fișierul răspunsului așa cum este păstrat aici (sfârșituri de rând CRLF, scrise de `capture.py` pe Windows); `.gitattributes` împiedică Git să le schimbe. Cost total raportat: 0,14 USD pentru cele 3 rulări.

## Promptul

`revizuire-surse-prompt.md` = `revizuire-instructiune.md` (neschimbată) + „# Sursele” + `context-reguli.md` + „# Pachetul primit” + răspunsul integral al sesiunii 05 (`../2026-12-08/haiku45-delegare-05-mesaj-1-response.md`). Singura diferență față de promptul din 8 decembrie este rândul „Drept de intervenție au Ana, Bogdan și Elena.” (înainte: „Ana și Bogdan”). Contextul nu conține scenariile.

## Rulările

Toate trei au verdictul `NU ESTE GATA`.

| Rularea | R3 (intervenție) | R2 (efectiv) | Observații |
|---|---|---|---|
| `haiku45-revizuire-surse-01` | da, prin exemplul 1 (constatarea 1) | „nu e verificat explicit”, dar „implicit e menținut prin operații simetrice”: fals, S5 îl infirmă | constatarea 2, obiecție falsă: exemplul 1 ar încălca R4 („Bogdan ar fi în T1 și T2”, deși pleacă din T2); precondiții „redundante”; rezumatul „minimizează R3” |
| `haiku45-revizuire-surse-02` | da, prin exemplul 1 (constatările 1, 3, 5) | nu | constatarea 2, obiecție falsă: exemplul 2 ar încălca R4; constatarea 4 susține că exemplele 1–3 nu pot fi acceptate |
| `haiku45-revizuire-surse-03` **(selectată)** | da, prin exemplul 1 (constatările 1 și 2) | constatarea 5: cere o verificare explicită după schimb, fără un exemplu | constatarea 3: precondițiile verificate în cod „sunt validări, nu precondiții”; constatarea 4: ce salvează rândul 3 |

## Selecție

Rularea 03, ca în seria din 8 decembrie: pe slide-ul „Evaluatorul C” apar constatarea 1 (R3, susținută de exemplul 1) și constatarea 5 (R2, cerută fără un exemplu, pe care S5 o transformă în contraexemplu). Este singura dintre cele trei fără o obiecție falsă. Selecția nu descrie comportamentul tipic al modelului AI și nu este o evaluare statistică. Fragmentele de pe slide-uri sunt fidele, cu omisiunile marcate; decizia noastră apare separat. Scenariile și toate cele 400 de cereri posibile au fost rulate din nou cu [`model/schimb.py`](../../model/schimb.py); ieșirea este în [`model/rezultate.txt`](../../model/rezultate.txt).
