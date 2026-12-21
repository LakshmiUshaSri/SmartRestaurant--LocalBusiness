
FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000 8501

CMD ["sh", "-c", "uvicorn app.api:app --host 0.0.0.0 --port 8000 & exec streamlit run app/ui.py --server.address 0.0.0.0 --server.port ${PORT:-8501} --server.headless true"]
