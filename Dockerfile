FROM python:3.9-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Environment variable for Streamlit to find the API when running in containers
ENV API_URL=http://backend:8000/predict
