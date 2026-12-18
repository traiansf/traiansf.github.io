"""Minidosarul „Secret Santa pe Discord” (Laboratorul 6): ce trageri respectă cerințele.

Utilizare: python tragere.py > rezultate.txt
Nu are dependențe; ieșirea este aceeași la fiecare rulare (generatorul de numere
aleatoare pornește de la o valoare fixă).

O tragere dă fiecărui participant un destinatar. Programul numără, prin
enumerarea tuturor permutărilor, tragerile care respectă R2 (un cadou), R3 (nu
sieși) și R4 (excluderi), și rulează decizia D1 a dosarului: botul amestecă
lista și, dacă rezultatul încalcă R3 sau R4, o amestecă din nou.
"""
import itertools
import random

CEI_CINCI = ['Irina', 'Matei', 'Oana', 'Radu', 'Sara']
CEI_TREI = ['Irina', 'Oana', 'Sara']
EXCLUDERE = [('Irina', 'Oana')]
# perechile de anul trecut, cum și le amintesc participanții: cine cui a dăruit
ANUL_TRECUT = [('Irina', 'Matei'), ('Matei', 'Oana'), ('Oana', 'Radu'),
               ('Radu', 'Sara'), ('Sara', 'Irina')]
LIMITA = 100_000  # D1 nu are limită; modelul se oprește aici, ca să poată raporta


def respecta(tragere, excluderi=(), interzise=()):
    """R3, R4 și perechile orientate interzise; R2 este respectată de orice permutare."""
    for cine, cui in tragere.items():
        if cine == cui:
            return False
        if (cine, cui) in excluderi or (cui, cine) in excluderi:
            return False
        if (cine, cui) in interzise:
            return False
    return True


def trageri_valide(participanti, excluderi=(), interzise=()):
    valide = []
    for permutare in itertools.permutations(participanti):
        tragere = dict(zip(participanti, permutare))
        if respecta(tragere, excluderi, interzise):
            valide.append(tragere)
    return valide


def d1(participanti, excluderi, generator):
    """Decizia D1: amestecă lista până când rezultatul respectă R3 și R4."""
    for amestecari in range(1, LIMITA + 1):
        amestecata = list(participanti)
        generator.shuffle(amestecata)
        tragere = dict(zip(participanti, amestecata))
        if respecta(tragere, excluderi):
            return tragere, amestecari
    return None, LIMITA


def arata(tragere):
    return ', '.join(f'{cine} → {cui}' for cine, cui in tragere.items())


def numara(titlu, participanti, excluderi=(), interzise=(), reguli='R2–R4'):
    valide = trageri_valide(participanti, excluderi, interzise)
    total = len(list(itertools.permutations(participanti)))
    print(f'{titlu}: {len(valide)} din {total} permutări respectă {reguli}')
    return valide


print('=== Câte trageri respectă R2 (un cadou), R3 (nu sieși) și R4 (excluderi)')
numara('trei participanți, fără excluderi', CEI_TREI)
numara('trei participanți, excluderea (Irina, Oana)', CEI_TREI, EXCLUDERE)
numara('cinci participanți, fără excluderi', CEI_CINCI)
numara('cinci participanți, excluderea (Irina, Oana)', CEI_CINCI, EXCLUDERE)

print()
print('=== V2 (o mie de trageri): D1 cu cei cinci și excluderea (Irina, Oana)')
generator = random.Random(2026)
incalcari = 0
amestecari = []
for _ in range(1000):
    tragere, cate = d1(CEI_CINCI, EXCLUDERE, generator)
    amestecari.append(cate)
    if tragere is None or not respecta(tragere, EXCLUDERE):
        incalcari += 1
print(f'trageri: 1000; încălcări ale lui R3 sau R4: {incalcari}')
print(f'amestecări pentru o tragere: în medie {sum(amestecari) / 1000:.1f}, cel mult {max(amestecari)}')

print()
print('=== S1 (trei participanți, o excludere): D1 cu Irina, Oana, Sara și excluderea (Irina, Oana)')
for cine in CEI_TREI:
    permise = [cui for cui in CEI_TREI if respecta({cine: cui}, EXCLUDERE)]
    print(f'{cine} poate dărui: {", ".join(permise)}')
tragere, cate = d1(CEI_TREI, EXCLUDERE, random.Random(2026))
if tragere is None:
    print(f'D1: nicio tragere după {cate} de amestecări; modelul se oprește, botul nu')
else:
    print('D1:', arata(tragere))

print()
print('=== S2 (organizatoarea): ce conține foaia de calcul după D3')
tragere, _ = d1(CEI_CINCI, EXCLUDERE, random.Random(2026))
print('foaia organizatoarei:', arata(tragere))
print('organizatoarea poate citi toate cele', len(tragere), 'perechi')

print()
print('=== C1 (anul trecut): nimeni nu are același destinatar ca anul trecut')
print('anul trecut, din amintirile participanților:',
      ', '.join(f'{cine} → {cui}' for cine, cui in ANUL_TRECUT))
numara('C1 ca o condiție proprie (este interzis numai destinatarul de anul trecut), fără excluderi',
       CEI_CINCI, (), ANUL_TRECUT, 'R2, R3 și C1')
valide = numara('C1 ca o condiție proprie, cu excluderea (Irina, Oana)',
                CEI_CINCI, EXCLUDERE, ANUL_TRECUT, 'R2–R4 și C1')
print('   de exemplu:', arata(valide[0]))
numara('modificare locală: perechile de anul trecut ca excluderi R4, fără excluderea (Irina, Oana)',
       CEI_CINCI, ANUL_TRECUT)
numara('modificare locală: perechile de anul trecut ca excluderi R4, cu excluderea (Irina, Oana)',
       CEI_CINCI, EXCLUDERE + ANUL_TRECUT)
print('cu modificarea locală, cui mai poate dărui fiecare:')
for cine in CEI_CINCI:
    permise = [cui for cui in CEI_CINCI if respecta({cine: cui}, EXCLUDERE + ANUL_TRECUT)]
    print(f'   {cine}: {", ".join(permise)}')
tragere, cate = d1(CEI_CINCI, EXCLUDERE + ANUL_TRECUT, random.Random(2026))
if tragere is None:
    print(f'D1 cu modificarea locală: nicio tragere după {cate} de amestecări; modelul se oprește, botul nu')
else:
    print('D1 cu modificarea locală:', arata(tragere))
