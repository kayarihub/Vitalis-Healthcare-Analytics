import sqlite3
import pandas as pd
from pathlib import Path
from generate import generate
def main():
    root=Path(__file__).resolve().parents[1]
    df=pd.read_csv(generate())
    assert len(df)==10000 and df.encounter_id.is_unique
    assert not df.isna().any().any()
    assert (df.cost>0).all() and (df.stay_days>0).all()
    assert df.denied.isin([0,1]).all() and df.readmitted_30d.isin([0,1]).all()
    with sqlite3.connect(root/'data'/'vitalis.db') as con:
        df.to_sql('encounters',con,if_exists='replace',index=False)
        result=pd.read_sql_query((root/'sql'/'kpis.sql').read_text(),con)
    result.to_csv(root/'reports'/'department_kpis.csv',index=False)
    print(result.to_string(index=False))
if __name__=='__main__':
    main()
