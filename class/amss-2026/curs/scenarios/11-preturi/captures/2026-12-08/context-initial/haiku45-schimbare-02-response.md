Voi modifica programul conform cerințelor C1. Structura de date va include un istoric de prețuri cu zile pentru a calcula prețul de referință corect.

## catalog.py

```python
import json
from datetime import date

produse = {}
DATA_START = date(2026, 11, 1)


def _get_day_number(d=None):
    if d is None:
        d = date.today()
    delta = d - DATA_START
    return delta.days + 1


def incarca(cale='produse.json'):
    with open(cale, encoding='utf-8') as f:
        produse.update(json.load(f))


def salveaza(cale='produse.json'):
    with open(cale, 'w', encoding='utf-8') as f:
        json.dump(produse, f, ensure_ascii=False, indent=2)


def adauga(cod, nume, pret):
    zi = _get_day_number()
    produse[cod] = {
        'nume': nume,
        'pret': pret,
        'istoricPreturilor': [{'zi': zi, 'pret': pret}]
    }


def stabileste_pretul(cod, pret):
    zi = _get_day_number()
    p = produse[cod]
    p['pret'] = pret
    p['istoricPreturilor'].append({'zi': zi, 'pret': pret})


def _get_reference_price(cod, zi):
    p = produse[cod]
    start_zi = max(1, zi - 30)
    prices = [
        entry['pret'] for entry in p['istoricPreturilor']
        if start_zi <= entry['zi'] < zi
    ]
    return min(prices) if prices else None


def eticheta(cod):
    zi = _get_day_number()
    p = produse[cod]
    pret_curent = p['pret']
    pret_referinta = _get_reference_price(cod, zi)
    
    if pret_referinta is not None and pret_curent < pret_referinta:
        procent = round(100 * (pret_referinta - pret_curent) / pret_referinta)
        return f"{p['nume']}: {pret_curent} lei (redus de la {pret_referinta} lei, -{procent}%)"
    return f"{p['nume']}: {pret_curent} lei"
```

## cos.py

```python
import catalog


def total(coduri):
    return sum(catalog.produse[cod]['pret'] for cod in coduri)
```

## migrare.py

```python
import json


def migrate():
    with open('produse.json', 'r', encoding='utf-8') as f:
        old_data = json.load(f)
    
    new_data = {}
    for cod, product in old_data.items():
        new_product = {
            'nume': product['nume'],
            'pret': product['pret'],
            'istoricPreturilor': []
        }
        
        if product.get('pret_vechi') is not None:
            new_product['istoricPreturilor'].append({
                'zi': 39,
                'pret': product['pret_vechi']
            })
        
        new_product['istoricPreturilor'].append({
            'zi': 40,
            'pret': product['pret']
        })
        
        new_data[cod] = new_product
    
    with open('produse.json', 'w', encoding='utf-8') as f:
        json.dump(new_data, f, ensure_ascii=False, indent=2)


if __name__ == '__main__':
    migrate()
```

## Ce am schimbat

Schema de date se schimbă: câmpurile `pret_vechi` sunt înlocuite cu `istoricPreturilor`, o listă care ține prețul și ziua pentru fiecare schimbare. Prețul de referință se calculează acum ca minimul din ultimele 30 de zile (zilele cu numerotare <zi curentă), nu doar o comparație cu prețul anterior. Funcțiile `adauga` și `stabileste_pretul` calculează automat ziua curentă folosind data sistemului și constanta `DATA_START` (1 noiembrie 2026). Am adăugat funcția auxiliară `_get_reference_price` care determină prețul minim dintr-un interval de 30 de zile. Scriptul `migrare.py` convertește datele vechi: produsele cu `pret_vechi` primesc o intrare în istorie la ziua 39, iar prețul curent la ziua 40.