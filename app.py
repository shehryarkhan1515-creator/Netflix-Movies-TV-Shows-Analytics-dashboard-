import streamlit as st
import pandas as pd
from filters import load_and_clean_data, apply_filters
import charts

st.set_page_config(
    page_title="Moviebox Series & TV Shows Dashboard",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Subtle custom CSS for clean KPI cards & cohesive typography
st.markdown(
    """
    <style>
    .block-container { padding-top: 1.5rem; padding-bottom: 2rem; }
    [data-testid="stMetric"] {
        background-color: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-radius: 10px;
        padding: 12px 16px;
        box-shadow: 0 1px 2px rgba(0,0,0,0.04);
    }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data
def get_data():
    return load_and_clean_data("data/moviebox_series_tv_shows.csv")


df, clean_stats = get_data()

# --- Header ---
st.title("🎬 Moviebox Series & TV Shows Analytics Dashboard")
st.markdown(
    "Explore trends, ratings, viewership, genres, and network performance across "
    f"**{clean_stats['clean_rows']:,}** cleaned TV series & shows (2010–2026). "
    "Use the sidebar filters to dynamically update **every** chart and KPI."
)

# --- Sidebar Filters ---
st.sidebar.header("🔎 Interactive Filters")

min_date = df["release_date"].min().date()
max_date = df["release_date"].max().date()
genres_list = ["All"] + sorted(df["genre"].dropna().unique().tolist())
networks_list = sorted(df["network"].dropna().unique().tolist())
min_rating = float(df["rating"].min())
max_rating = float(df["rating"].max())

# Initialize session state for Reset button
if "date_range" not in st.session_state:
    st.session_state.date_range = (min_date, max_date)
if "selected_genre" not in st.session_state:
    st.session_state.selected_genre = "All"
if "selected_networks" not in st.session_state:
    st.session_state.selected_networks = []
if "rating_range" not in st.session_state:
    st.session_state.rating_range = (min_rating, max_rating)
if "search_query" not in st.session_state:
    st.session_state.search_query = ""


def reset_filters():
    st.session_state.date_range = (min_date, max_date)
    st.session_state.selected_genre = "All"
    st.session_state.selected_networks = []
    st.session_state.rating_range = (min_rating, max_rating)
    st.session_state.search_query = ""


date_range = st.sidebar.date_input(
    "Release Date Range",
    value=st.session_state.date_range,
    min_value=min_date,
    max_value=max_date,
    key="date_range",
)

selected_genre = st.sidebar.selectbox(
    "Category Filter (Genre)",
    options=genres_list,
    key="selected_genre",
)

selected_networks = st.sidebar.multiselect(
    "Multi-Select Filter (Networks)",
    options=networks_list,
    placeholder="All networks (select to narrow)",
    key="selected_networks",
)

rating_range = st.sidebar.slider(
    "Rating Range",
    min_value=min_rating,
    max_value=max_rating,
    step=0.1,
    key="rating_range",
)

search_query = st.sidebar.text_input(
    "Search / Keyword (Title, Country, Language)",
    placeholder="e.g., Echoes, South Korea, Sci-Fi",
    key="search_query",
)

st.sidebar.button("🔄 Reset / Clear Filters", on_click=reset_filters, use_container_width=True)

st.sidebar.divider()
with st.sidebar.expander("🧹 Data Cleaning Summary"):
    st.write(f"**Raw rows:** {clean_stats['raw_rows']:,}")
    st.write(f"**Duplicates removed:** {clean_stats['duplicates_removed']}")
    st.write(f"**Missing values fixed:** {clean_stats['missing_before']} → {clean_stats['missing_after']}")
    st.write(f"**Clean rows:** {clean_stats['clean_rows']:,}")
    st.write(f"**Columns:** {clean_stats['columns']}")

# --- Apply Linked Filters ---
filtered_df = apply_filters(
    df,
    date_range=date_range if isinstance(date_range, tuple) and len(date_range) == 2 else None,
    selected_genre=selected_genre,
    selected_networks=selected_networks,
    rating_range=rating_range,
    search_query=search_query,
)

if filtered_df.empty:
    st.warning("No shows match the current filter combination. Click **Reset / Clear Filters** in the sidebar.")
    st.stop()

# --- KPI Cards ---
k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("Total Shows", f"{len(filtered_df):,}")
k2.metric("Average Rating", f"{filtered_df['rating'].mean():.2f} / 10")
k3.metric("Avg Views (M)", f"{filtered_df['views_millions'].mean():.1f}M")
k4.metric("Highest Rating", f"{filtered_df['rating'].max():.1f}")
k5.metric("Lowest Rating", f"{filtered_df['rating'].min():.1f}")

st.divider()

# --- Section 1: Category & Distribution Overview ---
st.subheader("1. Category & Distribution Overview")
c1, c2 = st.columns(2)
with c1:
    st.pyplot(charts.plot_pie_genre_distribution(filtered_df), use_container_width=True)
with c2:
    st.pyplot(charts.plot_histogram_rating(filtered_df), use_container_width=True)

# --- Section 2: Trends Over Time ---
st.subheader("2. Trends Over Time")
c3, c4 = st.columns(2)
with c3:
    st.pyplot(charts.plot_line_yearly_trend(filtered_df), use_container_width=True)
with c4:
    st.pyplot(charts.plot_area_cumulative_releases(filtered_df), use_container_width=True)

# --- Section 3: Network & Relationship Analysis ---
st.subheader("3. Network Performance & Relationships")
c5, c6 = st.columns(2)
with c5:
    st.pyplot(charts.plot_bar_network_avg_views(filtered_df), use_container_width=True)
with c6:
    st.pyplot(charts.plot_scatter_popularity_vs_views(filtered_df), use_container_width=True)

# --- Section 4: Spread, Density & Counts ---
st.subheader("4. Spread, Outliers, Density & Content Ratings")
c7, c8 = st.columns(2)
with c7:
    st.pyplot(charts.plot_box_runtime_by_genre(filtered_df), use_container_width=True)
with c8:
    st.pyplot(charts.plot_violin_rating_by_status(filtered_df), use_container_width=True)

c9, c10 = st.columns(2)
with c9:
    st.pyplot(charts.plot_count_content_rating(filtered_df), use_container_width=True)
with c10:
    st.pyplot(charts.plot_heatmap_correlation(filtered_df), use_container_width=True)

# --- Section 5: Raw Data Preview ---
st.divider()
with st.expander("📋 Explore Filtered Dataset"):
    st.dataframe(filtered_df.reset_index(drop=True), use_container_width=True)
    csv_bytes = filtered_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="⬇️ Download Filtered Data as CSV",
        data=csv_bytes,
        file_name="moviebox_filtered_shows.csv",
        mime="text/csv",
    )
