# 🌍 AI-Based Carbon Footprint Predictor

An intelligent web application that predicts your carbon emissions based on lifestyle choices using Machine Learning.

## 🎯 Features

- ✅ AI-powered carbon footprint prediction
- ✅ Interactive web dashboard
- ✅ Personalized eco-friendly recommendations
- ✅ Visual emission breakdown
- ✅ Tree offset calculator
- ✅ Global comparison metrics

## 🛠️ Tech Stack

- **Python 3.8+**
- **Streamlit** - Web framework
- **Scikit-learn** - Machine learning
- **Plotly** - Data visualization
- **Pandas** - Data processing

## 📦 Installation & Setup

### 1. Clone/Download the project
```bash
cd carbon-footprint-predictor
```

### 2. Create virtual environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Generate training data
```bash
python generate_data.py
```

### 5. Train the AI model
```bash
python train_model.py
```

### 6. Run the web app
```bash
streamlit run app.py
```

The app will open at: `http://localhost:8501`

## 📊 Usage

1. Enter your monthly lifestyle data in the sidebar
2. Click "🔮 Calculate Footprint"
3. View your carbon emissions and personalized tips
4. Take action to reduce your environmental impact!

## 🌱 Project Structure
```
carbon-footprint-predictor/
├── venv/                   # Virtual environment
├── data/
│   └── carbon_data.csv     # Training dataset
├── model/
│   └── carbon_model.pkl    # Trained ML model
├── app.py                  # Main Streamlit app
├── train_model.py          # Model training script
├── generate_data.py        # Dataset generator
├── requirements.txt        # Dependencies
└── README.md              # Documentation
```

## 🤝 Contributing

Feel free to fork this project and submit pull requests!

## 📄 License

MIT License - Feel free to use for learning and personal projects.

## 🌍 Make a Difference

Every small action counts. Start reducing your carbon footprint today! 🌱