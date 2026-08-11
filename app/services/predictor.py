import joblib

from app.core.config import MODEL_PATH


class Predictor:

    def __init__(self):
        self.model = joblib.load(MODEL_PATH)

    def predict(self, data):

        prediction = self.model.predict(data)

        probability = self.model.predict_proba(data)

        return {
            "prediction": int(prediction[0]),
            "probability": float(probability[0][1])
        }


predictor = Predictor()