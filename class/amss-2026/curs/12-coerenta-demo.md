# Cursul 12 — ghid de predare

[Prezentarea](12-coerenta.md) are **24 de slide-uri cu copertă**, dintre care unul pentru studiu individual (transferul), și un parcurs planificat de **89 de minute din 100**. [Enunțul](scenarios/12-garda/brief.md), [referința](scenarios/12-garda/reference.md) și [modelul](scenarios/12-garda/model/schimb.py) cu [ieșirile înregistrate](scenarios/12-garda/model/rezultate.txt) fixează regulile și răspunsurile. Toate datele folosite la curs apar pe slide-uri; nu sunt necesare calculatoare sau fișe pentru studenți și nu se rulează nimic în timpul cursului. Este ultimul curs dinaintea vacanței de iarnă: exemplul este programul turelor de gardă de sărbători ale unei echipe de operațiuni.

## Parcurs

| Minute | Activitate |
|---|---|
| 0–18 | Orientare, citatul, întrebarea deschisă „Ce ați verificat?” (5), garda de sărbători: ce reguli ar trebui să aibă registrul (2), regulile noastre și cererile S1–S3 (6), coerență, trasabilitate, supraveghere (3). |
| 18–44 | Rezumatul primit, cu regulile alături (6), contractul și exemplele de acceptare (7), pseudocodul: o părere, apoi S5 și S3 (7), tabelul de trasabilitate (6). |
| 44–64 | Mesajul nostru de delegare (5), drumul sarcinii, desenat: unde s-a pierdut fiecare regulă și cu ce comparăm pachetul (2), o corecție și locurile ei (6), ce verificăm întâi și întrebarea despre proiect (7). |
| 64–89 | Lecția AI: cei trei evaluatori (agenți AI de revizuire) și predicția (4), A (5), B (5), C (6), decizia, cu predicția pentru D (5). |
| 89–100 | Rezervă. Dacă rămâne timp: întrebarea 1 a transferului sau întrebări despre proiect, înaintea Laboratorului 6. |

Aproape fiecare slide are un exercițiu, iar cele 11 minute de rezervă se duc în discuții. Dacă rămâneți în urmă, tăiați în ordinea aceasta: S2 de pe slide-ul cu pseudocodul (o spuneți voi), evaluatorul B (rezultatul lui este în tabelul deciziei), întrebarea despre proiect de pe „Ce verificăm întâi?” (o reia Laboratorul 6). Nu tăiați „Mesajul nostru de delegare”, S5 (`schimbă(Ana, T1, Elena, T3)`, la care se întorc evaluatorul C și decizia) și nici evaluatorul C.

## Distincțiile importante

**Coerența se judecă față de surse:** pachetul și rezumatul lui tratează aceleași reguli, R4 și apartenența la ture din R5, dar omit R2 și R3 dintre regulile convenite. Un pachet coerent cu rezumatul lui poate fi greșit; de aceea regulile stau pe fiecare slide lângă ce verificăm.

**Precondiție sau condiție de succes (cursul 6):** contractul capturat pune apartenența la ture în precondiție. R5 cere `refuz` când a nu este în t (scenariul S4), deci apartenența este o parte a condiției de succes; un contract cu această precondiție nu promite nimic pentru S4. Precondiția pornește din mesajul nostru, care spune „persoana a, din tura t” și nu cere `refuz` când a nu este în t: toate cele cinci sesiuni au scris-o așa. În tabelul de trasabilitate, decizia care aplică R5 este „pseudocod 1–2; precondiție”.

**O omisiune nu se vede din rezumat:** un rezumat este scurt prin construcție. Din el nu putem deosebi „nu am mai spus” de „nu am făcut”; se vede numai cu sursele alături.

**Două omisiuni, două origini:** R3 (intervenție) lipsește din mesajul nostru de delegare: analistul nu avea cum să o aplice. R2 (efectiv) era în mesaj: analistul nu a aplicat-o și nu a pomenit-o. Celelalte abateri (apartenența la ture ca precondiție, lipsa unui refuz în exemple) pornesc tot din mesaj, care nu cere nici `refuz` când a nu este în t, nici exemple de refuz. Simptomul este același. Întrebarea „cine a pierdut regula?” are răspunsul „și noi”: primul rezumat de pe drum a fost al nostru.

**Trasabilitatea este un mijloc:** un tabel în care fiecare regulă are decizia care o aplică și verificarea care o arată. O regulă neaplicată de nicio decizie este o omisiune; una pomenită fără o verificare care o arată rămâne o afirmație, care poate fi adevărată. Tabelul de la Laboratorul 6 are aceeași formă, cu cerințele dosarului pe rânduri.

**Costul corecției depinde de locul de la care pornește problema:** omisiunea nu era un `dacă` lipsă. Registrul trebuie să știe cine are drept de intervenție: o dată nouă și o responsabilitate nouă. Revizuim decizia de la care pornește problema și tot ce depinde de ea, ca la cursul 11.

