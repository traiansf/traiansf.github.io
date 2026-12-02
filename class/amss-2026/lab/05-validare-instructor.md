# Laboratorul 5 — ghid pentru profesor

**100 de minute, după cursurile 9–10; 17 slide-uri cu copertă.** [Prezentarea](05-validare.md), [enunțul](scenarios/05-validare/scenario.md), [referința](scenarios/05-validare/reference.md), [sprijinul facultativ](scenarios/05-validare/worksheet.md), [exploratorul](scenarios/05-validare/model/explorare.py) cu [rezultatele lui](scenarios/05-validare/model/rezultate.txt) și specificația [diagramei de clase cu interfață](diagrame/clase-interfata.md) alcătuiesc pachetul. Exercițiile nu cer documente de predat, încărcări, o notă separată sau implementare.

Laboratorul are formatul cu atelier de diagrame (decizia din 19 noiembrie 2026, `docs/ai-lessons-and-lab-diagrams.md`). Tipul diagramei, clase cu interfață, a fost ales de titular la 24 noiembrie 2026. Problema este alta decât la cursul 10 (exportul raportului), cum cere regula „o problemă distinctă pentru fiecare temă”; foaia de parcurs propusese inițial aceeași problemă pentru amândouă.

## Parcurs

| Minute | Activitate | Intervenția profesorului |
|---|---|---|
| 0–10 | Problema, citatul și recapitularea. | Clarificați: o explorare stabilește proprietatea pentru modelul explorat. |
| 10–19 | „Prioritarii întâi”: scenariul S2 și proprietățile. | „De ce ajunge o singură execuție?” |
| 19–24 | „Doi la rând”: explorarea cu N = 2. | „Ce putem afirma?”; nu dezvăluiți N = 3. |
| 24–34 | „Un loc în plus”: contraexemplul S3, trasat. | Cereți depășirile lui o2 după fiecare admitere. |
| 34–44 | Unde stă limita: variantele E și L; argumentul pentru orice N. | „Ce reverificați la o regulă nouă?” |
| 44–50 | De ce o interfață; ce trece prin ea. | „Ce ar putea strica o realizare?” |
| 50–70 | Atelier: sarcina 2, lucru individual 14, autoverificare 4. | Treceți printre bănci; alegeți voluntarii. |
| 70–80 | Verificarea în plen a unei diagrame sau a două. | Fiecare observație numește punctul și regula. |
| 80–87 | Schimbările C1 și C2, pe diagramă. | „Pentru care a fost făcută interfața? Ce realizări recitim?” |
| 87–95 | Diagrama de referință. | Variantele acceptabile față de greșeli. |
| 95–100 | Încheiere. | Două-trei exemple scurte. |

**Repere de timp:** 10, 34, 50, 70, 80, 87, 95. Dacă prima jumătate întârzie, scurtați discuția despre ce trece prin interfață (revine la verificarea în plen, punctul 4), nu trasarea lui S3 și nu atelierul. Atelierul are nevoie de cele 14 minute de lucru individual și de verificarea în plen.

## Răspunsuri și dificultăți de urmărit

**„Prioritarii întâi”, S2:** p2, p3, p4; o1 depășit de trei ori; A3 infirmată. A1 și A2 se justifică prin argumente din R4, nu prin scenarii.

**„Doi la rând”, N = 2:** explorarea nu găsește contraexemplu (33 de stări accesibile). Afirmația permisă: „în modelul cu cel mult două tichete care așteaptă, A3 este respectată”. Greșeala de urmărit: „regula respectă A3”. Altă greșeală: „nu știm nimic, fiindcă am explorat doar un model mic”; știm totul despre acel model. Modelul mai are o limită, pe lângă N: o singură regulă pe toată execuția. Evenimentul `fixează regula(r)` lipsește; cu el, dacă numărătoarea repornește, A3 este încălcată și cu N = 2 (vezi referința). Este întrebarea de validare a laboratorului, de pus dacă rămâne timp.

**S3, N = 3:** p3 (1, 1), p4 (2, 2), o1 (o2 rămâne 2), p5 (o2 = 3): A3 infirmată. Cu N = 2 nu apare, fiindcă doi obișnuiți ocupă ambele locuri și R3 refuză prioritarii. Dificultatea: studenții socotesc admiterea lui o1 drept depășire a lui o2; o1 a sosit înaintea lui o2.

**Reparația „un singur prioritar, apoi un obișnuit”** dă rezultatul așteptat pe S3 și respectă A3 la explorarea cu N = 2 și N = 3; cu trei obișnuiți și N = 4 o încalcă (`python explorare.py un_prioritar 4`, în rezultatele înregistrate). Cine o propune a găsit aceeași lecție.

**Variantele E și L:** în varianta L, S3 dă p3, p4, o1, o2; A3 respectată. La o regulă nouă, E cere reverificarea lui A3, L nu. Argumentul pentru orice N este în referință: cel mai vechi tichet are cel puțin atâtea depășiri câte are oricare altul. Nu toți îl vor găsi; puneți întrebările „cine mai este depășit când este depășit cel mai nou?” și „poate avea cel mai vechi tichet mai puține depășiri decât altul?”. L are un cost: regula aleasă nu este respectată întotdeauna; îl notăm ca întrebare de validare, pentru beneficiar.

