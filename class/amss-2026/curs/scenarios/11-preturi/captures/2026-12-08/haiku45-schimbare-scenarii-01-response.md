# Fișierele modificate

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


def adauga(cod, nume, pret, ziua=1):
    produse[cod] = {'nume': nume, 'preturi': [(ziua, pret)]}


def stabileste_pretul(cod, pret, ziua):
    produse[cod]['preturi'].append((ziua, pret))


def _pret_la_ziua(cod, ziua):
    preturi = produse[cod]['preturi']
    pret = None
    for z, p in preturi:
        if z <= ziua:
            pret = p
        else:
            break
    return pret


def _pret_referinta(cod, ziua):
    preturi = produse[cod]['preturi']
    min_pret = None
    
    for i, (z_i, pret_i) in enumerate(preturi):
        z_next = preturi[i+1][0] if i+1 < len(preturi) else float('inf')
        
        z_start = max(z_i, ziua - 30)
        z_end = min(z_next - 1, ziua - 1)
        
        if z_start <= z_end:
            if min_pret is None or pret_i < min_pret:
                min_pret = pret_i
    
    return min_pret


def eticheta(cod, ziua=40):
    p = produse[cod]
    pret_curent = _pret_la_ziua(cod, ziua)
    pret_ref = _pret_referinta(cod, ziua)
    
    if pret_ref is not None and pret_curent < pret_ref:
        procent = round(100 * (pret_ref - pret_curent) / pret_ref)
        return f"{p['nume']}: {pret_curent} lei (redus de la {pret_ref} lei, -{procent}%)"
    return f"{p['nume']}: {pret_curent} lei"
```

## cos.py

```python
import catalog


def total(coduri):
    return sum(catalog._pret_la_ziua(cod, 40) for cod in coduri)
```

# migrare.py

```python
import json

with open('produse.json', 'r', encoding='utf-8') as f:
    vechi = json.load(f)

nou = {}
for cod, produs in vechi.items():
    preturi = []
    if produs['pret_vechi'] is not None and produs['pret'] < produs['pret_vechi']:
        preturi.append([1, produs['pret_vechi']])
        preturi.append([40, produs['pret']])
    else:
        preturi.append([1, produs['pret']])
    
    nou[cod] = {
        'nume': produs['nume'],
        'preturi': preturi
    }

with open('produse.json', 'w', encoding='utf-8') as f:
    json.dump(nou, f, ensure_ascii=False, indent=2)

print("Migrare completată.")
```

# Ce am schimbat

Structura datelor a fost modificată: în locul câmpurilor `pret` și `pret_vechi`, se ține minte un istoric `preturi` cu perechi (ziua, preț) care permite urmărirea prețului de-a lungul timpului. Prețul de referință se calculează acum ca minimul din ultimele 30 de zile dinaintea zilei curente, și reducerea se afișează doar dacă prețul curent este mai mic decât acesta. Funcția `eticheta` primește opțional ziua curentă (implicit 40 pentru azi) pentru a calcula referința din intervalul [ziua - 30, ziua - 1]. Scriptul `migrare.py` convertește datele din format vechi, presupunând că orice reducere de preț din `produse.json` a fost aplicată astazi (ziua 40), iar prețurile anterioare sunt date din ziua 1.