import pandas as pd
import numpy as np


class EvaluateStats:
	def __init__(self, df):
		self.df = df

	def check_psd_for_covariances(self):

		def is_psd(df):
			cov_matrix = df.values
			# print(cov_matrix.shape[0], cov_matrix.shape[1])
			if cov_matrix.shape[0] != cov_matrix.shape[1]:
				return False
			eigenvalues = np.linalg.eigvals(cov_matrix)
			# Use -1e-8 to check the eigenvalues
			# print(all(eigenvalues >= -1e-8))
			return all(eigenvalues >= -1e-8)

		psd_results = self.df["Cov Matrix"].apply(is_psd)

		print(psd_results.value_counts())

		return psd_results



