# Comentarii curs 9

## Generale

- Cred că ar fi bine să avem un slide despre unelte gen TLA+, Spin, etc

- Cred că ar fi bine să avem o discuție despre ce se întămplă dacă
  avem flux de stări cu date și condiții pe tranziții

- violat suna prea puternic în lb. română - poate am putea folosi un sinonim
  fără conotații

## Slide 13

- În ultima întrebare, poate că P3 ar trebui șa aibă (fără blocaj) în paranteze
  ca să fie ca celelalte două - așa e puțin asimetric

- Poate putem face "ce proprietate lipsea?" propoziție de sine stătătoare; de
  asemenea de ce "lipsea" și nu "lipsește"?

## Slide 15

- "registrul de locuri din cursul 8" - nu știu dacă pot să și-l amintească așa ușor
  - poate putem muta ambele întrebări pe un slide nou și să dăm mai mult context?

## Slide 18

- aș elimina "după cod" din ambele locuri unde apare
- Aș pune "Asisentul AI ..." cu alineat

## Slide 19

- de ce "06, noi"?
- la cod, după `if count > 1` ar trebui să indicăm cumva că acolo se decide că
  P1 este încălcată

## Slide 20

Poate ar trebui restructurat slide-ul (si poate să avem încă unul, dacă e necesar),
peideea: Who verifies the verifier?

Se poate trage concluziile că din ce produce AI-ul

- contraexemplele sunt bune, doar după ce verificăm
- nu putem avea încredere în programele de explorare (când zic că nu sunt probleme)
  decât dacă le audităm noi sursa
- asemenea și cu argumentele în proză legate de corectitudine

In loc sa cerem AI-ului sa scrie cod Python pentru explorare, care e mai greu
de auditat manual, am putea cere AI-ului
- să exprime modelul și proprietățile de interes pentru unul din tool-urile
menționate (TLA+, Spin, Lean, etc),
- să validăm manual prin inspecție codificarea modelului și a proprietăților
- să executăm tool-ul

Desigur, asta presupune să ne familiarizăm cu acele tool-uri

De asemenea, ar fi interesant de spus și ce se schimbă dacă lucrăm cu un agent
care poate să și execute cod.

