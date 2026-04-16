import matplotlib.pyplot as plt

def perform_eda(df):
    print(df.describe())

    df['temperature'].hist()
    plt.title("Temperature Distribution")
    plt.savefig("outputs/plots/temp_dist.png")