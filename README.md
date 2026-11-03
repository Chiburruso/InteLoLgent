# InteLoLgent
"Full-stack League of Legends AI prediction &amp; draft assistant engine powered by Flask, Pandas, Scikit-Learn, and Riot Data Dragon. Features zero-latency reflexes minigame and empirical itemization pipeline.

# ⚡ INTEOLGENT // LoL ML Draft & Build Engine

> Plataforma analítica de League of Legends desarrollada desde cero. Combina un motor de Machine Learning (Random Forest) entrenado con datos empíricos de la API de Riot Games con un recomendador táctico de builds y un simulador de esquiva de skillshots en tiempo real.

---

## 🛠️ Stack Tecnológico & Arquitectura

* **Backend / Servidor:** Python, Flask (API REST asíncrona).
* **Data Engineering & IA:** Pandas (ETL de JSONs anidados a CSV), Scikit-Learn (One-Hot Encoding, Modelos de Clasificación), Joblib (Persistencia de modelos `.pkl`).
* **Integración Externa:** Riot Games API (`Account-V1`, `Match-V5`) y Riot Data Dragon (CDN oficial de campeones, objetos y runas).
* **Frontend (UI/UX):** HTML5 Canvas (Simulador de mecánicas 0ms), CSS Custom (Estética Hextech / LCK Broadcast), JavaScript Vanilla asíncrono.

---

## 🚀 Módulos del Sistema

1. **`analizar_games_lol.py` (ETL & Pipeline de Datos):** 
   * Extracción masiva del historial de partidas vía API.
   * Procesamiento y cruce de datos para aislar composiciones 5v5 completas, KDA, objetos y runas clave (*Keystones*).
2. **`entrenar_ia.py` (Machine Learning Core):**
   * Transformación masiva de variables de texto a matrices binarias mediante *One-Hot Encoding*.
   * Entrenamiento y validación del modelo predictivo de winrate, congelando los artefactos binarios (`modelo_lol.pkl`, `columnas_ia.pkl`).
3. **`servidor.py` (Camarero / API Backend):**
   * Servidor Flask que conecta la interfaz web con el modelo predictivo de IA.
   * Motor empírico de cálculo de objetos y runas en base al rendimiento histórico del dataset.
4. **Frontend & Minijuego interactivo (`templates/index.html`):**
   * **Draft Analyzer:** Simulador de selección de campeones 5v5 con autocompletado en vivo y Splash Arts dinámicos.
   * **League of Dodge:** Simulador de mecánicas de juego en HTML5 Canvas con movimiento por clic derecho (kiting continuo), dash con la tecla `[E]` y destello (`[D]/[F]`) frente a bots de IA.
