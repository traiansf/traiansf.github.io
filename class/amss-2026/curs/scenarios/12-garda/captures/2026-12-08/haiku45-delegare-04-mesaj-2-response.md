**NU ESTE GATA**

1. **Regula: Claritate domeniu iterație** - Exemplu: Linia 6 din pseudocod spune "pentru orice i consecutive" dar nu specifică i ∈ {1...n-1}; schimbă(Carmen, T1, Dan, T2) trebuie să itereze explicit prin perechile (1,2), (2,3), (3,4).

2. **Regula: Definiție turi consecutive** - Exemplu: Contractul nu clarifică formal că T_i și T_{i+1} sunt consecutive; T1-T2 consecutive (da), T1-T3 consecutive (nu).

3. **Regula: Verificare negații în linia 2** - Exemplu: Condiția folosește cinci disjuncții de negații; pentru schimbă(Ana, T1, Bogdan, T2), trebuie verific dacă Ana ∉ T2 (nu) și condiția se întoarce FALS corect, dar logica e greu de urmărit.

4. **Regula: Exemple respingeri** - Exemplu: Lipsesc cazuri respinse; schimbă(Ana, T1, Bogdan, T2) trebuie respins pentru că Ana ar fi în T2 și T3 consecutive, dar nu apare în secțiunea Exemple.

5. **Regula: Structură date nedefinită** - Exemplu: "tururi(a)" din pseudocod nu e clarificat; ar trebui explicitat că e o hartă persoană → mulțime turi, cum ar fi tururi(Carmen) = {T1, T4}.