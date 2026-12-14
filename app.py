
from flask import Flask, jsonify, request

app = Flask(__name__)

# Temporary in-memory product storage
products = [
    {
        "id": 101,
        "name": "Wireless Headphones",
        "price": 129.99,
        "category": "Electronics",
        "availability": True,
        "region": "US-East"
    }
]

# GET: Retrieve all products
@app.route('/products', methods=['GET'])
def get_products():
    return jsonify(products), 200


# GET: Retrieve a product by ID
@app.route('/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    for product in products:
        if product["id"] == product_id:
            return jsonify(product), 200

    return jsonify({"error": "Product not found"}), 404


# POST: Create a new product
@app.route('/products', methods=['POST'])
def create_product():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "A JSON object is required"}), 400

    required_fields = ["id", "name", "price", "category",
                       "availability", "region"]

    if not all(field in data for field in required_fields):
        return jsonify({"error": "Missing required fields"}), 400

    if (type(data["id"]) is not int or
        not isinstance(data["name"], str) or not data["name"].strip() or
        type(data["price"]) not in (int, float) or data["price"] < 0 or
        not isinstance(data["category"], str) or
        not isinstance(data["availability"], bool) or
        not isinstance(data["region"], str)):
        return jsonify({"error": "Invalid product data"}), 400

    if any(p["id"] == data["id"] for p in products):
        return jsonify({"error": "Product ID already exists"}), 400

    products.append(data)
    return jsonify(data), 201


# PUT: Update an existing product
@app.route('/products/<int:product_id>', methods=['PUT'])
def update_product(product_id):
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "A JSON object is required"}), 400

    required_fields = ["name", "price", "category",
                       "availability", "region"]

    if not all(field in data for field in required_fields):
        return jsonify({"error": "Missing required fields"}), 400

    if (not isinstance(data["name"], str) or not data["name"].strip() or
        type(data["price"]) not in (int, float) or data["price"] < 0 or
        not isinstance(data["category"], str) or
        not isinstance(data["availability"], bool) or
        not isinstance(data["region"], str)):
        return jsonify({"error": "Invalid product data"}), 400

    for product in products:
        if product["id"] == product_id:
            product.update(data)
            return jsonify(product), 200

    return jsonify({"error": "Product not found"}), 404


# DELETE: Remove a product
@app.route('/products/<int:product_id>', methods=['DELETE'])
def delete_product(product_id):
    for product in products:
        if product["id"] == product_id:
            products.remove(product)
            return '', 204

    return jsonify({"error": "Product not found"}), 404


if __name__ == '__main__':
   app.run(host="0.0.0.0", port=5000)