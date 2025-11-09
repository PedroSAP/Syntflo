FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt /app/
RUN apt-get update && apt-get install -y gcc g++ libffi-dev && rm -rf /var/lib/apt/lists/*
RUN pip install --upgrade pip && pip install -r requirements.txt
COPY . /app
EXPOSE 5000
ENV FLASK_APP=app.py
ENV PORT=5000
CMD ["gunicorn", "--workers=3", "--bind", "0.0.0.0:5000", "app:app"]
