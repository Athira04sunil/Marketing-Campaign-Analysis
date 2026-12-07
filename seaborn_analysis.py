
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("Dataset/marketing-campaigns-1000.csv")

# Set visualization style
sns.set_theme(style="whitegrid")

# Select numerical columns
numeric_df = df.select_dtypes(include="number")

# Create correlation matrix
correlation = numeric_df.corr()

# Create dashboard
fig, axes = plt.subplots(1, 2, figsize=(16, 6))

# Chart 1: Correlation Heatmap
sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    ax=axes[0]
)

axes[0].set_title("Marketing Metrics Correlation")

# Chart 2: ROAS by Marketing Channel
sns.boxplot(
    data=df,
    x="channel",
    y="roas",
    ax=axes[1]
)

axes[1].set_title("ROAS by Marketing Channel")
axes[1].tick_params(axis="x", rotation=30)

plt.tight_layout()

# Save dashboard
plt.savefig(
    "Visualization/seaborn_dashboard.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
