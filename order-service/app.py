from flask import Flask, jsonify
import requests

app = Flask(__name__)

@app.route("/")
def home():
    return "Order Service is running"

@app.route("/orders/101")
def order():
    url = "http://product-service:5001/products/1"
    product = requests.get(url, timeout=5).json()
    return jsonify({
        "order_id": 101,
        "product": product["name"],
        "quantity": 2,
        "total": product["price"] * 2,
        "status": "Order Created"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)
