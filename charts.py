import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

# Consistent, clean dark-accented editorial palette
PALETTE = [
    "#1F4E79", "#2E75B6", "#3AA6B9", "#5B9BD5", "#E07A5F",
    "#F2CC8F", "#81B29A", "#3D405B", "#7D8597", "#B56576",
]
PRIMARY = "#1F4E79"
ACCENT = "#E07A5F"
BG_COLOR = "#FFFFFF"

sns.set_theme(style="whitegrid", palette=PALETTE)
plt.rcParams.update({
    "axes.titlesize": 13,
    "axes.titleweight": "bold",
    "axes.labelsize": 11,
    "xtick.labelsize": 9.5,
    "ytick.labelsize": 9.5,
    "figure.facecolor": BG_COLOR,
    "axes.facecolor": "#F8FAFC",
    "grid.color": "#E2E8F0",
    "grid.linestyle": "--",
    "grid.alpha": 0.7,
})


def plot_pie_genre_distribution(df: pd.DataFrame):
    """1. Pie Chart: Proportional distribution of top genres."""
    fig, ax = plt.subplots(figsize=(6.5, 4.8))
    counts = df["genre"].value_counts()
    if len(counts) > 6:
        top = counts.head(6)
        other = pd.Series({"Other": counts.iloc[6:].sum()})
        counts = pd.concat([top, other])
    wedges, texts, autotexts = ax.pie(
        counts.values,
        labels=counts.index,
        autopct="%1.1f%%",
        startangle=140,
        colors=PALETTE[: len(counts)],
        wedgeprops={"edgecolor": "white", "linewidth": 1.5},
        textprops={"fontsize": 9.5},
    )
    for autotext in autotexts:
        autotext.set_color("white")
        autotext.set_fontweight("bold")
    ax.set_title("Share of Shows by Genre", pad=12)
    plt.tight_layout()
    return fig


def plot_histogram_rating(df: pd.DataFrame):
    """2. Histogram: Frequency distribution of show ratings."""
    fig, ax = plt.subplots(figsize=(6.5, 4.8))
    sns.histplot(df["rating"], bins=20, kde=True, color=PRIMARY, edgecolor="white", alpha=0.85, ax=ax)
    mean_val = df["rating"].mean()
    ax.axvline(mean_val, color=ACCENT, linestyle="--", linewidth=2, label=f"Mean: {mean_val:.2f}")
    ax.set_title("Distribution of Show Ratings")
    ax.set_xlabel("Rating (0 - 10)")
    ax.set_ylabel("Number of Shows")
    ax.legend()
    plt.tight_layout()
    return fig


def plot_line_yearly_trend(df: pd.DataFrame):
    """3. Line Chart: Average rating & release volume trend over time."""
    fig, ax = plt.subplots(figsize=(6.8, 4.5))
    yearly = df.groupby("release_year", as_index=False).agg(
        avg_rating=("rating", "mean"),
        show_count=("show_id", "count"),
    ).sort_values("release_year")
    sns.lineplot(
        data=yearly, x="release_year", y="avg_rating",
        marker="o", linewidth=2.5, color=PRIMARY, label="Avg Rating", ax=ax
    )
    ax.set_title("Average Show Rating Over Release Years")
    ax.set_xlabel("Release Year")
    ax.set_ylabel("Average Rating")
    ax.legend()
    plt.tight_layout()
    return fig


def plot_bar_network_avg_views(df: pd.DataFrame):
    """4. Bar Chart: Average views (millions) across streaming networks."""
    fig, ax = plt.subplots(figsize=(6.8, 4.5))
    net_views = (
        df.groupby("network", as_index=False)["views_millions"]
        .mean()
        .sort_values("views_millions", ascending=False)
    )
    sns.barplot(data=net_views, x="views_millions", y="network", palette=PALETTE[: len(net_views)], ax=ax)
    ax.set_title("Average Estimated Views by Network")
    ax.set_xlabel("Average Views (Millions)")
    ax.set_ylabel("Network")
    plt.tight_layout()
    return fig


