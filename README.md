# 4DV510-project, Elias Hanna eh223yw


# How to run the code:
Go to src

for "Project Requirements 1 - Clustering" run "pipeline1.py"

for "Project Requirements 2" run "pipeline1.py"

for "Project Requirements 3 and 4" "pipeline1.py"

Below is the requested discussion of the results. 

the results for pipline 1 are in "resultsp1.csv"

the results for pipline 2 are in "resultsp2.csv"

If you want to see a visualisation of the results of the first pipline, check "eval/p1_eval.py"

if you want to see a visualisation of the results of the second pipline, check "eval/p1_vs_p2.py"


# Analysis of the outputs

## Discussing the output of the clustering techniques (first pipeline / Project Requirements 1 - Clustering)
![first pipeline visualisation](src/results/pipeline1_eval.png)

## Overall Observations:


K-Means consistently performs well across different datasets and distance measures, often achieving the highest scores.

Spectral Clustering also shows strong performance, especially when using Euclidean or Manhattan distance.

Agglomerative Clustering tends to have lower scores compared to K-Means and Spectral Clustering.

## Dataset-Specific Observations:


Dataset1: K-Means with Euclidean distance and Manhattan distance shows the best performance.

Dataset2: K-Means with Euclidean distance and Manhattan distance again performs well, but Spectral Clustering with Cosine distance also shows good results.

Dataset3: K-Means with Euclidean distance and Manhattan distance continues to be the top performer.

## Distance Measure-Specific Observations:


Euclidean Distance: K-Means and Spectral Clustering generally perform well with this distance measure.

Manhattan Distance: K-Means and Spectral Clustering again show strong performance.

Cosine Distance: Spectral Clustering seems to benefit from this distance measure, particularly in Dataset2.

## Quality Measure-Specific Observations:


Calinski-Harabasz: This measure tends to favor K-Means, especially with Euclidean distance.

Silhouette: This measure is more balanced, with K-Means and Spectral Clustering often showing good results.

Davies-Bouldin: This measure is more sensitive to outliers and tends to penalize K-Means more than Hierarchical Clustering.

## Conclusion:

The results suggest that K-Means with Euclidean or Manhattan distance is a good starting point for clustering these datasets. 
## Discssing the output of the dimensionality reduction techniques (second pipeline / Project Requirements 2)
![Comparing the performance of clustering with DR and without DR](src/results/p1_vs_p2.png)

## Overall Observations:


Without Dimensionality Reduction: K-Means consistently shows the best performance across all quality measures.

With Dimensionality Reduction (PCA, t-SNE, ICA): K-Means still performs well, but Spectral Clustering becomes a strong competitor, especially with t-SNE and ICA.

Agglomerative Clustering generally shows lower scores compared to K-Means and Spectral Clustering, regardless of dimensionality reduction.

## Dimensionality Reduction Impact:


PCA: While PCA helps improve the performance of Spectral Clustering in some cases, it doesn't significantly impact K-Means.

t-SNE: t-SNE seems to be the most beneficial dimensionality reduction technique, especially for Spectral Clustering. It consistently improves the performance of Spectral Clustering across different quality measures.

ICA: ICA also improves the performance of Spectral Clustering, but to a lesser extent compared to t-SNE.

## Conclusion:

