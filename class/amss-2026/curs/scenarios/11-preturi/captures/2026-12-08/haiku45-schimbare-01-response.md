## **catalog.py**

```python
import json
from datetime import date

produse = {}
_data_curenta = None


def seteaza_data_curenta(ziua):
    global _data_curenta
    _data_curenta = ziua


def obtine_ziua_curenta():
    if _data_curenta is not None:
        return _data_curenta
    ziua_1 = date(2026, 11, 1)
    zilele_trecute = (date.today() - ziua_1).days
    return zilele_trecute + 1


def incarca(cale='produse.json'):
    with open(cale, encoding='utf-8') as f:
        produse.update(json.load(f))


def salveaza(cale='produse.json'):
    with open(cale, 'w', encoding='utf-8') as f:
        json.dump(produse, f, ensure_ascii=False, indent=2)


def adauga(cod, nume, pret):
    ziua = obtine_ziua_curenta()
    produse[cod] = {
        'nume': nume,
        'istoric_preturi': [{'zi': ziua, 'pret': pret}]
    }


def stabileste_pretul(cod, pret):
    ziua = obtine_ziua_curenta()
    p = produse[cod]
    if not p['istoric_preturi'] or p['istoric_preturi'][-1]['zi'] != ziua:
        p['istoric_preturi'].append({'zi': ziua, 'pret': pret})
    else:
        p['istoric_preturi'][-1]['pret'] = pret


def _obtine_pret_referinta(cod):
    p = produse[cod]
    ziua_curenta = obtine_ziua_curenta()
    ziua_minima = max(1, ziua_curenta - 30)
    preturi = [item['pret'] for item in p['istoric_preturi']
               if ziua_minima <= item['zi'] < ziua_curenta]
    if preturi:
        return min(preturi)
    return p['istoric_preturi'][-1]['pret']


def eticheta(cod):
    p = produse[cod]
    pret_curent = p['istoric_preturi'][-1]['pret']
    pret_ref = _obtine_pret_referinta(cod)
    if pret_curent < pret_ref:
        procent = round(100 * (pret_ref - pret_curent) / pret_ref)
        return f"{p['nume']}: {pret_curent} lei (redus de la {pret_ref} lei, -{procent}%)"
    return f"{p['nume']}: {pret_curent} lei"
```

## **cos.py**

```python
import catalog


def total(coduri):
    return sum(catalog.produse[cod]['istoric_preturi'][-1]['pret'] for cod in coduri)
```

## **migrare.py**

```python
import json


def migreaza(cale_intrare='produse.json', cale_iesire='produse.json'):
    with open(cale_intrare, encoding='utf-8') as f:
        produse_vechi = json.load(f)
    
    produse_noi = {}
    ziua_curenta = 40
    
    for cod, produs in produse_vechi.items():
        istoric = []
        
        if produs['pret_vechi'] is not None:
            istoric.append({'zi': ziua_curenta - 1, 'pret': produs['pret_vechi']})
        
        istoric.append({'zi': ziua_curenta, 'pret': produs['pret']})
        
        produse_noi[cod] = {
            'nume': produs['nume'],
            'istoric_preturi': istoric
        }
    
    with open(cale_iesire, 'w', encoding='utf-8') as f:
        json.dump(produse_noi, f, ensure_ascii=False, indent=2)


if __name__ == '__main__':
    migreaza()
```

## **produse.json** (după migrare)

```json
{
  "K7": {
    "nume": "Tastatură K7",
    "istoric_preturi": [
      {"zi": 39, "pret": 400},
      {"zi": 40, "pret": 500}
    ]
  },
  "M2": {
    "nume": "Mouse M2",
    "istoric_preturi": [
      {"zi": 40, "pret": 120}
    ]
  },
  "V5": {
    "nume": "Placă video V5",
    "istoric_preturi": [
      {"zi": 39, "pret": 2600},
      {"zi": 40, "pret": 2400}
    ]
  }
}
```

## Ce am schimbat

Structura JSON ține acum un istoric complet al prețurilor asociate cu zilele, în loc de doar prețul curent și cel anterior. Funcția `eticheta()` calculează prețul de referință ca cel mai mic preț din ultimele 30 de zile, conform cererii C1. Adăugat sistemul de urmărire a zilelor (ziua 1 = 1 noiembrie 2026). Introduse `obtine_ziua_curenta()` și `seteaza_data_curenta()` pentru gestiunea datelor și teste. Actualizat `cos.py` pentru accesul la prețurile din noul format.