import pandas as pd
from src.loader import load_actions_csv

def buildActions(df):
    tempActions = []
    for _, rows in df.iterrows():
        actionDict = {"id": rows["id"], "name": rows["comment"], "mp": rows["mp"], "category": str(rows["category"]), "note": ""}
        tempActions.append(actionDict)
    return tempActions


if __name__ == "__main__":
    df = load_actions_csv("tests/fixtures/fixtureTest.csv")
    actions = buildActions(df)
    print(actions[0])