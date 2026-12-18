FROM python:3.13-slim

WORKDIR /app
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY seed_db.py train_and_predict.py ./

CMD ["sh", "-c", "python seed_db.py && python train_and_predict.py"]
