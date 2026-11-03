import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

datos = pd.read_csv("mis_estadisticas.csv")

# Columnas que representan el Draft 5v5 antes de empezar la partida
columnas_draft = [
    "my_champion", "my_role",
    "ally_TOP", "ally_JUNGLE", "ally_MIDDLE", "ally_BOTTOM", "ally_UTILITY",
    "enemy_TOP", "enemy_JUNGLE", "enemy_MIDDLE", "enemy_BOTTOM", "enemy_UTILITY"
]

# Convertimos los 10 campeones y el rol a formato numérico binario (One-Hot Encoding)
X = pd.get_dummies(datos[columnas_draft], columns=columnas_draft, dtype=int)
y = datos["victory"].astype(int)

# Entrenamos el modelo con el historial disponible
modelo = RandomForestClassifier(n_estimators=100, random_state=42)
modelo.fit(X, y)

# Guardamos el cerebro y las columnas en disco
joblib.dump(modelo, "modelo_lol.pkl")
joblib.dump(X.columns, "columnas_ia.pkl")

print(f"¡IA 5v5 entrenada con éxito! Total de variables aprendidas: {len(X.columns)}")