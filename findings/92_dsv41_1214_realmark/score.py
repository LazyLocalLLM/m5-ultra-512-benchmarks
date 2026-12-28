"""Recompute the tables of finding 92 from repeats.csv. Python 3, no packages.   python3 score.py
Score = 1000 x asinh(words a second / 10) / asinh(1). The overall score is the geometric mean of 1, 2 and 4 agents."""
import csv, math, os
rows = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'repeats.csv'), encoding='utf-8')))
GROUPS = [['ciru_swarm'], ['botdev'], ['sioq'], ['mlxs'], ['tf150'], ['omlx', 'omlx_b'], ['omlx'], ['omlx_b'], ['tf']]


def score(picked):
    speed = sum(float(r['words']) for r in picked) / sum(float(r['seconds']) for r in picked)
    return 1000 * math.asinh(speed / 10) / math.asinh(1)


for label, only_kept in (('All went well', True), ('Every repeat', False)):
    print('\n%-20s %9s %9s %9s %9s  repeats used' % (label, 'overall', '1 agent', '2 agents', '4 agents'))
    for group in GROUPS:
        cells = [[r for r in rows if r['run'] in group and r['agents'] == n and (r['kept'] == '1' or not only_kept)] for n in ('1', '2', '4')]
        s = [score(c) for c in cells]
        print('%-20s %9.1f %9.1f %9.1f %9.1f  %d' % ('+'.join(group), (s[0] * s[1] * s[2]) ** (1 / 3), s[0], s[1], s[2], sum(map(len, cells))))
