<div align="center">

# 🎧 Spotify Track Popularity Predictor

**A production-style machine learning application that predicts whether a Spotify track is likely to be popular — powered by a trained Scikit-learn pipeline, a FastAPI backend, and a Streamlit UI.**

![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-UI-FF4B4B?logo=streamlit&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-Pipeline-F7931E?logo=scikitlearn&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

### 🌐 [Live Demo](https://spotify-tracks-audio-popularity-predictor.streamlit.app/) &nbsp;|&nbsp; 🔌 [API (Render)](https://spotify-tracks-audio-popularity-predictor.onrender.com/)

> ℹ️ The Render API is on a free tier — the first request after inactivity can take ~30–60s to spin up.

</div>

---

## 📋 Table of Contents

- [Project Overview](#-project-overview)
- [Architecture](#️-architecture)
- [Project Structure](#-project-structure)
- [ML Pipeline](#-ml-pipeline)
- [User-Friendly Input Names](#-user-friendly-input-names)
- [Target Definition](#-target)
- [Model](#-model)
- [Training](#️-training)
- [Model Performance](#-model-performance--evaluation)
- [Getting Started](#-getting-started)
  - [Create Conda Environment](#1-create-conda-environment)
  - [Model Setup](#2-model-setup)
  - [Verify Model](#3-verify-model)
  - [Run FastAPI](#4-run-fastapi)
  - [Run Streamlit](#5-run-streamlit)
- [Prediction API](#-prediction-api)
- [Running Tests](#-running-tests)
- [Common Problems](#️-common-problems)
- [Data](#-data)
- [Configuration](#-configuration)
- [Development Workflow](#-development-workflow)
- [Production Notes](#-production-notes)
- [Project Summary](#-project-summary)

---

## 📌 Project Overview

The application predicts whether a Spotify track is likely to be **popular**, based on its audio characteristics.

| Output | Meaning |
|:---:|---|
| `0` | Not Popular |
| `1` | Popular |

The API also returns the model's predicted **probability** alongside the classification.

---

## 🏗️ Architecture

```mermaid
flowchart TD
    A[👤 User] --> B[🎨 Streamlit UI]
    B --> C[⚡ FastAPI Backend]
    C --> D[🧠 Predictor Service]
    D --> E[(📦 spotify_model.pkl)]
    E --> F[🔮 Prediction]
```

---

## 📁 Project Structure

```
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
```

---

## 🧠 ML Pipeline

The saved **Scikit-learn Pipeline** bundles preprocessing and the trained classifier together:

| Stage | Technique |
|---|---|
| Numerical features | `StandardScaler` |
| Categorical features | `OneHotEncoder` |
| Final classifier | `RandomForestClassifier` |

> Keeping preprocessing inside the saved pipeline prevents training/serving feature mismatches.

---

## 🔑 User-Friendly Input Names

Raw feature names are mapped to friendlier labels for the UI:

| Raw Feature | Friendly Name |
|---|---|
| `duration_ms` | Song Length |
| `explicit` | Explicit Content |
| `danceability` | Dance Vibe |
| `energy` | Energy Level |
| `key` | Musical Key |
| `loudness` | Sound Strength |
| `mode` | Musical Mode |
| `speechiness` | Vocal/Rap Presence |
| `acousticness` | Acoustic Feel |
| `instrumentalness` | Instrumental Level |
| `liveness` | Live Performance Feel |
| `valence` | Mood Score |
| `tempo` | Song Speed |
| `time_signature` | Beat Structure |
| `track_genre` | Music Genre |

---

## 🎯 Target

| Condition | Label |
|---|:---:|
| Popularity ≥ 50 | Popular (`1`) |
| Popularity < 50 | Not Popular (`0`) |

---

## 🤖 Model

Candidate classifiers evaluated during training:

- Logistic Regression
- Decision Tree
- Random Forest
- KNN
- Gradient Boosting

The final tuned **Random Forest** model is saved as:

```
artifacts/model/spotify_model.pkl
```

---

## ☁️ Training

Training is performed in **Google Colab**. The notebook:

1. Loads and cleans the dataset
2. Creates the target variable
3. Splits the data
4. Builds preprocessing
5. Trains and compares models
6. Tunes the final model
7. Evaluates it
8. Saves `spotify_model.pkl`

> ℹ️ The local application does **not** need to retrain the model.

---

## 📈 Model Performance & Evaluation

### Model Comparison

| Model | Accuracy | Precision (1) | Recall (1) | F1 (1) |
|---|:---:|:---:|:---:|:---:|
| **Logistic Regression** | 0.8004 | 0.63 | 0.39 | 0.48 |
| **Gradient Boosting** | 0.7962 | 0.78 | 0.19 | 0.31 |
| **Decision Tree** | 0.7941 | 0.75 | 0.19 | 0.31 |
| **KNN** | 0.7937 | 0.62 | 0.33 | 0.43 |
| **Random Forest** | 0.7866 | 0.90 | 0.11 | 0.20 |

*(Precision/Recall/F1 shown for the **Popular (1)** class — the minority class, support 4,242 vs 13,706 for class 0.)*

> ⚠️ Recall on the Popular class is weak across all models — a class-imbalance effect worth keeping in mind rather than reading off accuracy alone.

### Cross-Validation — Random Forest (Final Model)

5-fold cross-validation on the training set, using the Random Forest pipeline:

| Fold 1 | Fold 2 | Fold 3 | Fold 4 | Fold 5 | Mean | Std |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 0.7676 | 0.7674 | 0.7669 | 0.7674 | 0.7673 | **0.7673** | 0.0002 |

> The low standard deviation (±0.0002) indicates the Random Forest pipeline's performance is stable and not overly sensitive to how the training data is split.

### Confusion Matrix

<!-- Replace the line below with your confusion matrix image, e.g. ![Confusion Matrix](artifacts/model/confusion_matrix.png) -->

*Confusion matrix image goes here.*

---

## 🚀 Getting Started

### 1. Create Conda Environment

```bash
conda create -n spotify-ml python=3.11
conda activate spotify-ml
cd E:\ML-projects\spotify-tracks-audio-features\spotify-popularity-predictor
pip install -r requirements.txt
```

### 2. Model Setup

After training in Google Colab, place the downloaded model here:

```
artifacts/model/spotify_model.pkl
```

The local application loads this artifact and does not retrain the model.

### 3. Verify Model

```bash
python -c "from app.services.predictor import predictor; print(type(predictor.model))"
```

**Expected output:**

```
<class 'sklearn.pipeline.Pipeline'>
```

### 4. Run FastAPI

```bash
conda activate spotify-ml
uvicorn app.main:app --reload
```

| Resource | URL |
|---|---|
| Backend | http://127.0.0.1:8000 |
| Swagger Docs | http://127.0.0.1:8000/docs |

### 5. Run Streamlit

Open a **second terminal**:

```bash
conda activate spotify-ml
streamlit run streamlit/app.py
```

The UI normally opens at: `http://localhost:8501`

---

## 🔮 Prediction API

**Endpoint:** `POST /predict`

**Example request:**

```json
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
```

---

## 🧪 Running Tests

```bash
pytest tests -v
```

Tests should cover:

- ✅ Model loading
- ✅ Prediction methods
- ✅ Prediction output
- ✅ Health checks
- ✅ The prediction endpoint

---

## ⚠️ Common Problems

| Problem | Solution |
|---|---|
| **Model not found** | Verify `artifacts/model/spotify_model.pkl` exists. |
| **Scikit-learn compatibility error** | Use the same Scikit-learn version used to train the pickle artifact. |
| **FastAPI connection error** | Start `uvicorn` before using Streamlit. |
| **Feature mismatch** | Send original features such as `track_genre="pop"`. Do not manually create `track_genre_enc` — the saved pipeline performs categorical encoding. |

---

## 📊 Data

Training data can be organized under:

```
data/raw/
data/interim/
data/processed/
```

> ℹ️ The production prediction service does not need the training CSV — it only needs the trained model artifact.

---

## 📝 Configuration

Example `config/config.yaml`:

```yaml
model:
  artifact_path: artifacts/model/spotify_model.pkl
```

---

## 🔄 Development Workflow

```mermaid
flowchart LR
    A[Google Colab] --> B[Train]
    B --> C[Evaluate]
    C --> D[Save spotify_model.pkl]
    D --> E[Replace local artifact]
    E --> F[Run tests]
    F --> G[Start FastAPI]
    G --> H[Test /predict]
    H --> I[Start Streamlit]
    I --> J[Test UI]
```

---

## 🔐 Production Notes

- 🚫 Do not commit API keys, credentials, `.env` files, or `kaggle.json`.
- 📌 Pin the exact training dependency versions in `requirements.txt` — especially **Scikit-learn** — when producing the final model artifact.

---

## 📌 Project Summary

```mermaid
flowchart LR
    A[Dataset] --> B[Data Cleaning]
    B --> C[Feature Engineering]
    C --> D[Model Training]
    D --> E[Model Evaluation]
    E --> F[Hyperparameter Tuning]
    F --> G[Production Pipeline]
    G --> H[spotify_model.pkl]
    H --> I[FastAPI]
    I --> J[Streamlit]
    J --> K[User Prediction]
```