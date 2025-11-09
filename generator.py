import pandas as pd
import numpy as np
import random, re, os
from transformers import pipeline

def add_text_noise(value):
    if not isinstance(value, str) or len(value) < 3:
        return value
    variants = [
        value.lower(), value.upper(), value.title(),
        value.replace(" ", ""), value.replace(" ", "-"),
        value.replace("a", "á").replace("e", "ê").replace("i", "í"),
        value.replace("s", "ss").replace("c", "ç"),
    ]
    return random.choice(list(set(variants)))

def apply_textual_noise(df, noise_pct):
    n_rows = len(df)
    n_noisy = int(n_rows * noise_pct / 100)
    for col in df.columns:
        if df[col].dtype == object:
            idx = np.random.choice(df.index, n_noisy, replace=False)
            df.loc[idx, col] = df.loc[idx, col].apply(add_text_noise)
    return df

def generate_prompt(records, columns, id_col, outliers, noise):
    col_desc = "\n".join([f"- {c['name']} ({c['type']})" for c in columns])
    return f"""
Generate a synthetic healthcare dataset with {records} records.
Each record must contain the following columns:
{col_desc}

The column '{id_col}' should be a unique code for each record.

Make the dataset realistic but entirely synthetic.
Add {outliers}% numeric outliers and {noise}% text noise (variations in names of entities).
Output only the dataset in CSV format (no explanations).
"""

def extract_csv_from_text(text):
    pattern = r"(?s)([A-Za-z0-9_,.\-\n áéíóúçÇÁÉÍÓÚ]+)"
    matches = re.findall(pattern, text)
    csv_text = max(matches, key=len)
    return csv_text.strip()

def generate_synthetic_dataset(records, columns, id_col, outliers, noise):
    model_name = "mistralai/Mixtral-8x7B-Instruct-v0.1"
    generator = pipeline("text-generation", model=model_name, device_map="auto")

    prompt = generate_prompt(records, columns, id_col, outliers, noise)
    response = generator(prompt, max_new_tokens=1800, temperature=0.7)[0]["generated_text"]
    csv_text = extract_csv_from_text(response)

    os.makedirs("datasets", exist_ok=True)
    path = "datasets/generated_dataset.csv"
    with open(path, "w", encoding="utf-8") as f:
        f.write(csv_text)

    try:
        df = pd.read_csv(path)
        df = apply_textual_noise(df, noise)
        df.to_csv(path, index=False)
    except Exception as e:
        print(f"⚠️ Error applying textual noise: {e}")

    return path
