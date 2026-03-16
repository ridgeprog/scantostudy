import streamlit as st
import cv2
import numpy as np
from PIL import Image
from datetime import date

st.set_page_config(
    page_title="Scan2Study",
    page_icon="📚",
    layout="centered"
)

# SIDEBAR
st.sidebar.title("📚 Scan2Study")

# Calendar
selected_date = st.sidebar.date_input("📅 Select Study Date", date.today())

st.sidebar.write("Selected Date:", selected_date)

# Menu
option = st.sidebar.selectbox(
    "Choose a tool",
    ["Scan Notes", "About"]
)

# MAIN PAGE
if option == "Scan Notes":

    st.title("📷 Scan Your Notes")
    st.write("Upload a photo of your notes.")

    uploaded_file = st.file_uploader(
        "Upload note image",
        type=["png","jpg","jpeg"]
    )

    if uploaded_file is not None:

        image = Image.open(uploaded_file)
        st.image(image, caption="Original Image", use_container_width=True)

        img = np.array(image)

        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        blur_value = cv2.Laplacian(gray, cv2.CV_64F).var()

        st.subheader("📊 Image Analysis")

        if blur_value < 100:
            st.error("⚠️ Your notes might be blurry.")
        else:
            st.success("✅ Your notes look readable!")

        thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)[1]

        st.subheader("🖼 Enhanced Image")
        st.image(thresh, use_container_width=True)

elif option == "About":

    st.title("About Scan2Study")
    st.write("This app helps students check if their handwritten notes are readable.")