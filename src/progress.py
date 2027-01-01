import pandas as pd
import json

def loadProgress(path):
    defaultProgress = {"disc": 1,"area": "", "activeBuildId": None }
    try:
        with open(path,"r") as progressFile:
            prog = json.load(progressFile)
            return prog
    except FileNotFoundError:
        return defaultProgress

def saveProgress(progress, path):
    with open(path, "w") as progressFile:
        json.dump(progress, progressFile)


if __name__ == "__main__":
    progress = loadProgress("data/progress.json")
    progress["disc"] = 2
    saveProgress(progress,"data/progress.json")
    print(loadProgress("data/progress.json"))
