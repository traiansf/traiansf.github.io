## Contract

**Precondții:** 
- Persoana `a` se găsește în tura `t`
- Persoana `b` se găsește în tura `u`
- Persoana `a` nu este deja în tura `u`
- Persoana `b` nu este deja în tura `t`

**Postcondții (dacă schimbul e valid):**
- Persoana `a` pleacă din tura `t` și merge în tura `u`
- Persoana `b` pleacă din tura `u` și merge în tura `t`
- Fiecare tură rămâne cu exact 2 persoane
- Nicio persoană nu se găsește în ture consecutive

**Excepție:** Dacă schimbul ar încălca regulile, se refuză fără modificări.

## Pseudocod

```
1. DACĂ a ∉ tura t ATUNCI returnează REFUZAT
2. DACĂ b ∉ tura u ATUNCI returnează REFUZAT
3. DACĂ a ∈ tura u ATUNCI returnează REFUZAT
4. DACĂ b ∈ tura t ATUNCI returnează REFUZAT
5. noua_pozitie_a ← (tura u) + (pozitiile_curente_a − {t})
6. noua_pozitie_b ← (tura t) + (pozitiile_curente_b − {u})
7. DACĂ exista_ture_consecutive_in(noua_pozitie_a) ATUNCI returnează REFUZAT
8. DACĂ exista_ture_consecutive_in(noua_pozitie_b) ATUNCI returnează REFUZAT
9. tura_t ← (tura_t − {a}) ∪ {b}
10. tura_u ← (tura_u − {b}) ∪ {a}
11. pozitii_a ← noua_pozitie_a
12. pozitii_b ← noua_pozitie_b
```

## Exemple de acceptare

| Operație | Stare inițială | Stare finală | Rezultat |
|----------|---|---|---|
| schimbă(Carmen, T1, Bogdan, T2) | T1: {Ana, Carmen}, T2: {Bogdan, Dan} | T1: {Ana, Bogdan}, T2: {Carmen, Dan} | ✓ ACCEPTAT |
| schimbă(Carmen, T1, Dan, T2) | T1: {Ana, Carmen}, T2: {Bogdan, Dan} | T1: {Ana, Dan}, T2: {Bogdan, Carmen} | ✓ ACCEPTAT |
| schimbă(Dan, T2, Elena, T3) | T2: {Bogdan, Dan}, T3: {Ana, Elena} | T2: {Bogdan, Elena}, T3: {Ana, Dan} | ✓ ACCEPTAT |
| schimbă(Ana, T1, Dan, T2) | T1: {Ana, Carmen}, T2: {Bogdan, Dan} | — | ✗ REFUZAT (Ana ar fi în T2 și T3, ture consecutive) |

## Rezumat

Operația `schimbă(a, t, b, u)` permite doar schimburi între ture non-adiacente sau care nu plasează vreo persoană în ture consecutive. Validarea verifică patru condiții preliminare de existență și patru condiții post-operație pentru a respecta regulile. Programul de azi permite trei schimburi valide: (Carmen, T1) ↔ (Bogdan, T2), (Carmen, T1) ↔ (Dan, T2) și (Dan, T2) ↔ (Elena, T3), iar toate celelalte sunt refuzate din cauza încălcării consecutivității.