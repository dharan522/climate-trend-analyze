def analyze_trend(df):
    yearly = df.groupby('year')['temperature'].mean()
    print("Yearly Temperature Trend:\n", yearly)