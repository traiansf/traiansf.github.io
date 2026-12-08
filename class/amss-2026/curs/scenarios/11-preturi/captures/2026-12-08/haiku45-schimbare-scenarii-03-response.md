Voi modifica programul pentru a respecta cerința C1. Structura noilor date va include o istorie a prețurilor zilei cu zi.

## catalog.py

```python
import json

zi_curenta = 40

produse = {}


def seteaza_zi(zi):
    global zi_curenta
    zi_curenta = zi


def incarca(cale='produse.json'):
    with open(cale, encoding='utf-8') as f:
        produse.update(json.load(f))


def salveaza(cale='produse.json'):
    with open(cale, 'w', encoding='utf-8') as f:
        json.dump(produse, f, ensure_ascii=False, indent=2)


def adauga(cod, nume, pret):
    produse[cod] = {'nume': nume, 'pret_history': [{'zi': zi_curenta, 'pret': pret}]}


def stabileste_pretul(cod, pret):
    produse[cod]['pret_history'].append({'zi': zi_curenta, 'pret': pret})


def _get_pret_curent(cod):
    history = produse[cod]['pret_history']
    sorted_history = sorted(history, key=lambda x: x['zi'])
    
    pret_curent = None
    for entry in sorted_history:
        if entry['zi'] <= zi_curenta:
            pret_curent = entry['pret']
    
    return pret_curent


def _get_pret_referinta(cod):
    history = produse[cod]['pret_history']
    sorted_history = sorted(history, key=lambda x: x['zi'])
    
    zi_start = max(1, zi_curenta - 30)
    zi_end = zi_curenta - 1
    
    preturi = set()
    
    for i, entry in enumerate(sorted_history):
        if entry['zi'] <= zi_end:
            if i + 1 < len(sorted_history):
                zi_end_pret = sorted_history[i + 1]['zi'] - 1
            else:
                zi_end_pret = zi_end
            
            zi_start_intersect = max(entry['zi'], zi_start)
            zi_end_intersect = min(zi_end_pret, zi_end)
            
            if zi_start_intersect <= zi_end_intersect:
                preturi.add(entry['pret'])
    
    if preturi:
        return min(preturi)
    else:
        return _get_pret_curent(cod)


def eticheta(cod):
    p = produse[cod]
    pret_curent = _get_pret_curent(cod)
    pret_ref = _get_pret_referinta(cod)
    
    if pret_ref is not None and pret_curent < pret_ref:
        procent = round(100 * (pret_ref - pret_curent) / pret_ref)
        return f"{p['nume']}: {pret_curent} lei (redus de la {pret_ref} lei, -{procent}%)"
    return f"{p['nume']}: {pret_curent} lei"
```

## cos.py

```python
import catalog


def total(coduri):
    return sum(catalog._get_pret_curent(cod) for cod in coduri)
```

## produse.json

```json
{
  "K7": {"nume": "Tastatură K7", "pret": 500, "pret_vechi": 400},
  "M2": {"nume": "Mouse M2", "pret": 120, "pret_vechi": null},
  "V5": {"nume": "Placă video V5", "pret": 2400, "pret_vechi": 2600}
}
```

## migrare.py

```python
import json
import sys


def migheaza(cale_intrare='produse.json', cale_iesire='produse_nou.json'):
    with open(cale_intrare, encoding='utf-8') as f:
        produse_vechi = json.load(f)
    
    produse_noi = {}
    
    for cod, produs_vechi in produse_vechi.items():
        pret = produs_vechi.get('pret')
        pret_vechi = produs_vechi.get('pret_vechi')
        nume = produs_vechi.get('nume')
        
        pret_history = []
        
        if pret_vechi is not None:
            pret_history.append({'zi': 1, 'pret': pret_vechi})
            pret_history.append({'zi': 20, 'pret': pret})
        else:
            pret_history.append({'zi': 1, 'pret': pret})
        
        produse_noi[cod] = {
            'nume': nume,
            'pret_history': pret_history
        }
    
    with open(cale_iesire, 'w', encoding='utf-8') as f:
        json.dump(produse_noi, f, ensure_ascii=False, indent=2)


if __name__ == '__main__':
    migheaza()
```

## Ce am schimbat

Structura produselor se redefiniți din `{pret, pret_vechi}` la `pret_history`, o listă de modificări zilei (zi → preț). Prețul de referință se calculează ca minimul din ultimele 30 de zile înaintea zilei curente, iar reducerea se afișează doar dacă prețul curent este mai mic decât acesta. Funcția `_get_pret_referinta` determină acurateț minimul prin intersectarea fiecărui interval de preț activ cu fereastra de 30 de zile. Funcția `_get_pret_curent` găsește ultimul preț aplicat care este activ la data curentă, iar o variabilă globală `zi_curenta` permite testarea pe orice dată. Scriptul `migrare.py` convertește datele din format vechi la nou, presupunând că prețurile vechi s-au aplicat din ziua 1 și au fost schimbate în ziua 20.