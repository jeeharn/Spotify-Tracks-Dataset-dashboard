import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Spotify Tracks Dashboard",
    page_icon="🎵",
    layout="wide"
)

st.title("🎧 Spotify Tracks Interactive Dashboard")
st.markdown("Dashboard สำหรับวิเคราะห์ข้อมูลเพลงจาก Spotify")

# ===============================
# Upload CSV
# ===============================
uploaded_file = st.file_uploader("📂 Upload Spotify CSV File", type=["csv"])

if uploaded_file:

    # อ่านไฟล์ CSV
    df = pd.read_csv(uploaded_file)

    st.subheader("📄 ข้อมูลทั้งหมด (Raw Data)")
    st.dataframe(df)

    # ===============================
    # Sidebar Filters
    # ===============================
    st.sidebar.header("🔎 Filters")

    # เลือกศิลปิน
    if "artists" in df.columns:
        artists = df["artists"].unique()
        selected_artists = st.sidebar.multiselect(
            "เลือกศิลปิน",
            artists,
            default=artists
        )
        df = df[df["artists"].isin(selected_artists)]

    # เลือกแนวเพลง
    if "genre" in df.columns:
        genres = df["genre"].unique()
        selected_genres = st.sidebar.multiselect(
            "เลือกแนวเพลง",
            genres,
            default=genres
        )
        df = df[df["genre"].isin(selected_genres)]

    # ===============================
    # Top 10 Most Popular
    # ===============================
    st.subheader("🏆 Top 10 Songs by Popularity")

    if "popularity" in df.columns:
        top_pop = df.sort_values(by="popularity", ascending=False).head(10)

        fig1 = px.bar(
            top_pop,
            x="popularity",
            y="track_name",
            orientation="h",
            text="popularity",
            title="Top 10 Most Popular Tracks"
        )
        fig1.update_traces(textposition="outside")
        st.plotly_chart(fig1, use_container_width=True)

    # ===============================
    # Duration vs Popularity Scatter
    # ===============================
    st.subheader("📊 Duration vs Popularity")

    if "duration_ms" in df.columns and "popularity" in df.columns:
        fig2 = px.scatter(
            df,
            x="duration_ms",
            y="popularity",
            hover_data=["track_name", "artists"],
            title="Track Duration vs Popularity"
        )
        st.plotly_chart(fig2, use_container_width=True)

    # ===============================
    # Feature Histogram (Energy)
    # ===============================
    st.subheader("📈 Energy Distribution")

    if "energy" in df.columns:
        fig3 = px.histogram(
            df,
            x="energy",
            nbins=20,
            title="Distribution of Energy Level"
        )
        st.plotly_chart(fig3, use_container_width=True)

    # ===============================
    # Download Filtered Data
    # ===============================
    st.subheader("⬇ Download Filtered Data")

    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Download Spotify Filtered Data",
        data=csv,
        file_name="spotify_filtered.csv",
        mime="text/csv"
    )

else:
    st.info("📂 กรุณาอัปโหลดไฟล์ CSV เพื่อเริ่มใช้งาน")
