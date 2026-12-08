# catalog.py

```python
import json

produse = {}
ziua_curenta = 40


def incarca(cale='produse.json'):
    with open(cale, encoding='utf-8') as f:
        produse.update(json.load(f))


def salveaza(cale='produse.json'):
    with open(cale, 'w', encoding='utf-8') as f:
        json.dump(produse, f, ensure_ascii=False, indent=2)


def adauga(cod, nume, pret):
    produse[cod] = {
        'nume': nume,
        'pret_actual': pret,
        'istoricul_preturilor': [{'pret': pret, 'zi': ziua_curenta}]
    }


def stabileste_pretul(cod, pret):
    p = produse[cod]
    p['pret_actual'] = pret
    p['istoricul_preturilor'].append({'pret': pret, 'zi': ziua_curenta})


def eticheta(cod):
    p = produse[cod]
    pret_actual = p['pret_actual']
    
    pret_referinta = None
    for intrare in p['istoricul_preturilor']:
        if intrare['zi'] >= ziua_curenta - 30 and intrare['zi'] < ziua_curenta:
            if pret_referinta is None or intrare['pret'] < pret_referinta:
                pret_referinta = intrare['pret']
    
    if pret_referinta is not None and pret_actual < pret_referinta:
        procent = round(100 * (pret_referinta - pret_actual) / pret_referinta)
        return f"{p['nume']}: {pret_actual} lei (redus de la {pret_referinta} lei, -{procent}%)"
    return f"{p['nume']}: {pret_actual} lei"
```

# cos.py

```python
import catalog


def total(coduri):
    return sum(catalog.produse[cod]['pret_actual'] for cod in coduri)
```

# produse.json

```json
{
  "K7": {
    "nume": "Tastatură K7",
    "pret_actual": 500,
    "istoricul_preturilor": [
      {"pret": 400, "zi": 39},
      {"pret": 500, "zi": 40}
    ]
  },
  "M2": {
    "nume": "Mouse M2",
    "pret_actual": 120,
    "istoricul_preturilor": [
      {"pret": 120, "zi": 40}
    ]
  },
  "V5": {
    "nume": "Placă video V5",
    "pret_actual": 2400,
    "istoricul_preturilor": [
      {"pret": 2600, "zi": 39},
      {"pret": 2400, "zi": 40}
    ]
  }
}
```

# migrare.py

```python
import json

with open('produse.json', encoding='utf-8') as f:
    date_vechi = json.load(f)

date_noi = {}

for cod, produs_vechi in date_vechi.items():
    istoric = []
    
    if produs_vechi.get('pret_vechi') is not None:
        istoric.append({'pret': produs_vechi['pret_vechi'], 'zi': 39})
    
    istoric.append({'pret': produs_vechi['pret'], 'zi': 40})
    
    date_noi[cod] = {
        'nume': produs_vechi['nume'],
        'pret_actual': produs_vechi['pret'],
        'istoricul_preturilor': istoric
    }

with open('produse.json', 'w', encoding='utf-8') as f:
    json.dump(date_noi, f, ensure_ascii=False, indent=2)
```

## Ce am schimbat

Fiecare produs acum ține un `istoricul_preturilor` cu toate prețurile și zilele lor, în loc de `pret_vechi`. Funcția `eticheta()` calculează prețul de referință ca minimul din ultimele 30 de zile (zilele dinaintea zilei curente) și arată reducere doar dacă prețul actual e mai mic decât acesta. Referința se calculează excludând ziua curentă din căutare. Funcția `stabileste_pretul()` adaugă noul preț în istoric cu ziua curentă. Fișierul `cos.py` a fost actualizat pentru a citi din `pret_actual`.