import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import ast  # To convert string representation of dictionary to a dict

# We make finding the file path easier by using the pathlib library
from pathlib import Path



df = pd.read_csv(Path(__file__).parent.parent / "resultsp1.csv")


# Parse the clustering_quality_scores column to convert strings to dictionaries
df['clustering_quality_scores'] = df['clustering_quality_scores'].apply(ast.literal_eval)

# Normalize the clustering quality scores into separate columns
quality_scores_df = pd.json_normalize(df['clustering_quality_scores'])
df = pd.concat([df, quality_scores_df], axis=1)

# Initialize the visualization style
sns.set(style="whitegrid")

# Get unique combinations of distance_measure and dataset for plotting
datasets = df["dataset"].unique()
distance_measures = df["distance_measure"].unique()
clustering_techniques = df["clustering_technique"].unique()

# Create subplots for each combination of dataset and distance_measure
num_rows = len(datasets)
num_cols = len(distance_measures)
fig, axes = plt.subplots(num_rows, num_cols, figsize=(18, 12), sharey=True)

for i, dataset in enumerate(datasets):
    for j, distance in enumerate(distance_measures):
        # Filter data for the current combination of dataset and distance measure
        subset = df[(df["dataset"] == dataset) & (df["distance_measure"] == distance)]

        # Melt the dataframe to long format for easier plotting
        melted_subset = subset.melt(id_vars=['quality_measure', 'clustering_technique'],
                                     value_vars=['CalinskiHarabaszMeasure', 'DaviesBouldinMeasure', 'SilhouetteMeasure'],
                                     var_name='Measure', value_name='Score')

        # Plot each clustering technique in a separate subplot
        sns.barplot(
            data=melted_subset,
            x="Measure", y="Score", hue="clustering_technique",
            ax=axes[i, j]
        )

        # Set the y-axis to logarithmic scale
        axes[i, j].set_yscale("log")

        # Set titles and labels
        axes[i, j].set_title(f"{dataset} - {distance}")
        axes[i, j].set_xlabel("Quality Measure")
        axes[i, j].set_ylabel("Score" if j == 0 else "")

        # Rotate x-axis labels for clarity
        axes[i, j].tick_params(axis="x", rotation=45)

# Adjust layout to prevent overlapping elements
plt.tight_layout()
plt.subplots_adjust(top=0.92)
plt.suptitle("Log-Scaled Quality Measures by Clustering Technique, Distance Measure, and Dataset", fontsize=18)
plt.show()

# Save the plot to a file

fig.savefig(Path(__file__).parent.parent / "results/pipeline1_eval.png")
