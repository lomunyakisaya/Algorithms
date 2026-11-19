#estimating pi using Leibniz formula
#pi/4 = 1 -1/3 + 1/5 - 1/7 + 1/9 + .......
#pi/4 = sumation((-1)^(k+1)1/(2*k-1))
import math

if __name__ == "__main__":
    pi_est = 0
    N = 100
    for k in range(1, N+1):
        pi_est += math.pow(-1, k+1)/(2*k-1)
    pi_est = 4 * pi_est
print(f"Estimated is {pi_est}")
    
    