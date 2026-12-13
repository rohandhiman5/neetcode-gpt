class Solution:
    def get_minimizer(self, iterations: int, learning_rate: float, init: int) -> float:
        # Objective function: f(x) = x^2
        # Derivative:         f'(x) = 2x
        # Update rule:        x = x - learning_rate * f'(x)
        # Round final answer to 5 decimal places
        x_new = init 
        x_old = init
        while (iterations > 0 ) :
            x_new = x_old - 2*learning_rate * x_old
            x_old = x_new 
            iterations -= 1
            #print(x_new)
        return round(x_new, 5) 

