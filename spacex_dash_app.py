
import pandas as pd
import dash
from dash import html, dcc
from dash.dependencies import Input, Output
import plotly.express as px

# Load SpaceX dataset
spacex_df = pd.read_csv("spacex_launch_dash.csv")

# Initialize Dash application
app = dash.Dash(__name__)

# Available launch sites
launch_sites = spacex_df["Launch Site"].unique()

# Dashboard layout
app.layout = html.Div([

    html.H1(
        "SpaceX Launch Records Dashboard",
        style={
            "textAlign": "center",
            "color": "#503D36",
            "fontSize": 40
        }
    ),

    # TASK 1: Launch site dropdown
    dcc.Dropdown(
        id="site-dropdown",
        options=[
            {"label": "All Sites", "value": "ALL"}
        ] + [
            {"label": site, "value": site}
            for site in launch_sites
        ],
        value="ALL",
        placeholder="Select a Launch Site",
        searchable=True,
        clearable=False
    ),

    html.Br(),

    # Success pie chart
    html.Div(
        dcc.Graph(id="success-pie-chart")
    ),

    html.Br(),

    html.P("Payload range (Kg):"),

    # TASK 3: Payload range slider
    dcc.RangeSlider(
        id="payload-slider",
        min=0,
        max=10000,
        step=1000,
        marks={
            i: str(i)
            for i in range(0, 10001, 2500)
        },
        value=[0, 10000]
    ),

    # Payload scatter plot
    html.Div(
        dcc.Graph(id="success-payload-scatter-chart")
    )

])


# TASK 2: Pie chart callback
@app.callback(
    Output("success-pie-chart", "figure"),
    Input("site-dropdown", "value")
)
def get_pie_chart(entered_site):

    if entered_site == "ALL":

        filtered_df = spacex_df[
            spacex_df["class"] == 1
        ]

        fig = px.pie(
            filtered_df,
            names="Launch Site",
            title="Total Successful Launches by Site"
        )

    else:

        filtered_df = spacex_df[
            spacex_df["Launch Site"] == entered_site
        ].copy()

        filtered_df["Outcome"] = filtered_df[
            "class"
        ].map({
            1: "Success",
            0: "Failure"
        })

        fig = px.pie(
            filtered_df,
            names="Outcome",
            title=f"Launch Outcomes for {entered_site}"
        )

    return fig


# TASK 4: Scatter plot callback
@app.callback(
    Output("success-payload-scatter-chart", "figure"),
    [
        Input("site-dropdown", "value"),
        Input("payload-slider", "value")
    ]
)
def get_scatter_chart(entered_site, payload_range):

    low, high = payload_range

    filtered_df = spacex_df[
        spacex_df["Payload Mass (kg)"].between(low, high)
    ]

    if entered_site != "ALL":

        filtered_df = filtered_df[
            filtered_df["Launch Site"] == entered_site
        ]

    fig = px.scatter(
        filtered_df,
        x="Payload Mass (kg)",
        y="class",
        color="Booster Version Category",
        title=(
            "Correlation between Payload and Success "
            f"for {entered_site}"
        )
    )

    return fig


# Run the application
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=8050,
        debug=False
    )
