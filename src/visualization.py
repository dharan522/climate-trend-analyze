import matplotlib.pyplot as plt

def plot_trends(df):
    plt.figure(figsize=(10,5))
    plt.plot(df['date'], df['temperature'])
    plt.title("Temperature Over Time")
    plt.savefig("outputs/plots/temp_trend.png")