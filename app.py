import streamlit as st
import pandas as pd
import os

# ------------------- PAGE CONFIGURATION ------------------- #
st.set_page_config(
    page_title="Air Quality Analysis Dashboard",
    page_icon="🌍",
    layout="wide"
)

# ------------------- SIDEBAR NAVIGATION ------------------- #
st.sidebar.title("📂 Navigation")
page = st.sidebar.radio("Select Section", ["📁 Task 1: Data Handling", "📊 Task 2: EDA", "🤖 Task 3: Machine Learning"])

st.sidebar.markdown("---")
st.sidebar.markdown("Developed by: `Gouravjeet Singh`")
st.sidebar.markdown("CMP7005 - PRAC1")

# ------------------- PAGE 1: DATA HANDLING ------------------- #
if page.startswith("📁"):
    st.title("📁 Task 1: Data Handling")
    st.markdown("Efficiently collecting, merging, and previewing air quality datasets.")

    with st.expander("✅ 1. Import of Datasets", expanded=True):
        st.markdown("""
        - Multiple air quality CSVs were imported.
        - Features include: `PM2.5`, `PM10`, `SO2`, `NO2`, `CO`, `O3`, `TEMP`, `PRES`, `DEWP`, `RAIN`, `WSPM`, and more.
        - Stations recorded data from **2013 to 2017**.
        """)

    with st.expander("✅ 2. Merging of Datasets", expanded=True):
        st.markdown("""
        - All station-wise data were combined into one master DataFrame: `combined_data`.
        - Time columns such as `year`, `month`, `day`, `hour` help in time-series and trend analysis.
        """)

    with st.expander("✅ 3. Preview of Combined Data", expanded=True):
        try:
            df = pd.read_csv("combined_dataset.csv")
            st.dataframe(df.head(10), use_container_width=True)
        except Exception as e:
            st.error(f"Error loading dataset: {e}")

    st.success("📁 Combined dataset saved successfully as `combined_dataset.csv`")

# ------------------- PAGE 2: EDA ------------------- #
elif page.startswith("📊"):
    st.title("📊 Task 2: Exploratory Data Analysis")
    st.markdown("In-depth understanding of dataset characteristics, trends, and relationships.")

    image_folder = "Results"
    image_files = [f"result{i}.png" for i in range(1, 22)]

    for idx, img_file in enumerate(image_files, start=1):
        img_path = os.path.join(image_folder, img_file)
        if os.path.exists(img_path):
            st.image(img_path, caption=f"📈 Figure {idx}: {img_file}", use_column_width=True)
            st.markdown("---")
        else:
            st.warning(f"Image {img_file} not found.")


# ------------------- PAGE 3: MACHINE LEARNING ------------------- #
elif page.startswith("🤖"):
    st.title("🤖 Task 3: Machine Learning Model")
    st.markdown("Implementation of ML models for station classification and pollution prediction.")

    st.markdown("### 🧠 Model Objectives")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("- Predict station codes based on air quality & weather data.")
        st.markdown("- Analyze classification metrics and trends.")
    

    st.markdown("---")

    st.markdown("### 📊 Model Visualizations")

    image_folder = "Results"
    image_files = [f"result{i}.png" for i in range(22, 25)]

    for idx, img_file in enumerate(image_files, start=22):
        img_path = os.path.join(image_folder, img_file)
        if os.path.exists(img_path):
           st.image(img_path, caption=f"📌 Result {idx}: {img_file}", use_column_width=True)
        else:
         st.warning(f"Image {img_file} not found.")

