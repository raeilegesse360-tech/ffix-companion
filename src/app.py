from flask import Flask
import json


app = Flask(__name__)

@app.get("/api/snapshot")
def getSnapshot():
    with open("data/snapshot.json","r") as snapshotFile:
        snapshot = json.load(snapshotFile)
        return snapshot