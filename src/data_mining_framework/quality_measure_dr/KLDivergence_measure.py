import numpy as np
from sklearn.neighbors import KernelDensity


class KLDivergence:
    def __init__(self):
        pass

    def compute(self, original_data, reduced_data):
        # Fit Kernel Density Estimate for the original data
        kde_original = KernelDensity(kernel='gaussian').fit(original_data)

        # Fit Kernel Density Estimate for the reduced data
        kde_reduced = KernelDensity(kernel='gaussian').fit(reduced_data)

        # Determine the shape of reduced data
        num_dimensions = reduced_data.shape[1]  # Automatically derive the number of dimensions
        print("We are working with ", num_dimensions, " dimensions")
        # Compute log densities
        log_density_original = kde_original.score_samples(original_data)
        log_density_reduced = kde_reduced.score_samples(reduced_data)

        # Compute KL Divergence (handling underflow/overflow if needed)
        kl_divergence = np.sum(np.exp(log_density_original) * (log_density_original - log_density_reduced))

        return kl_divergence
