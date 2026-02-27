import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return x**2 - x - 2

def bisection_convergence(a, b, n):
    iterations = []
    errors = []
    
    print(f"{'Iteration':>10} | {'Midpoint':>12} | {'f(x)':>12}")
    print("-" * 35)
    
    for i in range(1, n+1):
        x = (a + b) / 2
        error = abs(f(x))
        
        print(f"{i:>10} | {x:>12.6f} | {f(x):>12.6f}")
       
        iterations.append(i)
        errors.append(error)
        
        if f(a) * f(x) < 0:
            b = x
        else:
            a = x
            
    return iterations, errors


a = float(input("Interval a: "))
b = float(input("Interval b: "))
n = int(input("Number of iterations: "))

if f(a) * f(b) > 0:
    print("Root might not exist in this interval.")
else:
    iterations, errors = bisection_convergence(a, b, n)

   
    plt.figure(figsize=(10, 6))
    plt.plot(iterations, errors, marker='o', linestyle='-', color='red', label='Bisection |f(x_n)|')
    
    
    plt.yscale('log')
    
    plt.title('Convergence Speed: Bisection Method')
    plt.xlabel('Iteration Number (n)')
    plt.ylabel('Absolute Error |f(x_n)| (Log Scale)')
    plt.grid(True, which="both", ls="-", alpha=0.5)
    plt.legend()
    plt.show()