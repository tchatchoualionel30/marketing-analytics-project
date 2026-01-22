# 🛍️ Advanced Marketing Analytics Suite: Attribution & Segmentation

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Frontend-Streamlit-red)](https://streamlit.io/)
[![Power BI](https://img.shields.io/badge/Integration-Power%20BI-yellow)](https://powerbi.microsoft.com/)

## 📋 Executive Summary
Ce projet est une démonstration de **"Marketing Science"** appliquée, conçue pour répondre aux exigences des cabinets de conseil data  et du Retail de Luxe .

Il dépasse l'analyse descriptive traditionnelle pour proposer des modèles **prescriptifs** et **prédictifs** :
1.  **Attribution Multi-Touch :** Utilisation de la **Théorie des Jeux (Shapley Values)** pour corriger les biais du modèle "Last Click" et optimiser le ROI publicitaire.
2.  **Segmentation IA :** Clustering non-supervisé (**K-Means**) sur données transactionnelles pour identifier des personas clients actionnables.
3.  **NLP & Voix du Client :** Analyse de sentiments automatisée sur les avis produits.

##  Architecture Technique Hybride
Ce projet implémente une architecture résiliente capable de traiter des données réelles ou de simuler des scénarios si les données manquent.

* **ETL & Logic :** Python (Pandas, NumPy).
* **Machine Learning :** Scikit-learn (StandardScaler, K-Means).
* **NLP Engine :** TextBlob (Polarity Analysis).
* **Visualization :** Plotly (Interactive 3D Charts) & Bridge vers **Microsoft Power BI**.

##  Fonctionnalités Détaillées

### 1. Attribution Marketing (Game Theory)
Le modèle calcule la **contribution marginale** de chaque canal (TV, Email, Social, Search).
* **Challenge :** Les outils classiques surestiment le "Last Click" (Google Ads).
* **Solution :** L'algorithme de Shapley réalloue le mérite aux canaux d'influence (Email, TV) qui initient la conversion.

### 2. Segmentation RFM & K-Means
Analyse des données transactionnelles (Compatible avec le dataset Kaggle *Online Retail II*).
* **Preprocessing :** Standardisation des variables Récence, Fréquence, Montant.
* **Clustering :** Identification automatique de groupes homogènes (ex: "VIPs", "Churn Risks", "Low Value").
* **Impact :** Permet un ciblage CRM différencié (Offre VIP vs Relance inactifs).

### 3. NLP : Analyse de Sentiments
Traitement des avis clients (Compatible avec le dataset Kaggle *Amazon Reviews*).
* Transformation de texte non-structuré en score de polarité (-1 à +1).
* Catégorisation automatique : Positif / Neutre / Négatif.

## 🚀 Guide d'Installation

```bash
# 1. Cloner le dépôt
git clone [https://github.com/tchatchoualionel30/marketing-analytics-project.git](https://github.com/tchatchoualionel30/marketing-analytics-project.git)
cd marketing-analytics-project

# 2. Créer l'environnement virtuel
python -m venv venv_marketing
source venv_marketing/bin/activate  # Sur Windows: .\venv_marketing\Scripts\Activate

# 3. Installer les dépendances
pip install -r requirements.txt
# (Note: installez streamlit, pandas, numpy, scikit-learn, plotly, textblob, openpyxl)

# 4. Lancer l'application
streamlit run app_marketing.py