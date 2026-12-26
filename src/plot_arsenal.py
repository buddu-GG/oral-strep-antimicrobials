import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("results/bgc_summary.csv")

# Build a count matrix: rows = strains, columns = BGC product classes
counts = pd.crosstab(df["strain"], df["products"])

plt.figure(figsize=(10, 4))
sns.heatmap(counts, annot=True, fmt="d", cmap="YlGnBu", linewidths=0.5)
plt.title("Predicted Antimicrobial BGCs: Oral Streptococcus Comparison")
plt.xlabel("BGC Product Class")
plt.ylabel("Strain")
plt.tight_layout()
plt.savefig("results/bgc_comparison.png", dpi=300)
print("Saved results/bgc_comparison.png")