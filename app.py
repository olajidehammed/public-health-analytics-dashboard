"""Streamlit interface for the fictional screening dashboard."""
from pathlib import Path
import pandas as pd
import streamlit as st
from analytics import read_records, filter_records, summarize, breakdown, REGIONS, SEXES, MONTHS

st.set_page_config(page_title='Public Health Analytics | Screening Demo', layout='wide')
st.title('Public Health Analytics Dashboard')
st.info('Synthetic data only. Illustrative screening threshold: SBP ≥140 or DBP ≥90 mmHg. Not a diagnosis, population estimate, or clinical decision tool.')
rows = read_records(Path(__file__).parent/'data/screenings.csv')
regions = st.sidebar.multiselect('Region', REGIONS, default=list(REGIONS))
sexes = st.sidebar.multiselect('Recorded sex', SEXES, default=list(SEXES))
ages = st.sidebar.slider('Age range', 18, 85, (18,85))
months = st.sidebar.select_slider('Month range', options=MONTHS, value=(MONTHS[0], MONTHS[-1]))
selected = filter_records(rows, regions, sexes, ages, tuple(m for m in MONTHS if months[0] <= m <= months[1]))
s = summarize(selected)
cols = st.columns(4)
cols[0].metric('Screening records', s['records']); cols[1].metric('Complete BP pairs', s['complete_bp']); cols[2].metric('Flagged among complete pairs', '—' if s['flagged_pct'] is None else f"{s['flagged_pct']:.1f}%"); cols[3].metric('Incomplete BP pairs', s['missing_bp'])
st.caption('Denominator for flagged percentage: records with both BP values. No survey weighting or inferential claims.')
if not selected: st.warning('No records match these filters.')
left, right = st.columns(2)
with left:
    st.subheader('Screening volume by month')
    st.line_chart(pd.DataFrame(breakdown(selected, 'month')).set_index('group')['records'])
with right:
    st.subheader('Flagged share by region (%)')
    st.bar_chart(pd.DataFrame(breakdown(selected, 'region')).set_index('group')['flagged_pct'])
dim = st.selectbox('Breakdown', ['age_group','sex','region','month'])
st.dataframe(pd.DataFrame(breakdown(selected,dim)), hide_index=True, use_container_width=True)
st.download_button('Download filtered synthetic records', pd.DataFrame(selected, columns=['record_id','month','region','sex','age','sbp','dbp']).to_csv(index=False), 'filtered_screenings.csv', 'text/csv')
