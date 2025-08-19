import pandas as pd
import numpy as np

import math

if __name__ == "__main__":

	
	data = { 'A': [0.1, 0.2, 0.3],
			'B': [0.1, 0.1, 0.4]} 
	N = 3 # Span
	a = 2./(1 + N) # Alpha


	df = pd.DataFrame(data)
	ewma_volatility  = df['A'].ewm(span = N, min_periods = N).var()
	print(ewma_volatility)
	
	varcalc = []
	for i in range(2,len(df.A)):
		z = np.array(df.A.iloc[0:i+1].tolist())
		n = len(z)
		w = (1-a)**np.arange(n-1, -1, -1)
		ewma = np.sum(w * z) / np.sum(w)
		bias = np.sum(w)**2 / (np.sum(w)**2 - np.sum(w**2))
		ewmvar = bias * np.sum(w * (z - ewma)**2) / np.sum(w)
		varcalc.append(ewmvar)
		print('ewmvar:',ewmvar)
	
	'''
	cov_matrix = np.array([
	[0.000500, 0.000100],
	[0.000100, 0.000200]
	])

	eigenvalues = np.linalg.eigvals(cov_matrix)
	print(eigenvalues)
	'''

