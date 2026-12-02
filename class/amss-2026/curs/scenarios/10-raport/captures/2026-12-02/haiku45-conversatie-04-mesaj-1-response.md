**V3 — interfață**

Recomand V3 pentru trei motive:

1. **Extensibilitate:** Dacă beneficiarul va solicita în viitor alte formate (JSON, XML), nu va necesita modificarea codului lui `exportă` — doar adăugarea unei noi realizări a interfeței.

2. **Separarea responsabilităților:** Ascunderea se face o singură dată în `vizibil(raport)`. Fiecare formator se concentrează pe propria logică. Codul e mai curat și mai testabil.

3. **Principii solide:** Urmează Open/Closed Principle — deschis la extensie, închis la modificare.

V1 are duplicare periculoasă. V2 e mai bună ca V1, dar `exportă` trebuie modificat pentru noi formate. V3 evită ambele probleme și e ideal pentru o aplicație care va crește.