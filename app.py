import streamlit as st
import pandas as pd
import numpy as np
import joblib
from pathlib import Path

st.set_page_config(
    page_title="Housing Price Estimator",
    layout="wide",
)

BASE_DIR = Path(__file__).parent

@st.cache_resource
def load_model():
    model = joblib.load(BASE_DIR / "models" / "housing_model.joblib")
    columns = joblib.load(BASE_DIR / "models" / "feature_columns.joblib")
    return model, columns

@st.cache_data
def load_data():
    return pd.read_csv(BASE_DIR / "data" / "california_housing_clean.csv")

model, columns = load_model()
df = load_data()

st.title("Housing Price Estimator")
st.write("Enter neighborhood details to get an estimated median house price.")

tab1, tab2 = st.tabs(["Predict Price", "Explore Data"])

with tab1:
    st.subheader("Input Neighborhood Details")

    def slider(label, col):
        return st.slider(
            label,
            float(df[col].min()),
            float(df[col].max()),
            float(df[col].median()),
        )

    col1, col2 = st.columns(2)
    with col1:
        med_inc = slider("Median Income ($100,000s)", "MedInc")
        house_age = slider("Median House Age (Years)", "HouseAge")
        ave_rooms = slider("Average Rooms Per House", "AveRooms")
        ave_bedrooms = slider("Average Bedrooms Per House", "AveBedrms")
    with col2:
        population = slider("Population", "Population")
        ave_occupancy = slider("Average Occupancy Per House", "AveOccup")
        latitude = slider("Latitude", "Latitude")
        longitude = slider("Longitude", "Longitude")

    if st.button("Predict Price"):
        input_data = {
                "MedInc": med_inc,
                "HouseAge": house_age,
                "AveRooms": ave_rooms,
                "AveBedrms": ave_bedrooms,
                "Population": population,
                "AveOccup": ave_occupancy,
                "Latitude": latitude,
                "Longitude": longitude,
                "RoomsPerBedroom": ave_rooms / ave_bedrooms if ave_bedrooms != 0 else 0,
        }
        input_df = pd.DataFrame([input_data])[columns]
        prediction = model.predict(input_df)[0]
        st.metric("Estimated Median House Price", f"${prediction * 100000:,.2f}")

with tab2:
    st.subheader("Neighborhoods By Price Tier")
    tier_counts = df["PriceTier"].value_counts().reindex(["Budget", "Mid-Range", "Luxury"])
    st.bar_chart(tier_counts)

    st.subheader("Neighborhoods By Income Level")
    income_level = np.floor(df["MedInc"] + 0.5).astype(int)
    ave_price_by_income = df.groupby(income_level)["Price"].mean().round(2)
    st.bar_chart(ave_price_by_income)

    st.subheader("Income vs. Price")
    st.scatter_chart(df.sample(2000, random_state=42), x="MedInc", y="Price", color="PriceTier")