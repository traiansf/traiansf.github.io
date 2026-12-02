**V3 — interfață**

Acum e clar. Fără V3, alte echipe trebuie să-ți modifice codul (imposibil la scară). V3 e singura variantă care permite:

- Fiecare echipă implementează Formator cu propria logică
- Trec instanța lui `exportă(raport, formatorNou)`
- Zero modificări în codul tău

V1 și V2 necesită condiții noi în `exportă` — bottleneck. V3 e arhitectura corectă pentru acest caz. Aceasta nu e birocrație; e design necesar. Implementează V3.