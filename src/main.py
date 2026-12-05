from flask import Flask, jsonify, render_template
import random

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route("/sortear")
def sortear():
    numero = random.randint(1, 6)
    html = render_template(f"face{numero}.html")
    return jsonify(numero=numero, html=html)

if __name__ == "__main__":
    app.run(debug=True)