from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health_check():
    """Check that the API is running."""

    response = client.get("/health")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "healthy"


def test_prediction_endpoint():
    """Check that the prediction API works."""

    payload = {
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

    response = client.post(
        "/predict",
        json=payload,
    )

    assert response.status_code == 200

    data = response.json()

    assert "prediction" in data
    assert "probability" in data

    assert data["prediction"] in [0, 1]

    assert 0.0 <= data["probability"] <= 1.0