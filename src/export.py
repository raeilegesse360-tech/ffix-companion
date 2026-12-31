import pandas as pd
from src.loader import load_actions_csv
import json

def buildActions(df,abilitySchools):
    tempActions = []
    for _, rows in df.iterrows():
        actionDict = {"id": rows["id"], "name": cleanValue(rows["comment"],""), "mp": toInt(cleanValue(rows["mp"],None)), "category": abilitySchools.get(rows["id"],""), "note": ""}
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
    idList = [int(val) for val in idList if val]
    return commandName, idList

def loadCommands(path):
    with open(path, "r") as actionsFile:
        abilitySchools = {}
        for line in actionsFile:
            stripped = line.strip()
            if stripped.startswith("#"):
                continue
            strippedSplit = stripped.split(";")
            if strippedSplit[1] != "1":
                continue
            schoolName, abilityIds = parseCommandLine(stripped)
            for abilityId in abilityIds:
                if abilityId not in abilitySchools:
                    abilitySchools[abilityId] = schoolName
    return abilitySchools

        

if __name__ == "__main__":
    df = load_actions_csv("data/vanilla/Battle/Actions.csv")
    abilitySchools = loadCommands("data/vanilla/Characters/Commands.csv")
    actions = buildActions(df,abilitySchools)
    saveSnapshot(actions,"data/snapshot.json")
    print(len(actions))
    print(actions[:3])
