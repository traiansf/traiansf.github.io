# Pregătirea secțiunii AI — prețurile magazinului

Lecția AI a Cursului 11 (decizia din 19 noiembrie 2026): **ignorarea a ceea ce există**. Un asistent AI căruia îi cerem o schimbare într-un sistem existent rescrie, pierde comportamentul de păstrat sau inventează istoria care nu a fost înregistrată. Formatul: revizuim schimbarea propusă față de sistemul existent și față de scenariile de păstrare.

`context-catalog.md` conține sursele sistemului existent (`catalog.py`, `cos.py`, `produse.json`), numerotarea zilelor și cerința C1, fără regulile reconstruite, fără scenarii și fără variantele V1 și V2. `schimbare-instructiune.md` cere programul modificat, un script `migrare.py` și cel mult cinci propoziții despre schimbare; `schimbare-prompt.md` le reunește. `context-scenarii.md` adaugă scenariile S1–S4 cu etichetele așteptate și propoziția că zilele prețurilor existente nu sunt cunoscute; `schimbare-scenarii-prompt.md` este cererea cu scenarii.

Rulările, verificarea lor și motivul selecției sunt în [seria din 8 decembrie 2026](../captures/2026-12-08/README.md). După orice schimbare a codului sau a denumirilor din enunț, rulați din nou într-un dosar datat nou și rulați din nou `verificare.py`.
