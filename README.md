# Spotify Track Popularity Predictor

Production-ready ML service that predicts whether a Spotify track will be
"popular" (`popularity >= 50`) from its audio features (danceability,
energy, tempo, genre, etc.). Trained on the Kaggle
`maharshipandya/-spotify-tracks-dataset` dataset with a tuned
`RandomForestClassifier`, served behind a FastAPI REST endpoint.

## Project layout

```
spotify-popularity-predictor/
├── config/
│   └── config.yaml            # paths, model hyperparameter search space, feature list
├── data/
│   ├── raw/                   # untouched downloaded CSV lives here
│   └── processed/             # cleaned train/test splits (generated)
├── models/                    # trained pipeline.pkl, label_encoder.pkl, metadata.json (generated)
├── reports/
│   └── figures/                # confusion matrix / feature importance plots (generated)
├── src/
│   ├── __init__.py
│   ├── config.py               # loads config.yaml into a typed Settings object
│   ├── logger.py                # shared logging setup
│   ├── data_loader.py           # download / load raw data
│   ├── preprocessing.py         # cleaning + feature engineering, fit/transform encoders
│   ├── train.py                 # trains + tunes model, saves artifacts
│   ├── evaluate.py              # scores a saved model on the held-out test set
│   └── predict.py               # loads artifacts, exposes predict() for inference
├── api/
│   ├── __init__.py
│   ├── schemas.py                # pydantic request/response models
│   └── main.py                   # FastAPI app
├── tests/
│   ├── test_preprocessing.py
│   └── test_api.py
├── scripts/
│   └── run_training.sh
├── .github/workflows/ci.yml     # lint + test on push
├── Dockerfile
├── docker-compose.yml
├── Makefile
├── requirements.txt
├── pyproject.toml
├── .env.example
└── .gitignore
```

## Quickstart

```bash
# 1. create env
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# 2. put the Kaggle dataset at data/raw/dataset.csv
#    (or set KAGGLE_USERNAME / KAGGLE_KEY in .env and let data_loader.py fetch it)

# 3. train
python -m src.train

# 4. evaluate
python -m src.evaluate

# 5. serve
uvicorn api.main:app --reload --port 8000
# then POST to http://localhost:8000/predict
```

## Docker

```bash
docker compose up --build
```

## API

`POST /predict`

```json
{
  "duration_ms": 210000,
  "explicit": false,
  "danceability": 0.65,
  "energy": 0.8,
  "key": 5,
  "loudness": -5.2,
  "mode": 1,
  "speechiness": 0.05,
  "acousticness": 0.02,
  "instrumentalness": 0.0,
  "liveness": 0.12,
  "valence": 0.55,
  "tempo": 120.0,
  "time_signature": 4,
  "track_genre": "pop"
}
```

Response:

```json
{
  "is_popular": true,
  "popularity_probability": 0.81
}
```

## Design notes

- All preprocessing logic (dropping ID columns, encoding `explicit`,
  label-encoding `track_genre`) lives in `src/preprocessing.py` so training
  and inference use exactly the same transformation — this was previously
  duplicated/implicit in the notebook and is the most common source of
  train/serve skew.
- The trained artifact is a single `sklearn.Pipeline` (scaler + classifier)
  saved with `joblib`, plus a separately saved `LabelEncoder` for
  `track_genre` and a `metadata.json` recording feature order, metrics, and
  training date — so the API can validate/rebuild inputs safely and you can
  audit what's deployed.
- Config (paths, hyperparameter grid, test size, etc.) is centralized in
  `config/config.yaml` instead of being hardcoded, so retraining behavior
  can change without touching code.
