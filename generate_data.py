import pandas as pd
import numpy as np

print("🔄 Generating training dataset...")

np.random.seed(42)
n_samples = 100

data = {
    'electricity_kwh': np.random.randint(50, 400, n_samples),
    'fuel_liters': np.random.randint(5, 70, n_samples),
    'distance_km': np.random.randint(50, 1000, n_samples),
    'meat_meal_week': np.random.randint(0, 8, n_samples),
    'flights_per_year': np.random.randint(0, 5, n_samples)
}

df = pd.DataFrame(data)

df['carbon_kg'] = (
    df['electricity_kwh'] * 0.5 +
    df['fuel_liters'] * 2.3 +
    df['distance_km'] * 0.2 +
    df['meat_meal_week'] * 10 +
    df['flights_per_year'] * 200 +
    np.random.randint(-50, 50, n_samples)
)

df.to_csv('data/carbon_data.csv', index=False)
print(f"✅ Dataset created: data/carbon_data.csv ({n_samples} samples)")
print(f"📊 Sample data:\n{df.head()}")
