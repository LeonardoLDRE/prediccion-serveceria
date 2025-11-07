# backend/models/train_model.py
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
import pickle

# 1. Cargar datos
data = pd.read_csv("backend/models/tramites_data.csv")

# 2. Combinar texto relevante
data["texto"] = data["tipo_tramite"] + " " + data["descripcion"]

# 3. Vectorización
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(data["texto"])
y = data["prioridad"]

# 4. Entrenamiento
model = MultinomialNB()
model.fit(X, y)

# 5. Guardar modelo y vectorizador
with open("backend/models/ml_model.pkl", "wb") as f:
    pickle.dump((vectorizer, model), f)

print("✅ Modelo de prioridad entrenado y guardado correctamente.")
