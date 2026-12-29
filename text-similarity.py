
import streamlit as st
from sentence_transformers import SentenceTransformer, util

st.set_page_config(
    page_title="Text Similarity App",
    page_icon="🧠",
    layout="centered"
)

@st.cache_resource
def load_model():
    return SentenceTransformer("all-MiniLM-L6-v2")

model = load_model()

st.title("🧠 Text Similarity Checker")
st.write("Compare two sentences using AI embeddings.")

text1 = st.text_area(
    "First sentence",
    placeholder="Enter your first sentence..."
)

text2 = st.text_area(
    "Second sentence",
    placeholder="Enter your second sentence..."
)

if st.button("Calculate Similarity", type="primary"):

    if not text1.strip() or not text2.strip():
        st.warning("Please enter both sentences.")

    else:
        # Convert sentences into embeddings
        embedding1 = model.encode(
            text1,
            convert_to_tensor=True
        )

        embedding2 = model.encode(
            text2,
            convert_to_tensor=True
        )

        # Calculate cosine similarity
        similarity = util.cos_sim(
            embedding1,
            embedding2
        ).item()

        st.divider()

        st.subheader("Similarity Result")

        st.metric(
            "Cosine Similarity",
            f"{similarity:.4f}"
        )

        st.progress(max(0.0, min(1.0, (similarity + 1) / 2)))

        if similarity >= 0.75:
            st.success("Highly similar meaning")
        elif similarity >= 0.50:
            st.info("Moderately similar meaning")
        elif similarity >= 0.25:
            st.warning("Some semantic similarity")
        else:
            st.error("Low semantic similarity")

        st.caption(
            "Similarity is a model-dependent score, "
            "not a probability or factual guarantee."
        )