**Supravegherea nu reface lucrul:** trei pași, de la cel mai scurt la cel mai lung (rezumatul lângă reguli; un scenariu al nostru; o regulă urmărită prin tot pachetul). Costul unei greșeli nu este un pas, ci criteriul după care alegem regula și scenariul. Scenariul propriu se scrie înainte de a vedea pachetul; altfel alegem, fără să vrem, scenariile pe care pachetul le trece.

**Ce este construit și ce este captură:** regulile, programul, scenariile și mesajul de delegare sunt ale noastre (exemplu didactic; mesajul omite R3 intenționat). Pachetul, cu contract, pseudocod, exemple și rezumat, este răspunsul real al unui asistent AI la acel mesaj, redat neschimbat; cuvintele lui („turi”, „respins”, `true`/`false`, greșelile de scriere „Precondție”, „Postcondție”, „Validare precondițiilor”, „regulei”, „nu se verifica”) se glosează, nu se corectează.

## Pregătirea AI și proveniența

Lecția AI (decizia din 19 noiembrie 2026): **ce vede evaluatorul hotărăște ce poate găsi**, fără să garanteze că și găsește. Formatul: trei revizuiri ale aceluiași pachet, cerute aceluiași model AI cu aceeași întrebare, în trei contexte: A, analistul însuși, în sesiunea în care a scris pachetul; B, context nou, numai cu rezumatul; C, context nou, cu regulile, programul cu drepturile de intervenție și pachetul. Studenții prezic întâi verdictele, cine poate găsi R3 (se deduce din ce vede fiecare) și cine va găsi R2 (nu se deduce: A și C o aveau). D vine la sfârșit, ca a doua predicție.

Capturi reale Claude Haiku 4.5, fără unelte. În [arhiva din 8 decembrie 2026](scenarios/12-garda/captures/2026-12-08/README.md) (Claude Code 2.1.339): cinci sesiuni de delegare, fiecare cu autorevizuirea ei, și câte trei revizuiri în contexte noi pentru rezumat, pentru surse și pentru mesajul nostru de delegare, toate pe pachetul sesiunii 05. A: `GATA` în sesiunea 05, singura din cinci („Toate 4 exemplele verificate sunt corecte”, ceea ce este adevărat față de mesajul nostru); fiecare sesiune și-a revizuit propriul pachet; nicio autorevizuire nu pomenește dreptul de intervenție, iar cea a sesiunii 02 ajunge la problema din R2 (Bogdan „merge în T2”, unde este deja). B: `NU ESTE GATA` de trei ori, cu întrebări despre ce nu spune rezumatul și cu o obiecție falsă, pe care studenții o resping cu S1. Revizuirile pe surse au fost reluate la 17 decembrie 2026 (Claude Code 2.1.351, [arhiva](scenarios/12-garda/captures/2026-12-17/README.md)), după ce Elena a primit drept de intervenție, ca fiecare scenariu de refuz să încalce o singură regulă; mesajul de delegare, pachetul și rezumatul nu s-au schimbat. C: `NU ESTE GATA` de trei ori; toate rulările găsesc R3 prin exemplul 1 al pachetului (scenariul S3, cerut din partea cealaltă); despre R2, o rulare cere o verificare explicită fără un exemplu, iar alta susține greșit că efectivul se păstrează. Evaluatorul D, a doua predicție de pe slide-ul „Decizia noastră” (context nou, cu mesajul nostru în locul regulilor): `NU ESTE GATA` de trei ori, cu obiecții false care se contrazic. Selecția nu descrie comportamentul tipic al modelului AI.

Puncte de discuție: trei dintre cei patru evaluatori (B, C și D) au dat verdictul `NU ESTE GATA`, dar asta nu înseamnă trei revizuiri bune; numai C spune ce trebuie reparat. Verdictul lui B coincide cu al nostru din alte motive: dacă am repara numai ce cere B, R2 și R3 ar rămâne neaplicate. Un context nou nu ajunge (evaluatorul D): contează ce vede evaluatorul. Și C amestecă o constatare susținută, o întrebare și o observație fără sprijin: fiecare constatare este acceptată, respinsă cu justificare sau lăsată deschisă, iar decizia este a noastră. Pierderea lui R2 am arătat-o noi, cu S5, urmărit pe pseudocod. S3, în schimb, clasa l-a văzut înaintea pachetului.

## Încheiere

Cursul se încheie cu „Decizia noastră”. Transferul (programul meciurilor unui turneu de iarnă) este pentru studiu individual. Laboratorul 6, laboratorul deschis pentru proiect, reia tabelul de trasabilitate și cei trei pași pe un minidosar, apoi pe dosarele echipelor. Cursul 13 reunește întrebările semestrului într-o proiectare explicată de la un capăt la altul. Feedbackul pentru proiect poate fi cerut oricând.
