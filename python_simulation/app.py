from flask import Flask, render_template, jsonify
from python_simulation.simulator import latest_reading
from python_simulation.data_logger import generate_report
import pandas as pd
import os

app = Flask(
    __name__,
    template_folder="templates",
    static_folder="static"
)

@app.route('/')
def dashboard():
    return render_template('index.html')

@app.route('/api/current')
def current_data():
    return jsonify(latest_reading)

@app.route('/api/history')
def history():
    csv_path = "data/aqi_log.csv"

    if not os.path.exists(csv_path):
        return jsonify([])

    df = pd.read_csv(csv_path)

    # Return last 50 readings
    df = df.tail(50)

    return jsonify(df.to_dict(orient='records'))

@app.route('/api/report')
def report():
    rep = generate_report()
    return jsonify({"report": rep})

if __name__ == "__main__":
    app.run(debug=True)