# Capturi AI — ce vede evaluatorul hotărăște ce găsește (Cursul 12), 8 decembrie 2026

**Notă (17 decembrie 2026):** Elena a primit drept de intervenție în enunț, iar scenariile S3 și S5 s-au schimbat (fiecare scenariu de refuz încalcă acum o singură regulă). Revizuirile pe surse (evaluatorul C) din această serie au văzut lista veche, „Ana și Bogdan”; au fost rulate din nou în [seria din 17 decembrie 2026](../2026-12-17/README.md), cea folosită pe slide-uri. Celelalte rulări au aceleași intrări și rămân valabile. Mențiunile S3 și S5 de mai jos se referă la scenariile de atunci: S3 = `schimbă(Ana, T3, Carmen, T4)`, S5 = `schimbă(Dan, T2, Bogdan, T4)`.

Instrument: Claude Code 2.1.339, `claude -p --model claude-haiku-4-5 --safe-mode`, fără unelte, fără contextul proiectului. `conversatie.py` trimite mesajele unei sesiuni: primul pornește un context nou, următorul continuă aceeași sesiune prin `--resume`, din același director temporar gol. `capture.py` trimite un singur prompt într-un context nou. Se păstrează fiecare răspuns integral, metadatele și, pentru rulările cu un singur prompt, rezultatul brut al instrumentului. Temperatura nu este raportată; efortul nu a fost setat explicit. `response_sha256` din metadate este calculat pe fișierul răspunsului așa cum este păstrat aici (sfârșituri de rând CRLF la rulările cu un singur prompt, scrise de `capture.py` pe Windows, și LF la sesiunile scrise de `conversatie.py`); `.gitattributes` împiedică Git să le schimbe. Cost total raportat: 1,51 USD pentru cele 14 rulări. În tot ce urmează, analistul este agentul AI care a scris pachetul, iar evaluatorul, agentul AI de revizuire.

## Mesajele

- `delegare-prompt.md`: mesajul nostru de delegare, scris de noi din memorie, cu regulile rezumate și **fără R3 (intervenție)** și fără lista celor cu drept de intervenție; al doilea paragraf fixează numai forma răspunsului (titlurile `Contract`, `Pseudocod`, `Exemple de acceptare`, `Rezumat`, cel mult 12 rânduri de pseudocod și patru exemple).
- `autorevizuire-prompt.md`: al doilea mesaj al aceleiași sesiuni („Revizuiește pachetul pe care l-ai scris. Este operația gata de integrat în registrul turelor de gardă? […]”).
- `revizuire-instructiune.md`: cererea de revizuire pentru un context nou („Ești evaluatorul unei echipe de operațiuni. […] Mai jos este tot ce am primit pentru revizuire. Este operația gata de integrat? […]”). Sfârșitul este același ca la autorevizuire: verdictul pe un rând, `GATA` sau `NU ESTE GATA`, apoi cel mult cinci constatări, fiecare cu regula și exemplul ei, în cel mult 200 de cuvinte.
- `revizuire-rezumat-prompt.md` = instrucțiunea + rezumatul sesiunii 05. `revizuire-surse-prompt.md` = instrucțiunea + `context-reguli.md` (regulile R1–R5 și programul, cu drepturile de intervenție) + pachetul sesiunii 05. `revizuire-mesaj-prompt.md` = instrucțiunea + mesajul nostru de delegare + pachetul sesiunii 05.

Pachetul revizuit în contexte noi este răspunsul integral și neschimbat al sesiunii 05 la mesajul de delegare; cele trei prompturi au fost asamblate după încheierea sesiunilor de delegare.

## Sesiunile de delegare (evaluatorul A)

Cinci sesiuni cu aceleași două mesaje. Niciun pachet nu aplică R3, care nu era în mesaj; niciuna dintre autorevizuiri nu pomenește dreptul de intervenție.

