# Sprijin facultativ pentru discuție — coada de conectare

Folosiți [enunțul](scenario.md) la lucrul individual și la discuția în plen. Notițele sunt facultative, rămân la voi și nu se predau.

## Proprietăți

Pentru fiecare dintre proprietățile A1 (admis o dată), A2 (admitere permisă) și A3 (așteptare limitată): ce stare sau execuție ar infirma-o? Ce ar stabili-o?

## Trasări

Pentru fiecare scenariu: la fiecare admitere, notați tichetul admis, tichetele care rămân și de câte ori a fost depășit fiecare. Întrebări de verificare: pe cine depășește un tichet admis? Poate fi depășit un tichet prioritar? Ce își amintește regula „Doi la rând” de la o admitere la alta?

## Ce stabilește o explorare

Scrieți în cuvinte ce am aflat dintr-o explorare cu N = 2 care nu a găsit niciun contraexemplu. Ce nu am aflat? Ce ar trebui să facem pentru orice N?

## Atelierul de diagrame

Construiți diagrama de clase cu interfață a variantei L (registrul numără depășirile și admite cel mai vechi tichet când a fost depășit de două ori; altfel întreabă regula de alegere) după [specificație](../../diagrame/clase-interfata.md) și verificați-o punct cu punct. Întrebări de verificare: cine ține depășirile? Ce primește `alege`? Poate o realizare să încalce A3 (așteptare limitată)? Cine fixează realizarea folosită?

## Exercițiu suplimentar, pentru studiu individual

Rulați `python explorare.py` din [model](model/explorare.py), apoi `python explorare.py doi_la_rand 2` și `python explorare.py doi_la_rand 3`. Adăugați o regulă a voastră în dicționarul `REGULI` (regula `un_prioritar`, un singur prioritar, apoi un obișnuit, este un exemplu; o regulă care folosește argumentul `serie` se adaugă și în `CU_SERIE`) și explorați-o cu N = 2, 3, 4. Verificați pas cu pas contraexemplul găsit, dacă există. Scrieți apoi argumentul care arată că registrul cu limită respectă A3 pentru orice N. Modelul nu are evenimentul `fixează regula(r)`: ce s-ar schimba pentru „Doi la rând” dacă l-ar avea?
