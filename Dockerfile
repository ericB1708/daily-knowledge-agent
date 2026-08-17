
FROM python:3.11-slim

WORKDIR /app

# create if you have .venv with : pip freeze > requirements.txt
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python","-u","TelegramBot.py"]