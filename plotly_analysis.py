
import pandas as pd
import plotly.express as px

# Load dataset
df = pd.read_csv("Dataset/marketing-campaigns-1000.csv")

# 1. Interactive Scatter Plot
fig1 = px.scatter(
    df,
    x="spend",
    y="revenue",
    color="channel",
    size="conversions",
    hover_name="campaign_name",
    title="Advertising Spend vs Revenue",
    template="plotly_white"
)

fig1.show()

# 2. Revenue by Channel
channel_revenue = (
    df.groupby("channel", as_index=False)["revenue"]
    .sum()
)

fig2 = px.bar(
    channel_revenue,
    x="channel",
    y="revenue",
    color="channel",
    title="Total Revenue by Marketing Channel",
    template="plotly_white"
)

fig2.show()

# 3. ROAS by Channel
fig3 = px.box(
    df,
    x="channel",
    y="roas",
    color="channel",
    title="ROAS Comparison Across Channels",
    template="plotly_white"
)

fig3.show()

# Save interactive chart
fig1.write_html("Visualization/spend_revenue.html")
fig2.write_html("Visualization/channel_revenue.html")
fig3.write_html("Visualization/channel_roas.html")

print("Interactive visualizations saved successfully!")
