"""
Aplikasi Todo REST API sederhana menggunakan Flask.
Dibuat untuk Tugas Praktikum Terintegrasi - Cloud Computing
(Docker, Docker Compose, dan CI/CD)
"""

from flask import Flask, jsonify, request
from datetime import datetime

app = Flask(__name__)

# Penyimpanan data sementara (in-memory), cukup untuk kebutuhan praktikum
todos = []
next_id = 1


@app.route("/", methods=["GET"])
def index():
    return jsonify({
        "message": "Todo REST API berjalan dengan baik",
        "endpoints": {
            "GET /health": "Cek status aplikasi",
            "GET /todos": "Menampilkan seluruh todo",
            "GET /todos/<id>": "Menampilkan todo berdasarkan id",
            "POST /todos": "Menambahkan todo baru",
            "PUT /todos/<id>": "Memperbarui todo",
            "DELETE /todos/<id>": "Menghapus todo"
        }
    }), 200


@app.route("/health", methods=["GET"])
def health():
    """Endpoint health check, digunakan sebagai quality gate pada pipeline."""
    return jsonify({"status": "healthy"}), 200


@app.route("/todos", methods=["GET"])
def get_todos():
    return jsonify(todos), 200


@app.route("/todos/<int:todo_id>", methods=["GET"])
def get_todo(todo_id):
    todo = next((t for t in todos if t["id"] == todo_id), None)
    if todo is None:
        return jsonify({"error": "Todo tidak ditemukan"}), 404
    return jsonify(todo), 200


@app.route("/todos", methods=["POST"])
def create_todo():
    global next_id
    data = request.get_json(silent=True)

    if not data or "title" not in data or not str(data["title"]).strip():
        return jsonify({"error": "Field 'title' wajib diisi"}), 400

    todo = {
        "id": next_id,
        "title": data["title"],
        "completed": bool(data.get("completed", False)),
        "created_at": datetime.utcnow().isoformat()
    }
    todos.append(todo)
    next_id += 1
    return jsonify(todo), 201


@app.route("/todos/<int:todo_id>", methods=["PUT"])
def update_todo(todo_id):
    todo = next((t for t in todos if t["id"] == todo_id), None)
    if todo is None:
        return jsonify({"error": "Todo tidak ditemukan"}), 404

    data = request.get_json(silent=True) or {}
    if "title" in data:
        todo["title"] = data["title"]
    if "completed" in data:
        todo["completed"] = bool(data["completed"])

    return jsonify(todo), 200


@app.route("/todos/<int:todo_id>", methods=["DELETE"])
def delete_todo(todo_id):
    global todos
    todo = next((t for t in todos if t["id"] == todo_id), None)
    if todo is None:
        return jsonify({"error": "Todo tidak ditemukan"}), 404

    todos = [t for t in todos if t["id"] != todo_id]
    return jsonify({"message": "Todo berhasil dihapus"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
