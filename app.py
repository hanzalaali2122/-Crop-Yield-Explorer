# app.py

import pandas as pd
import numpy as np
import streamlit as st
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split


@st.cache_data
def load_data(path: str) -> pd.DataFrame:
    data = pd.read_csv(path)
    data = data.copy()
    data.fillna(method="ffill", inplace=True)
    data.fillna(0, inplace=True)
    data["year"] = data["year"].astype(int)
    return data


@st.cache_data
def build_wheat_model(data: pd.DataFrame) -> tuple:
    X = data[["year"]]
    y = data["wheat_production_mt"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    model = LinearRegression()
    model.fit(X_train, y_train)
    score = model.score(X_test, y_test)
    return model, score


def format_number(value: float) -> str:
    return f"{value:,.0f}"


def main() -> None:
    st.set_page_config(page_title="Crop Yield Dashboard", layout="wide")

    st.title("Crop Yield Explorer")
    st.write(
        "Interactive dashboard for global staple crop production and trends using the available dataset."
    )

    data = load_data("crop_yields.csv")

    years = int(data["year"].min()), int(data["year"].max())
    year_range = st.sidebar.slider(
        "Select year range",
        years[0],
        years[1],
        (years[0], years[1]),
        step=1,
    )

    crop_options = {
        "Maize": "maize_production_mt",
        "Rice": "rice_paddy_production_mt",
        "Wheat": "wheat_production_mt",
    }
    selected_crops = st.sidebar.multiselect(
        "Select crops",
        options=list(crop_options.keys()),
        default=list(crop_options.keys()),
    )

    chart_type = st.sidebar.selectbox(
        "Chart type",
        [
            "Production Trends",
            "Year-over-Year Growth",
            "Area vs Production",
            "Total Staple Production",
        ],
    )

    st.sidebar.markdown("---")
    st.sidebar.write("Use this sidebar to filter years, crop series, and chart type.")

    filtered = data[(data["year"] >= year_range[0]) & (data["year"] <= year_range[1])]

    st.subheader("Dataset overview")
    col1, col2 = st.columns([2, 1])
    with col1:
        st.dataframe(filtered.reset_index(drop=True), height=350)
    with col2:
        st.metric("Years available", f"{years[0]} – {years[1]}")
        st.metric(
            "Records",
            format_number(filtered.shape[0]),
        )
        st.metric(
            "Total staple production (latest year)",
            format_number(int(filtered["total_staple_production_mt"].iloc[-1])),
        )

    st.markdown("---")

    if chart_type == "Production Trends":
        st.subheader("Production trends")
        trend_df = filtered[["year"] + [crop_options[c] for c in selected_crops]]
        trend_df = trend_df.set_index("year")
        st.line_chart(trend_df)

    elif chart_type == "Year-over-Year Growth":
        st.subheader("Year-over-Year production growth")
        yoy_map = {
            "Maize": "maize_production_mt_yoy_pct",
            "Rice": "rice_paddy_production_mt_yoy_pct",
            "Wheat": "wheat_production_mt_yoy_pct",
        }
        yoy_df = filtered[["year"] + [yoy_map[c] for c in selected_crops]]
        yoy_df = yoy_df.set_index("year")
        st.line_chart(yoy_df)

    elif chart_type == "Area vs Production":
        st.subheader("Production vs planted area")
        area_columns = {
            "Maize": "maize_area_mha",
            "Rice": "rice_paddy_area_mha",
            "Wheat": "wheat_area_mha",
        }
        viz_df = filtered[["year"] + [crop_options[c] for c in selected_crops] + [area_columns[c] for c in selected_crops]]
        viz_df = viz_df.set_index("year")
        st.area_chart(viz_df)

    else:
        st.subheader("Total staple production")
        total_df = filtered[["year", "total_staple_production_mt"]].set_index("year")
        st.area_chart(total_df)
        st.write(
            "This chart shows aggregated annual production for all staple crops in the dataset."
        )

    st.markdown("---")

    st.subheader("Crop production statistics")
    stats_cols = [crop_options[c] for c in selected_crops]
    stats = filtered[stats_cols].agg(["mean", "median", "max", "min"]).T
    stats.index = selected_crops
    stats = stats.rename(
        columns={
            "mean": "Average",
            "median": "Median",
            "max": "Max",
            "min": "Min",
        }
    )
    st.table(stats.style.format("{:.0f}"))

    st.markdown("---")
    st.subheader("Wheat production forecast")

    model, score = build_wheat_model(data)
    forecast_year = st.slider("Forecast year", int(data["year"].max()) + 1, 2050, 2030)
    prediction = model.predict(np.array([[forecast_year]]))[0]

    st.metric("Linear regression R²", f"{score:.3f}")
    st.metric("Wheat forecast", f"{format_number(prediction)} mt", delta=f"{forecast_year}")
    st.write(
        "The forecast is built from a simple linear regression over wheat production by year. Use it as a trend indicator rather than a precise prediction."
    )

    st.markdown("---")
    st.subheader("Data source and usage")
    st.write(
        "This app loads `crop_yields.csv`, cleans missing values, and exposes trend charts for maize, rice, and wheat production."
    )
    st.write("To launch the app, run: `streamlit run app.py`")


if __name__ == "__main__":
    main()
