import pandas as pd
from model import predict_fraud

df=pd.read_excel("data/fraud2.xlsx")

results=[]

for _,row in df.iterrows():

    prob,risk,pred,_=predict_fraud(row.to_dict())

    results.append(risk)

df["fraud_risk"]=results

df.to_excel("fraud_results.xlsx",index=False)

print("Saved fraud_results.xlsx")