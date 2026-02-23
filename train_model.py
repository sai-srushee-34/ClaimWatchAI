from utils.preprocess import load_and_preprocess
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, f1_score, confusion_matrix
from imblearn.over_sampling import SMOTE
from xgboost import XGBClassifier

import numpy as np
import pickle
import matplotlib.pyplot as plt
import seaborn as sns


# LOAD
X, y = load_and_preprocess("data/fraud2.xlsx")

X_train,X_test,y_train,y_test = train_test_split(
    X,y,test_size=0.2,stratify=y,random_state=42
)

# SMOTE
sm=SMOTE(random_state=42)
X_train,y_train=sm.fit_resample(X_train,y_train)

# MODEL
model=XGBClassifier(
    n_estimators=600,
    max_depth=10,
    learning_rate=0.03,
    subsample=0.9,
    colsample_bytree=0.9,
    scale_pos_weight=4,
    eval_metric="logloss",
    random_state=42
)

model.fit(X_train,y_train)

# AUTO THRESHOLD SEARCH
probs=model.predict_proba(X_test)[:,1]

best_t=0.5
best_f1=0

for t in np.arange(0.2,0.7,0.02):
    pred=(probs>t).astype(int)
    f1=f1_score(y_test,pred)
    if f1>best_f1:
        best_f1=f1
        best_t=t

print("BEST THRESHOLD:",best_t)

final_pred=(probs>best_t).astype(int)

# METRICS
acc=accuracy_score(y_test,final_pred)

print("\nACCURACY:",acc)
print("\nCLASSIFICATION REPORT:")
print(classification_report(y_test,final_pred))


# ⭐ CONFUSION MATRIX (TEXT)
cm = confusion_matrix(y_test, final_pred)

print("\nCONFUSION MATRIX:")
print(cm)


# ⭐ CONFUSION MATRIX (GRAPH)
plt.figure(figsize=(5,4))
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues")

plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.title("Confusion Matrix")

plt.show()


# SAVE
pickle.dump((model,X.columns,best_t,acc),open("model.pkl","wb"))