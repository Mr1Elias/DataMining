import ast
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# Load datasets
df_without_dr = pd.read_csv(Path(__file__).parent.parent / "resultsp1.csv")  # First dataset (without DR)
df_with_dr = pd.read_csv(Path(__file__).parent.parent / "resultsp2.csv")  # Second dataset (with DR)


# Function to parse quality scores
def parse_quality_scores(df, score_column):
    df[score_column] = df[score_column].apply(ast.literal_eval)
    # Normalize the quality scores into separate columns
    quality_scores_df = pd.json_normalize(df[score_column])
    return pd.concat([df, quality_scores_df], axis=1)


# Parse quality scores for both datasets
df_without_dr = parse_quality_scores(df_without_dr, 'clustering_quality_scores')
df_with_dr = parse_quality_scores(df_with_dr, 'clustering_quality_scores')

# For the second dataset, also parse the dimensionality reduction quality scores
df_with_dr['dimensionality_reduction_quality_scores'] = df_with_dr['dimensionality_reduction_quality_scores'].apply(
    ast.literal_eval)
dr_quality_scores_df = pd.json_normalize(df_with_dr['dimensionality_reduction_quality_scores'])
df_with_dr = pd.concat([df_with_dr, dr_quality_scores_df], axis=1)

# List of dimensionality reduction methods
dr_methods = df_with_dr['dimensionality_reduction'].unique()

# Initialize the visualization style
sns.set(style="whitegrid")

# Create subplots for each dataset and DR approach
num_rows = 1 + len(dr_methods)  # 1 for without DR, then for each DR method
fig, axes = plt.subplots(num_rows, 1, figsize=(12, 8 * num_rows), sharey=True)

# Plot for dataset without DR
melted_without_dr = df_without_dr.melt(id_vars=['dataset', 'distance_measure', 'clustering_technique'],
                                       value_vars=['CalinskiHarabaszMeasure', 'DaviesBouldinMeasure',
                                                   'SilhouetteMeasure'],
                                       var_name='Measure', value_name='Score')
melted_without_dr['Type'] = 'Without DR'
bar_plot_without_dr = sns.barplot(data=melted_without_dr, x='Measure', y='Score', hue='clustering_technique',
                                  ax=axes[0])
axes[0].set_title('Without Dimensionality Reduction', fontsize=16)

# Annotate bars with values
for bar in bar_plot_without_dr.patches:
    bar_plot_without_dr.annotate(format(bar.get_height(), '.2f'),
                                 (bar.get_x() + bar.get_width() / 2, bar.get_height()),
                                 ha='center', va='bottom')

# Loop through each DR method and plot the results
for i, dr_method in enumerate(dr_methods):
    subset_with_dr = df_with_dr[df_with_dr['dimensionality_reduction'] == dr_method]
    melted_with_dr = subset_with_dr.melt(id_vars=['dataset', 'distance_measure', 'clustering_technique'],
                                         value_vars=['CalinskiHarabaszMeasure', 'DaviesBouldinMeasure',
                                                     'SilhouetteMeasure'],
                                         var_name='Measure', value_name='Score')
    melted_with_dr['Type'] = dr_method
    bar_plot_with_dr = sns.barplot(data=melted_with_dr, x='Measure', y='Score', hue='clustering_technique',
                                   ax=axes[i + 1])
    axes[i + 1].set_title(f'With Dimensionality Reduction: {dr_method}', fontsize=16)

    # Annotate bars with values
    for bar in bar_plot_with_dr.patches:
        bar_plot_with_dr.annotate(format(bar.get_height(), '.2f'),
                                  (bar.get_x() + bar.get_width() / 2, bar.get_height()),
                                  ha='center', va='bottom')

# Set y-axis to logarithmic scale if necessary
for ax in axes:
    ax.set_yscale('log')
    ax.set_xlabel('Quality Measure', fontsize=14)
    ax.set_ylabel('Quality Score (Log Scale)', fontsize=14)
    ax.legend(title='Clustering Technique')

# Adjust layout
plt.tight_layout()

# Save the plot to a file
plt.savefig(Path(__file__).parent.parent / "results/p1_vs_p2.png")
plt.show()
