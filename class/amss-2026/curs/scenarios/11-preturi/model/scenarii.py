"""Scenariile Cursului 11, rulate pe sistemul existent, pe V1 și pe V2.

Utilizare: python scenarii.py > rezultate.txt
Nu are dependențe; ieșirea este aceeași la fiecare rulare. Zilele sunt numere
întregi: ziua 1 = 1 noiembrie, ziua 42 = 12 decembrie. Produsele scenariilor
sunt adăugate în ziua -60 (începutul lui septembrie), cu primul lor preț.
"""
import json
from pathlib import Path

import catalog
import cos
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


def modificare_locala(nume, pret, preturi, zile, urma=False):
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
    print('V1:      ', *modificare_locala(produs, pret, preturi, zile))
    print('V2:      ', *cu_istoric(produs, pret, preturi, zile))

print()
print('=== V1 pe S5, câmpurile după fiecare preț nou')
for pas in modificare_locala('Tastatură K7', 300, [(10, 400), (20, 450), (42, 360)], [42], urma=True):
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
coduri = ['K7', 'M2']
print('S8 (coș actualizat), ziua 40:')
v2.nume.clear()
v2.istoric.clear()
for cod in coduri:
    v2.adauga(cod, date[cod]['nume'], date[cod]['pret'], 40)
total_existent = cos.total(coduri)
total_v2 = sum(v2.pret_curent(cod, 40) for cod in coduri)
assert total_existent == total_v2 == 620
print('existent:', total_existent, 'lei; V2:', total_v2, 'lei')
catalog.stabileste_pretul('K7', 360)
v2.stabileste_pretul('K7', 360, 42)
total_existent = cos.total(coduri)
total_v2 = sum(v2.pret_curent(cod, 42) for cod in coduri)
assert total_existent == total_v2 == 480
print('S8 (coș actualizat), ziua 42:')
print('existent:', total_existent, 'lei; V2:', total_v2, 'lei')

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

print()
print('=== Prețul de referință după migrarea M1 (istoricul începe în ziua 40)')
for cod in ['K7', 'M2', 'V5']:
    v2.nume[cod] = date[cod]['nume']
    v2.istoric[cod] = [(40, date[cod]['pret'])]
v2.stabileste_pretul('K7', 360, 42)
v2.stabileste_pretul('M2', 100, 70)
print('K7, 360 lei din ziua 42; ziua 42:', v2.eticheta('K7', 42))
print('K7, ziua 75 (fereastra 12-41 rămâne neacoperită):', v2.eticheta('K7', 75))
print('V5, fără preț nou; ziua 42:', v2.eticheta('V5', 42))
print('M2, 100 lei din ziua 70 (fereastra 40-69); ziua 70:', v2.eticheta('M2', 70))
print('M2, minimul din ce avem, 100 lei din ziua 70:', v2.eticheta('M2', 70, True))
assert v2.eticheta('K7', 42) == 'Tastatură K7: 360 lei'
assert v2.eticheta('V5', 42) == 'Placă video V5: 2400 lei'
assert v2.eticheta('M2', 70) == 'Mouse M2: 100 lei (redus de la 120 lei, -17%)'

# Verificări ale rezultatelor din enunț și ale limitelor temporale discutate.
# Păstrăm V1 greșită: ea este contraexemplul didactic, nu soluția de reparat.
ASTEPTATE = [
    'Mouse M2: 120 lei',
    'Mouse M2: 320 lei',
    'Tastatură K7: 400 lei (redus de la 500 lei, -20%)',
    'Tastatură K7: 360 lei (redus de la 400 lei, -10%)',
    'Tastatură K7: 360 lei (redus de la 400 lei, -10%)',
    'Tastatură K7: 400 lei (redus de la 500 lei, -20%)',
]
for scenariu, asteptata in zip(SCENARII, ASTEPTATE):
    nume_s, produs, pret, preturi, zile = scenariu
    assert cu_istoric(produs, pret, preturi, zile) == [asteptata], nume_s
    if nume_s.startswith(('S1 ', 'S2 ', 'S3 ', 'S7 ')):
        assert existent(produs, pret, preturi, zile) == [asteptata], nume_s

# Minimul din ultima zi exclusă nu contează; cel aplicat în prima zi inclusă contează.
for ziua_scumpirii, referinta in [(12, 400), (13, 300)]:
    v2.adauga('limita', 'Produs', 300, ADAUGAT)
    v2.stabileste_pretul('limita', 400, ziua_scumpirii)
    v2.stabileste_pretul('limita', 360, 42)
    assert v2.pret_de_referinta('limita', 42) == referinta
    assert v2.pret_de_referinta('limita', 43) == referinta

# Așteptarea nu completează trecutul; un preț nou poate avea fereastră completă.
v2.adauga('migrat', 'Produs', 500, 40)
v2.stabileste_pretul('migrat', 360, 42)
assert v2.pret_de_referinta('migrat', 70) is None
v2.stabileste_pretul('migrat', 350, 70)
assert v2.pret_de_referinta('migrat', 70) == 360
print()
print('Verificări: S1–S5, S7, S8, limitele ferestrei și istoricul incomplet — OK.')
