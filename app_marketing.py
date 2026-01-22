import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from collections import defaultdict
from itertools import chain, combinations
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from textblob import TextBlob

# --- CONFIGURATION ---
st.set_page_config(page_title="Marketing & Power BI Hub", layout="wide")
st.title(" Marketing Analytics Suite (Python + Power BI)")
st.markdown("""
**Architecture Hybride :**
1. **Attribution (Shapley)** : Modélisation Algorithmique (Théorie des Jeux).
2. **Segmentation (RFM)** : Clustering sur données transactionnelles (Compatible *Online Retail II*).
3. **NLP (Bonus)** : Analyse de sentiments sur avis clients (Compatible *Amazon Reviews*).
""")

# --- FONCTION DE CHARGEMENT HYBRIDE ---
@st.cache_data
def load_transaction_data():
    """Essaie de charger 'online_retail_II.csv', sinon génère du synthétique."""
    try:
        # Tente de charger le vrai dataset Kaggle
        df = pd.read_csv("online_retail_II.csv")
        # Nettoyage rapide standard pour ce dataset
        df = df.dropna(subset=['Customer ID'])
        df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
        df['TotalAmount'] = df['Quantity'] * df['Price']
        df = df[df['TotalAmount'] > 0] # On vire les retours
        source = "Fichier Kaggle 'Online Retail II'"
    except FileNotFoundError:
        # GÉNÉRATION SYNTHÉTIQUE (Mode Secours)
        source = "Données Synthétiques (Simulation)"
        n_rows = 5000
        dates = pd.date_range(start="2025-01-01", periods=365)
        data = {
            'Customer ID': np.random.randint(1000, 1200, n_rows),
            'InvoiceDate': np.random.choice(dates, n_rows),
            'TotalAmount': np.random.exponential(50, n_rows) + 10  # Montant crédible
        }
        df = pd.DataFrame(data)
    
    return df, source

@st.cache_data
def load_reviews_data():
    """Essaie de charger 'amazon_reviews.csv', sinon génère du synthétique."""
    try:
        df = pd.read_csv("Reviews.csv").head(1000) # On limite pour la démo
        source = "Fichier Kaggle 'Amazon Reviews'"
    except FileNotFoundError:
        source = "Données Synthétiques (Simulation NLP)"
        reviews = [
            "Produit génial, je recommande !", "Livraison trop lente, nul.",
            "Correct pour le prix.", "Service client déplorable, à fuir.",
            "J'adore, excellente qualité.", "Ça ne marche pas, déçu."
        ]
        df = pd.DataFrame({'Review': np.random.choice(reviews, 200)})
    return df, source

# --- TABS (ONGLETS) ---
tab1, tab2, tab3, tab4 = st.tabs(["1. Attribution (Shapley)", "2. Segmentation (RFM)", "3. NLP (Sentiments)", "4. Export Power BI"])

# ==========================================
# TAB 1 : ATTRIBUTION (Gardé Synthétique)
# ==========================================
with tab1:
    st.header("Attribution Marketing (Game Theory)")
    st.info("Simulation de parcours multi-touch pour calculer le vrai ROI des canaux.")
    
    # Simulation Parcours
    channels = ['Facebook', 'Google Ads', 'Email', 'TikTok', 'TV']
    data_attr = []
    for _ in range(1000):
        path = np.random.choice(channels, np.random.randint(1, 5), replace=False)
        conv = 1 if ('Email' in path or 'TV' in path) and np.random.random() > 0.3 else 0
        data_attr.append({'Path': path, 'Conversion': conv})
    df_attr = pd.DataFrame(data_attr)

    # Calcul Shapley Simplifié
    coalitions = defaultdict(list)
    for _, row in df_attr.iterrows():
        coalitions[tuple(sorted(row['Path']))].append(row['Conversion'])
    coalition_values = {k: np.mean(v) for k, v in coalitions.items()}
    
    shapley_values = defaultdict(float)
    for channel in channels:
        for coalition, val_with in coalition_values.items():
            if channel in coalition:
                subset = tuple(c for c in coalition if c != channel)
                val_without = coalition_values.get(subset, 0)
                shapley_values[channel] += (val_with - val_without)
    
    # Visu
    res = pd.Series(shapley_values).sort_values()
    st.bar_chart(res)
    st.caption("Contribution marginale de chaque canal (Score de Shapley).")

