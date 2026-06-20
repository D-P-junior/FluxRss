import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Dashboard BigData")

st.sidebar.title("Satistique")
section = st.sidebar.radio("Navigation", ["RSS Franceinfo", "Cancer du sein", "Genes"])


if section == "RSS Franceinfo":
    st.title("Analyse des articles RSS")

    data = pd.read_csv("dataset.csv")
    science = pd.read_csv("science.csv")
    economie = pd.read_csv("economie.csv")
    societe = pd.read_csv("societe.csv")

    st.subheader("Aperçu des articles")
    st.dataframe(data.head(10))

    st.subheader("Repartition par catégorie")
    categories = {
        "Science": len(science),
        "Economie": len(economie),
        "Société": len(societe)
    }
    fig, ax = plt.subplots()
    ax.pie(categories.values(), labels=categories.keys(), autopct="%1.1f%%")
    ax.set_title("Articles par catégorie")
    st.pyplot(fig)

    st.subheader("Articles par catégorie")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("**Science**")
        st.dataframe(science[["title", "date"]].head(5))
    with col2:
        st.markdown("**Economie**")
        st.dataframe(economie[["title", "date"]].head(5))
    with col3:
        st.markdown("**Société**")
        st.dataframe(societe[["title", "date"]].head(5))


elif section == "Cancer du sein":
    st.title("Prédiction Cancer du sein")

    dataset = pd.read_csv("data.csv")

    st.subheader("Aperçu du dataset")
    st.dataframe(dataset.head(10))

    st.subheader("Répartition des diagnostics")
    if "diagnosis" in dataset.columns:
        counts = dataset["diagnosis"].value_counts()
        fig, ax = plt.subplots()
        ax.bar(counts.index, counts.values, color=["green", "red"])
        ax.set_xlabel("Diagnostic")
        ax.set_ylabel("Nombre de cas")
        ax.set_title("Bénin (B) vs Malin (M)")
        st.pyplot(fig)

    st.subheader("Statistiques du dataset")
    st.write(dataset.describe())


elif section == "Genes":
    st.title("Analyse Génétique")

    genes = pd.read_csv("gene_expression.csv")

    st.subheader("Aperçu des données génétiques")
    st.dataframe(genes.head(10))

    st.subheader("Statistiques")
    st.write(genes.describe())

    st.subheader("Distribution des valeurs")
    col = st.selectbox("Choisir une colonne à visualiser", genes.columns)
    fig, ax = plt.subplots()
    ax.hist(genes[col], bins=30, color="purple", edgecolor="white")
    ax.set_title(f"Distribution de {col}")
    st.pyplot(fig)