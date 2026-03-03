import streamlit as st

st.title("Gestion des Accessoires")
nom = st.text_input("Nom de l'accessoire")
prix = st.number_input("Prix")

if st.button("Valider"):
    st.success(f"Accessoire ajouté : {nom} - {prix} DT")
