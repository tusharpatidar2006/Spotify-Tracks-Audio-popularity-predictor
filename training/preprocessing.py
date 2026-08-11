import pandas as pd


DROP_COLUMNS = [
    "track_id",
    "track_name",
    "artists",
    "album_name",
    "popularity",
    "Unnamed: 0",
]


def load_data(path: str) -> pd.DataFrame:
    """Load the Spotify dataset."""
    return pd.read_csv(path)


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Clean duplicate and missing records."""

    df = df.drop_duplicates(subset="track_id")
    df = df.dropna()

    return df


def create_target(
    df: pd.DataFrame,
    popularity_threshold: int = 50,
) -> pd.DataFrame:
    """Create binary popularity target."""

    df = df.copy()

    df["is_popular"] = (
        df["popularity"] >= popularity_threshold
    ).astype(int)

    return df


def remove_unused_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Remove columns that should not be used as model features."""

    columns_to_drop = [
        column
        for column in DROP_COLUMNS
        if column in df.columns
    ]

    return df.drop(columns=columns_to_drop)