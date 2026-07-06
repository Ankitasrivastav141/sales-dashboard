# 📊 Sales Dashboard (Streamlit + Plotly + TextBlob)

An interactive sales analytics dashboard built with **Streamlit**, **Plotly**, and
**TextBlob**, showing revenue/profit KPIs, regional & category breakdowns,
monthly trends, top products, and customer review sentiment.

---

## 📁 Project Structure

```
sales_dashboard/
├── app.py                     # Main Streamlit application
├── generate_data.py           # Script that creates the sample datasets
├── requirements.txt           # Python dependencies
├── README.md                  # This file
└── data/
    ├── sales_data.csv         # Synthetic sales transactions (3,000 rows)
    └── customer_reviews.csv   # Synthetic customer reviews (300 rows)
```

---

## ✅ Features

- **Revenue KPI** — total revenue for the selected filters
- **Profit KPI** — total profit + profit margin %
- **Sales by Region** — bar chart (Plotly)
- **Sales by Category** — donut chart (Plotly)
- **Monthly Trend** — revenue vs profit line chart
- **Top Products** — top 10 products by revenue
- **Region × Category Heatmap**
- **Interactive Filters** — date range, region, category, product (sidebar)
- **Customer Review Sentiment** — polarity scoring with TextBlob
- **Download filtered data** as CSV directly from the app

---

## 🛠️ Setup & Run in VS Code (Step by Step)

### 1. Prerequisites
- [Python 3.9+](https://www.python.org/downloads/) installed
- [VS Code](https://code.visualstudio.com/) installed
- (Recommended) the VS Code **Python** extension

### 2. Unzip the project
Extract `sales_dashboard.zip` anywhere on your computer, then open the
`sales_dashboard` folder in VS Code:
```
File → Open Folder... → select "sales_dashboard"
```

### 3. Open a terminal in VS Code
```
Terminal → New Terminal
```

### 4. (Recommended) Create a virtual environment
```bash
python -m venv venv
```
Activate it:
- **Windows (PowerShell):** `venv\Scripts\activate`
- **macOS / Linux:** `source venv/bin/activate`

### 5. Install dependencies
```bash
pip install -r requirements.txt
```

TextBlob needs a small corpora download the first time (only needed once):
```bash
python -m textblob.download_corpora
```
(If this step is skipped, the sentiment section will still generally work,
but running it once avoids any warnings.)

### 6. (Data already included) — Regenerate if you want fresh random data
The `data/` folder already ships with sample CSVs, so this step is optional:
```bash
python generate_data.py
```

### 7. Run the Streamlit app
```bash
streamlit run app.py
```

### 8. View the dashboard
VS Code / the terminal will print something like:
```
Local URL:   http://localhost:8501
Network URL: http://192.168.x.x:8501
```
Open **http://localhost:8501** in your browser — the dashboard will load
there. It will also usually open automatically.

### 9. Stop the app
Press `CTRL + C` in the terminal.

---

## 🔄 Using Your Own Data

Replace `data/sales_data.csv` with your own file, keeping these columns
(rename/map your columns to match, or edit `app.py` accordingly):

| Column      | Type   | Description                  |
|-------------|--------|-------------------------------|
| Order_ID    | int    | Unique order identifier       |
| Date        | date   | Order date (YYYY-MM-DD)       |
| Region      | text   | Sales region                  |
| Category    | text   | Product category              |
| Product     | text   | Product name                  |
| Quantity    | int    | Units sold                    |
| Unit_Price  | float  | Price per unit                |
| Revenue     | float  | Quantity × Unit Price          |
| Cost        | float  | Total cost                     |
| Profit      | float  | Revenue − Cost                 |
| Customer_ID | text   | Customer identifier            |

For review sentiment, replace `data/customer_reviews.csv` with your own file
containing at least a `Review_Text` column.

---

## 🧰 Tech Stack
- **Streamlit** — dashboard UI/framework
- **Plotly Express** — interactive charts
- **Pandas / NumPy** — data processing
- **TextBlob** — sentiment (polarity) analysis on customer reviews

---

## 🩹 Troubleshooting

- **`streamlit: command not found`** → Make sure your virtual environment is
  activated and `pip install -r requirements.txt` completed successfully.
- **Port already in use** → Run on a different port:
  `streamlit run app.py --server.port 8502`
- **TextBlob corpora error** → Run `python -m textblob.download_corpora`.
- **Blank/empty charts** → Check that your filters (sidebar) aren't excluding
  all data — click "No data matches..." warning for guidance.
