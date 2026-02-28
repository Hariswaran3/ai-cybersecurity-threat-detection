from flask import Flask, render_template_string
import pandas as pd
from sklearn.ensemble import IsolationForest

app = Flask(__name__)

def load_data():
    return pd.read_csv("data/network_logs.csv")

def train_model(data):
    model = IsolationForest(
        n_estimators=100,
        contamination=0.25,
        random_state=42
    )
    model.fit(data)
    return model

def detect_anomalies(data):
    model = train_model(data)
    predictions = model.predict(data)
    data['Status'] = predictions
    data['Status'] = data['Status'].map({1: 'Normal', -1: 'Threat'})
    return data

@app.route("/")
def dashboard():
    data = load_data()
    results = detect_anomalies(data)

    total_events = len(results)
    threat_count = (results['Status'] == 'Threat').sum()
    risk_score = round((threat_count / total_events) * 100, 2)

    html = """
    <html>
    <head>
        <title>AI Cybersecurity Dashboard</title>
        <style>
            body { font-family: Arial; background-color: #f4f6f7; }
            h1 { text-align: center; }
            .stats {
                display: flex;
                justify-content: space-around;
                margin: 20px;
            }
            .card {
                background: white;
                padding: 15px;
                width: 25%;
                text-align: center;
                border-radius: 8px;
                box-shadow: 0 2px 6px rgba(0,0,0,0.1);
            }
            table {
                margin: auto;
                border-collapse: collapse;
                width: 80%;
                background: white;
            }
            th, td {
                padding: 10px;
                border: 1px solid #ccc;
                text-align: center;
            }
            th { background-color: #2c3e50; color: white; }
            .Threat { background-color: #f8d7da; color: #721c24; }
            .Normal { background-color: #d4edda; color: #155724; }
            .note {
                margin: 20px auto;
                width: 80%;
                background: #ffffff;
                padding: 15px;
                border-radius: 8px;
            }
        </style>
    </head>
    <body>
        <h1>AI-Powered Cybersecurity Threat Detection</h1>

        <div class="stats">
            <div class="card">
                <h3>Total Events</h3>
                <h2>{{ total }}</h2>
            </div>
            <div class="card">
                <h3>Threats Detected</h3>
                <h2>{{ threats }}</h2>
            </div>
            <div class="card">
                <h3>Risk Score</h3>
                <h2>{{ risk }}%</h2>
            </div>
        </div>

        <table>
            <tr>
                <th>Bytes Sent</th>
                <th>Bytes Received</th>
                <th>Login Attempts</th>
                <th>Status</th>
            </tr>
            {% for row in rows %}
            <tr class="{{ row['Status'] }}">
                <td>{{ row['bytes_sent'] }}</td>
                <td>{{ row['bytes_received'] }}</td>
                <td>{{ row['login_attempts'] }}</td>
                <td>{{ row['Status'] }}</td>
            </tr>
            {% endfor %}
        </table>

        <div class="note">
            <strong>Explanation:</strong>
            This system uses AI-based anomaly detection to learn normal network behavior.
            Activities that significantly deviate from normal patterns are flagged as potential cyber threats in real time.
        </div>
    </body>
    </html>
    """

    return render_template_string(
        html,
        rows=results.to_dict(orient="records"),
        total=total_events,
        threats=threat_count,
        risk=risk_score
    )

if __name__ == "__main__":
    app.run(debug=True)