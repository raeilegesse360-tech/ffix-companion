import pandas as pd
from src.loader import load_actions_csv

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
    

if __name__ == "__main__":
    df = load_actions_csv("tests/fixtures/fixtureTest.csv")
    actions = buildActions(df)
    print(actions)