Based on the results that I got, dimensionality reduction can significantly improve the performance of clustering, particularly when using techniques like t-SNE
# Discussing the output of the networks (third pipeline / Project Requirements 3 and 4)
# Edge_list_1
## The output itself
```'
Results for edge_list_1.edgelist:
Communities:
  GirvanNewmanCommunityDetection: ({'3', '8', '6', '1', '10', '7'}, {'9', '4', '5'})
  LabelPropagationCommunityDetection: [{'3', '8', '5', '6', '1', '9', '4', '10', '7'}]
  LouvainCommunityDetection: ({'3', '10', '6', '7'}, {'1', '8'}, {'9', '4', '5'})
Node Measures:
    ClosenessCentralityMeasure: {'3': 0.7272727272727273, '8': 0.5333333333333333, '1': 0.5333333333333333, '5': 0.5, '4': 0.4, '9': 0.6153846153846154, '7': 0.4444444444444444, '6': 0.5714285714285714, '10': 0.5}
    DegreeCentralityMeasure: {'3': 0.625, '8': 0.25, '1': 0.375, '5': 0.25, '4': 0.125, '9': 0.375, '7': 0.125, '6': 0.375, '10': 0.25}
    PageRankMeasure: {'3': 0.21484548782233484, '8': 0.0904323373853331, '1': 0.13143965488533726, '5': 0.09394929907346639, '4': 0.056707497171764425, '9': 0.14131939729639087, '7': 0.05319053548363113, '6': 0.12851345910156106, '10': 0.08960233178018084}
Edge Measures:
    BetweennessCentralityMeasure: {('3', '8'): 0.18055555555555555, ('3', '7'): 0.2222222222222222, ('3', '9'): 0.3472222222222222, ('3', '10'): 0.15277777777777776, ('3', '6'): 0.15277777777777776, ('8', '1'): 0.09722222222222221, ('1', '5'): 0.15277777777777776, ('1', '6'): 0.1388888888888889, ('5', '9'): 0.18055555555555555, ('4', '9'): 0.2222222222222222, ('6', '10'): 0.06944444444444445}
    EdgeClosenessCentrality: {('3', '8'): 0.6303030303030304, ('3', '7'): 0.5858585858585859, ('3', '9'): 0.6713286713286714, ('3', '10'): 0.6136363636363636, ('3', '6'): 0.6493506493506493, ('8', '1'): 0.5333333333333333, ('1', '5'): 0.5166666666666666, ('1', '6'): 0.5523809523809524, ('5', '9'): 0.5576923076923077, ('4', '9'): 0.5076923076923077, ('6', '10'): 0.5357142857142857}
    EdgeDegreeMeasure: {('3', '8'): 7, ('3', '7'): 6, ('3', '9'): 8, ('3', '10'): 7, ('3', '6'): 8, ('8', '1'): 5, ('1', '5'): 5, ('1', '6'): 6, ('5', '9'): 5, ('4', '9'): 4, ('6', '10'): 5}

```
## Community Detection Results
Girvan-Newman: Communities: ({'3', '8', '6', '1', '10', '7'}, {'9', '4', '5'})

Label Propagation: Communities: [{'3', '8', '5', '6', '1', '9', '4', '10', '7'}]

Louvain: Communities: ({'3', '10', '6', '7'}, {'1', '8'}, {'9', '4', '5'})

## Node Measures
Closeness Centrality: Label Propagation highlights node '3' with the highest closeness, indicating a tightly connected community.

Degree Centrality: Higher degree centrality for nodes in Label Propagation suggests better overall connectivity.

PageRank: Similar to closeness, Label Propagation clusters influential nodes together, enhancing community stability.

## Edge Measures

Betweenness Centrality: Girvan-Newman shows significant bridging edges through node '3', but Label Propagation demonstrates stronger internal cohesion.

Edge Closeness Centrality: Label Propagation’s edges are less inter-connected but reveal tight internal links.

Edge Degree: Higher edge connections in Girvan-Newman indicate denser intra-community links, but Label Propagation shows stronger internal clustering.

## Conclusion: Best Method
Label Propagation is the superior method for this file.


