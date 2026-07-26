import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
import pickle
import os

# Mapping for interests and careers
INTEREST_MAP = {
    "Technology": 0,
    "Business": 1,
    "Public Service": 2,
    "Healthcare": 3,
    "Art": 4
}

CAREER_MAP = {
    0: "Data Science",
    1: "Software Engineering",
    2: "Civil Services",
    3: "Digital Marketing",
    4: "Design & UX",
    5: "Healthcare Professional"
}

def generate_dummy_data(n=1000):
    """Generates a high-quality synthetic dataset with weighted rules for career prediction."""
    data = []
    for _ in range(n):
        math = np.random.randint(40, 100)
        sci = np.random.randint(40, 100)
        logical = np.random.randint(1, 11)
        creative = np.random.randint(1, 11)
        verbal = np.random.randint(1, 11)
        
        # Interest Mapping
        interest_key = np.random.choice(list(INTEREST_MAP.keys()))
        interest_val = INTEREST_MAP[interest_key]
        
        # Complex Logic for 'Realistic' Training Data
        # Weights: Math (0.4), Logical (0.4), Interest (0.2)
        tech_score = (math * 0.4) + (logical * 4)
        art_score = (creative * 6) + (verbal * 4)
        business_score = (verbal * 5) + (math * 3) + (logical * 2)
        
        if interest_key == "Technology":
            if tech_score > 75: career = 0 # Data Science
            else: career = 1 # Software Engineering
        elif interest_key == "Art":
            career = 4 # Design & UX
        elif interest_key == "Healthcare":
            if sci > 80: career = 5 # Healthcare
            else: career = 1 # Soft Eng (Bio-tech path)
        elif interest_key == "Public Service":
            career = 2 # Civil Services
        elif interest_key == "Business":
            career = 3 # Digital Marketing
        else:
            career = np.random.randint(0, 6)
            
        data.append([math, sci, logical, creative, interest_val, career])
        
    return pd.DataFrame(data, columns=['math', 'sci', 'logical', 'creative', 'interest', 'career'])

def train_model():
    """Trains and saves the Random Forest model."""
    df = generate_dummy_data()
    X = df.drop('career', axis=1)
    y = df['career']
    
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X, y)
    
    # Save model and mapping
    with open('career_model.pkl', 'wb') as f:
        pickle.dump(model, f)
    print("Model trained and saved as career_model.pkl")

def predict_career(math, sci, logical, creative, interest_str):
    """Predicts career based on input scores and interest."""
    model_path = 'career_model.pkl'
    if not os.path.exists(model_path):
        train_model()
        
    with open(model_path, 'rb') as f:
        model = pickle.load(f)
        
    interest_val = INTEREST_MAP.get(interest_str, 0)
    features = np.array([[math, sci, logical, creative, interest_val]])
    prediction = model.predict(features)[0]
    probabilities = model.predict_proba(features)[0]
    
    return CAREER_MAP[prediction], max(probabilities) * 100

if __name__ == "__main__":
    train_model()
