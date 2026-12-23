import streamlit as st

# Page configuration
st.set_page_config(
    page_title="INFLAMM-PAIN",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Application header
st.title("INFLAMM-PAIN")
st.subheader(
    "Bioinformatics Analysis of CFA-Induced Inflammatory Pain"
)

st.markdown("""
An exploratory computational research project investigating
protein-coding genes associated with CFA-induced inflammatory
pain in mouse dorsal root ganglia (DRG).
""")

st.divider()

st.header("Research Overview")

st.write("""
This project analyses the GEO dataset GSE283287 to investigate
gene-expression patterns associated with CFA-induced inflammatory
pain, followed by functional annotation, protein characterisation,
protein-protein interaction analysis and exploratory molecular docking.
""")

st.info(
    "This application presents computational research findings. "
    "It does not constitute experimental or clinical validation."
)

st.caption("INFLAMM-PAIN | Research Dashboard")
