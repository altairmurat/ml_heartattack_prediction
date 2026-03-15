import pandas as pd
from dict_data import create_dict_from_clean_data

df = pd.DataFrame(create_dict_from_clean_data())

X = df[['trestbps', 'chol', 'thalach', 'fbs']]
y = df['num']

from sklearn.linear_model import LogisticRegression

model = LogisticRegression()
model.fit(X, y)

predictions = model.predict([[50, 104, 62, 1]]) #my values
#predictions = model.predict([[140, 263, 150, 1]]) #mean value

if int(predictions) == 0:
    print("Шансы сердечного заболевания ВЫСОКИ")
elif int(predictions) == 1:
    print("Шансы сердечного заболевания НИЗКИ")
    
print("Предсказанное значение:", predictions[0])