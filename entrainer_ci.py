import shutil
import mlflow.sklearn
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

# 1. Lire et preparer les donnees
df = pd.read_csv("churn_data.csv")
# get_dummies : transformer le texte "abonnement" en colonnes 0/1
X = pd.get_dummies(df.drop(columns=["churn"]), columns=["abonnement"])
y = df["churn"]

# 2. Entrainer le modele
# random_state=42 : meme resultat a chaque execution (indispensable en CI)
modele = RandomForestClassifier(n_estimators=100, random_state=42)
modele.fit(X, y)

# 3. Ecrire le modele dans le dossier model
# save_model refuse un dossier non vide : on supprime l'ancien d'abord
shutil.rmtree("model", ignore_errors=True)
mlflow.sklearn.save_model(modele, "model", serialization_format="cloudpickle")
print("Modele entraine et ecrit dans le dossier model/")