from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "bank-mini-project"


class BankAccount:
    def __init__(self, name, balance, pin):
        self.__name = name
        self.__balance = balance
        self.__pin = pin

    @property
    def name(self):
        return self.__name

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, value):
        if value >= 0:
            self.__balance = value
        else:
            raise ValueError("Balance cannot be negative")

    def check_pin(self, pin):
        return self.__pin == pin

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return f"Deposited ${amount:.2f}"
        return "Deposit amount must be positive"

    def withdraw(self, amount, pin):
        if not self.check_pin(pin):
            return "Wrong PIN"
        if amount <= 0:
            return "Invalid amount"
        if amount > self.balance:
            return "Insufficient balance"
        self.__balance -= amount
        return f"Withdrawn ${amount:.2f}"

    def show_balance(self, pin):
        if self.check_pin(pin):
            return self.balance
        return None

    @property
    def is_rich(self):
        return self.__balance > 10000


# Create account
account = BankAccount("Rafi", 1000, 1234)


@app.route("/")
def home():
    message = session.pop("message", None)
    msg_type = session.pop("msg_type", "info")
    return render_template(
        "index.html",
        name=account.name,
        balance=f"{account.balance:.2f}",
        is_rich=account.is_rich,
        message=message,
        msg_type=msg_type,
    )


@app.route("/deposit", methods=["POST"])
def deposit():
    try:
        amount = float(request.form["amount"])
        result = account.deposit(amount)
        session["message"] = result
        session["msg_type"] = "success" if "Deposited" in result else "error"
    except ValueError:
        session["message"] = "Please enter a valid number"
        session["msg_type"] = "error"
    return redirect(url_for("home"))


@app.route("/withdraw", methods=["POST"])
def withdraw():
    try:
        amount = float(request.form["amount"])
        pin = int(request.form["pin"])
        result = account.withdraw(amount, pin)
        session["message"] = result
        session["msg_type"] = "success" if "Withdrawn" in result else "error"
    except ValueError:
        session["message"] = "Please enter valid numbers"
        session["msg_type"] = "error"
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True, port=5001)
