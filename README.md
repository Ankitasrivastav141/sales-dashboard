# 📊 Sales Performance Dashboard

An interactive sales analytics dashboard built with **Streamlit**, **Plotly**, and **TextBlob** — featuring revenue & profit KPIs, regional and category breakdowns, monthly trends, top products, and customer review sentiment analysis.

🔗 **Live Demo:** [sales-dashboard-hhrdf4dcnji5gdbhctcn8n.streamlit.app](https://sales-dashboard-hhrdf4dcnji5gdbhctcn8n.streamlit.app/)

---

## ✨ Overview

This dashboard turns raw sales transaction data into an interactive, filterable analytics tool. It's designed to answer common business questions at a glance — *How much revenue and profit are we making? Which regions and categories perform best? What's trending month over month? What do customers think of our products?*

---

## 🚀 Features

| Feature | Description |
|---|---|
| 💰 **Revenue & Profit KPIs** | Total revenue, total profit, order count, average order value, and profit margin |
| 🌍 **Sales by Region** | Bar chart comparing revenue across regions |
| 🏷️ **Sales by Category** | Donut chart showing revenue share by product category |
| 📈 **Monthly Trend** | Line chart tracking revenue vs. profit over time |
| 🏆 **Top Products** | Horizontal bar chart of the top 10 products by revenue |
| 🔥 **Region × Category Heatmap** | Visualizes where revenue is concentrated across both dimensions |
| 🎛️ **Interactive Filters** | Filter by date range, region, category, and product from the sidebar |
| 💬 **Review Sentiment Analysis** | TextBlob-powered sentiment scoring (positive / neutral / negative) on customer reviews |
| 📥 **CSV Export** | Download the currently filtered dataset directly from the app |

---

## 🛠️ Tech Stack

- **[Streamlit](https://streamlit.io/)** — app framework & UI
- **[Plotly Express](https://plotly.com/python/plotly-express/)** — interactive charts
- **[Pandas](https://pandas.pydata.org/) / [NumPy](https://numpy.org/)** — data processing
- **[TextBlob](https://textblob.readthedocs.io/)** — natural language sentiment analysis

---

## 📁 Project Structure

```
sales_dashboard/
├── app.py                     # Main Streamlit application
├── generate_data.py           # Script that generates the sample datasets
├── requirements.txt           # Python dependencies
├── README.md                  # This file
├── .gitignore
└── data/
    ├── sales_data.csv         # Synthetic sales transactions (3,000 rows)
    └── customer_reviews.csv   # Synthetic customer reviews (300 rows)
```

---

## 💻 Run Locally

### 1. Clone the repository
```bash
git clone https://github.com/Ankitasrivastav141/sales-dashboard.git
cd sales-dashboard
```

### 2. Create and activate a virtual environment
```bash
python -m venv venv
```
- **Windows (PowerShell):** `venv\Scripts\activate`
- **macOS / Linux:** `source venv/bin/activate`

### 3. Install dependencies
```bash
pip install -r requirements.txt
python -m textblob.download_corpora
```

### 4. Run the app
```bash
streamlit run app.py
```

### 5. Open in browser
Navigate to **http://localhost:8501** (the terminal will print the exact URL).

---

## 🔄 Using Your Own Data

Replace `data/sales_data.csv` with your own file using this column structure:

| Column | Type | Description |
|---|---|---|
| `Order_ID` | int | Unique order identifier |
| `Date` | date | Order date (YYYY-MM-DD) |
| `Region` | text | Sales region |
| `Category` | text | Product category |
| `Product` | text | Product name |
| `Quantity` | int | Units sold |
| `Unit_Price` | float | Price per unit |
| `Revenue` | float | Quantity × Unit Price |
| `Cost` | float | Total cost |
| `Profit` | float | Revenue − Cost |
| `Customer_ID` | text | Customer identifier |

For sentiment analysis, replace `data/customer_reviews.csv` with your own file containing at least a `Review_Text` column.

---

## 🩹 Troubleshooting

- **`ModuleNotFoundError`** → Make sure your virtual environment is activated before installing packages or running the app.
- **Port already in use** → Run `streamlit run app.py --server.port 8502` to use a different port.
- **TextBlob corpora error** → Run `python -m textblob.download_corpora`.
- **Blank charts** → Check the sidebar filters aren't excluding all data.

---

## 📄 License

This project is open-source and free to use for learning and portfolio purposes.