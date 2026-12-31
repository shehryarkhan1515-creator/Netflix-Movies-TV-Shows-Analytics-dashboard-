import pandas as pd
import numpy as np


def load_and_clean_data(filepath: str = "data/moviebox_series_tv_shows.csv") -> tuple[pd.DataFrame, dict]:
    """Load the raw CSV dataset, clean duplicates/whitespace/missing values, and return (df, stats)."""
    raw_df = pd.read_csv(filepath)
    raw_rows = len(raw_df)
    missing_before = int(raw_df.isna().sum().sum())

    df = raw_df.copy()

    # Standardize string columns (strip whitespace & fix casing where appropriate)
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].astype("string").str.strip()

    if "genre" in df.columns:
        df["genre"] = df["genre"].str.title()
    if "country" in df.columns:
        df["country"] = df["country"].fillna("Unknown")
    if "content_rating" in df.columns:
        df["content_rating"] = df["content_rating"].fillna("Not Rated")
    if "network" in df.columns:
        # Preserve acronyms like HBO, BBC, FX, AMC
        acronym_map = {
            "HBO": "HBO",
            "BBC": "BBC",
            "AMC": "AMC",
            "FX": "FX",
            "NETFLIX": "Netflix",
            "AMAZON PRIME": "Amazon Prime",
            "DISNEY+": "Disney+",
            "APPLE TV+": "Apple TV+",
            "HULU": "Hulu",
            "SHOWTIME": "Showtime",
        }
        df["network"] = df["network"].apply(
            lambda x: acronym_map.get(str(x).upper(), str(x).title()) if pd.notna(x) else "Unknown"
        )

    # Remove exact duplicate rows
    dup_count = int(df.duplicated().sum())
    df = df.drop_duplicates().reset_index(drop=True)

    # Parse release_date and extract year/month
    if "release_date" in df.columns:
        df["release_date"] = pd.to_datetime(df["release_date"], errors="coerce")
        df["release_year"] = df["release_date"].dt.year

    # Impute numerical missing values with median
    num_cols = df.select_dtypes(include=[np.number]).columns
    for col in num_cols:
        if df[col].isna().any():
            df[col] = df[col].fillna(df[col].median())

    stats = {
        "raw_rows": raw_rows,
        "clean_rows": len(df),
        "duplicates_removed": dup_count,
        "missing_before": missing_before,
        "missing_after": int(df.isna().sum().sum()),
        "columns": len(df.columns),
    }
    return df, stats


def apply_filters(
    df: pd.DataFrame,
    date_range: tuple | None = None,
    selected_genre: str = "All",
    selected_networks: list | None = None,
    rating_range: tuple[float, float] | None = None,
    search_query: str = "",
) -> pd.DataFrame:
    """Apply all linked sidebar filters to the dataset."""
    filtered = df.copy()

    # 1. Date / Time Range Filter
    if date_range and len(date_range) == 2 and "release_date" in filtered.columns:
        start_date, end_date = pd.to_datetime(date_range[0]), pd.to_datetime(date_range[1])
        filtered = filtered[
            (filtered["release_date"] >= start_date) & (filtered["release_date"] <= end_date)
        ]

    # 2. Category Filter (Single Dropdown)
    if selected_genre and selected_genre != "All" and "genre" in filtered.columns:
        filtered = filtered[filtered["genre"] == selected_genre]

    # 3. Multi-Select Filter
    if selected_networks and "network" in filtered.columns:
        filtered = filtered[filtered["network"].isin(selected_networks)]

    # 4. Numerical Range Slider
    if rating_range and "rating" in filtered.columns:
        low, high = rating_range
        filtered = filtered[(filtered["rating"] >= low) & (filtered["rating"] <= high)]

    # 5. Search / Text Filter
    if search_query and search_query.strip():
        q = search_query.strip().lower()
        searchable_cols = [c for c in ["title", "genre", "network", "country", "language"] if c in filtered.columns]
        if searchable_cols:
            mask = filtered[searchable_cols].apply(
                lambda col: col.astype(str).str.lower().str.contains(q, na=False)
            ).any(axis=1)
            filtered = filtered[mask]

    return filtered
