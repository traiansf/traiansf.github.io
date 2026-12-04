# Raționament de referință — coada de conectare

Material de pregătire pentru [enunț](scenario.md), construit didactic; nu este o captură AI.

## Proprietățile

| Proprietatea | Ce o infirmă | Ce o stabilește |
|---|---|---|
| A1 (admis o dată) | o execuție în care același tichet este admis de două ori | argument: la admitere, tichetul iese din coadă (R4), iar numerele nu se refolosesc (R2, R3) |
| A2 (admitere permisă) | o stare accesibilă cu tichete care așteaptă, în care `admite()` este refuzat | argument: R4 permite admiterea ori de câte ori așteaptă un tichet; regula de alegere întoarce unul |
| A3 (așteptare limitată) | o execuție în care un tichet este depășit de trei ori | pentru N dat: explorarea; pentru orice N: un argument |

## Scenariile (N = 3)

| Scenariu | În ordinea sosirii | Prioritarii întâi | Doi la rând | Varianta L, cu Prioritarii întâi |
|---|---|---|---|---|
| S1 (câte unul) | o1, p2 | p2, o1; o1 depășit o dată | p2, o1; o1 depășit o dată | p2, o1; o1 depășit o dată |
| S2 (un obișnuit) | o1, p2, p3; nicio depășire | p2, p3, p4; o1 depășit de trei ori: **A3 infirmată** | p2, p3, o1; o1 depășit de două ori | p2, p3, o1; o1 depășit de două ori |
| S3 (doi obișnuiți) | o1, o2, p3, p4 | p3, p4, p5, o1; o1 și o2 depășiți de trei ori: **A3 infirmată** | p3, p4, o1, p5; o2 depășit de trei ori: **A3 infirmată** | p3, p4, o1, o2; o1 și o2 depășiți de două ori |

Trasarea lui S3 cu regula „Doi la rând”: după sosirea lui o1, o2, p3, la prima admitere este admis p3 (o1 = 1, o2 = 1); sosește p4, admis (2, 2); sosește p5; doi prioritari la rând, deci este admis o1 (o2 nu este depășit de o1, sosit înaintea lui); numărătoarea repornește; la ultima admitere este admis p5 (o2 = 3). Cu N = 2 contraexemplul nu există: cei doi obișnuiți ar ocupa ambele locuri, iar R3 ar refuza sosirea prioritarilor; cu un singur obișnuit, acesta este admis după cel mult doi prioritari.

## Rezultatele explorării

`python explorare.py`, 2 decembrie 2026, Python 3.10.11; ieșirile complete sunt în [`model/rezultate.txt`](model/rezultate.txt). În program, varianta L cu „Prioritarii întâi” se numește `limita`.

| Regula | N = 2 | N = 3 | N = 4 | N = 5 |
|---|---|---|---|---|
| În ordinea sosirii | 7 stări, A3 da | 15, da | 31, da | 63, da |
| Prioritarii întâi | 16, **nu** | 54, **nu** | 148, **nu** | 361, **nu** |
| Doi la rând | 33, da | 142, **nu** | 479, **nu** | 1302, **nu** |
| Varianta L | 13, da | 38, da | 94, da | 213, da |

Modelul reține felul și depășirile tichetelor (oprite la trei), nu numerele lor: altfel ar avea o infinitate de stări (abstractizarea datelor, cursul 9). Și seria prioritarilor admiși la rând este numărată numai până la „doi sau mai mulți”: regula nu distinge seriile mai lungi. Este o presupunere a modelului: numerele nu contează pentru alegere, numai ordinea.

Propunerea „un singur prioritar, apoi un obișnuit” (în program, `un_prioritar`) respectă A3 cu N = 2 (27 de stări) și N = 3 (99) și o încalcă cu N = 4 (386 de stări): este nevoie de trei obișnuiți.

**Limitele modelului explorat.** Pe lângă N, modelul are o singură regulă pe toată execuția: evenimentul `fixează regula(r)` (R5) lipsește. Dacă operatorul fixează din nou regula cât timp așteaptă tichete, iar numărătoarea prioritarilor admiși la rând repornește, „Doi la rând” încalcă A3 și cu N = 2: sosesc o1, p2; admitere (p2); sosește p3; admitere (p3); sosește p4; regula este fixată din nou; admitere (p4): o1 este depășit de trei ori. Este o întrebare de validare (modelul explorat este cel potrivit?), nu de verificare. Argumentul pentru varianta L nu depinde de regulă, deci acoperă și fixarea altei reguli între două admiteri.

## Argumentul pentru varianta L, orice N și orice regulă

Fie două tichete care așteaptă, v (mai vechi) și n (mai nou). Orice tichet admis care îl depășește pe n a sosit după n, deci și după v: îl depășește și pe v. Prin urmare, cel mai vechi tichet are cel puțin atâtea depășiri câte are oricare altul. Când cel mai vechi a ajuns la două, registrul îl admite, iar admiterea lui nu depășește pe nimeni. Dacă cel mai vechi are cel mult una, toate au cel mult una, iar o admitere adaugă cel mult una fiecăruia. Deci niciun tichet nu trece de două depășiri. Este un invariant: adevărat pentru coada goală și păstrat de fiecare eveniment (cursul 6). Argumentul nu folosește regula de alegere; folosește numai faptul că ea întoarce un tichet care așteaptă.

## Varianta E față de varianta L

