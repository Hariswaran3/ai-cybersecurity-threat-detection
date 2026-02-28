import pandas as pd
from sklearn.ensemble import IsolationForest

# Load data
def load_data(path):
    return pd.read_csv(path)

# Train anomaly detection model
def train_model(data):
    model = IsolationForest(
        n_estimators=100,
        contamination=0.25,
        random_state=42
    )
    model.fit(data)
    return model

# Predict anomalies
def detect_anomalies(model, data):
    predictions = model.predict(data)
    data['anomaly'] = predictions
    data['anomaly'] = data['anomaly'].map({1: 'Normal', -1: 'Threat'})
    return data

if __name__ == "__main__":
    data = load_data("data/network_logs.csv")
    model = train_model(data)
    results = detect_anomalies(model, data)
    print(results)