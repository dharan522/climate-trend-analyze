import pandas as pd

def preprocess(df):
    df['date'] = pd.to_datetime(df['date'])
    df.sort_values('date', inplace=True)

    df['year'] = df['date'].dt.year
    df['month'] = df['date'].dt.month

    return df


def detect_anomalies(df):
    mean = df['temperature'].mean()
    std = df['temperature'].std()

    df['anomaly'] = ((df['temperature'] > mean + 2*std) |
                     (df['temperature'] < mean - 2*std))

    return df