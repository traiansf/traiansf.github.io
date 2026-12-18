# Enunț — Secret Santa pe Discord

Exemplu didactic pentru Laboratorul 6, după cursurile 11–12. Versiune: 17 decembrie 2026. Este un **dosar de proiectare de dimensiuni reduse**, scris de noi: cerințe, decizii, verificări și o sinteză. Îl citim în plen cu întrebările cursurilor 11–12, apoi fiecare echipă își citește la fel propriul dosar. Nu este o captură AI și nu este un model de dosar. Nu se cere o aplicație.

O echipă de studenți și-a ales ca proiect **„Moș Secret”**, botul care organizează Secret Santa pe serverul de Discord al unui grup de colegi: organizatoarea, **Sara**, înscrie participanții, botul face tragerea la sorți, iar fiecare participant află cui îi pregătește un cadou.

## Cerințe convenite cu organizatoarea

- **R1 — context:** participă cei înscriși de organizatoare înainte de tragere; sunt cel puțin trei. Sara este și ea participantă. Nu modelăm bugetul cadourilor, listele de dorințe sau livrarea.
- **R2 — un cadou:** fiecare participant dăruiește exact unei persoane, **destinatarul** lui, și primește de la exact o persoană.
- **R3 — nu sieși:** nimeni nu își este propriul destinatar.
- **R4 — excluderi:** o **excludere** este o pereche de participanți declarată organizatoarei înainte de tragere (de exemplu, doi colegi de cameră); cei doi nu își dăruiesc unul altuia.
- **R5 — secret:** botul îi spune fiecărui participant numai numele propriului destinatar și nu arată nimănui, nici organizatoarei, perechile celorlalți.

## Dosarul echipei

### Decizii

- **D1 — tragere:** `trage()` amestecă la întâmplare lista participanților; participantul de pe poziția i a listei inițiale primește ca destinatar persoana de pe poziția i a listei amestecate. Dacă rezultatul încalcă R3 sau R4, botul amestecă lista din nou, până când le respectă.
- **D2 — mesaje private:** după tragere, botul trimite fiecărui participant, într-un mesaj privat, numele destinatarului său.
- **D3 — foaia organizatoarei:** botul scrie perechile (cine cui dăruiește) în foaia de calcul a Sarei; din ea, `destinatar(p)` îi spune din nou participantului p numele destinatarului său, dacă p nu a primit mesajul (de exemplu, are mesajele private dezactivate).

### Verificări

- **V1 — cinci participanți:** o tragere cu Irina, Matei, Oana, Radu și Sara, fără excluderi: fiecare a primit un mesaj privat, iar fiecare nume apare o dată ca destinatar.
- **V2 — o mie de trageri:** cu cei cinci și excluderea (Irina, Oana), operația `trage()` a fost rulată de o mie de ori: în fiecare tragere, nimeni nu este propriul destinatar, iar Irina și Oana nu își dăruiesc una alteia.
- **V3 — întreabă din nou:** după tragere, `destinatar(Radu)` întoarce același nume ca mesajul privat primit de Radu.

### Sinteza

> Moș Secret face tragerea la sorți pentru Secret Santa al grupului. Cerințele R1–R5 sunt acoperite de deciziile D1–D3 și verificate prin V1–V3. Tragerea se încheie întotdeauna, iar destinatarii rămân secreți.

## Scenariile noastre

Le-am scris noi, pornind de la cerințe și de la afirmațiile sintezei, înainte de a citi deciziile. Sunt independente.

| Scenariu | Stare de pornire și acțiune | Rezultat așteptat |
|---|---|---|
| S1 — trei participanți | participă Irina, Oana și Sara; Irina și Oana au declarat o excludere; `trage()` | tragerea se încheie (afirmația sintezei); cerințele nu spun cu ce rezultat |
| S2 — organizatoarea | după o tragere cu cei cinci, Sara, ea însăși una dintre participanți, caută numele destinatarului altui participant în tot ce îi arată botul | botul nu i-l arată (R5) |

## Schimbare

- **C1 — anul trecut:** Sara cere ca nimeni să nu aibă același destinatar ca anul trecut. Anul trecut, tragerea s-a făcut cu bilețele scoase dintr-o căciulă și nu a fost notată nicăieri. La întrebarea Sarei, cei cinci își amintesc: Irina i-a dăruit lui Matei, Matei Oanei, Oana lui Radu, Radu Sarei, iar Sara Irinei.

## Întrebările discuției

Ce afirmă sinteza și ce putem verifica numai din ea? Care afirmație ar costa cel mai mult dacă ar fi greșită? Pentru fiecare cerință: ce decizie o aplică și ce verificare o arată? Ce decizie nu pornește de la nicio cerință? La C1: ce date cere schimbarea și de unde vin? Ajunge o modificare locală sau revizuim o decizie anterioară? Ce trebuie să rămână la fel?

Puteți nota idei; nu se predă nimic. [Modelul](model/tragere.py) este opțional: rezultatele lui sunt pe slide-uri și în [`model/rezultate.txt`](model/rezultate.txt). După discuție, fiecare echipă poate face același audit pe dosarul ei, cu [fișa auditului](worksheet.md).
