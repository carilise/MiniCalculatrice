from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/calculate", methods=["POST"])
def calculate():
    expression = request.form.get("expression")
    try:
        result = eval(expression) 
    except Exception:
        result = "Erreur"
    return str(result)

if __name__ == "__main__":
    app.run(debug=True)
