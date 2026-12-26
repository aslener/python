import pandas as pd

df = pd.read_excel("Sales_Revenue_Dataset.xlsx")
print(df.head())
total_sales = df['Sales'].sum()
total_revenue = df['Revenue'].sum()
top_products = df.groupby('Product')['Revenue'].sum().nlargest(5)

print("Total Sales:", total_sales)
print("Total Revenue:", total_revenue)
print("Top Products:\n", top_products)
import matplotlib.pyplot as plt

df.groupby('Date')['Revenue'].sum().plot(kind='line', figsize=(10,5))
plt.title("Revenue Trend Over Time")
plt.show()
import dash
from dash import dcc, html
import plotly.express as px

app = dash.Dash(__name__)

fig = px.line(df, x="Date", y="Revenue", title="Revenue Trend")

app.layout = html.Div([
    html.H1("Sales & Revenue Dashboard"),
    dcc.Graph(figure=fig)
])

app.run_server(debug=True)
