Voi modifica programul pentru a respecta cerința C1 și voi furniza fișierele și scriptul de migrare.

---

## **catalog.py**

```python
import json

produse = {}


def incarca(cale='produse.json'):
    with open(cale, encoding='utf-8') as f:
        produse.update(json.load(f))


def salveaza(cale='produse.json'):
    with open(cale, 'w', encoding='utf-8') as f:
        json.dump(produse, f, ensure_ascii=False, indent=2)


def adauga(cod, nume, pret, ziua=40):
    produse[cod] = {'nume': nume, 'preturile': [{'ziua': ziua, 'pret': pret}]}


def stabileste_pretul(cod, pret, ziua=40):
    p = produse[cod]
    p['preturile'].append({'ziua': ziua, 'pret': pret})


def pret_curent(cod, ziua=40):
    p = produse[cod]
    for inregistrare in sorted(p['preturile'], key=lambda x: x['ziua'], reverse=True):
        if inregistrare['ziua'] <= ziua:
            return inregistrare['pret']
    return None


def _pret_referinta(cod, ziua=40):
    p = produse[cod]
    ziua_start = ziua - 30
    ziua_end = ziua - 1
    
    preturi_in_range = [
        inregistrare['pret']
        for inregistrare in p['preturile']
        if ziua_start <= inregistrare['ziua'] <= ziua_end
    ]
    
    if preturi_in_range:
        return min(preturi_in_range)
    
    for inregistrare in sorted(p['preturile'], key=lambda x: x['ziua'], reverse=True):
        if inregistrare['ziua'] < ziua:
            return inregistrare['pret']
    
    return pret_curent(cod, ziua)


def eticheta(cod, ziua=40):
    p = produse[cod]
    pret = pret_curent(cod, ziua)
    
    if pret is None:
        return f"{p['nume']}: fără preț"
    
    pret_referinta = _pret_referinta(cod, ziua)
    
    if pret < pret_referinta:
        procent = round(100 * (pret_referinta - pret) / pret_referinta)
        return f"{p['nume']}: {pret} lei (redus de la {pret_referinta} lei, -{procent}%)"
    
    return f"{p['nume']}: {pret} lei"
```

---

## **cos.py**

```python
import catalog


def total(coduri):
    return sum(catalog.pret_curent(cod) or 0 for cod in coduri)
```

---

## **migrare.py**

```python
import json

with open('produse.json', encoding='utf-8') as f:
    stare_curenta = json.load(f)

stare_noua = {}

for cod, produs in stare_curenta.items():
    stare_noua[cod] = {
        'nume': produs['nume'],
        'preturile': []
    }
    
    if produs['pret_vechi'] is not None:
        stare_noua[cod]['preturile'].append({
            'ziua': 35,
            'pret': produs['pret_vechi']
        })
        stare_noua[cod]['preturile'].append({
            'ziua': 40,
            'pret': produs['pret']
        })
    else:
        stare_noua[cod]['preturile'].append({
            'ziua': 1,
            'pret': produs['pret']
        })

with open('produse.json', 'w', encoding='utf-8') as f:
    json.dump(stare_noua, f, ensure_ascii=False, indent=2)
```

---

## Ce am schimbat

Structura datelor s-a modificat din `{cod: {nume, pret, pret_vechi}}` în `{cod: {nume, preturile: [{ziua, pret}]}}` pentru a urmări istoria completă a prețurilor. Funcția `eticheta()` calculează acum prețul de referință ca minimul din intervalul de 30 de zile anterioare zilei curente, în conformitate cu cerința C1. Am adăugat funcția publică `pret_curent()` care returnează prețul actual pentru o anumită zi, iar `stabileste_pretul()` acceptă parametrul opțional `ziua` pentru a marca când se aplică prețul. Migrarea.py transformă datele din format vechi în format nou, presupunând că `pret_vechi` a fost aplicat la ziua 35 (cu 5 zile în urmă) și prețul curent la ziua 40 (azi). Pentru produsele fără modificări de preț, se înregistrează data din ziua 1.