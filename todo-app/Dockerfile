# Base image resmi Python versi ringan (slim)
FROM python:3.12-slim

# Working directory di dalam container
WORKDIR /app

# Menyalin file dependency terlebih dahulu agar caching layer lebih optimal
COPY source-code/requirements.txt .

# Instalasi dependency
RUN pip install --no-cache-dir -r requirements.txt

# Menyalin seluruh source code aplikasi ke dalam container
COPY source-code/ .

# Port yang digunakan aplikasi Flask
EXPOSE 5000

# Perintah untuk menjalankan aplikasi saat container dijalankan
CMD ["python", "app.py"]
