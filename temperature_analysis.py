#Task1
import numpy as np
temps_celsius = np.array([22, 25, 28, 24, 26])
temps_fahrenheit = temps_celsius * 1.8 + 32
avg_f = np.mean(temps_fahrenheit)
print(f"Celsius: {temps_celsius}")
print(f"Fahrenheit: {temps_fahrenheit}")
print(f"Average Fahrenheit: {avg_f:.1f}")
print()

#Task2
scores = np.array([85, 90, 78, 92, 88, 76, 95, 82, 89, 91, 87, 84])
shape = scores.shape
total_elements = scores.size
highest = np.max(scores)
lowest = np.min(scores)
score_range = highest - lowest
print(f"Shape: {shape}")
print(f"Total elements: {total_elements}")
print(f"Highest score: {highest}")
print(f"Lowest score: {lowest}")
print(f"Range: {score_range}")
print()

#Task3
import time
num_range = np.arange(1, 50001)
list_range = list(range(1, 50001))

t1 = time.time()
np_sum = np.sum(num_range)
t2 = time.time()
time_np = t2 - t1

t3 = time.time()
py_sum = sum(list_range)
t4 = time.time()
time_py = t4 - t3

speed_diff = time_py / time_np

print(f"NumPy sum: {np_sum}")
print(f"Python sum: {py_sum}")
print(f"NumPy time: {time_np:.4f} seconds")
print(f"Python time: {time_py:.4f} seconds")
print(f"NumPy is {speed_diff:.1f}x faster")

