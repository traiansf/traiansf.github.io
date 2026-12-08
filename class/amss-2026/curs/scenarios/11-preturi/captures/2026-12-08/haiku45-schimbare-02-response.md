Voi modifica programul pentru a implementa cerința C1 de preț de referință. Iată modificările:

## catalog.py

```python
import json

produse = {}


def incarca(cale='produse.json'):
    with open(cale, encoding='utf-8') as f:
        produse.update(json.load(f))


def salveaza(cale='produse.json'):
    with open(cale, 'w', encoding='utf-8') as f:
        json.dump(produse, f, ensure_ascii=False, indent=2)


def adauga(cod, nume, pret, pret_zi=40):
    produse[cod] = {
        'nume': nume,
        'pret': pret,
        'pret_zi': pret_zi,
        'istoric': {}
    }


def stabileste_pretul(cod, pret, pret_zi=40):
    p = produse[cod]
    p['istoric'][str(p['pret_zi'])] = p['pret']
    p['pret'] = pret
    p['pret_zi'] = pret_zi


def _pret_referinta(cod, pret_zi):
    p = produse[cod]
    zi_min = max(1, pret_zi - 30)
    zi_max = pret_zi - 1
    
    preturi_valid = []
    for zi_str, pret in p['istoric'].items():
        zi = int(zi_str)
        if zi_min <= zi <= zi_max:
            preturi_valid.append(pret)
    
    if not preturi_valid:
        return p['pret']
    
    return min(preturi_valid)


def eticheta(cod):
    p = produse[cod]
    pret = p['pret']
    pret_zi = p['pret_zi']
    pret_ref = _pret_referinta(cod, pret_zi)
    
    if pret < pret_ref:
        procent = round(100 * (pret_ref - pret) / pret_ref)
        return f"{p['nume']}: {pret} lei (redus de la {pret_ref} lei, -{procent}%)"
    return f"{p['nume']}: {pret} lei"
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


def migra():
    with open('produse.json', encoding='utf-8') as f:
        produse_vechi = json.load(f)
    
    produse_noi = {}
    for cod, produs_vechi in produse_vechi.items():
        produs_nou = {
            'nume': produs_vechi['nume'],
            'pret': produs_vechi['pret'],
            'pret_zi': 40,
            'istoric': {}
        }
        
        pret_vechi = produs_vechi.get('pret_vechi')
        if pret_vechi is not None:
            produs_nou['istoric']['39'] = pret_vechi
        else:
            produs_nou['istoric']['1'] = produs_vechi['pret']
        
        produse_noi[cod] = produs_nou
    
    with open('produse.json', 'w', encoding='utf-8') as f:
        json.dump(produse_noi, f, ensure_ascii=False, indent=2)


if __name__ == '__main__':
    migra()
```

## Ce am schimbat

Structura datelor a fost transformată: câmpul `pret_vechi` a fost înlocuit cu `pret_zi` (ziua aplicării prețului curent) și `istoric` (dicționar cu prețurile pe zile). Prețul de referință se calculează ca minimul din zilele [pret_zi - 30, pret_zi - 1] folosind funcția `_pret_referinta`. Eticheta acum arată reducere numai dacă prețul curent este mai mic decât prețul de referință, nu decât un preț anterior direct. Funcțiile `adauga` și `stabileste_pretul` acceptă parametrul opțional `pret_zi` pentru a specifica ziua aplicării prețului.