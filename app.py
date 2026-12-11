from flask import Flask, request, jsonify

app = Flask(__name__)

# Temporary storage for API data
items = []
next_id = 1


# Home route
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to Flask REST API",
        "status": "API is running successfully"
    }), 200


# GET API - Display all items
@app.route("/items", methods=["GET"])
def get_items():
    return jsonify({
        "message": "Items fetched successfully",
        "total_items": len(items),
        "data": items
    }), 200


# POST API - Add a new item
@app.route("/items", methods=["POST"])
def add_item():
    global next_id

    # Check JSON format
    if not request.is_json:
        return jsonify({
            "error": "Invalid input",
            "message": "Please send data in JSON format."
        }), 400

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "Invalid JSON",
            "message": "JSON body must be an object."
        }), 400

    # Validate item name
    name = data.get("name")

    if not isinstance(name, str) or not name.strip():
        return jsonify({
            "error": "Validation failed",
            "message": "Item name is required and must be text."
        }), 400

    # Validate price
    price = data.get("price")

    if isinstance(price, bool) or not isinstance(price, (int, float)):
        return jsonify({
            "error": "Validation failed",
            "message": "Price must be a valid number."
        }), 400

    if price < 0:
        return jsonify({
            "error": "Validation failed",
            "message": "Price cannot be negative."
        }), 400

    # Create item
    new_item = {
        "id": next_id,
        "name": name.strip(),
        "price": price
    }

    items.append(new_item)
    next_id += 1

    return jsonify({
        "message": "Item added successfully",
        "data": new_item
    }), 201


# GET API - Find item by ID
@app.route("/items/<int:item_id>", methods=["GET"])
def get_item(item_id):
    for item in items:
        if item["id"] == item_id:
            return jsonify({
                "message": "Item found",
                "data": item
            }), 200

    return jsonify({
        "error": "Not found",
        "message": "Item does not exist."
    }), 404


# Run Flask server
if __name__ == "__main__":
    app.run(debug=True)