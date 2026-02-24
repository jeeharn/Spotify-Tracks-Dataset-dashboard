import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Honda Car Selling Dashboard",
    page_icon="🚗",
    layout="wide"
)

st.title("🚘 Honda Car Selling Interactive Dashboard")
st.markdown("Dashboard สำหรับวิเคราะห์ข้อมูลการขายรถ Honda")

# ===============================
# Upload CSV
# ===============================
uploaded_file = st.file_uploader("📂 Upload Honda Car Selling CSV File", type=["csv"])

if uploaded_file:

    df = pd.read_csv(uploaded_file)

    st.subheader("📄 ข้อมูลทั้งหมด (Raw Data)")
    st.dataframe(df)

    # ===============================
    # Sidebar Filters
    # ===============================
    st.sidebar.header("🔎 Filters")

    # Filter ตามปี
    if "Year" in df.columns:
        years = sorted(df["Year"].unique())
        selected_years = st.sidebar.multiselect(
            "เลือกปี",
            years,
            default=years
        )
        df = df[df["Year"].isin(selected_years)]

    # Filter ตามเกียร์
    if "Transmission" in df.columns:
        trans = df["Transmission"].unique()
        selected_trans = st.sidebar.multiselect(
            "เลือกเกียร์",
            trans,
            default=trans
        )
        df = df[df["Transmission"].isin(selected_trans)]

    # Filter ตาม Fuel
    if "Fuel_Type" in df.columns:
        fuels = df["Fuel_Type"].unique()
        selected_fuels = st.sidebar.multiselect(
            "เลือกเชื้อเพลิง",
            fuels,
            default=fuels
        )
        df = df[df["Fuel_Type"].isin(selected_fuels)]

    # ===============================
    # Price Distribution
    # ===============================
    st.subheader("💰 Price Distribution")

    if "Price" in df.columns:
        fig1 = px.histogram(
            df,
            x="Price",
            nbins=25,
            title="Distribution of Selling Price"
        )
        st.plotly_chart(fig1, use_container_width=True)

    # ===============================
    # Price vs KM Driven
    # ===============================
    st.subheader("📊 Price vs KM Driven")

    if "Price" in df.columns and "Kms_Driven" in df.columns:
        fig2 = px.scatter(
            df,
            x="Kms_Driven",
            y="Price",
            hover_data=["Model", "Year"],
            title="Price vs Kms Driven"
        )
        st.plotly_chart(fig2, use_container_width=True)

    # ===============================
    # Average Price by Year
    # ===============================
    st.subheader("📈 Average Price by Year")

    if "Year" in df.columns and "Price" in df.columns:
        avg_df = df.groupby("Year")["Price"].mean().reset_index()
        fig3 = px.line(
            avg_df,
            x="Year",
            y="Price",
            title="Average Selling Price by Year"
        )
        st.plotly_chart(fig3, use_container_width=True)

    # ===============================
    # Download Filtered Data
    # ===============================
    st.subheader("⬇ Download Filtered Data")

    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Download Filtered Data",
        data=csv,
        file_name="filtered_honda_cars.csv",
        mime="text/csv"
    )

else:
    st.info("📂 กรุณาอัปโหลดไฟล์ CSV เพื่อเริ่มใช้งาน")
