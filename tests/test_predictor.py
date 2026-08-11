import pandas as pd

from app.services.predictor import predictor


def test_model_loaded():
    """Check that the trained Spotify model loads successfully."""
    assert predictor.model is not None


def test_model_has_predict_method():
    """Check that the loaded model can make predictions."""
    assert hasattr(predictor.model, "predict")


def test_model_has_predict_proba_method():
    """Check that the model supports probability predictions."""
    assert hasattr(predictor.model, "predict_proba")


def test_prediction_output():
    """Check that the model can generate a valid prediction."""

    sample = pd.DataFrame(
        [
            {
                "duration_ms": 210000,
                "explicit": False,
                "danceability": 0.75,
                "energy": 0.80,
                "key": 5,
                "loudness": -5.2,
                "mode": 1,
                "speechiness": 0.04,
                "acousticness": 0.10,
                "instrumentalness": 0.00,
                "liveness": 0.08,
                "valence": 0.70,
                "tempo": 120.0,
                "time_signature": 4,
                "track_genre": "pop",
            }
        ]
    )

    result = predictor.predict(sample)

    assert "prediction" in result
    assert "probability" in result

    assert result["prediction"] in [0, 1]

    assert 0.0 <= result["probability"] <= 1.0