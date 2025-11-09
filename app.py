from flask import Flask, render_template, request, send_file
from generator import generate_synthetic_dataset
import pandas as pd
import json, os

app = Flask(__name__)

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    records = int(request.form.get("records"))
    if records > 200: records = 200

    n_cols = int(request.form.get("n_cols"))
    if n_cols > 50: n_cols = 50

    id_col = request.form.get("id_col")
    outliers = float(request.form.get("outliers"))
    noise = float(request.form.get("noise"))

    columns_raw = request.form.get("columns")
    try:
        columns = json.loads(columns_raw)
    except:
        return "Error parsing columns. Use valid JSON format.", 400

    os.makedirs("datasets", exist_ok=True)
    path = generate_synthetic_dataset(records, columns, id_col, outliers, noise)

    try:
        df = pd.read_csv(path)
        preview = df.head().to_html(classes="table table-striped table-bordered", index=False)
    except Exception as e:
        preview = f"<p>Error generating preview: {e}</p>"

    return render_template("preview.html", preview_table=preview, file_path=path)

@app.route("/download", methods=["GET"])
def download():
    path = request.args.get("path", "datasets/generated_dataset.csv")
    return send_file(path, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
