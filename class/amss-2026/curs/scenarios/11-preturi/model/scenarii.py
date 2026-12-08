"""Scenariile Cursului 11, rulate pe sistemul existent, pe V1 și pe V2.

Utilizare: python scenarii.py > rezultate.txt
Nu are dependențe; ieșirea este aceeași la fiecare rulare. Zilele sunt numere
întregi: ziua 1 = 1 noiembrie, ziua 42 = 12 decembrie. Produsele scenariilor
sunt adăugate în ziua -60 (începutul lui septembrie), cu primul lor preț.
"""
import json
from pathlib import Path

import catalog
import v1
import v2

ADAUGAT = -60
AICI = Path(__file__).resolve().parent

# nume, primul preț, [(ziua, prețul nou)], zilele în care citim eticheta
SCENARII = [
    ('S1 (un singur preț)', 'Mouse M2', 120, [], [42]),
    ('S2 (scumpire)', 'Mouse M2', 300, [(20, 320)], [42]),
    ('S3 (reducere)', 'Tastatură K7', 500, [(42, 400)], [42]),
    ('S4 (scumpire, apoi reducere)', 'Tastatură K7', 400, [(31, 500), (42, 360)], [42]),
    ('S5 (trei prețuri)', 'Tastatură K7', 300, [(10, 400), (20, 450), (42, 360)], [42]),
    ('S7 (a doua zi): S3, citit în ziua 43', 'Tastatură K7', 500, [(42, 400)], [43]),
]


def existent(nume, pret, preturi, zile):
    catalog.produse.clear()
    catalog.adauga('p', nume, pret)
    for _, nou in preturi:
        catalog.stabileste_pretul('p', nou)
    return [catalog.eticheta('p') for _ in zile]


def petic(nume, pret, preturi, zile, urma=False):
    v1.produse.clear()
    v1.adauga('p', nume, pret)
    pasi = [dict(v1.produse['p'], ziua='adăugat')]
    for ziua, nou in preturi:
        v1.stabileste_pretul('p', nou, ziua)
        pasi.append(dict(v1.produse['p'], ziua=ziua))
    return pasi if urma else [v1.eticheta('p') for _ in zile]


def cu_istoric(nume, pret, preturi, zile):
    v2.nume.clear()
    v2.istoric.clear()
    v2.adauga('p', nume, pret, ADAUGAT)
    for ziua, nou in preturi:
        v2.stabileste_pretul('p', nou, ziua)
    return [v2.eticheta('p', ziua) for ziua in zile]


print('=== Etichetele de azi (produse.json, sistemul existent)')
catalog.produse.clear()
catalog.produse.update(json.loads((AICI / 'produse.json').read_text(encoding='utf-8')))
for cod in catalog.produse:
    print(f'{cod}:', catalog.eticheta(cod))

print()
print('=== Scenariile S1-S5 (eticheta din ziua 42) și S7 (eticheta din ziua 43)')
for nume_s, produs, pret, preturi, zile in SCENARII:
    print(f'--- {nume_s}: {pret} lei' + ''.join(f'; ziua {z}: {p} lei' for z, p in preturi))
    print('existent:', *existent(produs, pret, preturi, zile))
    print('V1:      ', *petic(produs, pret, preturi, zile))
    print('V2:      ', *cu_istoric(produs, pret, preturi, zile))

print()
print('=== V1 pe S5, câmpurile după fiecare preț nou')
for pas in petic('Tastatură K7', 300, [(10, 400), (20, 450), (42, 360)], [42], urma=True):
    print(f"ziua {pas['ziua']}: pret={pas['pret']}, pret_vechi={pas['pret_vechi']}, "
          f"pret_minim={pas['pret_minim']}, ziua_minim={pas['ziua_minim']}")
v2.nume.clear()
v2.istoric.clear()
v2.adauga('p', 'Tastatură K7', 300, ADAUGAT)
for ziua, nou in [(10, 400), (20, 450), (42, 360)]:
    v2.stabileste_pretul('p', nou, ziua)
fereastra = sorted({v2.pret_in('p', z) for z in range(12, 42)})
print('V2 pe S5: prețurile aplicate în zilele 12-41:', fereastra,
      '; preț de referință:', v2.pret_de_referinta('p', 42))

print()
print('=== S6 (preț programat, C2): 500 lei; în ziua 40 se stabilește 400 lei din ziua 56')
catalog.produse.clear()
catalog.adauga('p', 'Tastatură K7', 500)
catalog.stabileste_pretul('p', 400)
print('existent, ziua 42:', catalog.eticheta('p'))
v2.nume.clear()
v2.istoric.clear()
v2.adauga('p', 'Tastatură K7', 500, ADAUGAT)
v2.stabileste_pretul('p', 400, 56)
for ziua in (42, 55, 56):
    print(f'V2, ziua {ziua}:', v2.eticheta('p', ziua))

print()
print('=== Coșul: K7 și M2 din produse.json')
date = json.loads((AICI / 'produse.json').read_text(encoding='utf-8'))
catalog.produse.clear()
catalog.produse.update(date)
print('existent: total =', sum(catalog.produse[cod]['pret'] for cod in ['K7', 'M2']), 'lei')

print()
print('=== Migrarea lui K7 (pret 500, pret_vechi 400, fără zile), apoi 360 lei din ziua 42')
MIGRARI = [
    ('M1: numai prețul curent, din ziua migrării (40)', [(40, 500)]),
    ('M2: și prețul vechi, cu ziua 10 aleasă de noi', [(10, 400), (40, 500)]),
]
for nume_m, inregistrari in MIGRARI:
    v2.nume['K7'] = date['K7']['nume']
    v2.istoric['K7'] = list(inregistrari)
    v2.stabileste_pretul('K7', 360, 42)
    print('---', nume_m)
    print('referință necunoscută dacă fereastra nu este acoperită:', v2.eticheta('K7', 42))
    print('minimul din ce avem:                                 ', v2.eticheta('K7', 42, True))
print('--- Ce nu poate ști nicio migrare: dacă, de fapt, prețurile au fost')
print('    380 lei până în ziua 24, 400 lei din ziua 25, 500 lei din ziua 31')
v2.nume['K7'] = date['K7']['nume']
v2.istoric['K7'] = [(ADAUGAT, 380), (25, 400), (31, 500), (42, 360)]
print('istoricul adevărat ar da:', v2.eticheta('K7', 42))
