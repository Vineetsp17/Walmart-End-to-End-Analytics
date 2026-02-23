# 🛍 End-to-End Retail Analytics Platform

An integrated **Streamlit-based Retail Analytics Platform** that covers
the complete analytics lifecycle:

-   📊 Descriptive Analytics (Exploratory Data Analysis)
-   📈 Predictive Analytics (Machine Learning Forecasting)
-   📦 Prescriptive Analytics (Business Recommendations & Optimization)

This project demonstrates how raw retail data can be transformed into
insights, forecasts, and actionable business strategies --- all within a
single interactive dashboard.

------------------------------------------------------------------------

# 🚀 Project Overview

This platform allows users to:

✔ Upload retail sales datasets\
✔ Apply interactive filters\
✔ Perform Exploratory Data Analysis (EDA)\
✔ Train and compare Machine Learning models\
✔ Generate future forecasts\
✔ Convert forecasts into business recommendations\
✔ Download results as CSV files

The application is fully deployable on **Streamlit Community Cloud**.

------------------------------------------------------------------------

# 🛠 Tech Stack

-   Python
-   Streamlit
-   Pandas
-   NumPy
-   Matplotlib
-   Seaborn
-   Scikit-learn

------------------------------------------------------------------------

# 📊 1️⃣ Descriptive Analytics Module

The descriptive dashboard provides:

### Features

-   Interactive global filters (Date, Category, Region, Channel)
-   Sales distribution analysis
-   Profit distribution analysis
-   Category & Subcategory performance
-   Regional & City insights
-   Sales trend over time
-   Channel & Payment behavior
-   Discount vs Profit relationship
-   Inventory vs Demand relationship
-   Correlation heatmap

### Output

-   Visual charts
-   Auto-generated business conclusions
-   Downloadable filtered dataset

This module helps understand **what happened in the past**.

------------------------------------------------------------------------

# 📈 2️⃣ Predictive Analytics Module

The predictive dashboard enables Machine Learning forecasting.

### Included ML Models

-   Linear Regression
-   Random Forest
-   Gradient Boosting
-   Support Vector Regressor (SVR)

### Features

-   Upload cleaned sales dataset
-   Weekly time-series aggregation
-   Time-based train/test split
-   Performance metrics display:
    -   MAE
    -   RMSE
    -   MAPE
    -   R² Score
-   Actual vs Predicted visualization
-   Future forecast generation

This module answers:\
**"What is likely to happen next?"**

------------------------------------------------------------------------

# 📦 3️⃣ Prescriptive Analytics Module

The prescriptive module converts forecasts into business decisions.

### Features

-   Upload engineered dataset
-   Upload trained ML model (.pkl)
-   Future demand forecasting
-   Reorder quantity calculation
-   Safety stock logic (Service Level Z)
-   Promotion trigger identification
-   Priority period ranking
-   Executive-style business conclusions
-   Downloadable forecast & recommendation files

This module answers:\
**"What should the business do about it?"**

------------------------------------------------------------------------

# 📁 Recommended Folder Structure

    Walmart-End-to-End-Analytics/
    │
    ├── app.py
    ├── requirements.txt
    ├── README.md
    │
    ├── data/
    │   ├── Walmart Sales_Dataset_Original.csv
    │   ├── Walmart_Sales_Dataset_Cleaned.csv
    │   └── engineered_full.csv
    │
    ├── models/
    │   └── final_model.pkl

------------------------------------------------------------------------

# ⚙️ Installation & Local Run

### 1️⃣ Install Python

Check installation:

    python --version

### 2️⃣ Create Virtual Environment (Recommended)

    python -m venv venv
    .\venv\Scripts\Activate

### 3️⃣ Install Dependencies

    pip install -r requirements.txt

### 4️⃣ Run the Application

    streamlit run app.py

Open browser at:

    http://localhost:8501

------------------------------------------------------------------------

# ☁️ Deploy on Streamlit Cloud

### Step 1: Push to GitHub

Upload the following files:

-   app.py
-   requirements.txt
-   datasets (optional)
-   model file (optional)

### Step 2: Deploy

1.  Visit https://share.streamlit.io\
2.  Connect your GitHub repo\
3.  Select `app.py`\
4.  Click Deploy

You will receive a public URL that can be shared.

------------------------------------------------------------------------

# 🎯 Use Cases

-   Retail Sales Analysis
-   Business Intelligence Demonstration
-   Machine Learning Portfolio Project
-   Academic Capstone Project
-   Interview Showcase Project
-   End-to-End Analytics Demonstration

------------------------------------------------------------------------

# 📌 Key Highlights

✔ Complete Analytics Lifecycle\
✔ Modular Architecture\
✔ Interactive Dashboard\
✔ Cloud Deployment Ready\
✔ Business-Oriented Insights\
✔ Downloadable Outputs

------------------------------------------------------------------------

# 🧠 Analytics Flow

Raw Data → Descriptive Insights → Predictive Forecast → Prescriptive
Decisions

------------------------------------------------------------------------

# 👨‍💻 Author

Personal End-to-End Analytics Project\
Built for portfolio, learning, and demonstration purposes.

------------------------------------------------------------------------

⭐ If you found this project useful, consider starring the repository!
