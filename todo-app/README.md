# Todo REST API

Aplikasi Todo sederhana berbasis Flask, dibuat untuk Tugas Praktikum Terintegrasi mata kuliah Cloud Computing (integrasi Docker, Docker Compose, dan CI/CD).

## Teknologi

- Python 3.12 + Flask
- Docker & Docker Compose
- Pytest (automated testing)
- GitHub Actions (CI pipeline)

## Struktur Folder

```
todo-app/
├── source-code/
│   ├── app.py
│   └── requirements.txt
├── tests/
│   └── test_app.py
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── README.md
└── .github/
    └── workflows/
        └── ci.yml
```

## Menjalankan Secara Lokal (tanpa Docker)

```bash
cd source-code
pip install -r requirements.txt
python app.py
```

Aplikasi dapat diakses di `http://localhost:5000`.

## Menjalankan Test

```bash
pip install -r source-code/requirements.txt
pytest tests/ -v
```

## Menjalankan dengan Docker

```bash
docker build -t aplikasi-mahasiswa:v1 .
docker run -d --name aplikasi-mahasiswa -p 8080:5000 aplikasi-mahasiswa:v1
docker ps
```

Aplikasi dapat diakses di `http://localhost:8080`.

## Menjalankan dengan Docker Compose

```bash
docker compose up -d
docker compose ps
```

Aplikasi dapat diakses di `http://localhost:8080`.

Menghentikan service:

```bash
docker compose down
```

## Daftar Endpoint

| Method | Endpoint       | Keterangan                     |
|--------|----------------|---------------------------------|
| GET    | /              | Info aplikasi                  |
| GET    | /health        | Health check                   |
| GET    | /todos         | Menampilkan seluruh todo       |
| GET    | /todos/<id>    | Menampilkan todo berdasarkan id|
| POST   | /todos         | Menambahkan todo baru          |
| PUT    | /todos/<id>    | Memperbarui todo               |
| DELETE | /todos/<id>    | Menghapus todo                 |

### Contoh request POST

```bash
curl -X POST http://localhost:8080/todos \
  -H "Content-Type: application/json" \
  -d '{"title": "Belajar Docker"}'
```

## CI/CD

Pipeline GitHub Actions (`.github/workflows/ci.yml`) otomatis menjalankan:
1. Checkout source code
2. Instalasi dependency
3. Automated test (pytest)
4. Docker build

Pipeline berjalan setiap kali ada push atau pull request ke branch `main`.
