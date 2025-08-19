File structure: 

There are five .py file.
main.py is the main function to perform the excution.
preprocess_data.py has the preprocess functions including return calculation, NA value check, and sorting columns..
calculate_stats.py has the calculation functions for varianve and covariance. As well as, the assembly function.
evaluate_stats.py has the function to check the PSD property for covariance matrix.
test.py is just help me understand how pandas.DataFrame.ewm function work.

Note:
1. The input parameter can be assigned through class Param.
2. The result covaraice is the forcast on the index date for the next day.
3. -1e-8 is used as the tolerance when checking eigenvalues. For a covariance matrix, it can ba a very small negative number, so use a negative tolerance here.
4. There are lots of matrixes are not PSD. As I mentioned in the summary, it probably due to the replacement of diagonal element. While I feel it will not have much impact for future use.