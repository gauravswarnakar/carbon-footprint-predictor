import streamlit as st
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
    st.info("🌍 Global Average\n4 tons/year")
    st.success("🎯 Paris Target\n2 tons/year")
    if predict_button:
        trees = int(annual / 22)
        st.success(f"🌳 Trees needed: {trees}")

st.markdown("---")
st.markdown("Built with ❤️ using Streamlit & ML | 🌱 Go Green!")
