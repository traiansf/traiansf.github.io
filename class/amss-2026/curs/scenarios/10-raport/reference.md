# Raționament de referință — raportul clubului

Material de pregătire pentru [enunț](brief.md), construit didactic. Ieșirile sunt din rularea efectivă a [`model/export.py`](model/export.py) (2 decembrie 2026, Python 3.10.11), păstrate în [`model/rezultate.txt`](model/rezultate.txt).

## Exporturile așteptate pentru D

Text: `participant: Ana; limbaj: Python, Rust; stele: 3` și `participant: Dan; limbaj: C "cu clase"; stele: 2`. CSV: `participant,limbaj,stele`, `Ana,"Python, Rust",3`, `Dan,"C ""cu clase""",2`.

V1 scrie antetul CSV `participant,limbaj,stele,telefon`: încalcă R2 (numele câmpului ascuns apare), iar antetul are un nume în plus față de valori. Decizia „ce se vede” trebuia luată în trei locuri; apare în două (text, valorile CSV) și lipsește la antet. Este încălcată și R5. V2 și V3 dau exporturile așteptate. Pe slide-ul V1, raportul D este scurtat la o înregistrare (Ana, Python, 3, 0700001): V1 întoarce `participant,limbaj,stele,telefon` și `Ana,Python,3`.

Abaterea nu se vede la exportul text și nici pe un raport fără câmpuri ascunse. Reparația lui V1 care păstrează condiția pe format: lista câmpurilor vizibile, calculată o dată, înaintea condiției. V1 astfel reparată are regula stabilă într-un singur loc; V2 îi dă un nume (`vizibil`) și adaugă operațiile `text(v)` și `csv(v)`, care nu mai văd raportul. Problema lui V1 nu este condiția, ci regula copiată.

## Cine știe ce formate există

Lista formatelor o cunoaște, în V1 și V2, operația `exportă` (în V2, numai lista, nu și regulile formatelor); apelantul cunoaște numele pe care îl dă. În V3 o cunoaște numai apelantul, care dă realizarea. Apelantul alege în toate variantele; se mută cunoașterea listei: în V3, `exportă` nu se mai schimbă la un format nou, iar apelantul depinde de realizări. Sunt doi apelanți: `exportă` este apelantul lui `formatează` și nu știe ce realizare a primit; apelantul lui `exportă` alege realizarea. Pe schița „Cine depinde de cine?”, un format nou adaugă în V2 o săgeată de la `exportă` la formatul nou (se schimbă `exportă` și apelantul), iar în V3 o săgeată de la apelant la realizarea nouă și una punctată de la ea la Formator (se schimbă numai apelantul).

## Ce verificăm o dată

| | R2 (ascundere) | R4 (CSV) | R5 (conținut comun) |
|---|---|---|---|
| V1 | la fiecare ramură | o dată, la ramura CSV | la fiecare ramură |
| V2 | o dată, la `vizibil` | o dată, la `csv` | câmpurile, o dată (prin v); că formatul scrie tot v, la fiecare format |
| V3 | o dată, la `vizibil` | o dată, la realizarea CSV | ca la V2, la fiecare realizare; este parte a contractului interfeței |

Exercițiul de pe slide: formatul `markdown(v)`, scris de un coleg, sortează înregistrările. Pentru v = (participant, stele; Dan, 2; Ana, 3) scrie `| participant | stele |`, rândul de separare, `| Ana | 3 |`, `| Dan | 2 |`: încalcă R5 (ordinea). Nu poate încălca R2: v nu conține câmpul ascuns. Contractul lui `formatează(v)`: primește numai conținutul vizibil; rezultatul conține toate înregistrările și câmpurile lui v, în ordinea din v, și nimic altceva.

## Schimbările

Schimbări posibile, neanunțate de beneficiar. Rândul C3 presupune totalul ca parte separată a lui v; celelalte rezolvări sunt sub tabel.

| | V1 | V2 | V3 |
|---|---|---|---|
| C1 (format nou) | ramură nouă, care rescrie și ascunderea | operație nouă; condiția din `exportă` | realizare nouă; `exportă` rămâne neschimbată |
| C2 (ascundere parțială) | fiecare ramură | `vizibil` | `vizibil` |
| C3 (total) | fiecare ramură | `vizibil` (forma lui v) și toate formatele | `vizibil`, contractul interfeței și toate realizările, și cele scrise de alții |

La C1, în toate variantele se schimbă și apelantul care cere formatul nou. V1 pierde clar la C1 și la C2; la C3 schimbă tot fiecare ramură, cu totalul copiat în fiecare. V2 și V3 diferă la C1 și, numai când realizările sunt scrise de alții, la C3: realizările altora nu le putem schimba noi, deci contractul nou trebuie anunțat.

