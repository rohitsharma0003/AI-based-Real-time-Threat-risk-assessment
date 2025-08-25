import pandas as pd
import pickle
from sklearn.ensemble import RandomForestClassifier

# Load dataset
df = pd.read_csv("data/risk_data.csv")

# Features & Target
X = df[["criticality", "vulnerability", "threat"]]
y = df["risk"]

# Train model
model = RandomForestClassifier()
model.fit(X, y)

# Save model
with open("model/risk_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model trained and saved from CSV dataset!")
