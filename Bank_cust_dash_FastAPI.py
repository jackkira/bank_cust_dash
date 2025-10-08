"""
This module provides a factory function to create a Dash web application for
visualizing bank customer data.

The created Dash app is intended to be mounted as a sub-application within a
FastAPI server. It includes various interactive charts and metrics for analyzing
customer demographics, credit scores, and other banking-related data.
"""
import dash
from dash.dependencies import Input, Output
from dash import Dash, Input, dcc, html, Output, dash, State
import dash_bootstrap_components as dbc
import plotly.express as px
import flask
import pandas as pd
import os


def create_dash_app(requests_pathname_prefix: str = None) -> Dash:
    """
    Creates and configures a Dash application for bank customer analytics.

    This function initializes a Dash app, loads customer data, defines the app's
    layout, and sets up all the callback functions for interactivity.

    Args:
        requests_pathname_prefix (str, optional): The prefix for the Dash app's
            URL paths. This is used when mounting the app within another server
            like FastAPI. Defaults to None.

    Returns:
        dash.Dash: The configured Dash application instance.
    """
    server = flask.Flask(__name__)
    server.secret_key = os.environ.get('secret_key', 'secret')

    app = dash.Dash(__name__, server=server, requests_pathname_prefix=requests_pathname_prefix)

    bank_cust_data = "https://raw.githubusercontent.com/jackkira/bank_cust_dash/99197ebc28b802e70ddb24b2472d6d312f2f3be3/Bank_customer_dataset.csv"

    df = pd.read_csv(bank_cust_data, encoding='utf-8')

    alert = dbc.Alert("Please choose Credit Score Type from dropdown to avoid further disappointment!", color="red",
                  dismissable=True),  # use dismissible or duration=5000 for alert to close in x milliseconds

    # Overwrite your CSS setting by including style locally
    colors = {
        'background': '#2D2D2D',
        'text': '#E1E2E5',
        'figure_text': '#ffffff',
        'confirmed_text': '#3CA4FF',
        'deaths_text': '#f44336',
        'recovered_text': '#5A9E6F',
        'highest_case_bg': '#393939',

    }

    # Creating custom style for local use
    divBorderStyle = {
        'backgroundColor': '#393939',
        'borderRadius': '12px',
        'lineHeight': 0.9,
    }

    # Creating custom style for local use
    boxBorderStyle = {
        'borderColor': '#393939',
        'borderStyle': 'solid',
        'borderRadius': '10px',
        'borderWidth': 2,
    }

    # total Customer
    df_customer_total = df['CustomerId'].count()
    df_active_total = len(df[df['IsActiveMember'] == 1])
    df_creditcard_total = len(df[df['HasCrCard'] == 1])


    # CreditScore Good or Bad
    def credit_score_table(row):
        """
        Categorizes a customer's credit score into a descriptive tag.

        Args:
            row (pd.Series): A row from the customer DataFrame.

        Returns:
            str: The credit score category (e.g., "Good", "Poor").
        """
        credit_score = row.CreditScore
        if 300 <= credit_score < 500:
            return "Very Poor"
        elif 500 <= credit_score < 601:
            return "Poor"
        elif 601 <= credit_score < 661:
            return "Fair"
        elif 661 <= credit_score < 781:
            return "Good"
        elif credit_score >= 851:
            return "Top"
        elif 781 <= credit_score < 851:
            return "Excellent"
        elif credit_score < 300:
            return "Deep"


    df['credit_tag'] = df.apply(credit_score_table, axis=1)

    app.layout = html.Div([
        html.Div([
            # Title
            html.Div([
                html.H1(children='Bank Customer Analytics Dummy Data',
                        style={
                            'textAlign': 'left', 'color': colors['text'], 'backgroundColor': colors['background'], },
                        className='ten columns', )], className="row"),
            # Total Customer, Active Members and CreditCard
            html.Div([
                html.Div([
                    html.H4(children='Total Customer: ', style={'textAlign': 'center', 'color': "#33c3f0", }),
                    html.P(f"{df_customer_total:,d}", style={'textAlign': 'center', 'color': "#33c3f0", 'fontSize': 30, })],
                    style=divBorderStyle, className='four columns', ),
                html.Div([
                    html.H4(children='Total Active Members: ', style={'textAlign': 'center', 'color': "#33c3f0", }),
                    html.P(f"{df_active_total:,d}", style={'textAlign': 'center', 'color': "#33c3f0", 'fontSize': 30, })],
                    style=divBorderStyle, className='four columns', ),
                html.Div([
                    html.H4(children='Total Creditcard User: ', style={'textAlign': 'center', 'color': "#33c3f0", }),
                    html.P(f"{df_creditcard_total:,d}", style={'textAlign': 'center', 'color': "#33c3f0", 'fontSize': 30, })
                ],
                    style=divBorderStyle, className='four columns', )
            ]),
            # Male and female Country Vise
            html.Div([
                html.H4(children='Male and Female count by Country',
                        style={
                            'textAlign': 'left',
                            'color': colors['text'],
                            'backgroundColor': colors['background'],

                        },
                        className='twelve columns'
                        ),
                html.Div([
                    # Male and female Country Vise
                    dcc.Dropdown(id="geo_dropdown",
                                options=df['Geography'].unique(),
                                value='Spain',
                                style={'fontSize': 20,
                                        'color': colors['text']
                                        }, ),
                ], className='twelve columns'),
                html.Div((
                    html.Div([
                        dcc.Graph(id='graph')
                    ], className='four columns'),
                    # Tenure
                    html.Div([
                        dcc.Graph(id='tenure_graph')
                    ], className='four columns'),
                    # Number of Product by GEO and SEX
                    html.Div([
                        dcc.Graph(id='num_of_prod_graph')
                    ], className='four columns'),
                ), className='twelve columns', style={'margin-bottom': '5rem'}),
                # sum_balance_scatter
                html.Div([
                    html.Div([
                        dcc.Graph(id='sum_balance_scatter')
                    ], className='twelve columns'),
                ], className='twelve columns', style={'margin-bottom': '5rem'}),
                html.Div([
                    dcc.Dropdown(id="sex_dropdown",
                                options=df['Gender'].unique(),
                                value='Male',
                                style={'fontSize': 20,
                                        'color': colors['text']
                                        }, ),
                ], className='twelve columns'),

                html.Div([
                    # AGE
                    html.Div([
                        dcc.Graph(id='age_graph')
                    ], className='six columns'),
                    # sum balance by GEO and SEX
                    html.Div([
                        dcc.Graph(id='sum_balance_graph')
                    ], className='six columns'),
                ], className='twelve columns', style={'margin-bottom': '5rem'}),
                html.Div([
                    # CreditScore 5 Level
                    html.Div([
                        html.Div([
                            html.Div(id="credit_alert", children=[]),
                            dcc.Dropdown(id="credit_dropdown",
                                        options=df['credit_tag'].unique(),
                                        value=['Good', 'Poor'],
                                        style={'fontSize': 18,
                                                'color': 'black'
                                                },
                                        multi=True, persistence=True, persistence_type='session'),
                        ], className='twelve columns', style={'margin-bottom': '0.5rem'}),
                        html.Div([
                            html.Button(id='my-button', n_clicks=0, children="Show breakdown", style={'text': 'white',
                                                                                                    'color': 'white'},)
                        ]),
                        html.Div([
                            dcc.Graph(id='credit_graph', figure={})
                        ], className='twelve columns'),
                    ], className='twelve columns'),
                ], className='nine columns, offset-by-two columns'),
            ], className="row"),
        ], className="row"),
    ])


    # for Gender by Geography
    @app.callback(
        Output("graph", "figure"),
        Input("geo_dropdown", "value"), )
    def update_gender_pie_chart(geo):
        """
        Updates the gender distribution pie chart based on the selected geography.

        Args:
            geo (str): The selected geography from the dropdown menu.

        Returns:
            plotly.graph_objs.Figure: A pie chart showing the percentage of male and
            female customers in the selected geography.
        """
        mask_geo = df["Geography"] == geo
        fig = px.pie(df[mask_geo], names='Gender',
                    title=f'Gender count of {geo}',
                    color_discrete_sequence=px.colors.qualitative.T10,
                    hole=0.6)
        fig.update_layout(
            hovermode='x',
            font=dict(
                family="Courier New, monospace",
                size=14,
                color=colors['figure_text'],
            ),
            legend=dict(
                traceorder="normal",
                font=dict(
                    family="sans-serif",
                    size=12,
                    color=colors['figure_text']
                ),
                bgcolor=colors['background'],
                borderwidth=5
            ),
            paper_bgcolor=colors['background'],
            plot_bgcolor=colors['background'],
            margin=dict(l=0, r=0, t=65, b=0),
            height=350,
        )
        return fig


    # sum_balance_scatter
    @app.callback(
        Output("sum_balance_scatter", "figure"),
        Input("geo_dropdown", "value"),)
    def update_exited_scatter_plot(geo):
        """
        Updates the scatter plot of exited customers based on geography.

        This chart shows the relationship between customer age, credit score, and
        balance for customers who have exited versus those who have not.

        Args:
            geo (str): The selected geography from the dropdown menu.

        Returns:
            plotly.graph_objs.Figure: A scatter plot visualizing customer exit status.
        """
        df['Exited'] = df['Exited'].astype(str)
        mask_geo = df["Geography"] == geo
        fig = px.scatter(df[mask_geo], y='Age', x='CreditScore', size='Balance',
                        symbol='Exited', color='Exited', title=f'Exited Scatter Plot with AGE and Balance of {geo}',
                        color_discrete_sequence=px.colors.qualitative.T10)
        fig.update_traces(marker=dict(line=dict(width=2,
                                                color='DarkSlateGrey')),
                        selector=dict(mode='markers'))

        fig.update_layout(
            hovermode='x',
            font=dict(
                family="Courier New, monospace",
                size=14,
                color=colors['figure_text'],
            ),
            legend=dict(
                traceorder="normal",
                font=dict(
                    family="sans-serif",
                    size=12,
                    color=colors['figure_text']
                ),
                bgcolor=colors['background'],
                borderwidth=5
            ),
            paper_bgcolor=colors['background'],
            plot_bgcolor=colors['background'],
            margin=dict(l=0, r=0, t=65, b=0),
            height=350,
        )
        return fig


    # for Gender by CreditScore 5 Level
    @app.callback([
        Output('credit_graph', 'figure'),
        Output('credit_alert', 'children')],
        [Input('my-button', 'n_clicks')],
        [State('credit_dropdown', 'value')]
    )
    def update_credit_tag_histogram(n_clicks, selected_credit_type):
        """
        Updates the histogram for customer exit status based on credit score tags.

        This function is triggered by a button click and uses the selected credit
        score tags from a dropdown to filter the data.

        Args:
            n_clicks (int): The number of times the button has been clicked (not used).
            selected_credit_type (list): A list of credit score tags selected
                by the user.

        Returns:
            tuple: A tuple containing the updated figure and a potential alert message.
                   Returns (dash.no_update, alert) if no credit type is selected.
        """
        if len(selected_credit_type) == 0:
            return dash.no_update, alert
        else:
            mask_cred = df[df["credit_tag"].isin(selected_credit_type)]
            fig = px.histogram(mask_cred, x='credit_tag', color='Exited', barmode='group',
                            color_discrete_sequence=px.colors.qualitative.T10)
            fig.update_layout(hovermode='x', font=dict(
                family="Courier New, monospace",
                size=14,
                color=colors['figure_text'],
            ),
                            legend=dict(
                                traceorder="normal",
                                font=dict(
                                    family="sans-serif",
                                    size=12,
                                    color=colors['figure_text']
                                ),
                                bgcolor=colors['background'],
                                borderwidth=5
                            ),
                            paper_bgcolor=colors['background'],
                            plot_bgcolor=colors['background'],
                            margin=dict(l=0, r=0, t=65, b=0),
                            height=350,
                            )

            return fig, dash.no_update


    # AGE
    @app.callback(
        Output('age_graph', 'figure'),
        Input('sex_dropdown', 'value')
    )
    def update_age_chart(selected_sex_type):
        """
        Updates the age distribution histogram based on the selected gender.

        Args:
            selected_sex_type (str): The gender selected from the dropdown ('Male' or 'Female').

        Returns:
            plotly.graph_objs.Figure: A histogram showing the age distribution for
            the selected gender.
        """
        mask_cred = df["Gender"] == selected_sex_type
        fig = px.histogram(df[mask_cred], x='Age', nbins=10, text_auto=True,
                        title=f'AGE count of {selected_sex_type}',
                        color_discrete_sequence=px.colors.qualitative.T10)
        fig.update_layout(
            hovermode='x',
            font=dict(
                family="Courier New, monospace",
                size=14,
                color=colors['figure_text'],
            ),
            legend=dict(
                traceorder="normal",
                font=dict(
                    family="sans-serif",
                    size=12,
                    color=colors['figure_text']
                ),
                bgcolor=colors['background'],
                borderwidth=5
            ),
            paper_bgcolor=colors['background'],
            plot_bgcolor=colors['background'],
            margin=dict(l=0, r=0, t=65, b=0),
            height=350,
            bargap=0.1,
        )
        return fig


    # Tenure
    @app.callback(
        Output("tenure_graph", "figure"),
        Input("geo_dropdown", "value"))
    def update_tenure_chart(geo):
        """
        Updates the customer tenure histogram based on the selected geography.

        Args:
            geo (str): The selected geography from the dropdown menu.

        Returns:
            plotly.graph_objs.Figure: A histogram showing the distribution of customer
            tenure for the selected geography.
        """
        mask_geo = df["Geography"] == geo
        fig = px.histogram(df[mask_geo], x='Tenure', text_auto=True, title=f"Tenure of {geo}",
                        color_discrete_sequence=px.colors.qualitative.T10)
        fig.update_layout(
            hovermode='x',
            font=dict(
                family="Courier New, monospace",
                size=14,
                color=colors['figure_text'],
            ),
            legend=dict(
                traceorder="normal",
                font=dict(
                    family="sans-serif",
                    size=12,
                    color=colors['figure_text']
                ),
                bgcolor=colors['background'],
                borderwidth=5
            ),
            paper_bgcolor=colors['background'],
            plot_bgcolor=colors['background'],
            margin=dict(l=0, r=0, t=65, b=0),
            height=350,
            bargap=0.1,
        )
        return fig


    # sum_balance
    @app.callback(
        Output('sum_balance_graph', 'figure'),
        Input('sex_dropdown', 'value')
    )
    def update_sum_balance_chart(selected_sum_balance_type):
        """
        Updates the total balance histogram by geography, based on the selected gender.

        Args:
            selected_sum_balance_type (str): The gender selected from the dropdown.

        Returns:
            plotly.graph_objs.Figure: A histogram showing the sum of customer balances
            for each geography, filtered by the selected gender.
        """
        mask_cred = df['Gender'] == selected_sum_balance_type
        fig = px.histogram(df[mask_cred], x='Geography', y='Balance', text_auto=True,
                        title=f'Summation Balance of {selected_sum_balance_type}',
                        color_discrete_sequence=px.colors.qualitative.T10)
        fig.update_layout(
            hovermode='x',
            font=dict(
                family="Courier New, monospace",
                size=14,
                color=colors['figure_text'],
            ),
            legend=dict(
                traceorder="normal",
                font=dict(
                    family="sans-serif",
                    size=12,
                    color=colors['figure_text']
                ),
                bgcolor=colors['background'],
                borderwidth=5
            ),
            paper_bgcolor=colors['background'],
            plot_bgcolor=colors['background'],
            margin=dict(l=0, r=0, t=65, b=0),
            height=350,
            bargap=0.1,
        )
        return fig


    # Number of Product
    @app.callback(
        Output("num_of_prod_graph", "figure"),
        Input("geo_dropdown", "value"))
    def update_nop_chart(geo):
        """
        Updates the 'Number of Products' histogram based on the selected geography.

        This chart shows how many products customers are using, grouped by gender.

        Args:
            geo (str): The selected geography from the dropdown menu.

        Returns:
            plotly.graph_objs.Figure: A histogram showing the distribution of the
            number of products held by customers.
        """
        mask_geo = df["Geography"] == geo
        fig = px.histogram(df[mask_geo], x='NumOfProducts', color='Gender', barmode='group',
                        text_auto=True, title=f"Number of Product of {geo}",
                        color_discrete_sequence=px.colors.qualitative.T10)
        fig.update_layout(
            hovermode='x',
            font=dict(
                family="Courier New, monospace",
                size=14,
                color=colors['figure_text'],
            ),
            legend=dict(
                traceorder="normal",
                font=dict(
                    family="sans-serif",
                    size=12,
                    color=colors['figure_text']
                ),
                bgcolor=colors['background'],
                borderwidth=5
            ),
            paper_bgcolor=colors['background'],
            plot_bgcolor=colors['background'],
            margin=dict(l=0, r=0, t=65, b=0),
            height=350,
            bargap=0.1,
        )
        return fig

    return app