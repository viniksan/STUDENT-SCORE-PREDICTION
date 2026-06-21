import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import GridSearchCV

df = pd.read_csv("data/student_data.csv")

X = df[["StudyHours"]]
y = df["Marks"]

params = {
    "n_estimators": [10, 50, 100],
    "max_depth": [2, 3, 5]
}

grid = GridSearchCV(
    RandomForestRegressor(),
    params,
    cv=3
)

grid.fit(X, y)

print("Best Parameters:")
print(grid.best_params_)