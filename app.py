import streamlit as st
import pandas as pd

# Configuration de la page
st.set_page_config(page_title="Edilkamin Support Assistant", layout="wide")

st.title("🛠️ Edilkamin : Assistant Diagnostic & Pannes")
st.markdown("---")

# Simulation de la base de données extraite de votre fichier "FR Alarmes Produits 18_09_2024.xlsx"
# Dans une version finale, ce dictionnaire serait alimenté automatiquement par le fichier Excel.
data = {
    "Allumage échoué (AL 10 / Feuille 1)": {
        "description": "La température des fumées ne dépasse pas le seuil de START dans les 15 minutes.",
        "questions": ["La flamme est-elle apparue ?", "Y a-t-il du pellet dans le creuset ?"],
        "actions": ["Vider et nettoyer le creuset", "Vérifier la qualité du granulé", "Vérifier la résistance d'allumage"],
        "pieces": ["Bougie d'allumage", "Motoréducteur (si pas de pellet)"]
    },
    "Stop Flamme (AL 11 / Feuille 9)": {
        "description": "La température des fumées est descendue sous le seuil de fonctionnement.",
        "questions": ["Le réservoir est-il vide ?", "Le feu s'est-il étouffé doucement ?"],
        "actions": ["Nettoyage complet du poêle", "Vérifier si le motoréducteur tourne"],
        "pieces": ["Sonde de température fumées", "Motoréducteur de la vis sans fin"]
    },
    "Échec Vérification Air (AL 01 / Feuille 3)": {
        "description": "Le capteur de flux détecte un débit d'air insuffisant.",
        "questions": ["La porte est-elle bien fermée ?", "Le joint est-il en bon état ?"],
        "actions": ["Nettoyer le tube d'aspiration", "Vérifier l'étanchéité de la porte"],
        "pieces": ["Capteur de flux", "Joint de porte"]
    }
}

# --- INTERFACE UTILISATEUR ---

col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("📋 Identification de l'appel")
    produit = st.selectbox("Sélectionnez le produit Edilkamin :", 
                          ["Aida", "Iris Plus", "The Mind", "Laguna", "Aris", "Cherie Up"])
    
    alarme = st.selectbox("Code Alarme affiché :", list(data.keys()))
    
    st.info(f"📍 Modèle détecté : {produit}\n⚠️ Code : {alarme}")

with col2:
    res = data[alarme]
    st.subheader(f"🔍 Diagnostic : {alarme}")
    
    st.warning(f"**Signification :** {res['description']}")
    
    tabs = st.tabs(["💬 Questions Client", "🛠️ Actions Employé", "📦 Pièces à Prévoir"])
    
    with tabs[0]:
        for q in res['questions']:
            st.write(f"- {q}")
            
    with tabs[1]:
        st.success("Demandez au client d'effectuer ces étapes :")
        for a in res['actions']:
            st.write(f"✅ {a}")
            
    with tabs[2]:
        st.error("Si l'intervention technicien est nécessaire :")
        st.write("**Pièces probables à emporter :**")
        st.code(", ".join(res['pieces']))

st.markdown("---")
st.caption("Base de données basée sur le fichier : FR Alarmes Produits 18_09_2024.xlsx")