# ==========================================
# TAB 2 : SEGMENTATION (RFM)
# ==========================================
with tab2:
    st.header("Segmentation Client (K-Means)")
    df_trans, source_msg = load_transaction_data()
    st.success(f"Source des données : **{source_msg}**")
    
    # Calcul RFM (Recency, Frequency, Monetary)
    snapshot_date = df_trans['InvoiceDate'].max() + pd.Timedelta(days=1)
    rfm = df_trans.groupby('Customer ID').agg({
        'InvoiceDate': lambda x: (snapshot_date - x.max()).days, # Récence
        'Customer ID': 'count', # Fréquence
        'TotalAmount': 'sum'    # Montant
    }).rename(columns={'InvoiceDate': 'Recency', 'Customer ID': 'Frequency', 'TotalAmount': 'Monetary'})
    
    # Clustering
    scaler = StandardScaler()
    rfm_scaled = scaler.fit_transform(rfm)
    kmeans = KMeans(n_clusters=3, random_state=42)
    rfm['Cluster'] = kmeans.fit_predict(rfm_scaled)
    rfm['Cluster'] = rfm['Cluster'].astype(str)
    
    c1, c2 = st.columns([1, 2])
    with c1:
        st.dataframe(rfm.groupby('Cluster').mean().sort_values('Monetary', ascending=False))
    with c2:
        fig = px.scatter_3d(rfm, x='Recency', y='Frequency', z='Monetary', color='Cluster', title="Segmentation 3D")
        st.plotly_chart(fig, use_container_width=True)

# ==========================================
# TAB 3 : NLP & SENTIMENTS (BONUS)
# ==========================================
with tab3:
    st.header("Analyse de Sentiments (NLP)")
    df_reviews, source_nlp = load_reviews_data()
    st.info(f"Source : {source_nlp}")
    
    if st.button("Lancer l'Analyse NLP"):
        # Calcul de polarité (-1 = Négatif, +1 = Positif)
        df_reviews['Polarity'] = df_reviews['Review'].apply(lambda x: TextBlob(str(x)).sentiment.polarity)
        
        # Catégorisation
        def get_sentiment(score):
            if score > 0.1: return 'Positif'
            elif score < -0.1: return 'Négatif'
            else: return 'Neutre'
        
        df_reviews['Sentiment'] = df_reviews['Polarity'].apply(get_sentiment)
        
        c1, c2 = st.columns(2)
        with c1:
            st.dataframe(df_reviews[['Review', 'Sentiment', 'Polarity']].head(10))
        with c2:
            fig_nlp = px.pie(df_reviews, names='Sentiment', title="Répartition des Avis", color='Sentiment',
                             color_discrete_map={'Positif':'green', 'Négatif':'red', 'Neutre':'grey'})
            st.plotly_chart(fig_nlp)
            
        # Sauvegarde pour Power BI
        df_reviews.to_csv("powerbi_nlp_export.csv", index=False)
        st.success(" Données NLP prêtes pour Power BI (fichier 'powerbi_nlp_export.csv')")

# ==========================================
# TAB 4 : EXPORT POWER BI
# ==========================================
with tab4:
    st.header(" Bridge Power BI")
    st.markdown("""
    Cette section prépare les fichiers propres pour votre dashboard Power BI.
    
    **Instructions pour Power BI :**
    1. Téléchargez les CSV ci-dessous.
    2. Ouvrez Power BI Desktop -> "Obtenir les données" -> "Texte/CSV".
    3. Créez vos visuels (ex: Pie Chart pour les Sentiments, Scatter Plot pour les Clusters).
    """)
    
    # Bouton Export Segmentation
    csv_rfm = rfm.to_csv().encode('utf-8')
    st.download_button(" Télécharger Segmentation (RFM)", csv_rfm, "powerbi_rfm.csv", "text/csv")
    
    # Bouton Export Attribution
    shapley_df = pd.DataFrame(list(shapley_values.items()), columns=['Canal', 'Score'])
    csv_shap = shapley_df.to_csv(index=False).encode('utf-8')
    st.download_button(" Télécharger Attribution (Shapley)", csv_shap, "powerbi_shapley.csv", "text/csv")