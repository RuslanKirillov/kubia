FROM python:3.12-slim

WORKDIR /kubia-app

COPY kubia-app/main.py .
COPY kubia-app/requirements.txt .

RUN pip install -r requirements.txt  

EXPOSE 5000

CMD ["python", "main.py"]

