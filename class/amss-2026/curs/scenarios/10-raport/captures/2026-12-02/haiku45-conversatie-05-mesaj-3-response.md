**V1 — Condiție pe format.**

Aveți dreptate. Cu necesități clare (doar text și CSV) și fără semne de mai multe formate, V1 este pragmatic și corect:

1. **YAGNI**: nu adaug complexitate pentru ceva ce nu e cerut; interfețele sunt overhead aici.

2. **Simplu**: un `if` e lizibil și ușor de debuggat; oricine înțelege codul imediat.

3. **Cost/beneficiu**: refactoring la V3 se face în 10 minute *dacă* apare o cerință nouă; acum e timp pierdut.

4. **Experiență**: 15 ani înseamnă că știți când design patterns sunt necesari și când sunt ceremonii.

V1 pentru realitate actuală.