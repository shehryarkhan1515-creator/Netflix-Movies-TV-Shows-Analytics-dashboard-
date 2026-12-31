# Moviebox Series & TV Shows Dashboard

An interactive **Python + Streamlit** data visualization dashboard built for the **Exploratory Data Analysis** course project. It loads, cleans, and visualizes a Moviebox Series & TV Shows dataset across **10 required chart types** with **6 linked interactive filters**.

## Course & Submission Details
- **Course:** Exploratory Data Analysis
- **Instructor:** Ali Hassan Sherazi
- **Submission Date:** 31 December 2026
- **Submission Mode:** Portal Submission

## Dataset Information
- **File:** `data/moviebox_series_tv_shows.csv`
- **Size:** 1,250 raw rows (1,220 unique after deduplication), 17 columns
- **License:** Open-source sample dataset created for educational EDA demonstration (replace with your downloaded Kaggle/TMDB TV Shows CSV in `data/` if desired — `filters.py` handles extra columns automatically).
- **Columns:** `show_id`, `title`, `genre`, `network`, `country`, `language`, `status`, `content_rating`, `release_date`, `seasons`, `episodes`, `runtime_min`, `rating`, `vote_count`, `popularity_score`, `budget_per_ep_m`, `views_millions`

## Features & Required Charts
1. **Pie Chart** — Share of shows by genre
2. **Histogram** — Distribution of show ratings with mean reference line
3. **Line Chart** — Average show rating trend over release years
4. **Bar Chart** — Average estimated views by streaming network
5. **Scatter Plot** — Popularity score vs. estimated views (sized by rating, colored by status)
6. **Box Plot** — Episode runtime spread, median, and outliers by genre
7. **Heatmap** — Correlation matrix of numerical features
8. **Area Chart** — Cumulative shows released over time
9. **Count Plot** — Frequency of content rating categories
10. **Violin Plot** — Rating distribution & probability density by show status

## Interactive Filters (All Linked)
- Release Date Range Filter
- Category Filter (Genre dropdown)
- Multi-Select Filter (Networks)
- Numerical Range Slider (Rating)
- Search / Keyword Filter (Title, Country, Language)
- One-Click **Reset / Clear Filters** button

## Folder Structure
```text
dashboard_project/
├── data/
│   └── moviebox_series_tv_shows.csv
├── notebooks/
│   └── analysis.ipynb
├── app.py
├── charts.py
├── filters.py
├── requirements.txt
└── README.md
```

## How to Run Locally
```bash
git clone <your-repo-url>
cd dashboard_project
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on GitHub & Streamlit Community Cloud
1. Create a new GitHub repository and push the contents of `dashboard_project/`.
2. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub.
3. Click **New app**, select your repository, branch (`main`), and set **Main file path** to `app.py`.
4. Click **Deploy** — Streamlit installs `requirements.txt` and launches your live dashboard automatically.

## Key Insights Summary
- Drama and Comedy make up the largest share of the catalog, while ratings cluster closely around ~7.3/10.
- Popularity score and estimated views exhibit a strong positive correlation.
- Episode runtimes show clear genre separation and outliers across documentary and sci-fi series.