# Edge_list_2
## The output itself
```

Results for edge_list_2.edgelist:
Communities:
  GirvanNewmanCommunityDetection: ({'5', '6', '2', '9', '1', '10', '7'}, {'3', '4', '8'})
  LabelPropagationCommunityDetection: [{'9', '10', '7', '2'}, {'3', '8', '5', '6', '1', '4'}]
  LouvainCommunityDetection: ({'9', '10', '7', '2'}, {'3', '1', '6'}, {'4', '8', '5'})
Node Measures:
    ClosenessCentralityMeasure: {'9': 0.5, '10': 0.5625, '6': 0.6428571428571429, '2': 0.75, '3': 0.6, '8': 0.45, '5': 0.6, '7': 0.5, '4': 0.45, '1': 0.5}
    DegreeCentralityMeasure: {'9': 0.2222222222222222, '10': 0.4444444444444444, '6': 0.4444444444444444, '2': 0.6666666666666666, '3': 0.3333333333333333, '8': 0.2222222222222222, '5': 0.3333333333333333, '7': 0.2222222222222222, '4': 0.2222222222222222, '1': 0.2222222222222222}
    PageRankMeasure: {'9': 0.06858715458707539, '10': 0.1290208131146035, '6': 0.12761635203029328, '2': 0.18472842721295285, '3': 0.10040187404488903, '8': 0.07556021638679271, '5': 0.10040187404488903, '7': 0.06858715458707539, '4': 0.07556021638679271, '1': 0.06953591760463601}
Edge Measures:
    BetweennessCentralityMeasure: {('9', '10'): 0.05555555555555556, ('9', '2'): 0.14444444444444446, ('10', '7'): 0.05555555555555556, ('10', '1'): 0.08888888888888889, ('10', '2'): 0.13333333333333333, ('6', '2'): 0.08888888888888889, ('6', '5'): 0.1, ('6', '1'): 0.13333333333333333, ('6', '3'): 0.1, ('2', '3'): 0.18888888888888888, ('2', '7'): 0.14444444444444446, ('2', '5'): 0.18888888888888888, ('3', '8'): 0.17777777777777778, ('8', '4'): 0.06666666666666667, ('5', '4'): 0.17777777777777778}
    EdgeClosenessCentrality: {('9', '10'): 0.53125, ('9', '2'): 0.625, ('10', '7'): 0.53125, ('10', '1'): 0.53125, ('10', '2'): 0.65625, ('6', '2'): 0.6964285714285714, ('6', '5'): 0.6214285714285714, ('6', '1'): 0.5714285714285714, ('6', '3'): 0.6214285714285714, ('2', '3'): 0.675, ('2', '7'): 0.625, ('2', '5'): 0.675, ('3', '8'): 0.525, ('8', '4'): 0.45, ('5', '4'): 0.525}
    EdgeDegreeMeasure: {('9', '10'): 6, ('9', '2'): 8, ('10', '7'): 6, ('10', '1'): 6, ('10', '2'): 10, ('6', '2'): 10, ('6', '5'): 7, ('6', '1'): 6, ('6', '3'): 7, ('2', '3'): 9, ('2', '7'): 8, ('2', '5'): 9, ('3', '8'): 5, ('8', '4'): 4, ('5', '4'): 5}
```

## Community Detection Results
Girvan-Newman: Communities: ({'5', '6', '2', '9', '1', '10', '7'}, {'3', '4', '8'})

Label Propagation: Communities: [{'9', '10', '7', '2'}, {'3', '8', '5', '6', '1', '4'}]

Louvain: Communities: ({'9', '10', '7', '2'}, {'3', '1', '6'}, {'4', '8', '5'})

## Node Measures

Closeness Centrality: Label Propagation indicates node '2' with the highest closeness centrality (0.75), suggesting tight connectivity within its community.

Degree Centrality: Node '2' also shows high degree centrality (0.67), reinforcing its role as a central node in the community structure.

PageRank: The highest PageRank (0.18) for node '2' suggests it plays a crucial role in the overall network dynamics and influences other nodes significantly.

## Edge Measures

Betweenness Centrality: Edge pairs such as ('2', '3') and ('2', '5') in Label Propagation show high betweenness centrality, indicating that these edges act as critical connectors within and between communities.

Edge Closeness Centrality: The edges connecting '2' with '9' and '10' have high closeness scores (0.625 and 0.656), emphasizing strong internal connectivity.

Edge Degree Measure: The highest edge degrees (e.g., ('10', '2') with a degree of 10) suggest dense connections, which is vital for forming cohesive communities.

## Conclusion: Best Method
Label Propagation is the best method for this file.

