## Contract

- **Intrare:** persoana a, tura t, persoana b, tura u
- **Ieșire:** boolean (true dacă acceptat, false dacă respins)
- **Precondție:** a se află în tura t, b se află în tura u
- **Postcondție:** dacă acceptat, se interschimbă pozițiile; dacă respins, starea rămâne nemodificată

## Pseudocod

```
1. dacă a nu e în tura[t] sau b nu e în tura[u]:
2.     returnează false
3. salvează starea curentă
4. elimină a din tura[t]
5. elimină b din tura[u]
6. adaugă a în tura[u]
7. adaugă b în tura[t]
8. pentru fiecare persoană p:
9.     dacă p e în turele consecutive i și i+1:
10.         restabilește starea
11.         returnează false
12. returnează true
```

## Exemple de acceptare

| Operație | Rezultat |
|----------|----------|
| schimbă(Carmen, T1, Bogdan, T2) | Acceptat |
| schimbă(Dan, T2, Elena, T3) | Acceptat |
| schimbă(Elena, T3, Dan, T2) | Acceptat |
| schimbă(Carmen, T4, Elena, T3) | Acceptat |

## Rezumat

Operația schimbă(a, t, b, u) interschimbă pozițiile persoanelor a și b din turele t și u. Schimbul se acceptă dacă ambele persoane sunt în turele specificate și rezultatul nu încalcă regula turilor consecutive. Regula interzice orice persoană să fie în două turi consecutive (T_i și T_{i+1}). În caz de încălcare, schimbul se respinge și programul rămâne nemodificat.