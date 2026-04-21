#Technical Trainig Project- app1.py, templates-> index1.html, process.html, bill.html
#Run-> pip install flask -> python app1.py -> http://127.0.0.1:5000/

from flask import Flask, render_template, request, redirect
from collections import deque

app = Flask(__name__)

MENU = {
    "pizza": 200,
    "burger": 100,
    "fries": 80,
    "coke": 50,
    "choco lava cake": 100,
    "pasta": 120,
    "springroll": 80,
    "dosa": 90,
    "momos": 60,
    "cold coffee": 85,
    "waffle": 150
}

order_queue = deque()
orders = []

class Payment:
    def pay(self, amount):
        pass

class UPI(Payment):
    def pay(self, amount):
        return f"Paid ₹{amount} via UPI"

class Card(Payment):
    def pay(self, amount):
        return f"Paid ₹{amount} via Card"

class Cash(Payment):
    def pay(self, amount):
        return f"Paid ₹{amount} via Cash"

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        item = request.form.get("item").lower()
        if item in MENU:
            order_queue.append(item)
            orders.append(item)
    return render_template("index1.html", menu=MENU)

@app.route("/process")
def process():
    processed = []
    while order_queue:
        processed.append(order_queue.popleft())
    return render_template("process.html", processed=processed)

@app.route("/bill", methods=["GET", "POST"])
def bill():
    global orders

    total = sum(MENU[item] for item in orders)
    payment_msg = ""

    if request.method == "POST":
        method = request.form.get("payment")

        if method == "upi":
            payment = UPI()
        elif method == "card":
            payment = Card()
        else:
            payment = Cash()

        payment_msg = payment.pay(total)
        orders.clear()

    return render_template(
        "bill.html",
        orders=orders,
        menu=MENU,
        total=total,
        msg=payment_msg
    )

if __name__ == "__main__":
    app.run(debug=True)