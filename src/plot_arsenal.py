import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("results/bgc_summary.csv")

# Build count matrix and wrap long BGC names onto multiple lines
counts = pd.crosstab(df["strain"], df["products"])
counts.columns = [c.replace(", ", ",\n") for c in counts.columns]
counts.index = [s.replace("_", " ") for s in counts.index]

plt.figure(figsize=(9, 4))
sns.heatmap(
    counts,
    annot=True,
    fmt="d",
    cmap="YlGnBu",
    linewidths=1,
    cbar_kws={"label": "BGC Count", "ticks": [0, 1, 2]},
)

plt.title("Predicted Antimicrobial BGCs: Oral Streptococcus Comparison", pad=12)
plt.xlabel("BGC Product Class", labelpad=10)
plt.ylabel("Strain")
plt.yticks(rotation=0)      # Keeps strain names horizontal and readable
plt.xticks(rotation=0)      # Horizontal wrapped labels prevent squishing
plt.tight_layout()
plt.savefig("results/bgc_comparison.png", dpi=300)
print("Saved clean results/bgc_comparison.png")