
from flask import Flask, render_template_string
import requests

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>USD to PKR Converter</title>
    <style>
        body {
            font-family: Arial;
            background: #f0f2f5;
            text-align: center;
            padding: 50px;
        }
        .container {
            background: white;
            padding: 30px;
            border-radius: 15px;
            max-width: 400px;
            margin: auto;
        }
        input, button {
            padding: 12px;
            width: 90%;
            margin: 10px;
            font-size: 16px;
        }
        button {
            background: #087f5b;
            color: white;
            border: none;
            cursor: pointer;
        }
        h2 { color: #087f5b; }
    </style>
</head>
<body>
    <div class="container">
        <h1>USD to PKR</h1>
        <form method="POST">
            <input type="number" name="amount"
                   placeholder="Enter USD amount"
                   min="0.01" step="any" required>
            <button type="submit">Convert</button>
        </form>

        {% if result %}
            <h2>{{ result }} PKR</h2>
            <p>Exchange Rate: {{ rate }}</p>
            <p>Rate Date: {{ date }}</p>
        {% endif %}

        {% if error %}
            <p>{{ error }}</p>
        {% endif %}
    </div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    rate = None
    date = None
    error = None

    if __import__("flask").request.method == "POST":
        try:
            amount = float(
                __import__("flask").request.form["amount"]
            )

            if amount <= 0:
                raise ValueError("Amount must be positive.")

            response = requests.get(
                "https://api.frankfurter.dev/v2/rate/USD/PKR",
                timeout=10
            )
            response.raise_for_status()
            data = response.json()

            rate = data["rate"]
            result = round(amount * rate, 2)
            date = data["date"]

        except Exception:
            error = "Unable to fetch exchange rate. Try again."

    return render_template_string(
        HTML, result=result, rate=rate,
        date=date, error=error
    )

if __name__ == "__main__":
    app.run(debug=True)
