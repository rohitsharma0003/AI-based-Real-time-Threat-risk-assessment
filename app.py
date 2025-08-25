from flask import Flask, request, jsonify, render_template
import pickle
import numpy as np

app = Flask(__name__)

# Load trained ML model (dummy placeholder)
model = pickle.load(open("model/risk_model.pkl", "rb"))

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json  # Expect JSON input
    # Example: {"criticality": 5, "vulnerability": 8, "threat": 2}
    features = np.array([[data['criticality'], data['vulnerability'], data['threat']]])
    #featurespd= pd.array([[data['criticality'], data['vulnerability'], data['threat']]])
    risk_score = model.predict(features)[0]
    #risk_score = model.predict(features)[0]
    return jsonify({"predicted_risk": str(risk_score)})

if __name__ == '__main__':
    app.run(debug=True)
