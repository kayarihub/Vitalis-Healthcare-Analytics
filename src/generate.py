import csv, random
from pathlib import Path
from datetime import date, timedelta
def generate():
    r=random.Random(42)
    path=Path(__file__).resolve().parents[1]/'data'/'encounters.csv'
    path.parent.mkdir(exist_ok=True)
    departments={'Cardiology':12000,'Orthopedics':10000,'Oncology':9500,'Emergency':4500,'General medicine':3500}
    with path.open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['encounter_id','admission_date','department','stay_days','cost','billed','denied','readmitted_30d'])
        for i in range(10000):
            d=r.choice(list(departments))
            day=date(2025,1,1)+timedelta(days=r.randrange(365))
            stay=r.randint(1,8)
            cost=round(departments[d]*r.uniform(.65,1.35)+stay*250,2)
            w.writerow([i+1,day,d,stay,cost,round(cost*r.uniform(1.1,1.6),2),int(r.random()<.072),int(r.random()<(.16 if d=='Cardiology' else .11))])
    return path
if __name__=='__main__':
    print(generate())
