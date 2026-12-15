# import json
# import os
# from flask import Flask, request, jsonify, send_from_directory

# app = Flask(__name__)

# DATA_FILE = "expenses.json"
# MONTHLY_BUDGET = (5000,)  # Tuple: fixed budget limit


# def load_expenses():
#     if not os.path.exists(DATA_FILE):
#         return []
#     with open(DATA_FILE, "r", encoding="utf-8") as f:
#         return json.load(f)


# def save_expenses(data):
#     with open(DATA_FILE, "w", encoding="utf-8") as f:
#         json.dump(data, f, indent=2)


# # Apan shiklelya data structures + JSON persistence:
# expenses = load_expenses()


# def clean_expense(amount, category, note):
#     return {
#         "amount": float(amount),
#         "category": category.strip().lower(),
#         "note": note.strip()
#     }


# @app.route("/")
# def home():
#     return send_from_directory(".", "index.html")


# @app.route("/manifest.json")
# def manifest():
#     return send_from_directory(".", "manifest.json", mimetype="application/manifest+json")


# @app.route("/sw.js")
# def service_worker():
#     return send_from_directory(".", "sw.js", mimetype="application/javascript")


# @app.route("/api/expenses", methods=["GET"])
# def get_expenses():
#     total = sum(item["amount"] for item in expenses)
#     categories = list({item["category"] for item in expenses})  # Set ne unique categories
#     return jsonify({
#         "expenses": expenses,
#         "total": total,
#         "budget": MONTHLY_BUDGET[0],
#         "categories": categories
#     })


# @app.route("/api/expenses", methods=["POST"])
# def add_expense():
#     data = request.json
#     if not data.get("amount") or not data.get("category"):
#         return jsonify({"error": "Amount ani Category garjeche aahe"}), 400

#     item = clean_expense(data["amount"], data["category"], data.get("note", ""))
#     expenses.append(item)
#     save_expenses(expenses)
#     return jsonify({"message": "Saved!", "item": item}), 201


# if __name__ == "__main__":
#     app.run(debug=True)