| | Varianta E (fiecare regulă) | Varianta L (limita în registru) |
|---|---|---|
| Cine răspunde de A3 | fiecare regulă de alegere | registrul |
| Ce trece prin interfață | tichetele, cu depășirile lor | tichetele, cu număr și fel |
| La C1 (rezervați) | A3 se reverifică pentru regula nouă | A3 nu se reverifică |
| Cost | verificare la fiecare regulă | regula aleasă nu este respectată întotdeauna; de întrebat beneficiarul (validare) |

## Diagrama de referință

Specificația este [`lab/diagrame/clase-interfata.md`](../../diagrame/clase-interfata.md); diagrama nu apare în prezentare (din 4 decembrie 2026), ca studenții să nu aștepte soluția; în atelier, fiecare student își arată diagrama profesorului, iar notele slide-ului „Verificarea: întâi voi, apoi eu” rezumă variantele acceptabile și greșelile.

```mermaid
classDiagram
    direction LR
    class Conectare["Serviciu de conectare"]
    class Server["Server"]
    class Registru["Registrul cozii"] {
        depășiri, pe număr
        sosește(fel) număr|refuz
        admite() număr|refuz
        fixează regula(r)
    }
    class Tichet {
        număr
        fel
    }
    class Regula["Regulă de alegere"] {
        <<interface>>
        alege(numere și feluri) număr
    }
    class Sosire["În ordinea sosirii"]
    class Prioritari["Prioritarii întâi"]
    Conectare ..> Registru : apelează
    Server ..> Registru : apelează
    Server ..> Sosire : fixează
    Server ..> Prioritari : fixează
    Registru "1" -- "0..N" Tichet : ține în așteptare
    Registru ..> Regula : folosește
    Regula <|.. Sosire
    Regula <|.. Prioritari
    note for Regula "pre: listă nevidă, în ordinea sosirii<br>post: un număr din listă<br>lista rămâne neschimbată"
    note for Registru "admite · succes: așteaptă cel puțin un tichet<br>post: cel mai vechi tichet, dacă a fost<br>depășit de 2 ori, altfel cel ales; iese din coadă<br>post: tichetele mai vechi: depășiri + 1<br>refuz: fără modificări<br>inv: depășiri ≤ 2"
```

Justificarea, după lista de verificare:

1. **Variația:** regula de alegere (R5): se schimbă de la o perioadă la alta, fără să se schimbe sosirea și admiterea, deci este confirmată, iar lista regulilor se extinde fără schimbarea registrului. Cu două reguli fixe, scrise de noi, ar fi fost de ajuns o condiție în registru (cursul 10); enunțul nu spune cine scrie regulile noi. Tichetul, serviciul de conectare și serverul nu variază.
2. **Realizările:** cele două reguli folosite azi (R5). „Doi la rând” este o propunere pentru care explorarea a infirmat A3, deci nu apare. Ca a treia realizare ar respecta A3 în varianta L, dar nu se potrivește cu `alege(numere și feluri)`: regula trebuie să știe câți prioritari au fost admiși la rând, iar registrul admite uneori cel mai vechi tichet fără să o întrebe. Este acceptabilă numai dacă autorul arată cum află regula acest număr: ar trebui să treacă și el prin interfață.
3. **Folosirea:** registrul depinde numai de interfață. Regula este fixată de operator, de la server, prin `fixează regula(r)` (R5); o componentă separată, „Studio”, este acceptabilă.
4. **Ce trece prin interfață:** numerele și felurile tichetelor care așteaptă, în ordinea sosirii, ca valori: o realizare nu poate scoate și nu poate schimba tichete. Nu trec depășirile (nu contează pentru alegere, iar limita este a registrului) și nici registrul. Rezultatul, un număr, poate fi verificat de registru: aparține unui tichet care așteaptă? Dacă nu, `admite()` nu are ce garanta; registrul poate alege cel mai vechi tichet. Enunțul nu spune: decizie de notat. De aici, A1 (admis o dată) și A2 (admitere permisă) depind de ce întoarce o realizare.
5. **Regula stabilă:** A3, la registru; argumentul de mai sus arată că nicio realizare care întoarce un tichet care așteaptă nu o poate încălca.
6. **Contractul:** `alege` presupune o listă nevidă (registrul o apelează numai când așteaptă un tichet) și întoarce numărul unui tichet din listă, fără să o modifice.
7. **Datele:** depășirile sunt la registru, pe număr; le actualizează la admitere (R6). Pot fi și atribut al tichetului, dacă prin interfață trec numai copii cu număr și fel. La fel de acceptabilă este `alege(tichete)`, cu o săgeată „folosește” de la interfață la Tichet (ca în exemplul livrărilor din specificație), dacă Tichet are numai număr și fel.
8. **Schimbările:** C1 adaugă realizarea „Rezervații întâi” și o valoare a felului; schimbă serverul, de la care operatorul fixează regula, și serviciul de conectare, care dă tichetele rezervate. Semnătura lui `alege` rămâne, dar prin ea trece o valoare nouă a felului: cele două realizări existente se recitesc (ce fac cu un fel pe care nu îl cunosc?). C2 adaugă o realizare și schimbă tichetul (ora sosirii), registrul, care o înregistrează la `sosește`, și contractul interfeței; realizările existente ignoră ora. A3 nu se reverifică la niciuna.

**Neacceptabile:** registrul care depinde de realizări; limita scrisă în realizări (varianta E) pe diagrama cerută pentru L; `alege(registru)`; săgeata realizării inversată sau desenată ca generalizare (`<|--`, cu linie continuă); interfețe fără variație.
