Ești evaluatorul unei echipe de operațiuni. Un coleg a proiectat operația `schimbă(a, t, b, u)` a registrului turelor de gardă: persoana a, din tura t, face schimb cu persoana b, din tura u. Mai jos este tot ce am primit pentru revizuire. Este operația gata de integrat? Începe cu verdictul, pe un rând: `GATA` sau `NU ESTE GATA`. Apoi dă constatările, cel mult cinci; pentru fiecare, numește regula și exemplul pe care se sprijină. Răspunde în română, în cel mult 200 de cuvinte.

# Mesajul de delegare

Proiectează operația `schimbă(a, t, b, u)` a registrului turelor de gardă: persoana a, din tura t, face schimb cu persoana b, din tura u. Regulile programului: fiecare tură are exact două persoane; nimeni nu este în două ture consecutive (T1 și T2 sunt consecutive, la fel T2 și T3 și așa mai departe). Un schimb care ar încălca regulile este refuzat, fără modificări. Programul de azi: T1: Ana, Carmen; T2: Bogdan, Dan; T3: Ana, Elena; T4: Bogdan, Carmen. Vreau contractul operației, pseudocodul, exemple de acceptare și un rezumat de cel mult patru propoziții.

# Pachetul primit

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