**De ce o interfață:** după tabelul de alegere din cursul 10, două reguli scrise de noi ar încăpea într-o condiție în registru. R5 o justifică: regula se schimbă de la o perioadă la alta, fără să se schimbe sosirea și admiterea. Cine scrie regulile noi, enunțul nu spune; este o întrebare pentru beneficiar. La cursul 10 apelantul dădea formatorul la fiecare apel; aici realizarea este fixată o dată și păstrată de registru.

## Atelierul de diagrame

**Moduri de lucru:** de mână, în Mermaid (mermaid.live sau previzualizarea GitHub) ori cu un asistent AI, din enunț și specificație, după care studentul revizuiește diagrama. Cine folosește un asistent AI îi dă și varianta L, de pe slide (enunțul nu o conține, ca să nu anticipeze discuția), dar nu îi dă referința.

**Ce urmăriți la bănci:** registrul legat direct de realizări (punctul 3); nimeni nu fixează realizarea sau lipsește `fixează regula(r)` (3); `alege(registru)` sau depășiri trecute prin interfață (4); limita scrisă în fiecare realizare (5); interfață fără contract (6); interfețe pentru tichet, server sau serviciul de conectare (1); săgeata realizării inversată (2); „Doi la rând” desenată ca realizare, deși R5 numește numai două reguli folosite azi (2; acceptabilă numai dacă autorul arată de unde știe regula câți prioritari au fost admiși la rând: prin `alege(numere și feluri)` nu are de unde).

**Erori ale diagramelor generate cu un asistent AI.** Promptul din specificație, cu varianta L și enunțul, a fost rulat de cinci ori cu Claude Haiku 4.5 la 2 decembrie 2026 ([rulările](scenarios/05-validare/captures/2026-12-02/README.md)); toate diagramele se randează. Au apărut: „Doi la rând” desenată ca realizare (două rulări din cinci), o dată cu o numărătoare proprie pe care varianta L o strică, pentru că registrul admite uneori fără să întrebe regula; registrul care fixează el însuși realizările (una), deși textul spune că depinde numai de interfață; tichetul lipsă (patru) sau desenat cu depășirile ca atribut și trecut prin interfață (una), cu un text care spune contrariul la punctele 5 și 7; serviciul de conectare lipsă (trei); contractul interfeței fără `pre:` listă nevidă (trei); C2 descrisă fără a numi contractul (două). Niciuna nu arată pe diagramă depășirile ca date ale registrului, iar `alege` întoarce un tichet, nu un număr. Limita este aplicată în toate celui mai vechi tichet. **Toate cele cinci răspunsuri declară fiecare punct al listei îndeplinit:** cereți studentului să arate elementul din diagramă, nu bifa. Rularea 03 este apropiată de referință; un răspuns corect este la fel de util, dacă studentul îl verifică. Cele cinci rulări nu descriu comportamentul obișnuit al modelului.

**Verificarea în plen:** cereți clasei să inventeze o realizare greșită (întoarce ultimul tichet; întoarce un număr inexistent) și să spună ce se strică pe diagrama voluntarului. Ultimul tichet: A3 rămâne respectată în varianta L. Număr inexistent: registrul trebuie să verifice rezultatul sau contractul este încălcat; enunțul nu spune ce face atunci registrul, deci este o decizie de notat.

**Schimbările C1 și C2:** la C1, semnătura lui `alege` rămâne, dar prin ea trece o valoare nouă a felului, deci realizările existente se recitesc; la C2 se schimbă contractul interfeței (ce primește `alege`). A3 nu se reverifică la niciuna. C2 este discutată prima dată aici, pe diagramă (pe slide-ul sarcinii este numai numită, pentru cine termină); în prima jumătate nu o discutăm.

**Referința:** pe slide, contractele sunt scrise sub diagramă, ca să fie lizibile la proiector; în [referință](scenarios/05-validare/reference.md) sunt note legate de clase.

Exploratorul este opțional: rezultatele sunt pe slide-uri. Îl puteți rula pe calculatorul din laborator, `python explorare.py doi_la_rand 3`, dacă are Python; nu depindeți de el.

Nu se predau, nu se încarcă și nu se notează diagrame.

## Varianta online

[Prezentarea online](05-validare-online.md) păstrează cele 17 slide-uri, regulile, scenariile, diagrama de referință și toate duratele. Întâlnirea Teams se desfășoară numai în plen, fără grupuri separate:

- Predicțiile se scriu în chat și se trimit la semnal (tichetele admise în S2, depășirile lui o2 în S3, răspunsul la variantele E și L). Puneți în chat linkul prezentării.
- Trasarea lui S3 se face în ștafetă: un coleg dictează câte un pas, profesorul completează tabelul pe ecranul partajat, un coleg numit verifică regula.
- **Atelierul:** lucru individual, cu aceleași trei moduri; întrebările se pun în chat. Puneți în chat linkurile enunțului și specificației. Cereți dinainte unui voluntar și unui coleg numit să se pregătească.
- **Verificarea în plen:** voluntarul își partajează ecranul sau trimite textul Mermaid, pe care profesorul îl randează în mermaid.live. La diagrama de referință, colegii trimit în chat numărul punctului la care diferă.

Nu faceți push pe `main` în timpul întâlnirii sincronizate: deploy-ul repornește serviciul.
