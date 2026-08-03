import streamlit as st
from quality_assessment import quality_gate
import tempfile


st.set_page_config(
    page_title="Fingerprint Quality Assessment",
    page_icon="🖐",
    layout="centered"
)

st.title("Fingerprint Quality Assessment")

uploaded_file = st.file_uploader(
    "Upload Fingerprint Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file:

    st.image(
    uploaded_file,
    caption="Uploaded Fingerprint",
    width=350
    )

    with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as temp_file:
        temp_file.write(uploaded_file.read())
        temp_path = temp_file.name

    result = quality_gate(temp_path)

    st.divider()

    st.subheader("Overall Result")

    st.metric(
        label="Composite Score",
        value=f"{result['composite_score']} / 100"
    )

    st.progress(result["composite_score"] / 100)

    if result["passed"]:
        st.success("✅ PASS")
    else:
        st.error("❌ FAIL")

    st.divider()

    st.subheader("Individual Quality Checks")

    st.divider()

    st.subheader("Guidance")

    st.info(result["guidance"])

    with st.expander("Detailed Values"):

        st.json(result)