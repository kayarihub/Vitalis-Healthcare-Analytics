import sys
from pathlib import Path
import pandas as pd
import streamlit as st
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'src'))
from generate import generate
st.set_page_config(page_title='Vitalis | Healthcare Intelligence',layout='wide')
st.title('VITALIS | Healthcare Intelligence')
st.caption('Synthetic hospital operations • 2025 • Portfolio demonstration')
@st.cache_data
def load():
    return pd.read_csv(generate(),parse_dates=['admission_date'])
df=load()
selected=st.sidebar.multiselect('Department',sorted(df.department.unique()),default=sorted(df.department.unique()))
df=df[df.department.isin(selected)].copy()
if df.empty:
    st.warning('Select at least one department.')
    st.stop()
a,b,c=st.columns(3)
a.metric('Encounters',f'{len(df):,}')
b.metric('30-day readmission flag rate',f'{df.readmitted_30d.mean():.1%}')
c.metric('Average treatment cost',f'${df.cost.mean():,.0f}')
a,b,c=st.columns(3)
a.metric('Average stay',f'{df.stay_days.mean():.1f} days')
b.metric('Claims denial rate',f'{df.denied.mean():.1%}')
c.metric('Modeled margin',f'${df.loc[df.denied==0,"billed"].sum()-df.cost.sum():,.0f}')
st.subheader('Average cost by department')
st.bar_chart(df.groupby('department').cost.mean())
st.subheader('Monthly readmission flag rate (%)')
st.line_chart(df.groupby(df.admission_date.dt.to_period('M').astype(str)).readmitted_30d.mean()*100)
st.subheader('Department performance')
st.dataframe(df.groupby('department').agg(encounters=('encounter_id','count'),average_cost=('cost','mean'),readmission_rate=('readmitted_30d','mean'),denial_rate=('denied','mean')))
st.download_button('Download filtered data',df.to_csv(index=False),'vitalis.csv')