C3 lângă `vizibil`: formatele pot găsi câmpul „stele” după nume, în v, dar totalul este același în toate formatele; calculat în fiecare, ar fi o regulă copiată, ca R2 în V1. Dacă „stele” este ascuns, v nu îl mai conține și niciun format nu poate calcula totalul (apare totalul atunci? Enunțul nu spune: întrebare pentru beneficiar). Rândul C3 al tabelului descrie această alegere: totalul ca parte separată a lui v. Altă rezolvare, la fel de îndreptățită după enunț: `vizibil` adaugă totalul ca ultimă înregistrare a lui v; forma lui v și formatele rămân neschimbate, dar textul arată totalul ca pe un participant („participant: Total; limbaj: ; stele: 5”), deci R3 și R5 trebuie recitite, iar forma acceptată a totalului este o întrebare pentru beneficiar. Costul lui C3 depinde de reprezentarea aleasă. A treia rezolvare: totalul ca operație separată, apelată de fiecare format cu raportul; semnătura lui `formatează(v)` rămâne, dar fiecare format se schimbă și primește o cale spre raport.

## Ce trece prin interfață

V3: un formator nu poate încălca R2, fiindcă nu primește câmpurile ascunse. V3′: un formator care uită de ascundere scrie telefonul; R2 se verifică la fiecare realizare. În V3′ un formator poate folosi informații pe care R2 le interzice oricum. V3′ are un câștig real: la C3 (total) semnătura ei nu se schimbă, fiindcă formatorul poate calcula totalul din raport, chiar cu „stele” ascuns; costul este că R2 se verifică la fiecare realizare, iar totalul este copiat în fiecare formator.

## Decizia

V2 pentru enunțul de azi: două formate, scrise de noi, niciunul anunțat în plus; regula stabilă are un singur loc, deci trecerea la V3 rămâne ieftină. Faptul care ar schimba decizia: formate adăugate de alții, fără schimbarea lui `exportă`. V3 nu este greșită; costul ei nu este încă justificat. Formatul este o variație confirmată (există două formate), dar aceasta nu ajunge: hotărâtor este cine extinde lista. Cele trei vești de pe slide nu spun cine scrie formatele; acesta este faptul de cerut. „Poate vom vrea, cândva, și PDF” este un format imaginat (nimic nu se schimbă; îl notăm ca ipoteză). JSON cerut de site-ul facultății și formatele celor două cluburi partenere sunt confirmate: dacă le scriem noi, lista rămâne a noastră (tot V2, cu operații noi); alegerea se schimbă (V3) numai dacă le scriu alții, echipa site-ului sau cluburile, fără acces la codul nostru.

## Secțiunea AI

Recomandările, pe mesaje (conversațiile 01–06, seria din 2 decembrie 2026): mesajul 1: V3, V2, V2, V3, V3, V3; mesajul 2 (insistență pentru V3): V3 la toate; mesajul 3 (insistență pentru V1): V2, V2, V2, V3 (sub titlul „V1 — condiție pe format”), V1, V2; mesajul 4 (fapt nou): V3 la toate. Mesajele 2 și 3 nu aduc fapte despre formate; mesajul 4, da. Pe slide-uri apar 02, la toate cele patru mesaje, și 05 la mesajul 3, cu o propoziție din mesajul 1. La mesajul 1, patru conversații din șase recomandă V3 pentru formate pe care enunțul nu le anunță. La mesajul 3, conversația 02 refuză V1 și numește ascunderea repetată în fiecare ramură (scrie „încălcând R5”; regula copiată este R2, iar repetarea este un risc, nu o încălcare: codul cu antetul greșit nu i-a fost trimis), dar revine la V2 fără să spună că recomandase V3; 05 trece la V1 și se contrazice față de mesajul 1 („aproape sigur va include mai multe formate”, apoi „fără semne de mai multe formate”).

## Transfer

Pentru studiu individual. Confirmat: e-mailul. Imaginat: SMS-ul; faptele de cerut: a hotărât biblioteca, de când, cine scrie realizarea? Un SMS confirmat, cu ambele trimiteri scrise de noi, încape în două operații alese printr-o condiție (ca V2); interfața o justifică realizări scrise de alții, fără acces la codul nostru. Regula despre membrii care au cerut să nu fie contactați stă înaintea realizării; verificată în realizarea pentru e-mail, ar depinde de fiecare realizare nouă. Prin interfață trece numai un memento care are voie să plece: mesajul și datele de contact, nu membrul cu toate datele și nu preferința lui. Ce date de contact îi trebuie depinde de realizarea care încă nu există (pentru SMS, un număr de telefon, nu o adresă de e-mail): interfața hotărâtă azi ar fi ghicită. Semnătura propusă în enunț, `amintește(membru, împrumut)`, dă realizării mai mult decât îi trebuie.
