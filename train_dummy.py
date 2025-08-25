import pickle
from sklearn.ensemble import RandomForestClassifier
import numpy as np

# Dummy training data
X = np.array([[1,2,3],[2,3,4],[3,4,5],[4,5,6]])
y = [0, 1, 0, 1]  # Risk levels (0=Low, 1=High)

# Train simple model
model = RandomForestClassifier()
model.fit(X, y)

# Save model
with open("model/risk_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Dummy model saved successfully!")
