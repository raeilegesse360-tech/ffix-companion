import pandas as pd
from src.loader import load_actions_csv
import json

def buildActions(df):
    tempActions = []
    for _, rows in df.iterrows():
        actionDict = {"id": rows["id"], "name": cleanValue(rows["comment"],""), "mp": toInt(cleanValue(rows["mp"],None)), "category": str(cleanValue(rows["category"],"")), "note": ""}
        tempActions.append(actionDict)
    return tempActions

def cleanValue(value, fallback):
    if pd.isna(value):
        return fallback
    return value

def toInt(value):
    if value is not None:
        value = int(value)
    return value

def saveSnapshot(actions, path):
    with open(path, "w") as actionsFile:
        json.dump({"actions": actions}, actionsFile, allow_nan=False)

def parseCommandLine(line):
    semiSplit = line.split(";")
    commandName = semiSplit[4].strip("# ")
    idList = semiSplit[3].split(",")
    idList = [int(val) for val in idList]
    return commandName, idList

test = "22;1;25;25, 26, 27;# Blk Mag"
if __name__ == "__main__":
    df = load_actions_csv("data/vanilla/Battle/Actions.csv")
    actions = buildActions(df)
    command = parseCommandLine(test)
    saveSnapshot(actions,"data/snapshot.json")
    print(len(actions))
    print(actions[:3])
    print(command)