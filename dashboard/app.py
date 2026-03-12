import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📊 Startup Product Analytics Dashboard")

df = pd.read_csv("data/user_events.csv")

# KPIs
total_users = df['user_id'].nunique()
total_events = len(df)

col1,col2 = st.columns(2)

col1.metric("Total Users",total_users)
col2.metric("Total Events",total_events)

# Feature Usage
st.subheader("Feature Usage")

feature_usage = df['feature'].value_counts().reset_index()
feature_usage.columns = ['feature','count']

fig1 = px.bar(feature_usage,x='feature',y='count',color='feature')

st.plotly_chart(fig1)

# Funnel
st.subheader("User Funnel")

funnel = df['event'].value_counts().reset_index()
funnel.columns = ['event','count']

fig2 = px.funnel(funnel,x='count',y='event')

st.plotly_chart(fig2)

# Daily Active Users
st.subheader("Daily Active Users")

df['timestamp'] = pd.to_datetime(df['timestamp'])
df['date'] = df['timestamp'].dt.date

dau = df.groupby('date')['user_id'].nunique().reset_index()

fig3 = px.line(dau,x='date',y='user_id')

st.plotly_chart(fig3)