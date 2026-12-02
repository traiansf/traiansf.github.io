**V3 — interfață**

Acum e clar: V3 e singura opțiune. Echipele externe implementează Formator în codul lor, iar `exportă(raport, f)` apelează orice formator primește. Zero modificări în codul nostru. V1 și V2 necesită modificări la fiecare nou format. V3 e arhitectura plugin perfectă pentru extensibilitate externă.