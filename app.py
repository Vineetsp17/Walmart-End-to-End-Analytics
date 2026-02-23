# ============================================================
# END-TO-END RETAIL ANALYTICS PLATFORM
# Descriptive + Predictive + Prescriptive
# ============================================================

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import pickle
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.linear_model import LinearRegression
from sklearn.svm import SVR
from math import sqrt

# ============================================================
# CONFIG
# ============================================================

st.set_page_config(page_title="Retail Analytics Platform", layout="wide")

st.title("🛍 End-to-End Retail Analytics Platform")
st.markdown("""
This unified dashboard covers:

- 📊 Descriptive Analytics (EDA)
- 📈 Predictive Analytics (ML Forecasting)
- 📦 Prescriptive Analytics (Business Recommendations)
""")

section = st.sidebar.radio(
    "Select Analytics Type",
    ["Descriptive Analytics", "Predictive Analytics", "Prescriptive Analytics"]
)

# ============================================================
# ================= DESCRIPTIVE ANALYTICS ====================
# ============================================================

if section == "Descriptive Analytics":

    st.header("📊 Descriptive Analytics Dashboard")

    uploaded_file = st.sidebar.file_uploader("Upload Dataset", type=["csv"])

    if uploaded_file:
        df = pd.read_csv(uploaded_file)
    else:
        st.info("Upload a CSV file to begin.")
        st.stop()

    if "Date" in df.columns:
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    st.subheader("Dataset Preview")
    st.dataframe(df.head())

    numeric_cols = df.select_dtypes(include=np.number).columns

    if "Total_Sales" in df.columns:
        st.subheader("Sales Distribution")
        fig, ax = plt.subplots()
        ax.hist(df["Total_Sales"].dropna(), bins=30)
        ax.set_title("Total Sales Distribution")
        st.pyplot(fig)

        mean_val = df["Total_Sales"].mean()
        median_val = df["Total_Sales"].median()

        st.markdown(f"""
        **Mean:** {mean_val:.2f}  
        **Median:** {median_val:.2f}
        """)

    if "Category" in df.columns and "Total_Sales" in df.columns:
        st.subheader("Sales by Category")
        cat_sales = df.groupby("Category")["Total_Sales"].sum()
        st.bar_chart(cat_sales)

    if len(numeric_cols) > 1:
        st.subheader("Correlation Heatmap")
        fig2, ax2 = plt.subplots(figsize=(8,6))
        sns.heatmap(df[numeric_cols].corr(), annot=True, cmap="coolwarm", ax=ax2)
        st.pyplot(fig2)

# ============================================================
# ================== PREDICTIVE ANALYTICS ====================
# ============================================================

elif section == "Predictive Analytics":

    st.header("📈 Predictive Analytics (ML Forecasting)")

    uploaded_file = st.sidebar.file_uploader("Upload Cleaned Dataset", type=["csv"])

    if uploaded_file:
        df = pd.read_csv(uploaded_file)
    else:
        st.info("Upload a CSV file to begin.")
        st.stop()

    st.dataframe(df.head())

    date_col = st.selectbox("Select Date Column", df.columns)
    target_col = st.selectbox("Select Target Column", df.columns)

    df[date_col] = pd.to_datetime(df[date_col])
    weekly = df.groupby(pd.Grouper(key=date_col, freq="W"))[target_col].sum().reset_index()
    weekly.rename(columns={target_col: "Sales"}, inplace=True)

    weekly["Year"] = weekly[date_col].dt.year
    weekly["Month"] = weekly[date_col].dt.month
    weekly["Week"] = weekly[date_col].dt.isocalendar().week.astype(int)
    weekly["TimeIndex"] = np.arange(len(weekly))

    st.line_chart(weekly.set_index(date_col)["Sales"])

    model_choice = st.selectbox(
        "Choose Model",
        ["Linear Regression", "Random Forest", "Gradient Boosting", "SVR"]
    )

    test_size = st.slider("Test Size %", 10, 40, 20) / 100

    if st.button("Train Model"):

        X = weekly[["Year", "Month", "Week", "TimeIndex"]]
        y = weekly["Sales"]

        split = int(len(X) * (1 - test_size))
        X_train, X_test = X[:split], X[split:]
        y_train, y_test = y[:split], y[split:]

        if model_choice == "Linear Regression":
            model = LinearRegression()
        elif model_choice == "Random Forest":
            model = RandomForestRegressor(n_estimators=200)
        elif model_choice == "Gradient Boosting":
            model = GradientBoostingRegressor()
        else:
            model = SVR()

        model.fit(X_train, y_train)
        preds = model.predict(X_test)

        col1, col2, col3 = st.columns(3)
        col1.metric("MAE", f"{mean_absolute_error(y_test, preds):.2f}")
        col2.metric("RMSE", f"{sqrt(mean_squared_error(y_test, preds)):.2f}")
        col3.metric("R²", f"{r2_score(y_test, preds):.3f}")

        results = pd.DataFrame({
            "Actual": y_test.values,
            "Predicted": preds
        }, index=weekly[date_col][split:])

        st.line_chart(results)

# ============================================================
# ================= PRESCRIPTIVE ANALYTICS ===================
# ============================================================

elif section == "Prescriptive Analytics":

    st.header("📦 Prescriptive Analytics")

    dataset_file = st.sidebar.file_uploader("Upload Engineered Dataset", type=["csv"])
    model_file = st.sidebar.file_uploader("Upload Trained Model (.pkl)", type=["pkl"])

    if dataset_file and model_file:

        df = pd.read_csv(dataset_file)
        model = pickle.load(model_file)

        df["Date"] = pd.to_datetime(df["Date"])
        df = df.sort_values("Date")

        feature_cols = df.select_dtypes(include=np.number).columns.tolist()
        feature_cols = [c for c in feature_cols if c != "Sales"]

        horizon = st.slider("Forecast Horizon (weeks)", 1, 24, 8)

        future_preds = []
        last_row = df.iloc[-1]

        for i in range(horizon):
            X_new = last_row[feature_cols].values.reshape(1, -1)
            pred = model.predict(X_new)[0]
            future_preds.append(pred)

        forecast_df = pd.DataFrame({
            "Week": range(1, horizon+1),
            "Forecast": future_preds
        })

        st.subheader("Forecast")
        st.dataframe(forecast_df)
        st.line_chart(forecast_df.set_index("Week")["Forecast"])

        st.subheader("Business Recommendation")

        avg_forecast = forecast_df["Forecast"].mean()

        st.markdown(f"""
        - Average expected demand: **{avg_forecast:.0f} units**
        - Ensure inventory planning covers forecasted levels.
        - Consider promotions if forecast shows declining trend.
        """)

    else:
        st.info("Upload both engineered dataset and model file to proceed.")