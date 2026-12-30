FROM python:3.13-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY Network_Connect_CI.py .
COPY devices.json .
CMD ["python", "Network_Connect_CI.py"]
