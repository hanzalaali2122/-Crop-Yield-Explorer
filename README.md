# 🌾 Crop Yield Explorer

An interactive data analysis and forecasting dashboard for global staple crop production (Wheat, Maize, Rice) built with Python, Streamlit, and Scikit-learn.

---

## 📋 Project Overview

This project analyzes historical crop production data to uncover trends, compare yields across crops, and forecast future wheat production using a linear regression model. It includes both an exploratory analysis script and a fully interactive web dashboard.

---

## 📁 Project Structure

```
├── app.py               # Streamlit web dashboard
├── main.py              # Data cleaning, EDA, and model training script
├── crop_yields.csv      # Raw dataset (required)
├── cleaned_crop_yields.csv  # Auto-generated after running main.py
└── README.md
```

---

## ⚙️ Features

- **Data Cleaning** — handles missing values, removes duplicates, and corrects data types
- **Exploratory Data Analysis (EDA)** — descriptive stats, averages, min/max, and trend identification
- **Visualizations** — production trends, year-over-year growth, area vs production, and outlier detection
- **Linear Regression Model** — trained on historical wheat production data to forecast future yields
- **Interactive Dashboard** — filter by year range, crop type, and chart style via a Streamlit web app

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/your-username/crop-yield-explorer.git
cd crop-yield-explorer
```

### 2. Install dependencies

```bash
pip install pandas numpy matplotlib scikit-learn streamlit
```

### 3. Add the dataset

Place `crop_yields.csv` in the project root directory. The file should contain the following columns:

| Column | Description |
|---|---|
| `year` | Year of record |
| `wheat_production_mt` | Wheat production (million tonnes) |
| `maize_production_mt` | Maize production (million tonnes) |
| `rice_paddy_production_mt` | Rice production (million tonnes) |
| `wheat_area_mha` | Wheat planted area (million hectares) |
| `maize_area_mha` | Maize planted area (million hectares) |
| `rice_paddy_area_mha` | Rice planted area (million hectares) |
| `total_staple_production_mt` | Total combined staple production |
| `*_yoy_pct` | Year-over-year growth % for each crop |

### 4. Run the analysis script

```bash
python main.py
```

This will clean the data, print statistics, generate plots, train the regression model, and save `cleaned_crop_yields.csv`.

### 5. Launch the dashboard

```bash
streamlit run app.py
```

Then open your browser at `http://localhost:8501`.

---

## 📊 Dashboard Sections

| Section | Description |
|---|---|
| **Dataset Overview** | Preview filtered data with key metrics |
| **Production Trends** | Line chart of crop output over selected years |
| **Year-over-Year Growth** | Annual percentage change per crop |
| **Area vs Production** | Compares harvested area with output volume |
| **Total Staple Production** | Aggregated annual production area chart |
| **Statistics Table** | Mean, median, max, min for selected crops |
| **Wheat Forecast** | Linear regression prediction up to 2050 |

---

## 🧠 Machine Learning

A **Linear Regression** model is trained on historical wheat production data:

- **Feature:** `year`
- **Target:** `wheat_production_mt`
- **Split:** 80% train / 20% test
- **Metric:** R² score (displayed in dashboard)

> Note: This is a trend-indicator model. Predictions should not be treated as precise forecasts.

---

## 🛠️ Tech Stack

- **Python 3.x**
- **Pandas** — data manipulation
- **NumPy** — numerical operations
- **Matplotlib** — static plots (main.py)
- **Scikit-learn** — linear regression model
- **Streamlit** — interactive web dashboard

---

## 📌 Notes

- Run `main.py` at least once to generate `cleaned_crop_yields.csv` before using it in analysis.
- The Streamlit app (`app.py`) reads directly from `crop_yields.csv` and handles cleaning internally.
- The `.gitignore` should exclude any large or auto-generated CSV files if needed.

---

## 🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first to discuss what you'd like to change.

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
