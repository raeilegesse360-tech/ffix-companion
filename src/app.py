from flask import Flask, request
import json
from src.progress import loadProgress, saveProgress

app = Flask(__name__)

@app.get("/api/snapshot")
def getSnapshot():
    with open("data/snapshot.json","r") as snapshotFile:
        snapshot = json.load(snapshotFile)
        snapshot["progress"] = loadProgress("data/progress.json")
        return snapshot

@app.post("/api/progress")
def setProgress():
    progress = loadProgress("data/progress.json")
    data = request.get_json()
    progress["disc"] = data["disc"]
    progress["area"] = data["area"]
    saveProgress(progress,"data/progress.json")
    return progress

@app.post("/api/builds/active")
def setActiveBuild():
    progress = loadProgress("data/progress.json")
    data = request.get_json()
    progress["activeBuildId"] = data["buildId"]
    saveProgress(progress,"data/progress.json")
    return progress
