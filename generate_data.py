import pandas as pd
import numpy as np

dates = pd.date_range(start="2015-01-01", end="2023-12-31")

temperature = 25 + 8*np.sin(np.linspace(0, 20, len(dates))) + np.random.normal(0, 2, len(dates))
rainfall = 50 + 40*np.sin(np.linspace(0, 15, len(dates))) + np.random.normal(0, 10, len(dates))
humidity = 60 + 20*np.sin(np.linspace(0, 10, len(dates))) + np.random.normal(0, 5, len(dates))

df = pd.DataFrame({
    "date": dates,
    "temperature": temperature,
    "rainfall": rainfall,
    "humidity": humidity
})

df.to_csv("data/climate_data.csv", index=False)

print("Dataset created successfully!")