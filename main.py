import pandas as pd
from preprocess_data import DataPreprocessor
from calculate_stats import CalculateStats
from evaluate_stats import EvaluateStats


class Param:
	data_file = "data.csv"
	span1 = 30
	weight = 0.5
	span2 = 180
	window_size = 30



if __name__ == "__main__":

	# Load data
	data = pd.read_csv(Param.data_file)

	# Preprocess the data
	preprocessor = DataPreprocessor(data)

	# Make sure there is no other NA value after the valida data.
	preprocessor.print_na_count_after_valid()

	# Preprocess the data and output it
	preprocessor.preprocess()
	
	first_valid_index = preprocessor.get_first_valid_index()
	# print(first_valid_index)
	zero_index = preprocessor.get_zero_pct_change_index()
	# print(zero_index)
	preprocessed_data = preprocessor.get_preprocessed_data()

	# preprocessed_data.to_csv("preprocess_data.csv")
	
	# Calculate the stats
	calculator = CalculateStats(preprocessed_data, first_valid_index, zero_index)
	
	# calculator.calc_ewma_variance(Param.span2)

	# Calculate blend EWAM variance
	# blended_vars = calculator.blend_ewma_variance(Param.span1, Param.weight, Param.span2)
	# print(blended_vars)
	# blended_vars.to_csv("blended_vars.csv")
	
	# Calculate rolling covariance

	covs = calculator.calculate_rolling_covariance_pairwise(Param.window_size)
	print(covs)

	'''
	rolling_covs = calculator.calculate_rolling_covariance_df_function(Param.window_size)
	# rolling_covs.to_csv("rolling_cov.csv")
	# print(rolling_covs)
	
	# Assemble the new covariance matrix
	result_covs = calculator.assemble_corvariance_matrix(blended_vars, rolling_covs)
	# Note: this covaraice is the forcast on the index date for the next day

	evaluator = EvaluateStats(result_covs)
	PSD_result = evaluator.check_psd_for_covariances()

	print(PSD_result)
	
	PSD_result.to_csv("PSD_result.csv")
	'''
	'''
	# result_covs.to_csv("covariance_data.csv")
	
	# result_covs = pd.read_csv("covariance_data.csv", dtype='float64')
	'''
