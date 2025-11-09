import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# -----------------------------
# Page configuration
# -----------------------------
st.set_page_config(page_title="Solar Data Week0", layout="wide")
st.title("Solar Data Week0 — Cross-country Explorer")

# -----------------------------
# Multiselect for countries
# -----------------------------
countries = st.multiselect(
    "Choose countries",
    ["Benin", "Sierra Leone", "Togo"],
    default=["Benin"]
)

# -----------------------------
# Load CSVs
# -----------------------------
@st.cache_data
def load_data():
    # Load CSVs
    file_paths = {
        "Benin": "/home/meseret/Documents/solar-challenge-week0/data/benin-malanville.csv",
        "Sierra Leone": "/home/meseret/Documents/solar-challenge-week0/data/sierraleone-bumbuna.csv",
        "Togo": "/home/meseret/Documents/solar-challenge-week0/data/togo-dapaong_qc.csv"
    }

    all_data_list = []
    for country, path in file_paths.items():
        df = pd.read_csv(path, parse_dates=["Timestamp"])
        df.columns = df.columns.str.strip()  # remove spaces
        df["Location"] = country
        # Ensure GHI is numeric
        df["GHI"] = pd.to_numeric(df["GHI"], errors="coerce")
        all_data_list.append(df)

    all_data = pd.concat(all_data_list, ignore_index=True)
    return all_data

# Load data
data = load_data()

# Debug: Show first 5 rows and columns
st.subheader("Loaded Data Preview")
st.write("Columns:", data.columns.tolist())
st.dataframe(data.head())

filtered_data = data[data["Location"].isin(countries)].dropna(subset=["GHI"])

# Debug: show filtered data info
st.subheader("Filtered Data Info")
st.write(f"Selected countries: {countries}")
st.write(f"Rows with GHI data: {len(filtered_data)}")
st.write("Unique countries in filtered data:", filtered_data["Location"].unique())

st.subheader("Data Table")
if filtered_data.empty:
    st.warning("No data available for the selected countries.")
else:
    st.dataframe(filtered_data[["Timestamp", "GHI", "Location"]])

# -----------------------------
# Show GHI boxplot
# -----------------------------
st.subheader("GHI Comparison")
if len(filtered_data["Location"].unique()) < 2:
    st.info("Select at least two countries with GHI data to show comparison.")
else:
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.boxplot(x="Location", y="GHI", data=filtered_data, ax=ax)
    sns.swarmplot(x="Location", y="GHI", data=filtered_data, color=".25", ax=ax)
    ax.set_title("GHI Distribution by Country")
    ax.set_ylabel("GHI (W/m²)")
    ax.set_xlabel("Country")
    st.pyplot(fig)
