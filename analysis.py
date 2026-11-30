import csv, random, sqlite3
from pathlib import Path
from statistics import mean
ROOT=Path(__file__).resolve().parent
random.seed(42)
markets=[("Atlanta",18500),("Chicago",21000),("Houston",18000),("Washington",20000),("Miami",19600)]
rows=[]
for market,capacity in markets:
    for game in range(1,42):
        weekend=int(game%3==0)
        premium=int(game%5==0)
        price=round(45+15*weekend+25*premium+random.uniform(-8,8),2)
        attendance=min(capacity,round(capacity*(.72+.09*weekend+.10*premium+random.uniform(-.06,.06))))
        rows.append((market,game,capacity,weekend,premium,price,attendance,round(price*attendance,2)))
fields="market game capacity weekend premium price attendance revenue".split()
(ROOT/"data").mkdir(exist_ok=True)
with (ROOT/"data/games.csv").open("w",newline="") as f:
    w=csv.writer(f);w.writerow(fields);w.writerows(rows)
with sqlite3.connect(ROOT/"sports.db") as db:
    db.execute("DROP TABLE IF EXISTS games")
    db.execute("CREATE TABLE games(market TEXT,game INTEGER,capacity INTEGER,weekend INTEGER,premium INTEGER,price REAL,attendance INTEGER,revenue REAL)")
    db.executemany("INSERT INTO games VALUES(?,?,?,?,?,?,?,?)",rows)
    for q in (ROOT/"queries.sql").read_text().split(";"):
        if q.strip(): print(db.execute(q).fetchall())
print("Synthetic games:",len(rows))
