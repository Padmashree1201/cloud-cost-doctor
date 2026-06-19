import pandas as pd
from sklearn.linear_model import LinearRegression

def predict_cost():

    data={
        "day":[1,2,3,4,5,6],
        "cost":[20,24,27,29,32,35]
    }

    df=pd.DataFrame(data)

    X=df[["day"]]
    y=df["cost"]

    model=LinearRegression()
    model.fit(X,y)

    prediction=model.predict([[30]])

    return float(prediction[0])