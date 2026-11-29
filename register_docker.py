import mlflow
import mlflow.sklearn
from mlflow import MlflowClient

# Cette fois, on parle au serveur MLflow lancé par Compose
mlflow.set_tracking_uri("http://localhost:5000")

# Charger le modèle exporté (dossier model/)
model = mlflow.sklearn.load_model("model")

# L'envoyer au serveur dans un run
mlflow.set_experiment("churn-docker")
with mlflow.start_run():
    info = mlflow.sklearn.log_model(
        model, name="model",
        skops_trusted_types=["sklearn.tree._tree.Tree"])

# Enregistrer dans le registre et poser l'alias champion
v = mlflow.register_model(info.model_uri, "churn-model")
MlflowClient().set_registered_model_alias("churn-model", "champion", v.version)
print("churn-model version", v.version, "-> alias champion")