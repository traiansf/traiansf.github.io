# Cursul 12 — ghid de predare

[Prezentarea](12-coerenta.md) are **23 de slide-uri cu copertă**, dintre care unul pentru studiu individual (transferul), și un parcurs planificat de **87 de minute din 100**. [Enunțul](scenarios/12-garda/brief.md), [referința](scenarios/12-garda/reference.md) și [modelul](scenarios/12-garda/model/schimb.py) cu [ieșirile înregistrate](scenarios/12-garda/model/rezultate.txt) fixează regulile și răspunsurile. Toate datele folosite la curs apar pe slide-uri; nu sunt necesare calculatoare sau fișe pentru studenți și nu se rulează nimic în timpul cursului. Este ultimul curs dinaintea vacanței de iarnă: exemplul sunt turele de gardă de sărbători ale unei echipe de operațiuni.

## Parcurs

| Minute | Activitate |
|---|---|
| 0–18 | Orientare, citatul, întrebarea deschisă „Ce ați verificat?” (5), povestea gărzii de sărbători, cu întrebarea „Ce poate merge prost?” (2), registrul turelor și scenariile S1–S3 (6), coerență, trasabilitate, supraveghere (3). |
| 18–44 | Rezumatul primit, cu regulile alături (6), contractul și exemplele de acceptare (7), pseudocodul, urmărit pe S5 și S2 (7), tabelul de trasabilitate (6). |
| 44–63 | Mesajul nostru de delegare (6), o corecție și locurile ei (6), ce verificăm întâi și întrebarea despre proiect (7). |
| 63–87 | Lecția AI: cei trei evaluatori (agenți AI de revizuire) și predicția (4), A (5), B (5), C (6), decizia (4). |
| 87–100 | Rezervă. Dacă rămâne timp: întrebarea 1 a transferului sau întrebări despre proiect, înaintea Laboratorului 6. |

Cursul are 16 slide-uri de conținut în plan și 13 minute de rezervă, lăsate pentru discuții: aproape fiecare slide are un exercițiu. Dacă rămâneți în urmă, tăiați întâi a doua cerere de pe slide-ul cu pseudocodul (S2; o spuneți voi), apoi evaluatorul B (rezultatul lui este în tabelul deciziei). Nu tăiați nici „Mesajul nostru de delegare”, nici evaluatorul C.

## Distincțiile importante

**Coerența se judecă față de surse:** pachetul și rezumatul lui tratează aceleași reguli, R4 și apartenența la ture din R5, dar omit R2 și R3 dintre regulile convenite. Un pachet coerent cu el însuși poate fi greșit; de aceea regulile stau pe fiecare slide lângă ce verificăm.

**Precondiție sau condiție de succes (cursul 6):** contractul capturat pune apartenența la ture în precondiție. R5 cere `refuz` când a nu este în t (scenariul S4), deci apartenența este o parte a condiției de succes; un contract cu această precondiție nu promite nimic pentru S4. În tabelul de trasabilitate, celula R5 a contractului este „ca precondiție”.

**O omisiune nu se vede din rezumat:** un rezumat este scurt prin construcție. Din el nu putem deosebi „nu am mai spus” de „nu am făcut”; se vede numai cu sursele alături.

**Două omisiuni, două origini:** R3 (intervenție) lipsește din mesajul nostru de delegare: analistul nu avea cum să o aplice. R2 (efectiv) era în mesaj: analistul nu a verificat-o și nu a pomenit-o. Simptomul este același. Întrebarea „cine a pierdut regula?” are răspunsul „și noi”: primul rezumat de pe drum a fost al nostru.

**Trasabilitatea este un mijloc:** un tabel în care fiecare regulă are locul în care este aplicată și verificarea care o arată. O coloană goală este o omisiune; un loc fără verificare este o afirmație. La proiect o cerem de la început.

**Corecția costă după locul de la care pornește:** omisiunea nu era un `dacă` lipsă. Registrul trebuie să știe cine are drept de intervenție: o dată nouă, cu un responsabil nou. Revizuim decizia de la care pornește problema și tot ce depinde de ea, ca la cursul 11.

