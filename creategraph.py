import pandas as pd
import plotly
import plotly.graph_objs as go
from sklearn.linear_model import LinearRegression

from clean_data import remove_columns_by_columnname, remove_question_mark_quantities

remove_columns_by_columnname(['slope', 'ca', 'thal'])
remove_question_mark_quantities()
data = pd.read_csv('new_data.csv')
#age,sex,cp,trestbps,chol,fbs,restecg,thalach,exang,oldpeak,num,mom

markersize = data['fbs']*10+5
markershape = data['num'].replace({0:'circle', 1:'square'})

#create figure
fig1 = go.Scatter3d(x=data['trestbps'].sort_values(),
                  y=data['chol'].sort_values(),
                  z=data['thalach'].sort_values(),
                  marker=dict(size=markersize,
                                 symbol=markershape,
                                 opacity=0.9,
                                 colorscale='Blues',
                                 reversescale=True),
                       line=dict(width=0.2),
                       mode='markers'
)

#create layout
mylayout = go.Layout(scene=dict(xaxis=dict(title="trestbps"),
                                yaxis=dict(title="chol"),
                                zaxis=dict(title="thalach")),
                     title="Scatter Plot")

#create diagram and plot
plotly.offline.plot({"data": [fig1],
                     "layout": mylayout},
                    auto_open=False,
                    filename="index.html")

#train model: it looks for a linear relation between age and chol
X = data[['age']]
y = data['chol']
model = LinearRegression()
model.fit(X, y)