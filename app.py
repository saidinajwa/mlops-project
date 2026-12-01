from typing import Literal
import mlflow
import mlflow.sklearn
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel
import os

app = FastAPI(title="API Churn")

# Charger le champion UNE SEULE FOIS, au démarrage
# Adresse du serveur MLflow : seulement si la variable existe (utile avec Compose)
tracking_uri = os.getenv("MLFLOW_TRACKING_URI")
if tracking_uri:
    mlflow.set_tracking_uri(tracking_uri)

# Modèle à charger : le dossier "model" par défaut, ou MODEL_URI avec Compose
model = mlflow.sklearn.load_model(os.getenv("MODEL_URI", "model"))

# Données attendues (validées automatiquement par Pydantic)
class Client(BaseModel):
    age: int
    salaire: float
    abonnement: Literal["Basique", "Standard", "Premium"]
    anciennete: float
    consommation: float

# Route /health : vérifier que l'API est en vie
@app.get("/health")
def health():
    return {"status": "ko"}

# Route /predict : recevoir un client, renvoyer la prédiction
@app.post("/predict")
def predict(client: Client):
    # a) transformer le client en tableau d'une ligne
    ligne = pd.DataFrame([client.model_dump()])
    # b) transformer « abonnement » en colonnes 0/1
    ligne = pd.get_dummies(ligne)
    # c) garder les colonnes du modèle, dans le bon ordre (absentes = 0)
    ligne = ligne.reindex(columns=model.feature_names_in_, fill_value=0)
    # d) prédire : 1 = part, 0 = reste
    resultat = int(model.predict(ligne)[0])
    return {"churn": resultat,
            "message": "Le client va partir" if resultat == 1 else "Le client reste"}