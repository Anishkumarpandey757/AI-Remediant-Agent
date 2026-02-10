# Dockerfile
FROM python:3.9-slim

WORKDIR /app

# Copy requirements file and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirement.txt

# Copy the entire project into the container
COPY . .

# Ensure the models directory is copied
COPY models/ models/

# Expose port 8000 (adjust if needed)
EXPOSE 8000

# To run the FastAPI chatbot use the below CMD; to run the Streamlit dashboard, uncomment its CMD
# CMD ["uvicorn", "chatbot.main:app", "--host", "0.0.0.0", "--port", "8000"]
CMD ["streamlit", "run", "dashboard/app.py", "--server.port", "8000"]
