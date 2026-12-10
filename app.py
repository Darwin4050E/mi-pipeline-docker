from flask import Flask, jsonify

app = Flask(__name__)

@app.get("/")
def inicio():
    return jsonify({"mensaje": "Hola desde Docker", "version": "1.0"})

@app.get("/salud")
def salud():
    return jsonify({"estado": "ok"})