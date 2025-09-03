FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ ./src/
COPY tests/ ./tests/
COPY pytest.ini .

EXPOSE 6379

# For development with auto-reload
CMD ["python", "-m", "src.server"]

# For production (uncomment below)
# CMD ["python", "-m", "src.server"]