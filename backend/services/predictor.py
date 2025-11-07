# backend/services/predictor.py
import pickle

# Cargar modelo y vectorizador
with open("backend/models/ml_model.pkl", "rb") as f:
    vectorizer, model = pickle.load(f)

def predecir_prioridad(tipo_tramite: str, descripcion: str):
    texto = tipo_tramite + " " + descripcion
    X = vectorizer.transform([texto])
    prediccion = model.predict(X)[0]
    return prediccion
