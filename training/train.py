import joblib
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import (
    train_test_split,
    RandomizedSearchCV,
)
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import (
    OneHotEncoder,
)
from sklearn.metrics import accuracy_score, f1_score


from preprocessing import (
    load_data,
    clean_data,
    create_target,
    remove_unused_columns,
)


DATA_PATH = "/content/dataset.csv"
MODEL_PATH = "../artifacts/model/spotify_model.joblib"


def build_pipeline(categorical_features, numerical_features):

    preprocessing = ColumnTransformer(
        transformers=[
            (
                "categorical",
                OneHotEncoder(
                    handle_unknown="ignore"
                ),
                categorical_features,
            ),
        ],
        remainder="passthrough",
    )

    model = RandomForestClassifier(
        random_state=42,
        n_jobs=-1,
    )

    pipeline = Pipeline(
        steps=[
            ("preprocessing", preprocessing),
            ("model", model),
        ]
    )

    return pipeline


def train():

    df = load_data(DATA_PATH)

    df = clean_data(df)

    df = create_target(df)

    df = remove_unused_columns(df)

    X = df.drop(columns=["is_popular"])
    y = df["is_popular"]

    categorical_features = ["track_genre"]

    numerical_features = [
        column
        for column in X.columns
        if column not in categorical_features
    ]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y,
    )

    pipeline = build_pipeline(
        categorical_features,
        numerical_features,
    )

    param_dist = {
        "model__n_estimators": [100, 200, 300],
        "model__max_depth": [5, 10, 15, None],
        "model__min_samples_split": [2, 5, 10],
        "model__min_samples_leaf": [1, 2, 4],
    }

    search = RandomizedSearchCV(
        pipeline,
        param_distributions=param_dist,
        n_iter=15,
        cv=3,
        scoring="f1",
        random_state=42,
        n_jobs=-1,
    )

    search.fit(X_train, y_train)

    best_model = search.best_estimator_

    predictions = best_model.predict(X_test)

    print(
        "Accuracy:",
        accuracy_score(y_test, predictions)
    )

    print(
        "F1:",
        f1_score(y_test, predictions)
    )

    joblib.dump(
        best_model,
        MODEL_PATH,
    )

    print(
        f"Model saved to {MODEL_PATH}"
    )


if __name__ == "__main__":
    train()