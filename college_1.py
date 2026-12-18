import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output

# Define your dataset URL or local file path
url = "your_dataset.csv"

# 1. LOAD DATA
df = pd.read_csv(url)

print("Dataset loaded successfully")
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())

# 2. DATA CLEANING
required_columns = ["latitude", "longitude", "price", "minimum_nights"]

missing = [c for c in required_columns if c not in df.columns]
if missing:
    raise ValueError(f"Missing columns in dataset: {missing}")

for col in required_columns:
    if col == "price":
        # Remove currency symbols, commas, spaces, etc., keeping digits and decimal points
        df[col] = pd.to_numeric(
            df[col].astype(str).str.replace(r"[^0-9.]", "", regex=True),
            errors="coerce",
        )
    else:
        df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.dropna(subset=required_columns)

# Remove invalid geographical coordinates
df = df[
    df["latitude"].between(-90, 90) & df["longitude"].between(-180, 180)
]

print("Clean dataset:", df.shape)
print(df.head())

if df.empty:
    raise ValueError("No valid records found in dataset.")

# 3. CREATE DASH APP
app = Dash(__name__)

app.layout = html.Div(
    [
        html.H1("Listings Dashboard"),
        dcc.Graph(
            id="map-graph",
            figure=px.scatter_mapbox(
                df,
                lat="latitude",
                lon="longitude",
                color="price",
                hover_data=["minimum_nights"],
                zoom=10,
                height=600,
            ).update_layout(mapbox_style="open-street-map"),
        ),
    ]
)

if __name__ == "__main__":
    app.run(debug=True)

import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output

# Define your dataset URL or local file path
url = "your_dataset.csv"

# 1. LOAD DATA
df = pd.read_csv(url)

print("Dataset loaded successfully")
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())

# 2. DATA CLEANING
required_columns = ["latitude", "longitude", "price", "minimum_nights"]

missing = [c for c in required_columns if c not in df.columns]
if missing:
    raise ValueError(f"Missing columns in dataset: {missing}")

for col in required_columns:
    if col == "price":
        # Remove currency symbols, commas, spaces, etc., keeping digits and decimal points
        df[col] = pd.to_numeric(
            df[col].astype(str).str.replace(r"[^0-9.]", "", regex=True),
            errors="coerce",
        )
    else:
        df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.dropna(subset=required_columns)

# Remove invalid geographical coordinates
df = df[
    df["latitude"].between(-90, 90) & df["longitude"].between(-180, 180)
]

print("Clean dataset:", df.shape)
print(df.head())

if df.empty:
    raise ValueError("No valid records found in dataset.")

# 3. CREATE DASH APP
app = Dash(__name__)

app.layout = html.Div(
    [
        html.H1("Listings Dashboard"),
        dcc.Graph(
            id="map-graph",
            figure=px.scatter_mapbox(
                df,
                lat="latitude",
                lon="longitude",
                color="price",
                hover_data=["minimum_nights"],
                zoom=10,
                height=600,
            ).update_layout(mapbox_style="open-street-map"),
        ),
    ]
)

if __name__ == "__main__":
    app.run(debug=True)

