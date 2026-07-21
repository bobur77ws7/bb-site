"""
AKFA — biznes sayti uchun Flask server.

Ishga tushirish:
    pip install flask --break-system-packages
    python server.py

Sayt manzili: http://localhost:5000
Kontakt formasidan kelgan soʻrovlar contact_submissions.json fayliga yoziladi.
"""

import json
import os
from datetime import datetime

from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

DATA_FILE = os.path.join(os.path.dirname(__file__), "contact_submissions.json")


def load_submissions():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []


def save_submission(entry):
    submissions = load_submissions()
    submissions.append(entry)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(submissions, f, ensure_ascii=False, indent=2)


# ---------- Sahifalar ----------

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/haqimizda")
def about():
    return render_template("about.html")


@app.route("/kontakt")
def contact():
    return render_template("contact.html")


# ---------- API ----------

@app.route("/api/contact", methods=["POST"])
def api_contact():
    data = request.get_json(silent=True) or {}

    name = (data.get("name") or "").strip()
    phone = (data.get("phone") or "").strip()
    email = (data.get("email") or "").strip()
    message = (data.get("message") or "").strip()

    if not name or not phone or not message:
        return jsonify({"error": "Ism, telefon va xabar maydonlari majburiy."}), 400

    entry = {
        "name": name,
        "phone": phone,
        "email": email,
        "message": message,
        "submitted_at": datetime.now().isoformat(timespec="seconds"),
    }
    save_submission(entry)

    # Bu yerda kelajakda email/SMS yuborish integratsiyasini qo'shish mumkin.
    return jsonify({"ok": True, "message": "Soʻrov qabul qilindi."}), 200


@app.route("/api/contact", methods=["GET"])
def api_contact_list():
    """Qabul qilingan soʻrovlar roʻyxatini koʻrish uchun (admin panel oʻrnida, demo)."""
    return jsonify(load_submissions())


if __name__ == "__main__":
    app.run(debug=True, port=5000)