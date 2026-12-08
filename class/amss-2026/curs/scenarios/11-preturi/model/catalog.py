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
    pret, vechi = p['pret'], p['pret_vechi']
    if vechi is not None and pret < vechi:
        procent = round(100 * (vechi - pret) / vechi)
        return f"{p['nume']}: {pret} lei (redus de la {vechi} lei, -{procent}%)"
    return f"{p['nume']}: {pret} lei"
