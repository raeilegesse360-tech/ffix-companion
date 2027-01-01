from flask import Flask
import json
from src.progress import loadProgress

app = Flask(__name__)

@app.get("/api/snapshot")
def getSnapshot():
    with open("data/snapshot.json","r") as snapshotFile:
        snapshot = json.load(snapshotFile)
        snapshot["progress"] = loadProgress("data/progress.json")
        return snapshot