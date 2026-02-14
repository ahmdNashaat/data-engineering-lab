# dashboard/app.py

import streamlit as st
import psycopg2
import pandas as pd
import plotly.express as px

st.title("📊 لوحة تحكم المبيعات")

# الاتصال بقاعدة البيانات
conn = psycopg2.connect(...)

# المقاييس الرئيسية
query = "SELECT COUNT(*), SUM(amount) FROM orders WHERE DATE(timestamp) = CURRENT_DATE"
df = pd.read_sql(query, conn)

col1, col2 = st.columns(2)
col1.metric("الطلبات اليوم", df.iloc[0, 0])
col2.metric("الإيرادات اليوم", f"${df.iloc[0, 1]:,.2f}")

# رسم بياني
query = "SELECT DATE(timestamp) as date, SUM(amount) FROM orders GROUP BY date"
df = pd.read_sql(query, conn)

fig = px.line(df, x='date', y='sum', title='الإيرادات اليومية')
st.plotly_chart(fig)