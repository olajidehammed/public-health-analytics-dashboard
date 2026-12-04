"""Pure-Python analytics for a fictional screening programme."""
import csv
from pathlib import Path
from statistics import mean

REGIONS = ('Central', 'East', 'North', 'West')
SEXES = ('Female', 'Male')
MONTHS = tuple(f'2025-{i:02d}' for i in range(1, 13))
AGE_GROUPS = ('18–39', '40–59', '60+')

def read_records(path):
    with Path(path).open(newline='', encoding='utf-8') as f:
        rows = []
        for r in csv.DictReader(f):
            rows.append({**r, 'age': int(r['age']), 'sbp': int(r['sbp']) if r['sbp'] else None,
                         'dbp': int(r['dbp']) if r['dbp'] else None})
        return rows

def filter_records(rows, regions=REGIONS, sexes=SEXES, ages=(18, 85), months=MONTHS):
    return [r for r in rows if r['region'] in regions and r['sex'] in sexes
            and ages[0] <= r['age'] <= ages[1] and r['month'] in months]

def valid_bp(r):
    return r['sbp'] is not None and r['dbp'] is not None

def elevated(r):
    return valid_bp(r) and (r['sbp'] >= 140 or r['dbp'] >= 90)

def summarize(rows):
    valid = [r for r in rows if valid_bp(r)]
    n = len(valid)
    flagged = sum(elevated(r) for r in valid)
    return {'records': len(rows), 'complete_bp': n, 'missing_bp': len(rows)-n,
            'flagged': flagged, 'flagged_pct': 100*flagged/n if n else None,
            'mean_sbp': mean(r['sbp'] for r in valid) if n else None}

def age_group(age):
    return AGE_GROUPS[0] if age < 40 else AGE_GROUPS[1] if age < 60 else AGE_GROUPS[2]

def breakdown(rows, dimension):
    groups = {'region': REGIONS, 'sex': SEXES, 'month': MONTHS, 'age_group': AGE_GROUPS}
    if dimension not in groups:
        raise ValueError('Unknown grouping dimension')
    return [{'group': g, **summarize([r for r in rows if (age_group(r['age']) if dimension == 'age_group' else r[dimension]) == g])} for g in groups[dimension]]
