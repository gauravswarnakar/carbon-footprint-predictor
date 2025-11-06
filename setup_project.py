import os
import subprocess
import sys

def create_file(filename, content):
    """Create a file with given content"""
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"✅ Created: {filename}")

def create_folders():
    """Create necessary folders"""
    folders = ['data', 'model']
    for folder in folders:
        os.makedirs(folder, exist_ok=True)
        print(f"📁 Created folder: {folder}")

def main():
    print("=" * 60)
    print("🌍 CARBON FOOTPRINT PREDICTOR - PROJECT SETUP")
    print("=" * 60)
    
    # Create folders
    print("\n📁 Creating project structure...")
    create_folders()
    
    # Generate data file
    print("\n📝 Creating generate_data.py...")
    generate_data_code = '''import pandas as pd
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
print(f"📊 Sample data:\\n{df.head()}")
'''
    create_file('generate_data.py', generate_data_code)
    
    # Train model file
    print("\n📝 Creating train_model.py...")
    train_model_code = '''import pandas as pd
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

print("\\n🔄 Loading dataset...")
data = pd.read_csv('data/carbon_data.csv')
print(f"✅ Loaded {len(data)} samples")

X = data[['electricity_kwh', 'fuel_liters', 'distance_km', 'meat_meal_week', 'flights_per_year']]
y = data['carbon_kg']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print(f"\\n📂 Train: {len(X_train)}, Test: {len(X_test)}")

print("\\n🧠 Training Random Forest model...")
model = RandomForestRegressor(n_estimators=100, max_depth=10, random_state=42, n_jobs=-1)
model.fit(X_train, y_train)
print("✅ Training completed!")

y_pred = model.predict(X_test)
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print(f"\\n📊 Model Evaluation:")
print(f"   MAE: {mae:.2f} kg CO₂")
print(f"   R² Score: {r2:.3f}")

os.makedirs('model', exist_ok=True)
with open('model/carbon_model.pkl', 'wb') as f:
    pickle.dump(model, f)

print(f"\\n💾 Model saved: model/carbon_model.pkl")
print("=" * 60)
print("✅ SUCCESS! Run: streamlit run app.py")
print("=" * 60)
'''
    create_file('train_model.py', train_model_code)
    
    # Streamlit app file
    print("\n📝 Creating app.py...")
    app_code = '''import streamlit as st
import pandas as pd
import pickle
import plotly.graph_objects as go
import os

if not os.path.exists('model/carbon_model.pkl'):
    st.error("❌ Model not found! Please run: python train_model.py")
    st.stop()

@st.cache_resource
def load_model():
    with open('model/carbon_model.pkl', 'rb') as f:
        return pickle.load(f)

model = load_model()

st.set_page_config(page_title="🌍 Carbon Footprint Predictor", page_icon="🌱", layout="wide")

st.title("🌍 AI-Based Carbon Footprint Predictor")
st.markdown("### Predict your carbon emissions using AI 🤖")
st.markdown("---")

st.sidebar.header("📝 Enter Your Lifestyle Data")

electricity = st.sidebar.slider("⚡ Electricity (kWh/month)", 0, 1000, 150, 10)
fuel = st.sidebar.slider("⛽ Fuel (liters/month)", 0, 200, 20, 5)
distance = st.sidebar.slider("🚗 Distance (km/month)", 0, 5000, 250, 50)
meat_meals = st.sidebar.slider("🍖 Meat Meals/Week", 0, 21, 3, 1)
flights = st.sidebar.slider("✈️ Flights/Year", 0, 50, 1, 1)

predict_button = st.sidebar.button("🔮 Calculate Footprint", type="primary")

col1, col2 = st.columns([2, 1])

with col1:
    if predict_button:
        user_data = pd.DataFrame([{
            'electricity_kwh': electricity,
            'fuel_liters': fuel,
            'distance_km': distance,
            'meat_meal_week': meat_meals,
            'flights_per_year': flights
        }])
        
        prediction = model.predict(user_data)[0]
        annual = prediction * 12
        
        st.success("### 🎯 Your Carbon Footprint")
        col_a, col_b = st.columns(2)
        with col_a:
            st.metric("Monthly", f"{prediction:.1f} kg CO₂")
        with col_b:
            st.metric("Annual", f"{annual/1000:.2f} tons CO₂")
        
        breakdown = {
            'Electricity': electricity * 0.5,
            'Fuel': fuel * 2.3,
            'Travel': distance * 0.2,
            'Food': meat_meals * 43.3,
            'Flights': flights * 16.67
        }
        
        fig = go.Figure(data=[go.Pie(
            labels=list(breakdown.keys()),
            values=list(breakdown.values()),
            hole=0.4,
            marker=dict(colors=['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8'])
        )])
        fig.update_layout(title="📊 Emission Breakdown")
        st.plotly_chart(fig, use_container_width=True)
        
        st.subheader("💡 AI Recommendations")
        if electricity > 200:
            st.warning("⚡ High electricity! Use LED bulbs and reduce AC.")
        if fuel > 30:
            st.warning("⛽ High fuel! Try carpooling or EV.")
        if meat_meals > 5:
            st.warning("🍖 High meat consumption! Try plant-based meals.")
    else:
        st.info("👈 Enter data and click Calculate")

with col2:
    st.markdown("### 📚 Climate Facts")
    st.info("🌍 Global Average\\n4 tons/year")
    st.success("🎯 Paris Target\\n2 tons/year")
    if predict_button:
        trees = int(annual / 22)
        st.success(f"🌳 Trees needed: {trees}")

st.markdown("---")
st.markdown("Built with ❤️ using Streamlit & ML | 🌱 Go Green!")
'''
    create_file('app.py', app_code)
    
    # Requirements file
    print("\n📝 Creating requirements.txt...")
    requirements = '''streamlit==1.32.0
pandas==2.1.0
scikit-learn==1.3.0
plotly==5.18.0
numpy==1.24.3
'''
    create_file('requirements.txt', requirements)
    
    # .gitignore
    print("\n📝 Creating .gitignore...")
    gitignore = '''venv/
__pycache__/
*.pyc
model/*.pkl
.DS_Store
'''
    create_file('.gitignore', gitignore)
    
    print("\n" + "=" * 60)
    print("✅ PROJECT SETUP COMPLETE!")
    print("=" * 60)
    print("\n📋 Next Steps:")
    print("1. pip install -r requirements.txt")
    print("2. python generate_data.py")
    print("3. python train_model.py")
    print("4. streamlit run app.py")
    print("=" * 60)

if __name__ == "__main__":
    main()