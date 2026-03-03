import streamlit as st
from pipeline.pipeline import AnimePipeline
from dotenv import load_dotenv

st.set_page_config(page_title="Anime Recommender", page_icon=":tv:", layout="wide")
load_dotenv()
@st.cache_resource
def init_pipeline():
    return AnimePipeline()
pipeline = init_pipeline()
st.title("Anime Recommender System")
st.write("Enter a query to get anime recommendations based on the synopsis and other metadata.")
query = st.text_input("Your Query", placeholder="e.g., Recommend me an action anime with a strong female lead.")
if st.button("Get Recommendations"):
    if query.strip():
        with st.spinner("Fetching recommendations..."):
            try:
                recommendation = pipeline.get_recommendation(query)
                st.markdown("### Recommendations:")
                st.markdown(recommendation)
            except Exception as e:
                st.error(f"Error: {e}")
    else:
        st.warning("Please enter a valid query.")
