## Contract

**Precondițiile:**
- `a` este persoană în tura `t`, `b` este persoană în tura `u`
- `t ≠ u` și sunt ture valide
- După schimb, `a` nu va fi în două turi consecutive
- După schimb, `b` nu va fi în două turi consecutive

**Postcondițiile (dacă operația se acceptă):**
- Persoana `a` este relocată din tura `t` în tura `u`
- Persoana `b` este relocată din tura `u` în tura `t`
- Fiecare tură rămâne cu exact 2 persoane
- Alte persoane rămân neschimbate
- Nicio persoană nu se află în turi consecutive

## Pseudocod

1. **dacă** `a = b` **atunci** refuză
2. **dacă** `t = u` **atunci** refuză
3. **dacă** `a` ∉ T(`t`) **sau** `b` ∉ T(`u`) **atunci** refuză
4. `a_noi_turi` ← T(`a`) ∖ {`t`} ∪ {`u`}
5. `b_noi_turi` ← T(`b`) ∖ {`u`} ∪ {`t`}
6. **pentru fiecare** tur1, tur2 **consecutive în** `a_noi_turi` **și** `b_noi_turi` **execută**
7.     **dacă** ambele conțin `a` **sau** ambele conțin `b` **atunci** refuză
8. T(`t`) ← (T(`t`) ∖ {`a`}) ∪ {`b`}
9. T(`u`) ← (T(`u`) ∖ {`b`}) ∪ {`a`}
10. T(`a`) ← `a_noi_turi`
11. T(`b`) ← `b_noi_turi`
12. **acceptă**

## Exemple de acceptare

| Nr. | Operație | Rezultat | Justificare |
|-----|----------|----------|-------------|
| 1 | `schimbă(Dan, T2, Elena, T3)` | Acceptat | Dan merge T2→T3, Elena T3→T2; nici o consecutivitate |
| 2 | `schimbă(Carmen, T4, Elena, T3)` | Acceptat | Carmen rămâne în T1∪T3, Elena merge T3→T4 |
| 3 | `schimbă(Dan, T2, Bogdan, T4)` | Acceptat | Dan merge T2→T4, Bogdan merge T4→T2; ambii evită consecutivitate |
| 4 | `schimbă(Ana, T1, Bogdan, T2)` | Refuzat | Ana ar intra în T2 consecutiv cu T3 unde deja se află |

## Rezumat

Operația `schimbă(a, t, b, u)` permite redistribuția de personal între două turi, cu condiția ca niciun angajat să nu se regăsească în turi consecutive și fiecare tură să rămână complet. Sistemul validează mai întâi că persoanele aparțin turelor specificate, apoi verifică dacă noua distribuție respectă restricțiile consecutive. Dacă vreuna din condiții nu este satisfăcută, schimbul este refuzat fără modificări. Exemplele arată că doar o jumătate din posibilele combinații sunt viabile, datorită încurcăturilor între persoanele deja prezente în mai multe ture.