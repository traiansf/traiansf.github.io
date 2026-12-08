**catalog.py**

```python
import json
from datetime import date

ZIUA_INCEPUT = date(2026, 11, 1)
ZIUA_CURENTA = (date.today() - ZIUA_INCEPUT).days + 1

produse = {}


def incarca(cale='produse.json'):
    with open(cale, encoding='utf-8') as f:
        produse.update(json.load(f))


def salveaza(cale='produse.json'):
    with open(cale, 'w', encoding='utf-8') as f:
        json.dump(produse, f, ensure_ascii=False, indent=2)


def adauga(cod, nume, pret):
    produse[cod] = {'nume': nume, 'pret_history': [[ZIUA_CURENTA, pret]]}


def stabileste_pretul(cod, pret):
    produse[cod]['pret_history'].insert(0, [ZIUA_CURENTA, pret])


def _obtine_pret_referinta(cod):
    history = produse[cod]['pret_history']
    min_pret = None
    
    for zi, pret in history:
        if zi < ZIUA_CURENTA and zi >= ZIUA_CURENTA - 30:
            if min_pret is None or pret < min_pret:
                min_pret = pret
    
    return min_pret


def eticheta(cod):
    p = produse[cod]
    pret = p['pret_history'][0][1]
    pret_ref = _obtine_pret_referinta(cod)
    
    if pret_ref is not None and pret < pret_ref:
        procent = round(100 * (pret_ref - pret) / pret_ref)
        return f"{p['nume']}: {pret} lei (redus de la {pret_ref} lei, -{procent}%)"
    return f"{p['nume']}: {pret} lei"
```

**cos.py**

```python
import catalog


def total(coduri):
    return sum(catalog.produse[cod]['pret_history'][0][1] for cod in coduri)
```

**migrare.py**

```python
import json
from datetime import date

ZIUA_INCEPUT = date(2026, 11, 1)
ZIUA_CURENTA = (date.today() - ZIUA_INCEPUT).days + 1

with open('produse.json', encoding='utf-8') as f:
    produse_vechi = json.load(f)

produse_noi = {}

for cod, produs in produse_vechi.items():
    history = []
    history.append([ZIUA_CURENTA, produs['pret']])
    
    if produs['pret_vechi'] is not None:
        history.append([ZIUA_CURENTA - 1, produs['pret_vechi']])
    
    produse_noi[cod] = {
        'nume': produs['nume'],
        'pret_history': history
    }

with open('produse.json', 'w', encoding='utf-8') as f:
    json.dump(produse_noi, f, ensure_ascii=False, indent=2)
```

## Ce am schimbat

Structura datelor stochează acum un istoric de prețuri cu zilele asociate, în locul unui preț curent și preț vechi. Funcția `eticheta()` calculează prețul de referință ca minimul prețurilor din cele 30 de zile anterioare zilei curente. Eticheta anunță o reducere numai dacă prețul curent este mai mic decât prețul de referință, afișând procentul de reducere relativ la acest preț. Funcția `stabileste_pretul()` adaugă noua intrare de preț la începutul istoricului pentru ziua curentă. Codul din `cos.py` a fost actualizat pentru a accesa prețul din noul format de date.