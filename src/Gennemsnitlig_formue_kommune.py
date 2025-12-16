import pandas as pd
import plotly.express as px
import json

# Load CSV
formuer = pd.read_csv("data\data-kusmD.csv")
formuer["Kommune"] = formuer["Kommune"].str.strip()
formuer = formuer[formuer["Kommune"] != "Hele landet"]

# Load GeoJSON
with open("data\kommuneinddeling.geojson", encoding="utf-8") as f:
    geojson = json.load(f)


# Create Mapbox choropleth
fig = px.choropleth_mapbox(
    data_frame=formuer,
    geojson=geojson,
    locations="Kommune",
    featureidkey="properties.navn",
    color="Gns.",
    color_continuous_scale=px.colors.sequential.Blues,
    mapbox_style="carto-positron",  # free, no token
    center={"lat": 56.0, "lon": 10.0},
    zoom=5.5,
    opacity=0.8,
    title="Kasper Ravn Instituttet Gennemsnitlig formue pr. kommune i Danmark",
    labels={"Gns.": "Gennemsnitsformue (kr.)"}
)

fig.update_traces(
    marker_line_width=0.6,
    marker_line_color="black"
)

fig.update_layout(
    height=800,
    margin={"r": 0, "t": 50, "l": 0, "b": 0}
)

fig.show(config={"scrollZoom":  True})
