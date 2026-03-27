FROM python:3.10
WORKDIR /app
COPY . .
RUN pip install pandas numpy scikit-learn tensorflow streamlit pydeck fastapi uvicorn paho-mqtt joblib
CMD sh -c "uvicorn src.deployment.api:app --host 0.0.0.0 --port 8000 & streamlit run src/dashboard/real3d.py --server.port 8501 --server.address 0.0.0.0"
