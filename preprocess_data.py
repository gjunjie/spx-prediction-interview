import pandas as pd
import numpy as np

class DataPreprocessor:
	# Constructor
	def __init__(self, df):
		self.df = df
		pass

	# Check the count of NA after first valid index
	def print_na_count_after_valid(self):
		na_counts = pd.DataFrame(columns = self.df.columns)

		for column in self.df.columns:

			first_nonna_index = self.df[column].first_valid_index()
			na_count = self.df[column][first_nonna_index:].isna().sum()
			na_counts[column] = [na_count]
		
		if not na_counts.any(axis = 1).any():
			print("There is no NA entry after the first valid value.")

		pass

	# Sort the colunm based on the first valid index
	def sort_df_with_leading_na(self):
		def first_non_na_index(column):
			first_idx = self.df[column].first_valid_index()
			return first_idx if first_idx is not None else pd.Timestamp.max

		sorted_columns = sorted(self.df.columns, key = lambda column: first_non_na_index(self.df[column]))
		self.df = self.df[sorted_columns]
		pass 

	# Preprocess function
	def preprocess(self):
		self.df['Dates'] = pd.to_datetime(self.df['Dates'])
		self.df.set_index('Dates', inplace=True)
		self.sort_df_with_leading_na()
		self.df = self.df.pct_change()
	
	def get_zero_pct_change_index(self):
		zero_data = []
		for column in self.df.columns:
			zero_indices = self.df[self.df[column] == 0].index.tolist()
			# print(len(zero_indices))
			if zero_indices:
				zero_data.append({'Column': column, 'Zero_Indices': zero_indices})
		self.df.replace(0, np.nan, inplace = True)
		return pd.DataFrame(zero_data)
		
	def get_first_valid_index(self):
		valid_index = {}
		for column in self.df.columns:
			first_nonna_index = self.df[column].first_valid_index()
			if first_nonna_index:
				valid_index[column] = first_nonna_index
		return valid_index

	# Output processed data
	def get_preprocessed_data(self):
		return self.df
