FROM python: 3.12

WORKDIR /opt/flask_scorepredictor

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY ..

Expose 5000

CMD ["python","flaskapp.py"]
