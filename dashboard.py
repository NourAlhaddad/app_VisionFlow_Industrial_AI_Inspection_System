import os
from datetime import datetime

import requests
import streamlit as st

API_URL = os.getenv("VISIONFLOW_API_URL", "http://localhost:8000")

st.set_page_config(page_title="VisionFlow", page_icon="VF", layout="wide")
st.markdown(
    """
    <style>
    .stApp { background: #0b1728; color: #dce6f2; }
    [data-testid="stSidebar"] { background: #101f33; }
    .metric-card { background: #13253a; border: 1px solid #264362; border-radius: 8px; padding: 14px; }
    .pass { color: #58d68d; }.fail { color: #ff6b6b; }.review { color: #f5b942; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("VisionFlow")
st.caption("Industrial AI Visual Inspection & Traceability Platform")

menu = st.sidebar.radio(
    "Navigation",
    ["Overview", "Live Inspection", "Image Analysis", "AI Inspection", "Device Management", "Inspection History", "API Integration", "Configuration"],
)

def get_json(path: str):
    try:
        response = requests.get(API_URL + path, timeout=3)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as exc:
        st.error(f"API unavailable: {exc}")
        return None

if menu == "Overview":
    metrics = get_json("/api/metrics")
    if metrics:
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Total Inspections", metrics["total"])
        c2.metric("PASS", metrics["pass"])
        c3.metric("FAIL", metrics["fail"])
        c4.metric("REVIEW", metrics["review_required"])
    st.subheader("Device Health")
    devices = get_json("/api/devices")
    if devices:
        for device in devices:
            state = "ONLINE" if device["connected"] else "OFFLINE"
            st.write(f"**{device['camera_id']}** — {state} ({'Simulated' if device['simulated'] else 'Physical'})")

elif menu == "Live Inspection":
    st.subheader("Live Inspection")
    if st.button("Run Demo Inspection", type="primary"):
        response = requests.post(API_URL + "/api/inspection", json={"camera_id": "dashboard-camera"}, timeout=15)
        if response.ok:
            data = response.json()
            c1, c2 = st.columns(2)
            c1.image(data["processed_image_path"] or data["original_image_path"], caption="Processed inspection")
            c2.subheader(data["outcome"])
            c2.json(data)
        else:
            st.error(response.text)

elif menu == "Image Analysis":
    st.subheader("Image Upload and Analysis")
    uploaded = st.file_uploader("Select product image", type=["jpg", "jpeg", "png", "bmp"])
    if uploaded and st.button("Analyze Image", type="primary"):
        response = requests.post(
            API_URL + "/api/image/upload",
            files={"file": (uploaded.name, uploaded.getvalue(), uploaded.type)},
            timeout=30,
        )
        if response.ok:
            data = response.json()
            st.image(data["processed_image_path"] or data["original_image_path"])
            st.subheader("Detections")
            st.json(data["detection_results"])
            st.subheader("OCR")
            st.json(data["ocr_results"])
            st.subheader("Barcodes")
            st.json(data["barcode_results"])
        else:
            st.error(response.text)

elif menu == "AI Inspection":
    st.subheader("AI Visual Inspection Summary")
    records = get_json("/api/inspection")
    if records:
        record = st.selectbox("Inspection", records, format_func=lambda r: f"{r['external_id']} — {r['outcome']}")
        st.write(record["ai_description"] or "No AI description available.")
        st.caption("AI observations are advisory and do not determine pass/fail.")

elif menu == "Device Management":
    st.subheader("Camera and Device Status")
    devices = get_json("/api/devices")
    if devices:
        st.dataframe(devices, use_container_width=True)

elif menu == "Inspection History":
    st.subheader("Inspection Traceability")
    outcome = st.selectbox("Outcome", ["", "PASS", "FAIL", "REVIEW_REQUIRED"])
    records = get_json("/api/inspection" + (f"?outcome={outcome}" if outcome else ""))
    if records:
        st.dataframe(records, use_container_width=True)

elif menu == "API Integration":
    st.subheader("REST API Integration")
    st.code(f"{API_URL}/api/inspection")
    st.caption("Swagger documentation is available at " + API_URL + "/docs")
    st.json(get_json("/api/health"))

else:
    st.subheader("Inspection Configuration")
    st.number_input("Detection confidence", 0.0, 1.0, 0.25)
    st.text_input("YOLO model", "demo/yolo-provider")
    st.text_input("Ollama model", "llava")
    st.toggle("Require product label", True)
    st.toggle("Require barcode", False)
