import streamlit as st
import requests
import json

st.set_page_config(
    page_title="Dental AI Treatment Planner",
    layout="wide"
)

st.title("Dental AI Treatment Planner")
st.write("Upload an intraoral photo to generate a full treatment plan with narrative and PMS export.")

uploaded_file = st.file_uploader("Upload Image", type=["jpg", "jpeg", "png"])

if uploaded_file:
    with st.spinner("Analyzing image..."):
        files = {"image": uploaded_file}
        response = requests.post(
            "http://localhost:8000/treatment/analyze",
            files=files
        )

        data = response.json()

    pipeline = data["pipeline"]
    pms_export = data["pms_export"]

    # ------------------------------------------------------------
    # NARRATIVE
    # ------------------------------------------------------------
    st.header("📝 Narrative Summary")
    st.write(pipeline["plan"]["narrative"])

    # ------------------------------------------------------------
    # PROCEDURES
    # ------------------------------------------------------------
    st.header("🦷 Procedures (Sorted by Priority)")
    for p in pipeline["plan"]["procedures"]:
        st.subheader(f"Tooth {p['tooth']} — {p['condition']}")
        st.write(f"Surface: {p['surface']} (confidence {p['surface_confidence']:.2f})")
        st.write(f"CDT Code: {p['code']}")
        st.write(f"Fee: ${p['fee']}")
        st.write(f"Insurance Pays: ${p['insurance_pay']}")
        st.write(f"Patient Pays: ${p['patient_pay']}")
        st.write(f"Priority Score: {p['priority_score']}")
        st.write(f"Category: {p['category']}")
        st.write(f"Flags: {p['validation_flags']}")

    # ------------------------------------------------------------
    # CATEGORY SUMMARY
    # ------------------------------------------------------------
    st.header("📊 Category Summary")
    st.json(pipeline["plan"]["category_summary"])

    # ------------------------------------------------------------
    # PRIORITY SUMMARY
    # ------------------------------------------------------------
    st.header("🔥 Priority Summary")
    st.json(pipeline["plan"]["priority_summary"])

    # ------------------------------------------------------------
    # PMS EXPORT
    # ------------------------------------------------------------
    st.header("🏥 PMS Export Preview")
    st.json(pms_export)
