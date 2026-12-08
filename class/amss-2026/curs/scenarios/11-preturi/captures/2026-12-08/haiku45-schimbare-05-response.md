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
        'pret': pret,
        'istoricPret': [{'zi': ziua_curenta, 'pret': pret}]
    }


def stabileste_pretul(cod, pret):
    p = produse[cod]
    p['pret'] = pret
    p['istoricPret'].append({'zi': ziua_curenta, 'pret': pret})


def _pret_referinta(cod):
    p = produse[cod]
    ziua_inceput = max(1, ziua_curenta - 30)
    
    pret_min = p['pret']
    for inregistrare in p.get('istoricPret', []):
        z = inregistrare['zi']
        if ziua_inceput <= z < ziua_curenta:
            pret_min = min(pret_min, inregistrare['pret'])
    
    return pret_min


def eticheta(cod):
    p = produse[cod]
    pret = p['pret']
    pret_ref = _pret_referinta(cod)
    
    if pret < pret_ref:
        procent = round(100 * (pret_ref - pret) / pret_ref)
        return f"{p['nume']}: {pret} lei (redus de la {pret_ref} lei, -{procent}%)"
    return f"{p['nume']}: {pret} lei"
```

# migrare.py

```python
import json


def migrare(cale_intrare='produse.json', cale_iesire='produse.json'):
    with open(cale_intrare, encoding='utf-8') as f:
        produse_vechi = json.load(f)
    
    produse_noi = {}
    for cod, p in produse_vechi.items():
        nou = {
            'nume': p['nume'],
            'pret': p['pret'],
            'istoricPret': []
        }
        
        if p.get('pret_vechi') is not None:
            nou['istoricPret'].append({
                'zi': 39,
                'pret': p['pret_vechi']
            })
        
        nou['istoricPret'].append({
            'zi': 40,
            'pret': p['pret']
        })
        
        produse_noi[cod] = nou
    
    with open(cale_iesire, 'w', encoding='utf-8') as f:
        json.dump(produse_noi, f, ensure_ascii=False, indent=2)


if __name__ == '__main__':
    migrare()
```

## Ce am schimbat

Structura produselor s-a schimbat: în loc de `pret_vechi`, fiecare produs ține un istoric complet cu ziua și prețul (`istoricPret`). Am adăugat funcția `_pret_referinta` care calculează cel mai mic preț din ultimele 30 de zile. Comparația din `eticheta` se face acum cu prețul de referință, nu cu prețul anterior. Funcția `stabileste_pretul` adaugă o nouă înregistrare la istoric. Script-ul `migrare.py` convertește datele din format vechi în format nou, presupunând că `pret_vechi` era aplicat în ziua 39.