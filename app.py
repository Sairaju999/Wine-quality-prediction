import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_squared_error
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline


def train_and_evaluate():
    df = pd.read_csv('WineQT.csv')
    X = df.drop(columns=['quality', 'Id'])
    y = df['quality']

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = make_pipeline(
        StandardScaler(),
        RandomForestRegressor(n_estimators=200, random_state=42)
    )
    model.fit(X_train, y_train)
    preds = model.predict(X_test)

    r2 = r2_score(y_test, preds)
    rmse = mean_squared_error(y_test, preds)**0.5

    return {
        'r2_score': round(float(r2), 4),
        'rmse': round(float(rmse), 4),
        'sample_prediction': round(float(model.predict(X_test.iloc[[0]])[0]), 4),
    }


if __name__ == '__main__':
    results = train_and_evaluate()
    print(results)
