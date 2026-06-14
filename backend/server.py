from flask import Flask, jsonify
from flask_cors import CORS
import json
import os

app = Flask(__name__)
CORS(app)

@app.route("/patients")
def get_patients():

    data = []

    folder = "generated_data"

    if os.path.exists(folder):

        for file in os.listdir(folder):

            if file.endswith(".json"):

                with open(os.path.join(folder,file),"r") as f:

                    data.append(json.load(f))

    return jsonify(data)

app.run(port=5000)