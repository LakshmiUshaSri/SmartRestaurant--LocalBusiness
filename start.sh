
#!/bin/bash
set -e

echo "Starting FastAPI backend..."

uvicorn app.api:app --host 0.0.0.0 --port 8000 &

echo "Starting Streamlit frontend..."

exec streamlit run app/streamlit_app.py \
    --server.address 0.0.0.0 \
    --server.port "${PORT:-8501}" \
    --server.headless true
