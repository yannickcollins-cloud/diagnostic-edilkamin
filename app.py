import streamlit as st
import pandas as pd

# Configuration de la page
st.set_page_config(page_title="Edilkamin Support Expert", layout="wide", page_icon="🔥")

@st.cache_data
def load_all_data():
    file_path = 'FR Alarmes Produits 18_09_2024.xlsx'
    xls = pd.ExcelFile(file_path)
    
    # 1. Extraire les descriptions détaillées (Feuilles)
    descriptions = {}
    for sheet in xls.sheet_names:
        if "Feuille" in sheet or "Foglio" in sheet:
            df = pd.read_excel(file_path, sheet_name=sheet)
            # On nettoie le texte pour en faire un bloc lisible
            content = []
            for _, row in df.iterrows():
                line = " ".join([str(val) for val in row if pd.notnull(val)])
                if line.strip(): content.append(line.strip())
            descriptions[sheet] = "\n".join(content)
            
    # 2. Extraire la liste des produits (on exclut les feuilles techniques)
    produits_exclus = ['Produits', 'smart', 'Paramètres', 'Feuille']
    liste_produits = [s for s in xls.sheet_names if not any(ex in s for ex in produits_exclus)]
    
    # 3. Mapper les alarmes par produit
    mapping_produits = {}
    for p in liste_produits:
        df_p = pd.read_excel(file_path, sheet_name=p)
        # On récupère toutes les valeurs uniques qui ressemblent à des alarmes ou des noms de feuilles
        potential_alarms = []
        for col in df_p.columns:
            vals = df_p[col].dropna().astype(str).unique()
            potential_alarms.extend([v for v in vals if len(v) < 30])
        mapping_produits[p] = sorted(list(set(potential_alarms)))
        
    return liste_produits, mapping_produits, descriptions

# Chargement des données
try:
    prods, maps, descs = load_all_data()
    
    st.title("🛠️ Edilkamin : Diagnostic Expert Complet")
    st.sidebar.header("Configuration")
    
    # Sélection du produit
    produit_sel = st.sidebar.selectbox("1. Choisissez le modèle :", prods)
    
    # Sélection de l'alarme
    alarme_dispo = maps.get(produit_sel, [])
    alarme_sel = st.sidebar.selectbox("2. Choisissez l'alarme ou le sujet :", alarme_dispo)
    
    st.markdown(f"### Diagnostic pour le modèle : **{produit_sel}**")
    st.info(f"Élément sélectionné : **{alarme_sel}**")
    
    # Affichage intelligent
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("📖 Description Technique")
        # On cherche si l'alarme sélectionnée correspond à une de nos feuilles de description
        found_desc = False
        for key, text in descs.items():
            if alarme_sel.lower() in key.lower() or key.lower() in alarme_sel.lower():
                st.markdown(f"**Source : {key}**")
                st.text_area("", text, height=400)
                found_desc = True
                break
        
        if not found_desc:
            st.warning("Détails spécifiques non trouvés dans les feuilles de description. Veuillez vérifier le manuel général.")

    with col2:
        st.subheader("💡 Aide rapide")
        st.write("Si cette alarme s'affiche :")
        st.markdown("- **Vérifier l'état de propreté**")
        st.markdown("- **Vérifier le type de granulés**")
        st.markdown("- **Vérifier les joints de porte**")
        
        if st.button("Générer un rapport d'intervention"):
            st.success("Rapport prêt à être envoyé au technicien.")

except Exception as e:
    st.error(f"Erreur lors de la lecture du fichier Excel : {e}")
    st.info("Vérifiez que le fichier 'FR Alarmes Produits 18_09_2024.xlsx' est bien présent sur votre GitHub.")
