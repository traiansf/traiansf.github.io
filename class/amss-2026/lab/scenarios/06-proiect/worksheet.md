# Fișa auditului — sprijin facultativ pentru dosarul echipei

Un mod de a vă citi propriul dosar cu întrebările cursurilor 11–12, exersat în plen pe [minidosarul „Secret Santa pe Discord”](scenario.md). Notițele rămân la voi: nu se predau și nu se notează. Timpii sunt orientativi; dacă aveți deja o listă de lucru, urmați-o pe a voastră.

Folosim cuvintele din [pagina proiectului](../../../proiect/README.md): cerințe, decizii, verificări, sinteză. Un **tabel de trasabilitate** pune fiecare cerință lângă decizia care o aplică și lângă verificarea care arată că este respectată (pe scurt, verificarea care o arată). Ca la cursul 12, o cerință pe care nu o aplică nicio decizie este o **omisiune**, iar una pomenită fără o verificare care o arată rămâne o **afirmație**.

## Pasul 1 — Sinteza, lângă surse (circa 10 minute)

Dacă sinteza nu este încă scrisă, notați trei propoziții pe care ați vrea să le puteți scrie în ea. Fiecare membru citește singur sinteza și notează trei afirmații ale ei; apoi comparați. Afirmațiile pe care doi membri le înțeleg diferit sunt primele de lămurit.

| Afirmația din sinteză | Cerința | Decizia care o aplică | Verificarea care o arată | Ce am găsit |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |

Întrebări de verificare:

- Afirmația repetă o cerință sau raportează o verificare?
- Cuvintele „întotdeauna”, „toate”, „niciodată” se sprijină pe un argument sau pe o verificare cu o singură stare de pornire?
- Legătura din sinteză duce la fișierul care susține afirmația? Fișierul spune același lucru?
- Care afirmație ar costa cel mai mult dacă ar fi greșită? De acolo începeți pasul 2.

## Pasul 2 — O cerință, urmărită peste tot (circa 15 minute)

Alegeți cerința a cărei pierdere ar costa cel mai mult. Înainte de a reciti verificările, scrieți pentru ea un scenariu nou; apoi urmăriți cerința și scenariul prin dosar. Rândurile urmează criteriile dosarului; nu fiecare se aplică fiecărei cerințe (nu orice cerință privește tranziții).

| Unde | Ce căutați | Ce ați găsit (fișier, identificator) |
|---|---|---|
| **Formularea problemei și cerințe** | identificatorul cerinței, sursa ei (beneficiar, enunț, propunerea echipei sau a unui asistent AI), un exemplu de acceptare | |
| **Modelarea domeniului** | conceptele și relațiile din cerință, cu aceleași nume ca în cerință | |
| **Contracte și invarianți** | operația care o aplică; contractul sau invariantul care o exprimă; un contraexemplu încercat | |
| **Stare și comportament** | tranzițiile pe care le permite sau le refuză; un scenariu excepțional urmărit până la capăt | |
| **Responsabilități, coeziune și cuplare** | componenta care răspunde de ea; cine depinde de acea componentă | |
| Scenariu nou | starea de pornire, acțiunea și rezultatul așteptat, scrise înainte de a reciti verificările | |
| Verificare | scenariul, exemplul sau modelul care o arată și limitele lui | |
| Sinteză | propoziția care o pomenește și legătura ei | |

Unde un rând nu se aplică cerinței, scrieți de ce. Dacă nicio decizie nu aplică cerința, este o omisiune; dacă există decizia, dar rândul verificării rămâne gol, cerința este deocamdată o afirmație. Citiți tabelul și invers: ce decizii și ce verificări din dosar nu pornesc de la nicio cerință? Sunt propuneri ale echipei? Notați-le ca atare și puneți-le lângă cerințele pe care le-ar putea contrazice.

## Pasul 3 — O schimbare (circa 15 minute)

Alegeți o schimbare plauzibilă a unei cerințe; pagina proiectului cere analiza efectului unei astfel de schimbări.

- **Ce trebuie să rămână la fel?** Scrieți două sau trei scenarii de păstrare înainte de a schimba ceva.
- **Modificare locală sau revizuire?** Schimbarea încape în deciziile existente sau schimbă o decizie anterioară și tot ce depinde de ea? Dacă refolosiți o decizie care seamănă cu cerința nouă, verificați că spune același lucru.
- **Ce date sau materiale existente atinge?** Ce nu a fost înregistrat rămâne necunoscut: notați-l, nu îl completați.
- **În câte locuri se schimbă ceva?** Numărați: cerințe, model, contracte, tranziții, responsabilități, verificări, sinteză.

## Ce faceți cu constatările

Pentru fiecare constatare, notați în repository ce ați hotărât: **acceptată** (și ce ați corectat), **respinsă cu justificare** sau **lăsată deschisă**, cu numele celui care o urmărește. O întrebare pentru beneficiar se scrie ca întrebare deschisă, nu se rezolvă prin presupunere.

## Dacă folosiți un evaluator (agent AI de revizuire)

Este opțional. Pagina proiectului cere o revizuire într-un context nou, care primește specificația și proiectarea curente. Pentru pasul 1, dați evaluatorului cerințele, modelele și verificările, nu numai sinteza: un evaluator care vede numai sinteza nu are cum să găsească ce lipsește din ea. Cereți-i, pentru fiecare constatare, cerința și locul din dosar pe care se sprijină și verificați voi fiecare constatare înainte de a o accepta.

## Exercițiu suplimentar, pentru studiu individual

Rulați `python tragere.py` din [modelul minidosarului](model/tragere.py) și comparați cu [`rezultate.txt`](model/rezultate.txt). Schimbați lista participanților sau excluderile și găsiți o altă stare de pornire, permisă de cerințe, în care nicio tragere nu este posibilă. Scrieți apoi cerința care lipsea din minidosar: ce trebuie să răspundă botul în acest caz și cine hotărăște?

O a doua întrebare: cu C1 (anul trecut) scrisă ca o condiție proprie și cu excluderea dintre Irina și Oana, rămân numai 5 trageri posibile. Enumerați-le. Ce poate deduce un participant care cunoaște regulile și tragerea de anul trecut? Ce spune R5 despre asta?
