# catalog.py

```python
import json
from datetime import date

produse = {}

REFERENCE_DATE = date(2026, 11, 1)

def get_current_day():
    today = date.today()
    return (today - REFERENCE_DATE).days + 1

def incarca(cale='produse.json'):
    with open(cale, encoding='utf-8') as f:
        produse.update(json.load(f))

def salveaza(cale='produse.json'):
    with open(cale, 'w', encoding='utf-8') as f:
        json.dump(produse, f, ensure_ascii=False, indent=2)

def adauga(cod, nume, pret):
    ziua = get_current_day()
    produse[cod] = {
        'nume': nume,
        'istoric_preturi': [{'ziua': ziua, 'pret': pret}]
    }

def stabileste_pretul(cod, pret):
    ziua = get_current_day()
    produse[cod]['istoric_preturi'].append({'ziua': ziua, 'pret': pret})

def _get_pret_curent(cod):
    istoric = produse[cod]['istoric_preturi']
    return istoric[-1]['pret']

def _get_pret_referinta(cod, ziua):
    istoric = produse[cod]['istoric_preturi']
    ziua_minima = max(1, ziua - 30)
    
    istoric_sortat = sorted(istoric, key=lambda x: x['ziua'])
    
    preturi_relevante = []
    pret_curent = None
    for entry in istoric_sortat:
        if entry['ziua'] >= ziua:
            break
        pret_curent = entry['pret']
        if entry['ziua'] >= ziua_minima:
            preturi_relevante.append(pret_curent)
    
    if not preturi_relevante and pret_curent is not None:
        preturi_relevante.append(pret_curent)
    
    if not preturi_relevante:
        return _get_pret_curent(cod)
    
    return min(preturi_relevante)

def eticheta(cod):
    p = produse[cod]
    ziua_curenta = get_current_day()
    pret_curent = _get_pret_curent(cod)
    pret_referinta = _get_pret_referinta(cod, ziua_curenta)
    
    if pret_curent < pret_referinta:
        procent = round(100 * (pret_referinta - pret_curent) / pret_referinta)
        return f"{p['nume']}: {pret_curent} lei (redus de la {pret_referinta} lei, -{procent}%)"
    return f"{p['nume']}: {pret_curent} lei"
```

# cos.py

```python
import catalog

def total(coduri):
    return sum(catalog._get_pret_curent(cod) for cod in coduri)
```

# migrare.py

```python
import json
from datetime import date

def migrate(input_file='produse.json', output_file='produse.json'):
    REFERENCE_DATE = date(2026, 11, 1)
    today = date.today()
    current_day = (today - REFERENCE_DATE).days + 1
    
    with open(input_file, encoding='utf-8') as f:
        old_data = json.load(f)
    
    new_data = {}
    
    for cod, info in old_data.items():
        new_data[cod] = {
            'nume': info['nume'],
            'istoric_preturi': []
        }
        
        if info['pret_vechi'] is not None:
            new_data[cod]['istoric_preturi'].append({
                'ziua': 1,
                'pret': info['pret_vechi']
            })
        else:
            new_data[cod]['istoric_preturi'].append({
                'ziua': 1,
                'pret': info['pret']
            })
        
        new_data[cod]['istoric_preturi'].append({
            'ziua': current_day,
            'pret': info['pret']
        })
    
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(new_data, f, ensure_ascii=False, indent=2)
    
    print(f"Migrare completă: {input_file} -> {output_file}")

if __name__ == '__main__':
    migrate()
```

## Ce am schimbat

Am ținut evidența schimbărilor de preț pentru fiecare produs prin stocarea unui istoric cu ziua și prețul corespunzător. Prețul de referință se calculează ca minimul prețurilor din ultimele 30 de zile înainte de ziua curentă, iar o reducere se anunță doar dacă prețul actual este mai mic decât referința. Scriptul `migrare.py` convertește datele din formatul vechi, presupunând că `pret_vechi` era aplicat din ziua 1 și `pret` este aplicat din ziua curentă. Calculul zilei se face automat pe baza datei de sistem, raportând-o la 1 noiembrie 2026 ca referință (ziua 1).