# Edge_list_3
## The output itself
```
Results for edge_list_3.edgelist:
Communities:
  GirvanNewmanCommunityDetection: ({'1', '10', '4', '5'}, {'3', '8', '6', '2', '9', '7'})
  LabelPropagationCommunityDetection: [{'3', '8', '5', '6', '2', '1', '9', '10', '4', '7'}]
  LouvainCommunityDetection: ({'1', '10', '4', '5'}, {'3', '6', '2'}, {'9', '8', '7'})
Node Measures:
    ClosenessCentralityMeasure: {'4': 0.5625, '10': 0.47368421052631576, '5': 0.3333333333333333, '3': 0.47368421052631576, '8': 0.6428571428571429, '1': 0.375, '6': 0.45, '7': 0.47368421052631576, '9': 0.5294117647058824, '2': 0.3333333333333333}
    DegreeCentralityMeasure: {'4': 0.3333333333333333, '10': 0.3333333333333333, '5': 0.1111111111111111, '3': 0.3333333333333333, '8': 0.5555555555555556, '1': 0.1111111111111111, '6': 0.2222222222222222, '7': 0.2222222222222222, '9': 0.3333333333333333, '2': 0.1111111111111111}
    PageRankMeasure: {'4': 0.1263871524483834, '10': 0.12751513600080663, '5': 0.051128619368802086, '3': 0.12497145603806127, '8': 0.1886513273570107, '1': 0.05081031634300638, '6': 0.08247914700126735, '7': 0.08031519328020703, '9': 0.11733297512251317, '2': 0.05040867703994194}
Edge Measures:
    BetweennessCentralityMeasure: {('4', '10'): 0.2, ('4', '1'): 0.2, ('4', '8'): 0.33333333333333337, ('10', '5'): 0.2, ('10', '9'): 0.2, ('3', '8'): 0.3111111111111111, ('3', '6'): 0.044444444444444446, ('3', '2'): 0.2, ('8', '6'): 0.15555555555555556, ('8', '9'): 0.2, ('8', '7'): 0.13333333333333333, ('7', '9'): 0.06666666666666667}
    EdgeClosenessCentrality: {('4', '10'): 0.5180921052631579, ('4', '1'): 0.46875, ('4', '8'): 0.6026785714285714, ('10', '5'): 0.40350877192982454, ('10', '9'): 0.5015479876160991, ('3', '8'): 0.5582706766917294, ('3', '6'): 0.4618421052631579, ('3', '2'): 0.40350877192982454, ('8', '6'): 0.5464285714285715, ('8', '9'): 0.5861344537815126, ('8', '7'): 0.5582706766917294, ('7', '9'): 0.5015479876160991}
    EdgeDegreeMeasure: {('4', '10'): 6, ('4', '1'): 4, ('4', '8'): 8, ('10', '5'): 4, ('10', '9'): 6, ('3', '8'): 8, ('3', '6'): 5, ('3', '2'): 4, ('8', '6'): 7, ('8', '9'): 8, ('8', '7'): 7, ('7', '9'): 5}
```

## Community Detection Results

Girvan-Newman: Communities: ({'1', '10', '4', '5'}, {'3', '8', '6', '2', '9', '7'})

Label Propagation: Communities: [{'3', '8', '5', '6', '2', '1', '9', '10', '4', '7'}]

Louvain: Communities: ({'1', '10', '4', '5'}, {'3', '6', '2'}, {'9', '8', '7'})

## Node Measures

Closeness Centrality: Node '8' has the highest closeness centrality (0.64), suggesting strong connectivity within its community. This indicates that nodes connected to '8' can reach other nodes more quickly.

Degree Centrality: Node '8' also exhibits the highest degree centrality (0.56), reinforcing its role as a central hub in the network.

PageRank: Node '8' has the highest PageRank (0.19), indicating its importance in the overall network structure and influence over other nodes.

## Edge Measures

Betweenness Centrality: Significant betweenness values for edges like ('4', '8') and ('3', '8') indicate that these edges act as critical bridges within and between communities, enhancing connectivity.

Edge Closeness Centrality: The edges involving node '8', such as ('3', '8') and ('8', '9'), have high closeness scores (around 0.56 to 0.59), indicating strong internal cohesion.

Edge Degree Measure: Edges like ('4', '8') and ('3', '8') exhibit high degrees (8), suggesting they are densely connected and play vital roles in community formation.

## Conclusion: Best Method

Label Propagation is the best method for this file as well.



# Why is Label Propagation the best method for all three files?

Each method is better at detecting communities in different scenarios.
But the files were created by me, thus perhaps due to some bias in how I created the files, the Label Propagation method was the best method for all three files.

This is not to say that one method is better than the others.
This is to say that my unconsious bias in creating the files made the files in such a way that the Label Propagation method was the best method for all three files.