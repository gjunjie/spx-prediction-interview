import pandas as pd
import numpy as np
from tqdm import tqdm
from datetime import datetime


class CalculateStats:
	def __init__(self, df, first_valid_index, zero_index):
		self.df = df
		self.first_valid_index = first_valid_index
		self.zero_index = zero_index
		
	def calc_ewma_variance(self, span):
		ewma_variance = pd.DataFrame(index = self.df.index)
		alpha = 2.0/(span + 1.0)
		with tqdm(total = len(self.df.columns), desc = "Processing") as pbar:
			for column in self.df.columns:
				ewma_var = 0
				first_valid_index = self.first_valid_index[column]
				ewma_mean = self.df.loc[first_valid_index][column]
				ewma_var_list = []
				for index, row in self.df.iterrows():
					x = row[column]
					if index <= first_valid_index:
						ewma_var_list.append(np.nan)
					else:
						if not np.isnan(x):
							ewma_mean = alpha * x + (1 - alpha) * ewma_mean
							sq_dev = (x - ewma_mean)**2
							ewma_var = alpha * sq_dev + (1 - alpha) * ewma_var
							ewma_var_list.append(ewma_var)
						else:
							ewma_var_list.append(ewma_var)
				ewma_variance[column] = ewma_var_list
				pbar.update(1)
		ewma_variance.iloc[:span] = np.nan
		# print(ewma_variance)	
		return ewma_variance
			
	# Calculate EWMA variance
	def ewma_variance_df_function(self, span):
		ewma_variance = self.df.ewm(span = span, min_periods = span).var()

		return ewma_variance

	# Blend EWMA variance wth weight
	def blend_ewma_variance(self, span1, weight1, span2):

		ewma_variance1 = self.ewma_variance_df_function(span1)
		ewma_variance2 = self.ewma_variance_df_function(span2)

		blended_variance = ewma_variance1 * weight1 + ewma_variance2 * (1 - weight1)

		return blended_variance
		
	# Calculate the rolling covariance
	def calculate_rolling_covariance_df_function(self, window):
		rolling_cov = self.df.rolling(window = window, min_periods = window).cov()

		'''
		rolling_cov_unstack = rolling_cov.unstack()


		first_valid_index = rolling_cov_unstack[columns[0]][columns[0]].first_valid_index()

		for idx, _ in rolling_cov_unstack.loc[first_valid_index:].iterrows():
			new_single_cov = covs.loc[idx][columns_list].loc[columns_list]

		'''



		return rolling_cov	
	
	def calculate_rolling_covariance_skipna(self, window_size, min_periods = 1):
		rolling_covariance = pd.DataFrame(index = self.df.index, 
									  columns=[f"Cov_{col1}_{col2}" for col1 in self.df.columns for col2 in self.df.columns])

		# Loop through each pair of columns
		with tqdm(total = len(self.df.columns)**2, desc = "Processing") as pbar:
			for col1 in self.df.columns:
				for col2 in self.df.columns:
					if col1 == col2:
						continue
					
					col_name = f"Cov_{col1}_{col2}"
					cov = self.df[[col1, col2]].rolling(window = window_size, min_periods = 1).cov()
					rolling_covariance[col_name] = cov.unstack()[col1][col2]
					pbar.update(1)
				break	
				
		rolling_covariance.to_csv("test.csv")
		print(rolling_covariance)
		return rolling_covariance


	def calculate_rolling_covariance_pairwise(self, window_size):
		col1 = "BCOM Index"
		col2 = "C 1 Comdty"
		A = self.df[[col1, col2]]
		rolling_cov = []

		# Loop through the DataFrame to calculate the rolling covariance
		for i in range(len(A)):
			if i < window_size - 1:
				# Not enough data to calculate covariance
				rolling_cov.append(np.nan)
			else:
				# Select the window of values
				x = A[col1].iloc[i - window_size + 1: i + 1]
				y = A[col2].iloc[i - window_size + 1: i + 1]
				
				# Remove NaN values
				valid_data = pd.concat([x, y], axis=1).dropna()
				x = valid_data[col1]
				y = valid_data[col2]
				
				if len(x) == 0:
					# All data in the window are NaN
					rolling_cov.append(np.nan)
				else:
					# Calculate the means for this window
					mean_x = x.mean()
					mean_y = y.mean()
					
					# Calculate the covariance for this window
					cov = ((x - mean_x) * (y - mean_y)).sum() / len(x)
					rolling_cov.append(cov)
				
		return pd.Series(rolling_cov, name=f'RollingCov_{col1}_{col2}') 


	def assemble_corvariance_matrix(self, variances, covs):

		columns = variances.columns

		# Unstack the covariance
		covs_unstack = covs.unstack()

		# Get the first valid index when we start create covariance matrix
		first_valid_index = max(variances[columns[0]].first_valid_index(), covs_unstack[columns[0]][columns[0]].first_valid_index())
		# print(first_valid_index)


		new_covs = pd.DataFrame(index = variances.index[variances.index >= first_valid_index], columns = ["Cov Matrix"])

		count = 0

		with tqdm(total = len(new_covs.index), desc = "Processing") as pbar:
			for idx, _ in covs_unstack.loc[first_valid_index:].iterrows():

				# idx = datetime.strptime("2023-09-01", '%Y-%m-%d')
				
				columns_list_var = variances.loc[idx][~pd.isna(variances.loc[idx])].index.tolist()

				# print(columns_list_var)

				columns_list_cov = covs.loc[idx].columns[~covs.loc[idx].isna().all()].tolist()

				# print(columns_list_cov)

				columns_list = [value for value in columns_list_var if value in columns_list_cov]

				# columns_list = [item for item in non_nan_columns_list if item not in inf_columns_list]

				# print(columns_list)

				# print(covs.loc[idx])

				if (idx >=  datetime.strptime("1988-12-09", '%Y-%m-%d') and idx <=  datetime.strptime("1988-12-13", '%Y-%m-%d')):
					if "KC1 Comdty" in columns_list:
						columns_list.remove("KC1 Comdty")
				
				if (idx >=  datetime.strptime("1994-12-09", '%Y-%m-%d') and idx <=  datetime.strptime("1997-12-31", '%Y-%m-%d')):
					if "SM1 Index" in columns_list:
						columns_list.remove("SM1 Index")

				if (idx >=  datetime.strptime("1998-06-12", '%Y-%m-%d') and idx <=  datetime.strptime("1998-9-18", '%Y-%m-%d')):
					if "SM1 Index" in columns_list:
						columns_list.remove("SM1 Index")

				
				new_single_cov = covs.loc[idx][columns_list].loc[columns_list]
				
				'''
				print(new_single_cov)
				# print(new_single_cov)
				cov_matrix = new_single_cov.values
				eigenvalues = np.linalg.eigvals(cov_matrix)
				print(np.linalg.eigvals(cov_matrix))
				print(all(eigenvalues >= -1e-8))
				'''
				
				
				np.fill_diagonal(new_single_cov.values, variances.loc[idx][columns_list].tolist())

				# Quick check on the matrix
				if new_single_cov.isna().any().any():
					print("Has_missing_values!")
					print(idx)
					print(new_single_cov)
					new_single_cov.to_csv("test.csv")
					
				
				# print(new_single_cov)

				# new_single_cov.to_csv("test.csv")
				

				
				
				cov_matrix = new_single_cov.values
				# print(new_single_cov)
				# print(idx)
				eigenvalues = np.linalg.eigvals(cov_matrix)
				# print(eigenvalues)
				
				
				if all(eigenvalues >= -1e-8):
					count += 1
					# print(count)
				
			
				
				new_covs.at[idx, "Cov Matrix"] = new_single_cov
				pbar.update(1)
				

				'''
				cov_matrix = new_single_cov.values
				print(np.linalg.eigvals(cov_matrix))
				break
				'''

				''' # for loop is too slow
				for row_index,row in new_single_cov.iterrows():
					for column_name, value in row.iteritems():
						if row_index == column_name:
							new_single_cov.at[row_index, column_name] = variances.loc[idx][row_index]
						else:
							new_single_cov.at[row_index, column_name] = single_cov[row_index][column_name]
				'''
		print(count)
		return new_covs

	'''
	def calculate_rolling_cov_for_two(self, df, col1, col2, window_size):
		count = 0
		pass
			
	
	
		
		
	def calculate_rolling_covariance(self, window):
		rolling_covariance = pd.Series(index=df.index, dtype=float)
		
		for index, row in self.df.iterrows():

		for i in range(window_size - 1, len(df)):
			window_data_col1 = df[col1].iloc[i - window_size + 1:i + 1]
			window_data_col2 = df[col2].iloc[i - window_size + 1:i + 1]

			mean_col1 = window_data_col1.mean()
			mean_col2 = window_data_col2.mean()

			cov = sum((window_data_col1 - mean_col1) * (window_data_col2 - mean_col2)) / window_size
			rolling_covariance[i] = cov

		return rolling_covariance
	'''
	





