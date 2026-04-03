from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<p>Hello, World!!!!?????!!</p>"


@app.route("/tweede")
def anders():
    return "Dit is een totaal andere functie"


@app.route("/tweede/<stad>")
def anders2(stad):
    return "Wat fijn dat je woont in: "+str(stad)