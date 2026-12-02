**V3 — Interfață.**

Recomand aceasta pentru că:

1. **Extensibilitate**: prin interfață Formator, noi formate se adaugă fără a modifica exportă (principiul Open/Closed). Dacă apar Excel, JSON sau alte formate, doar adaug o realizare nouă.

2. **Separare responsabilități**: ascunderea se aplică o singură dată, iar fiecare formator se concentrează doar pe conversia datelor în formatul lui.

3. **Inversare control**: exportă nu depinde de formate concrete; apelantul dă formatorul, ceea ce oferă flexibilitate și testabilitate (pot injecta formatoare false).

4. **Complexitate moderată**: V1 e prea cuplată, V2 e bună dar V3 nu complică semnificativ codul pentru necesitățile actuale, iar beneficiile pe termen lung sunt clare.

Protejează codul de viitor, care aproape sigur va include mai multe formate.