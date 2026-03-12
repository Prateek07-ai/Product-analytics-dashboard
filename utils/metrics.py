import pandas as pd


# Daily Active Users
def calculate_dau(df):

    df['timestamp'] = pd.to_datetime(df['timestamp'])
    df['date'] = df['timestamp'].dt.date

    dau = df.groupby('date')['user_id'].nunique().reset_index()

    dau.columns = ['date','active_users']

    return dau


# Feature Usage
def feature_usage(df):

    usage = df['feature'].value_counts().reset_index()

    usage.columns = ['feature','count']

    return usage


# Funnel Analysis
def funnel_analysis(df):

    funnel = df['event'].value_counts().reset_index()

    funnel.columns = ['event','count']

    return funnel


# Total Users
def total_users(df):

    return df['user_id'].nunique()


# Total Events
def total_events(df):

    return len(df)