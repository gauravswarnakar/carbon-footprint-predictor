import pandas as pd
import pickle
import os
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score, mean_squared_error

print("=" * 60)
print("🌍 CARBON FOOTPRINT PREDICTOR - MODEL TRAINING")
print("=" * 60)

if not os.path.exists('data/carbon_data.csv'):
    print("❌ Error: data/carbon_data.csv not found!")
    print("Run: python generate_data.py")
    exit()

print("\n🔄 Loading dataset...")
data = pd.read_csv('data/carbon_data.csv')
print(f"✅ Loaded {len(data)} samples")

X = data[['electricity_kwh', 'fuel_liters', 'distance_km', 'meat_meal_week', 'flights_per_year']]
y = data['carbon_kg']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print(f"\n📂 Train: {len(X_train)}, Test: {len(X_test)}")

print("\n🧠 Training Random Forest model...")
model = RandomForestRegressor(n_estimators=100, max_depth=10, random_state=42, n_jobs=-1)
model.fit(X_train, y_train)
print("✅ Training completed!")

y_pred = model.predict(X_test)
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print(f"\n📊 Model Evaluation:")
print(f"   MAE: {mae:.2f} kg CO₂")
print(f"   R² Score: {r2:.3f}")

os.makedirs('model', exist_ok=True)
with open('model/carbon_model.pkl', 'wb') as f:
    pickle.dump(model, f)

print(f"\n💾 Model saved: model/carbon_model.pkl")
print("=" * 60)
print("✅ SUCCESS! Run: streamlit run app.py")
print("=" * 60)
