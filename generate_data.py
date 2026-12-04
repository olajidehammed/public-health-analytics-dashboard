"""Generate reproducible fictional screening records; not a population model."""
import csv
import random
from pathlib import Path
from analytics import REGIONS, SEXES, MONTHS

def generate(n=1200, seed=20261204):
    rng = random.Random(seed)
    for i in range(n):
        age = rng.randint(18, 85)
        region = rng.choice(REGIONS)
        sex = rng.choice(SEXES)
        month = rng.choice(MONTHS)
        sbp = round(max(85, min(210, rng.gauss(111 + .38*(age-18) + REGIONS.index(region)*2, 13))))
        dbp = round(max(45, min(125, rng.gauss(70 + .13*(age-18), 9))))
        if rng.random() < .065:
            sbp = None
        if rng.random() < .04:
            dbp = None
        yield {'record_id':f'S{i+1:04}', 'month':month,'region':region,'sex':sex,'age':age,'sbp':sbp,'dbp':dbp}

def main():
    path = Path(__file__).parent/'data/screenings.csv'
    path.parent.mkdir(exist_ok=True)
    with path.open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f,fieldnames=['record_id','month','region','sex','age','sbp','dbp']); w.writeheader(); w.writerows(generate())
if __name__ == '__main__': main()
