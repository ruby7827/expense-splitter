"""Web version: a small Flask API plus the page in static/index.html.

It reuses the same modules as the console app (storage, group, balance),
so the rules and calculations are written only once.
"""
import math
import os

from flask import Flask, jsonify, request, send_from_directory

from src import balance, group, removal, storage

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATIC_DIR = os.path.join(BASE_DIR, "static")
DATA_PATH = "data.json"

app = Flask(__name__, static_folder=STATIC_DIR, static_url_path="/static")


def build_stats(data):
    """Numbers for the dashboard cards and the 'who paid what' chart."""
    people = data["people"]
    expenses = data["expenses"]
    paid = {name: 0.0 for name in people}
    for expense in expenses:
        paid[expense["payer"]] = paid.get(expense["payer"], 0.0) + float(expense["amount"])
    total = sum(float(expense["amount"]) for expense in expenses)
    return {
        "total": round(total, 2),
        "count": len(expenses),
        "per_person": round(total / len(people), 2) if people else 0.0,
        "paid": {name: round(value, 2) for name, value in paid.items()},
    }


def build_state(data):
    """Everything the page needs to draw itself."""
    balances = balance.calculate_balances(data)
    return {
        "people": data["people"],
        "expenses": data["expenses"],
        "balances": balances,
        "settlements": balance.settle_debts(balances),
        "stats": build_stats(data),
    }


def error_response(message, status=400):
    return jsonify({"error": message}), status


def parse_amount(value):
    """Turn the text from the form into a number. Accepts 12.5 and 12,5."""
    try:
        amount = float(str(value).strip().replace(",", "."))
    except ValueError:
        raise ValueError("Amount must be a number.")
    if not math.isfinite(amount):
        raise ValueError("Amount must be a number.")
    return amount


def apply_change(change):
    """Load the data, apply change(data), save it, and return the new state.
    Any ValueError (bad input, damaged file) becomes a 400 error message."""
    try:
        data = storage.load_data(DATA_PATH)
        change(data)
        storage.save_data(data, DATA_PATH)
    except ValueError as error:
        return error_response(str(error))
    return jsonify(build_state(data))


@app.route("/")
def index():
    return send_from_directory(STATIC_DIR, "index.html")


@app.route("/api/state")
def get_state():
    try:
        data = storage.load_data(DATA_PATH)
    except ValueError as error:
        return error_response(str(error), 500)
    return jsonify(build_state(data))


@app.route("/api/people", methods=["POST"])
def api_add_person():
    body = request.get_json(silent=True) or {}
    name = str(body.get("name", ""))
    return apply_change(lambda data: group.add_person(data, name))


@app.route("/api/people/remove", methods=["POST"])
def api_remove_person():
    body = request.get_json(silent=True) or {}
    name = str(body.get("name", ""))
    return apply_change(lambda data: removal.remove_person(data, name))


@app.route("/api/expenses", methods=["POST"])
def api_add_expense():
    body = request.get_json(silent=True) or {}
    description = str(body.get("description", "")).strip()
    payer = str(body.get("payer", "")).strip()

    def change(data):
        amount = parse_amount(body.get("amount"))
        group.add_expense(data, description, amount, payer)

    return apply_change(change)


@app.route("/api/expenses/<int:index>", methods=["DELETE"])
def api_remove_expense(index):
    return apply_change(lambda data: removal.remove_expense(data, index))


@app.route("/api/reset", methods=["POST"])
def api_reset():
    """Start from scratch. Works even if the data file is damaged."""
    data = {"people": [], "expenses": []}
    storage.save_data(data, DATA_PATH)
    return jsonify(build_state(data))


if __name__ == "__main__":
    app.run(debug=False)
