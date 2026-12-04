# Rulări AI — diagrama de clase cu interfață (Laboratorul 5), 2 decembrie 2026

**Serie arhivată.** La 4 decembrie 2026 enunțul și specificația au fost reformulate, iar promptul a fost rulat din nou: vezi [seria din 4 decembrie 2026](../2026-12-04/README.md). Fișierele de aici rămân neschimbate.

Serie nouă, după schimbarea exemplului laboratorului (coada de conectare la serverul unui joc); [seria din 24 noiembrie 2026](../2026-11-24/README.md), cu exemplul vechi, rămâne arhivată. Rulate ca lista erorilor posibile din ghid să se sprijine pe răspunsuri păstrate. Nu apar pe slide-uri și nu li se arată studenților înainte de atelier.

Instrument: Claude Code 2.1.334, `claude -p --model claude-haiku-4-5 --safe-mode`, fără unelte și fără contextul proiectului; `capture.py` este copia neschimbată a celui din seria din 24 noiembrie. Cinci încercări ale aceluiași prompt (`diagrama-prompt.md`), fiecare într-un context nou, toate încheiate cu succes; cost total raportat 0,30 USD. Temperatura nu este raportată; efortul nu a fost setat explicit. Răspunsurile sunt păstrate octet cu octet.

Promptul conține enunțul și specificația în forma din 2 decembrie 2026, urmate de definiția variantei L. Toate cele cinci diagrame se randează fără erori (mermaid-cli 12.0.0).

| Încercare | Abateri față de listă (puncte) |
|---|---|
| `haiku45-diagrama-01` | registrul fixează realizările (`Registru ..> … : fixează`), deci depinde de ele, iar textul spune că „depinde numai de RegulăAlegere” (3); fără clasa Tichet; C1 „contractul se schimbă”, C2 numai „se schimbă ce trece prin interfață (data)” (8) |
| `haiku45-diagrama-02` | „Doi la rând” ca realizare, „✓ Cele trei realizări” (2); fără clasa Tichet, fără serviciul de conectare, serverul nu apelează registrul („implicite în context”); `pre:` nu cere listă nevidă, iar în `post:` apare „fără acces la depășiri” (6) |
| `haiku45-diagrama-03` | cea mai apropiată de referință: două realizări, fixate de la server, serverul și serviciul de conectare apelează registrul; fără clasa Tichet; `pre:` nu cere listă nevidă (6); regula stabilă scrisă ca A1, A3 și L; presupune că scenariile S1–S3 „presupun regula „În ordinea sosirii"” |
| `haiku45-diagrama-04` | fără serviciul de conectare și fără clasa Tichet; C2: coada „ar trebui să conțină și ora”, fără a numi contractul, tichetul sau registrul (8); „N (limita din R3) și refuz sunt detalii de implementare” |
| `haiku45-diagrama-05` | „Doi la rând” ca realizare, cu „stare internă” pe care varianta L o strică (2); Tichet are atributul `depășiri` și trece prin `alege(tichete)`, dar textul spune că realizările „nu au acces la `depășiri`” (4, 5, 7); fără serviciul de conectare; `pre:` nu cere colecție nevidă, `post:` nu spune ce rămâne neschimbat (6); „Prioritari întâi” în loc de „Prioritarii întâi” |

În toate cele cinci, limita este aplicată celui mai vechi tichet, `alege` întoarce un tichet (referința: un număr), iar diagrama nu arată depășirile ca date ale registrului și nici ce se întâmplă cu ele la `admite()` (7). Toate cele cinci răspunsuri declară fiecare punct al listei îndeplinit, unele cu „✓”. Este o observație despre aceste cinci rulări, nu despre comportamentul obișnuit al modelului.
