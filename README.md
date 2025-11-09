# 🏥 SYNFLO — Healthcare Synthetic Data Generator

SYNFLO is an **interactive Flask + Hugging Face AI application** that generates realistic **synthetic healthcare datasets**.
It allows full user control over dataset schema, number of records, outliers, and semantic text noise — simulating real-world data variability found in hospitals, labs, and clinical records.

---

## 🚀 Features

✅ Web interface (Flask + Bootstrap)  
✅ Uses open-source model **Mixtral-8x7B** from Hugging Face  
✅ User-defined schema — add columns dynamically (name + type)  
✅ Control over: record count, column count, outliers, and text noise  
✅ Dataset preview before download  
✅ Dockerized with **Gunicorn** for production deployment  

---

## 🧠 How It Works

SYNFLO uses a generative LLM (Mixtral-8x7B) to produce healthcare-related records  
and applies controlled *outliers* and *semantic noise*.

---

## ⚙️ Local Installation & Usage

```bash
pip install -r requirements.txt
python app.py
```

Open in browser:
```
http://127.0.0.1:5000
```

---

## 🐳 Docker Deployment

```bash
docker build -t synflo .
docker run -d -p 5000:5000 synflo
```

Then open:
```
http://127.0.0.1:5000
```

---

## ☁️ Cloud Deployment

Push to GitHub → Deploy on Render / Hugging Face Spaces (auto-detects Dockerfile).

---

## 🧬 Author

**Pedro Arruda**  
AI Engineer · Data Scientist  
Project SYNFLO — 2025
