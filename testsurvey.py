import streamlit as st
import pandas as pd

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="Survey Data Analysis",
    page_icon="📊",
    layout="wide"
)

# =========================
# DARK MODE + CUTE PINK TITLE THEME
# =========================
custom_css = """
<style>
    /* Main background */
    .main {
        background-color: #1A1A1D;
    }

    /* Sidebar */
    .sidebar .sidebar-content {
        background-color: #2D2D31;
        color: #FFFFFF;
    }

    /* Headings */
    h1, h2, h3 {
        color: #E7A6F7;  /* cute pink-lilac color */
        font-weight: 800;
    }

    /* Text */
    p, .stMarkdown, label, span {
        color: #F5F5F7 !important;
    }
</style>
"""
st.markdown(custom_css, unsafe_allow_html=True)

# =========================
# SIDEBAR PROFILE
# =========================
st.sidebar.title("👩‍💻 Creator Profile")
st.sidebar.markdown("""
**Created by:**  
✨ *Zahira Putri Muqarrabin*  

**Final Project - Statistics**  

**Group Members:**  
1. Kenrick Sierra Kisworo (004202400070)  
2. Muhammad Dicky Ramadhan (00420240011)  
3. Osvaldo Yehuda Panjaitan (00420240031)  
4. Zahira Putri Muqarrabin (004202400127)  
""")

st.sidebar.markdown("---")

analysis_type = st.sidebar.radio("Select Analysis Type:", ["Descriptive Analysis", "Association Analysis"])
st.sidebar.markdown("---")

# =========================
# MAIN TITLE
# =========================
st.title("📊 Survey Data Analysis Web App")
st.write("Upload your Excel file to begin analysis.")

# =========================
# FILE UPLOAD
# =========================
uploaded_file = st.file_uploader("Upload Excel File", type=["xlsx"])

if uploaded_file:
    df = pd.read_excel(uploaded_file)

    st.subheader("📄 Data Preview")
    st.dataframe(df)

    # Select numeric variables only
    numeric_columns = df.select_dtypes(include=["int64", "float64"]).columns.tolist()

    if len(numeric_columns) == 0:
        st.error("No numeric columns found in the dataset.")

    else:

        # =========================
        # DESCRIPTIVE ANALYSIS
        # =========================
        if analysis_type == "Descriptive Analysis":
            st.header("📘 Descriptive Analysis")

            selected_var = st.selectbox("Choose a numerical variable:", numeric_columns)

            if selected_var:
                st.subheader(f"Statistics Summary for `{selected_var}`")
                st.write(df[selected_var].describe())

                # Histogram
                st.subheader("📊 Histogram")
                plt.figure(figsize=(7,4))
                sns.histplot(df[selected_var], kde=True)
                st.pyplot(plt)

        # =========================
        # ASSOCIATION ANALYSIS
        # =========================
        elif analysis_type == "Association Analysis":
            st.header("🔗 Association Between Two Variables")

            col1, col2 = st.columns(2)

            with col1:
                var1 = st.selectbox("Select Variable 1:", numeric_columns)
            with col2:
                var2 = st.selectbox("Select Variable 2:", numeric_columns)

            method = st.selectbox("Choose Correlation Method:", ["Pearson", "Spearman"])

            if var1 and var2:
                st.subheader(f"Correlation Result ({method})")

                corr_value = df[[var1, var2]].corr(method.lower()).iloc[0, 1]

                st.metric(label=f"{method} Correlation", value=round(corr_value, 4))

                # Scatter plot
                st.subheader("📈 Scatter Plot")
                plt.figure(figsize=(7,4))
                sns.scatterplot(data=df, x=var1, y=var2)
                st.pyplot(plt)

else:
    st.info("Please upload an Excel file to start.")
