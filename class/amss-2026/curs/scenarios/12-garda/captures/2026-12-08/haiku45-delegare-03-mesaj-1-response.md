## Contract

**Intrări:** persoană `a`, tură `t`, persoană `b`, tură `u`
**Ieșiri:** boolean (adevărat dacă schimbul e acceptat, fals altfel)

**Precondițiile necesare:**
- `a` ≠ `b`
- `t` ≠ `u`
- `a` ∈ T[t]
- `b` ∈ T[u]

**Postcondițiile (dacă returnează adevărat):**
- T[t] conține acum `b` în locul lui `a`
- T[u] conține acum `a` în locul lui `b`
- Fiecare tură are exact 2 persoane distincte
- Nicio persoană nu apare în două turi consecutive

## Pseudocod

1. dacă a = b sau t = u:
2.    returnează fals
3. dacă a ∉ T[t] sau b ∉ T[u]:
4.    returnează fals
5. dacă b ∈ T[t] sau a ∈ T[u]:
6.    returnează fals
7. pentru fiecare pereche de turi consecutive (Ti, Ti+1):
8.    dacă (a ∈ Ti și u = i+1) sau (a ∈ Ti+1 și u = i):
9.       returnează fals
10.   dacă (b ∈ Ti și t = i+1) sau (b ∈ Ti+1 și t = i):
11.      returnează fals
12. efectuează schimbul și returnează adevărat

## Exemple de acceptare

| Apel | Rezultat | Stare finală |
|------|----------|-------------|
| schimbă(Carmen, T4, Elena, T3) | Acceptat | T1: Ana, Carmen; T2: Bogdan, Dan; T3: Carmen, Ana; T4: Bogdan, Elena |
| schimbă(Elena, T3, Carmen, T4) | Acceptat | T1: Ana, Carmen; T2: Bogdan, Dan; T3: Carmen, Ana; T4: Bogdan, Elena |
| schimbă(Dan, T2, Carmen, T1) | Acceptat | T1: Ana, Dan; T2: Bogdan, Carmen; T3: Ana, Elena; T4: Bogdan, Carmen |
| schimbă(Carmen, T1, Dan, T2) | Acceptat | T1: Ana, Dan; T2: Bogdan, Carmen; T3: Ana, Elena; T4: Bogdan, Carmen |

## Rezumat

Operația schimbă doi participanți între ture diferite, validând mai întâi respectarea regulilor de structură. Verificările confirmă că persoana mutată nu va apărea în turi consecutive și că nu se crează duplicații în ture. În caz de conflict cu regulile, schimbul este refuzat și programul rămâne nemodificat. Schimbul e acceptat și efectuat dacă și numai dacă toate validările trec cu succes.