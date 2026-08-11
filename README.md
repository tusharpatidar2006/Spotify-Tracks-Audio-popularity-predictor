🎵 Spotify Track Popularity Predictor

A production-style machine learning application that predicts whether a Spotify track is likely to be popular using a trained Scikit-learn pipeline, FastAPI backend, and Streamlit UI.

📌 Project Overview

The application predicts whether a Spotify track is likely to be popular from audio characteristics.

Prediction:

0 = Not Popular

1 = Popular

The API also returns the model probability.

🏗️ Architecture

User

  ↓

Streamlit UI

  ↓

FastAPI Backend

  ↓

Predictor Service

  ↓

spotify_model.pkl

  ↓

Prediction

📁 Project Structure

spotify-popularity-predictor/

├── .github/

├── app/

│   ├── api/

│   │   ├── __init__.py

│   │   └── routes.py

│   ├── core/

│   │   ├── __init__.py

│   │   └── config.py

│   ├── services/

│   │   ├── __init__.py

│   │   └── predictor.py

│   └── main.py

├── artifacts/

│   └── model/

│       └── spotify_model.pkl

├── config/

│   └── config.yaml

├── data/

│   ├── raw/

│   ├── interim/

│   └── processed/

├── notebooks/

│   └── spotify_model_training_production.ipynb

├── streamlit/

│   ├── app.py

│   └── assets/

├── tests/

│   ├── __init__.py

│   ├── test_api.py

│   └── test_predictor.py

├── training/

│   ├── __init__.py

│   ├── preprocessing.py

│   ├── train.py

│   └── evaluate.py

├── .gitignore

├── README.md

├── requirements.txt

└── run.py

🧠 ML Pipeline

The saved Scikit-learn Pipeline contains preprocessing and the trained classifier together.

Numerical features → StandardScaler

Categorical features → OneHotEncoder

Final classifier → RandomForestClassifier

Keeping preprocessing inside the saved pipeline prevents training/serving feature mismatches.

🔑 User-Friendly Input Names

duration_ms → Song Length

explicit → Explicit Content

danceability → Dance Vibe

energy → Energy Level

key → Musical Key

loudness → Sound Strength

mode → Musical Mode

speechiness → Vocal/Rap Presence

acousticness → Acoustic Feel

instrumentalness → Instrumental Level

liveness → Live Performance Feel

valence → Mood Score

tempo → Song Speed

time_signature → Beat Structure

track_genre → Music Genre

🎯 Target

Popularity >= 50 → Popular (1)

Popularity < 50 → Not Popular (0)

🤖 Model

Candidate classifiers include Logistic Regression, Decision Tree, Random Forest, KNN, and Gradient Boosting.

The final Random Forest model is tuned and saved as:

artifacts/model/spotify_model.pkl

☁️ Training

Training is performed in Google Colab. The notebook loads and cleans the dataset, creates the target,

splits the data, builds preprocessing, trains and compares models, tunes the final model, evaluates it,

and saves spotify_model.pkl.

The local application does not need to retrain the model.

🐍 Create Conda Environment

conda create -n spotify-ml python=3.11

conda activate spotify-ml

cd E:\ML-projects\spotify-tracks-audio-features\spotify-popularity-predictor

pip install -r requirements.txt

💾 Model Setup

After training in Google Colab, place the downloaded model here:

artifacts/model/spotify_model.pkl

The local application loads this artifact and does not retrain the model.

🔍 Verify Model

python -c "from app.services.predictor import predictor; print(type(predictor.model))"

Expected:

<class 'sklearn.pipeline.Pipeline'>

🚀 Run FastAPI

conda activate spotify-ml

uvicorn app.main:app --reload

Backend:

http://127.0.0.1:8000

Swagger documentation:

http://127.0.0.1:8000/docs

🔮 Prediction API

Endpoint:

POST /predict

Example request:

{

  "duration_ms": 210000,

  "explicit": false,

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

  "tempo": 120,

  "time_signature": 4,

  "track_genre": "pop"

}

🎨 Run Streamlit

Open a second terminal:

conda activate spotify-ml

streamlit run streamlit/app.py

The UI normally opens at:

http://localhost:8501

🧪 Run Tests

pytest tests -v

Tests should cover model loading, prediction methods, prediction output,

health checks, and the prediction endpoint.

⚠️ Common Problems

Model not found:

Verify artifacts/model/spotify_model.pkl exists.

Scikit-learn compatibility error:

Use the same Scikit-learn version used to train the pickle artifact.

FastAPI connection error:

Start uvicorn before using Streamlit.

Feature mismatch:

Send original features such as track_genre="pop". Do not manually create

track_genre_enc because the saved pipeline performs categorical encoding.

📊 Data

Training data can be organized under:

data/raw/

data/interim/

data/processed/

The production prediction service does not need the training CSV.

It only needs the trained model artifact.

📝 Configuration

Example config/config.yaml:

model:

  artifact_path: artifacts/model/spotify_model.pkl

🔄 Development Workflow

Google Colab

→ Train

→ Evaluate

→ Save spotify_model.pkl

→ Replace local artifact

→ Run tests

→ Start FastAPI

→ Test /predict

→ Start Streamlit

→ Test UI

🔐 Production Notes

Do not commit API keys, credentials, .env files, or kaggle.json.

Pin the exact training dependency versions in requirements.txt,

especially Scikit-learn, when producing the final model artifact.

📌 Project Summary

Dataset

→ Data Cleaning

→ Feature Engineering

→ Model Training

→ Model Evaluation

→ Hyperparameter Tuning

→ Production Pipeline

→ spotify_model.pkl

→ FastAPI

→ Streamlit

→ User Prediction
