## Contract

**Preconditions:**
1. Person a is in tour t (a ∈ tura t)
2. Person b is in tour u (b ∈ tura u)
3. Tours are distinct (t ≠ u)
4. Person b is not in tour t (b ∉ tura t)
5. Person a is not in tour u (a ∉ tura u)

**Effect:**
- Person a joins tour u and leaves tour t
- Person b joins tour t and leaves tour u
- Each tour maintains exactly 2 people
- Each person's set of tours is updated accordingly

**Postconditions (validation):**
- After the swap, no person is in two consecutive tours
- If validation fails, the program remains unchanged and operation returns false
- If validation succeeds, the swap is executed and operation returns true

## Pseudocod

```
1. funcție schimbă(a, t, b, u):
2.   dacă a ∉ t ∨ b ∉ u ∨ t = u ∨ b ∈ t ∨ a ∈ u:
3.     returnează FALS
4.   tururi_a := (tururi(a) - {t}) ∪ {u}
5.   tururi_b := (tururi(b) - {u}) ∪ {t}
6.   pentru orice i consecutive (i, i+1):
7.     dacă (i, i+1 ⊂ tururi_a) ∨ (i, i+1 ⊂ tururi_b): returnează FALS
8.   tururi(a) := tururi_a; tururi(b) := tururi_b
9.   înlocuiește a cu b în tura t și b cu a în tura u
10.  returnează ADEVĂRAT
```

## Exemple de acceptare

| Operație | Status | Motivație |
|----------|--------|-----------|
| schimbă(Carmen, T1, Dan, T2) | ✓ Acceptată | Carmen va fi în T2 și T4 (ne-consecutive); Dan va fi în T1 |
| schimbă(Dan, T2, Elena, T3) | ✓ Acceptată | Dan va fi în T3; Elena va fi în T2; niciun conflict |
| schimbă(Carmen, T4, Elena, T3) | ✓ Acceptată | Carmen va fi în T1 și T3 (ne-consecutive); Elena va fi în T4 |
| schimbă(Elena, T3, Dan, T2) | ✓ Acceptată | Elena va fi în T2; Dan va fi în T3; niciun conflict |

## Rezumat

Operația `schimbă(a, t, b, u)` permite schimbul unui participant dintr-o tură cu altul din altă tură, validând cinci precondții: persoana a în tura t, persoana b în tura u, turele distincte, și niciun participant deja în tura celuilalt. Se verifică apoi că nici o persoană nu va fi în turi consecutive după schimb. Dacă oricare condiție eșuează, schimbul este refuzat fără modificări; altfel se execută și se returnează succes.