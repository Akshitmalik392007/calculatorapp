


from dash import Dash, html, dcc, Input, Output, dash
import plotly.express as px

# step 1 : load dataset
df = px.data.iris()

# step 2: create dash application
app = dash.Dash(__name__)

# step 3: Define layout
app.layout = html.Div([

    html.H1("Iris Flow Analysis Dashboard"),
    html.Label("Select Flower Species"),

    dcc.Dropdown(
        id='species_dropdown',
        options=[{"label": "setosa", "value": "setosa"},
                 {"label": "versicolor", "value": "versicolor"},
                 {"label": "virginica", "value": "virginica"}],
        value="setosa",
        clearable=False,
    ),

])

# step 4: create callback
@app.callback(
    Output('iris_graph', 'figure'),
    Input('species_dropdown', 'value')
)
def update_graph(selected_species):
    filtered_df = df[df['species'] == selected_species]
    fig = px.scatter(
        filtered_df,
        x='sepal_width',
        y='sepal_length',
        color='species',
        size='petal_length',
        title=f"Sepal Length vs Width ({selected_species})"
    )
    return fig

# step 5: run the app
if __name__ == '__main__':
    app.run(debug=True)