def plot_scatter_popularity_vs_views(df: pd.DataFrame):
    """5. Scatter Plot: Relationship between Popularity Score and Views."""
    fig, ax = plt.subplots(figsize=(6.8, 4.6))
    sns.scatterplot(
        data=df,
        x="popularity_score",
        y="views_millions",
        hue="status",
        size="rating",
        sizes=(25, 180),
        alpha=0.72,
        palette=PALETTE[: df["status"].nunique()],
        ax=ax,
    )
    ax.set_title("Popularity Score vs. Estimated Views")
    ax.set_xlabel("Popularity Score")
    ax.set_ylabel("Estimated Views (Millions)")
    ax.legend(bbox_to_anchor=(1.02, 1), loc="upper left", fontsize=8.5, title="Status / Rating")
    plt.tight_layout()
    return fig


def plot_box_runtime_by_genre(df: pd.DataFrame):
    """6. Box Plot: Spread, median, and outliers of runtime by genre."""
    fig, ax = plt.subplots(figsize=(6.8, 4.6))
    order = df.groupby("genre")["runtime_min"].median().sort_values(ascending=False).index
    sns.boxplot(data=df, x="runtime_min", y="genre", order=order, palette=PALETTE[: len(order)], ax=ax)
    ax.set_title("Episode Runtime Spread & Outliers by Genre")
    ax.set_xlabel("Runtime (Minutes)")
    ax.set_ylabel("Genre")
    plt.tight_layout()
    return fig


def plot_heatmap_correlation(df: pd.DataFrame):
    """7. Heatmap: Correlation matrix of numerical features."""
    fig, ax = plt.subplots(figsize=(7.2, 5.2))
    num_df = df.select_dtypes(include=[np.number]).drop(columns=["release_year"], errors="ignore")
    corr = num_df.corr()
    mask = np.triu(np.ones_like(corr, dtype=bool))
    sns.heatmap(
        corr,
        mask=mask,
        annot=True,
        fmt=".2f",
        cmap="RdBu_r",
        center=0,
        linewidths=0.6,
        cbar_kws={"shrink": 0.8},
        ax=ax,
    )
    ax.set_title("Feature Correlation Matrix Heatmap")
    plt.tight_layout()
    return fig


def plot_area_cumulative_releases(df: pd.DataFrame):
    """8. Area Chart: Cumulative trend of shows released over time."""
    fig, ax = plt.subplots(figsize=(6.8, 4.5))
    yearly = df.groupby("release_year").size().sort_index()
    cumulative = yearly.cumsum()
    ax.fill_between(cumulative.index, cumulative.values, color=PRIMARY, alpha=0.30)
    ax.plot(cumulative.index, cumulative.values, color=PRIMARY, linewidth=2.5, marker="o", label="Cumulative Shows")
    ax.set_title("Cumulative TV Shows & Series Released Over Time")
    ax.set_xlabel("Release Year")
    ax.set_ylabel("Cumulative Count of Shows")
    ax.legend(loc="upper left")
    plt.tight_layout()
    return fig


def plot_count_content_rating(df: pd.DataFrame):
    """9. Count Plot: Frequency of content rating categories."""
    fig, ax = plt.subplots(figsize=(6.5, 4.5))
    order = df["content_rating"].value_counts().index
    sns.countplot(data=df, x="content_rating", order=order, palette=PALETTE[: len(order)], ax=ax)
    ax.set_title("Count of Shows by Content Rating")
    ax.set_xlabel("Content Rating")
    ax.set_ylabel("Number of Shows")
    for container in ax.containers:
        ax.bar_label(container, fontsize=8.5, padding=2)
    plt.tight_layout()
    return fig


def plot_violin_rating_by_status(df: pd.DataFrame):
    """10. Violin Plot: Distribution and probability density of ratings by show status."""
    fig, ax = plt.subplots(figsize=(6.5, 4.5))
    sns.violinplot(
        data=df,
        x="status",
        y="rating",
        palette=PALETTE[: df["status"].nunique()],
        inner="quartile",
        ax=ax,
    )
    ax.set_title("Rating Distribution & Density by Show Status")
    ax.set_xlabel("Show Status")
    ax.set_ylabel("Rating")
    plt.xticks(rotation=15)
    plt.tight_layout()
    return fig
