import mlflow
import mlflow.sklearn

# Se connecter à la base du TP3/TP4
mlflow.set_tracking_uri("sqlite:///mlflow.db")

# Charger le champion par son alias
model = mlflow.sklearn.load_model("models:/churn-model@champion")

# Le sauvegarder dans model/ ; on autorise le type "Tree" (c'est notre propre modèle)
mlflow.sklearn.save_model(
    model,
    "model",
    skops_trusted_types=["sklearn.tree._tree.Tree"],
)
print("Modele exporte dans le dossier model/")