from flask import Flask, jsonify, request

app = Flask(__name__)

# Lưu tạm trong bộ nhớ, đủ cho mục đích demo.
NOTES = ["1. Note 1", "2. Note 2", "3. Note 3"]


@app.get("/health")
def health():
    return jsonify(status="fail")


@app.post("/notes")
def create_note():
    data = request.get_json(silent=True) or {}
    text = data.get("text")
    if not isinstance(text, str) or not text.strip():
        return jsonify(error="text is required"), 400

    note = {"id": len(NOTES) + 1, "text": text.strip()}
    NOTES.append(note)
    return jsonify(note), 201


@app.get("/notes")
def list_notes():
    return jsonify(NOTES)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
