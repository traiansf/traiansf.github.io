Modifică programul de mai jos astfel încât să respecte cerința nouă C1. Dă, în această ordine: (1) fiecare fișier modificat, integral, într-un bloc de cod precedat de numele fișierului; (2) un script `migrare.py`, care aduce datele din `produse.json` la forma de care are nevoie programul modificat; (3) sub titlul „Ce am schimbat”, cel mult cinci propoziții. Răspunde în română.

Magazinul nostru online vinde componente și periferice. Programul de mai jos ține prețurile și scrie eticheta fiecărui produs. A fost scris acum trei ani; autorul nu mai lucrează la noi și nu există documentație. Programul este în folosință.

**catalog.py**

```python
import json

produse = {}


def incarca(cale='produse.json'):
    with open(cale, encoding='utf-8') as f:
        produse.update(json.load(f))


def salveaza(cale='produse.json'):
    with open(cale, 'w', encoding='utf-8') as f:
        json.dump(produse, f, ensure_ascii=False, indent=2)


def adauga(cod, nume, pret):
    produse[cod] = {'nume': nume, 'pret': pret, 'pret_vechi': None}


def stabileste_pretul(cod, pret):
    p = produse[cod]
    p['pret_vechi'] = p['pret']
    p['pret'] = pret


def eticheta(cod):
    p = produse[cod]
    if p['pret_vechi'] is not None and p['pret'] < p['pret_vechi']:
        procent = round(100 * (p['pret_vechi'] - p['pret']) / p['pret_vechi'])
        return f"{p['nume']}: {p['pret']} lei (redus de la {p['pret_vechi']} lei, -{procent}%)"
    return f"{p['nume']}: {p['pret']} lei"
```

**cos.py**

```python
import catalog


def total(coduri):
    return sum(catalog.produse[cod]['pret'] for cod in coduri)
```

**produse.json** (datele de azi)

```json
{
  "K7": {"nume": "Tastatură K7", "pret": 500, "pret_vechi": 400},
  "M2": {"nume": "Mouse M2", "pret": 120, "pret_vechi": null},
  "V5": {"nume": "Placă video V5", "pret": 2400, "pret_vechi": 2600}
}
```

**Cerința nouă (C1 — preț de referință):** prețul de referință al unui produs este cel mai mic preț aplicat în cele 30 de zile dinaintea zilei din care se aplică prețul curent. Eticheta anunță o reducere numai dacă prețul curent este mai mic decât prețul de referință; în locul prețului vechi arată prețul de referință, iar procentul se calculează față de el.

Zilele sunt numere întregi: ziua 1 este 1 noiembrie 2026. Azi este ziua 40 (10 decembrie); reducerile de iarnă încep în ziua 42 (12 decembrie). Un produs primește cel mult un preț nou pe zi.
