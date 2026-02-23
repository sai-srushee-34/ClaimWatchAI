import pickle
import pandas as pd

model,cols,threshold,acc=pickle.load(open("model.pkl","rb"))

# ---------- RULE ENGINE ----------
def rule_score(data):

    score=0

    # Example industry rules
    if data.get("total_claim_amount",0)>150000:
        score+=0.25

    if data.get("incident_severity_Major Damage",0)==1:
        score+=0.20

    if data.get("number_of_vehicles_involved",1)>2:
        score+=0.15

    return min(score,0.6)


# ---------- FINAL PREDICT ----------
def predict_fraud(input_dict):

    from utils.preprocess import load_and_preprocess
import pandas as pd
import pickle

model,cols,threshold,acc = pickle.load(open("model.pkl","rb"))

def predict_fraud(input_dict):

    # convert user input into dataframe
    df = pd.DataFrame([input_dict])

    # run SAME preprocessing as training
    df = df.replace("?", pd.NA)

    # convert categorical
    df = pd.get_dummies(df)

    # add missing columns
    for c in cols:
        if c not in df.columns:
            df[c]=0

    df=df[cols]

    prob=model.predict_proba(df)[0][1]
    pred=1 if prob>threshold else 0

    risk=int(prob*100)

    return prob,risk,pred,acc