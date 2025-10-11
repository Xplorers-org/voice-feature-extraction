import utils.session
import joblib
import os

MODEL_PATH = os.path.join(os.path.dirname(__file__), 'parkinson_model.pkl')

model = joblib.load(MODEL_PATH)

def predict_parkinson(features: dict):

    # Convert dict to ordered list for model
    input_values = list(features.values())

    # Make the prediction according to the model
    prediction = model.predict([input_values])[0]
    return prediction.item('motor_UPDRS') 