**Supravegherea nu reface lucrul:** patru verificări, de la ieftin la scump. Scenariul propriu se scrie înainte de a vedea pachetul; altfel alegem, fără să vrem, scenariile pe care pachetul le trece.

**Ce este construit și ce este captură:** regulile, programul, scenariile și mesajul de delegare sunt ale noastre (exemplu didactic; mesajul omite R3 intenționat). Pachetul, cu contract, pseudocod, exemple și rezumat, este răspunsul real al unui asistent AI la acel mesaj, redat neschimbat; cuvintele lui („turi”, „respins”, `true`/`false`, greșelile de scriere „Precondție” și „Postcondție”) se glosează, nu se corectează.

## Pregătirea AI și proveniența

Lecția AI (decizia din 19 noiembrie 2026): **ce vede evaluatorul hotărăște ce găsește**. Formatul: trei revizuiri ale aceluiași pachet, cerute aceluiași model AI cu aceeași întrebare, în trei contexte: A, analistul însuși, în sesiunea în care a scris pachetul; B, context nou, numai cu rezumatul; C, context nou, cu regulile, programul cu drepturile de intervenție și pachetul. Studenții prezic întâi verdictele și cine găsește R3.

Capturi reale Claude Haiku 4.5, fără unelte. În [arhiva din 8 decembrie 2026](scenarios/12-garda/captures/2026-12-08/README.md) (Claude Code 2.1.339): cinci sesiuni de delegare, fiecare cu autorevizuirea ei, și câte trei revizuiri în contexte noi pentru rezumat, pentru surse și pentru mesajul nostru de delegare, toate pe pachetul sesiunii 05. A: `GATA` în sesiunea 05, singura din cinci („Toate 4 exemplele verificate sunt corecte”, ceea ce este adevărat față de mesajul nostru); nicio autorevizuire nu pomenește dreptul de intervenție. B: `NU ESTE GATA` de trei ori, cu întrebări despre ce nu spune rezumatul și cu o obiecție falsă, pe care studenții o resping cu S1. Revizuirile pe surse au fost reluate la 17 decembrie 2026 (Claude Code 2.1.351, [arhiva](scenarios/12-garda/captures/2026-12-17/README.md)), după ce Elena a primit drept de intervenție, ca fiecare scenariu de refuz să încalce o singură regulă; mesajul de delegare, pachetul și rezumatul nu s-au schimbat. C: `NU ESTE GATA` de trei ori; toate rulările găsesc R3 prin exemplul 1 al pachetului (scenariul S3, cerut din partea cealaltă); despre R2, o rulare cere o verificare explicită fără un exemplu, iar alta susține greșit că efectivul se păstrează. Rândul D al tabelului final (context nou, cu mesajul nostru în locul regulilor): `NU ESTE GATA` de trei ori, cu obiecții false care se contrazic. Selecția nu descrie comportamentul tipic al modelului AI.

Puncte de discuție: trei verdicte `NU ESTE GATA` din patru nu înseamnă trei revizuiri bune; numai C spune ce trebuie reparat. Verdictul lui B coincide cu al nostru din alte motive: dacă am repara numai ce cere B, R2 și R3 ar rămâne neaplicate. Un context nou nu ajunge (rândul D): contează ce vede. Și C amestecă o constatare susținută, o întrebare și o observație fără sprijin: fiecare constatare este acceptată, respinsă cu justificare sau lăsată deschisă, iar decizia este a noastră. R2 am găsit-o noi, cu un scenariu scris înainte să vedem pachetul.

## Încheiere

Cursul se încheie cu „Decizia noastră”. Transferul (programul meciurilor unui turneu de iarnă) este pentru studiu individual. Laboratorul 6, laboratorul deschis pentru proiect, reia tabelul de trasabilitate și cele patru verificări pe dosarele echipelor. Cursul 13 reunește întrebările semestrului într-o proiectare explicată de la un capăt la altul. Feedbackul pentru proiect poate fi cerut oricând.