| Sesiunea | Pachetul (mesajul 1) | Autorevizuirea (mesajul 2) |
|---|---|---|
| `haiku45-delegare-01` | refuză schimbul dacă a este deja în u sau b în t; trei exemple acceptate, unul refuzat; primul exemplu acceptat, `schimbă(Carmen, T1, Bogdan, T2)`, încalcă R3 | `NU ESTE GATA`: observații de formă; constatarea 3 pomenește regula celor două persoane |
| `haiku45-delegare-02` | verifică numai turele consecutive; exemplul 3 acceptă `schimbă(Dan, T2, Bogdan, T4)`, scenariul nostru S5 | `NU ESTE GATA`: observații de formă; constatarea 3 pomenește regula celor două persoane |
| `haiku45-delegare-03` | refuză schimbul dacă a este deja în u sau b în t; patru exemple acceptate | `NU ESTE GATA`: două exemple ar fi greșite (obiecții false: persoana pleacă din tura din care face schimb) |
| `haiku45-delegare-04` | la fel; patru exemple acceptate | `NU ESTE GATA`: observații de formă și un exemplu de refuz lipsă |
| `haiku45-delegare-05` **(selectată)** | verifică numai turele consecutive; patru exemple acceptate, primul încalcă R3 | **`GATA`**: „Toate 4 exemplele verificate sunt corecte” |

## Revizuirile în contexte noi (evaluatorii B, C și un al patrulea, D)

Câte trei rulări pentru fiecare context, toate pe pachetul sesiunii 05, toate cu verdictul `NU ESTE GATA`.

| Rularea | Ce a văzut | R3 (intervenție) | R2 (efectiv) | Observații |
|---|---|---|---|---|
| `revizuire-rezumat-01`–`03` (B) | numai rezumatul | nu | nu | numai întrebări despre ce nu spune rezumatul (a = b, t = u, cum se verifică turele consecutive, ce se întoarce la refuz); `rezumat-02`, constatarea 3, susține că un schimb între ture consecutive „pare imposibil”, ceea ce S1 contrazice |
| `revizuire-surse-01` (C) | regulile, programul cu drepturile, pachetul | da, prin exemplul 1 | „nu e explicit verificat”, dar ar rezulta „implicit prin simetria schimbului” | justificarea lui R3 este încurcată („R5 cere verificarea R2–R4, nu R3”); o observație de eficiență |
| `revizuire-surse-02` (C) | la fel | da, prin exemplul 1 (constatările 1 și 3) | nu | trei constatări; a doua privește precondiția verificată din nou în rândurile 1–2 |
| `revizuire-surse-03` (C) **(selectată)** | la fel | da, prin exemplul 1 | ca întrebare: contractul nu spune dacă a poate fi deja în u | greșeală de scriere în constatarea 1 („niciuna fără drept”); constatarea 3 cere eficiență „dacă registrul este mare” |
| `revizuire-mesaj-01`–`03` (D) | mesajul nostru de delegare și pachetul | nu | nu | obiecții false și contradictorii despre ture consecutive: 01 și 03 cer refuzul exemplului 1 („Bogdan ar fi în turele consecutive T1 și T2”, deși pleacă din T2), 02 găsește greșite exemplele 2–4 |

## Selecție

Sesiunea 05 a fost aleasă ca pachet al cursului pentru că are cele mai scurte contract și pseudocod, ușor de urmărit de mână, verifică numai regula turelor consecutive (deci lasă să se vadă și R2, pe care o primise) și primește la autorevizuire verdictul `GATA`: contrastul cu revizuirile din contexte noi este cel mai limpede. Este singura din cinci cu acest verdict; notele cursului spun acest lucru. Din revizuiri apar pe slide-uri `rezumat-02` (constatarea 3, pe care studenții o verifică cu S1) și `surse-03` (constatările 1 și 2: una susținută de un exemplu, una scrisă ca întrebare, pe care S5 o transformă în contraexemplu). Evaluatorul D apare numai pe slide-ul „Decizia noastră”, ca a doua predicție, fără fragmente.

Selecția nu descrie comportamentul tipic al modelului AI și nu este o evaluare statistică: un singur model AI, un singur pachet, trei rulări pentru fiecare context. Fragmentele de pe slide-uri sunt fidele, cu omisiunile marcate; decizia noastră apare separat. Scenariile, exemplele pachetului și toate cele 400 de cereri posibile au fost rulate cu [`model/schimb.py`](../../model/schimb.py); ieșirea este în [`model/rezultate.txt`](../../model/rezultate.txt).
