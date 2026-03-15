#age,sex,cp,trestbps,chol,fbs,restecg,thalach,exang,oldpeak

#checked,sex: female=69, male=192
#age: number of patients with age 20-29: 2, 30-39: 45, 40-49: 94, 50-59: 110, 60-69: 10, 70-79: 0
#cp: typical angina=10, atypical angina=92, non-anginal pain=46, asymptomatic=112
#cheked,trestbps: number of patients with trestbps 100-119: 33, 120-139: 127, 140-159: 68, 160-179: 24, 180-199: 6
#chol: number of patients with chol 100-199: 51, 200-299: 171, 300-399: 32, 400-499: 3, 500-599: 2
#fbs: true=19, false=242
#restecg: normal=208, abnormality=47, probable/definite left ventricular hypertrophy=6
#thalach: number of patients with thalach 100-119: 36, 120-139: 68, 140-159: 81, 160-179: 47, 180-199: 12
#exang: true=83, false=178
#oldpeak: number of patients with oldpeak 0.0-0.9: 168, 1.0-1.9: 51, 2.0-2.9: 31, 3.0-3.9: 9, 4.0-4.9: 1, 5.0-5.9: 1

import pandas as pd
from dict_data import create_dict_from_clean_data

df = pd.DataFrame(create_dict_from_clean_data())

X = df[['trestbps', 'chol', 'thalach', 'fbs']]
y = df['num']

#train the model
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LogisticRegression()
model.fit(X_train, y_train)

#predict
predictions = model.predict(X_test)
print("Predictions:", predictions)

#check accuracy
from sklearn.metrics import accuracy_score
accuracy = accuracy_score(y_test, predictions)
print("Accuracy:", accuracy)