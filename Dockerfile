# Gunakan dasar Python
FROM python:3.9-slim

# Tentukan folder kerja di dalam kontainer
WORKDIR /app

# Install library yang dibutuhkan
RUN pip install fastapi uvicorn

# Copy kode kita ke dalam kontainer
COPY main.py .

# Perintah untuk menjalankan API
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "80"]