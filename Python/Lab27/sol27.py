import numpy as np

print("=========================================")
print("      DATA ANALYSIS & VARIATION TOOL     ")
print("=========================================\n")

n = int(input("How many values do you want to analyze? "))
values = []
for i in range(n):
    val = float(input(f"Enter value {i + 1}: "))
    values.append(val)
arr = np.array(values)
total_sum = np.sum(arr)
mean_val = np.mean(arr)
min_val = np.min(arr)
max_val = np.max(arr)
print("\n--- Dataset Summary ---")
print(f"Values Entered   : {arr}")
print(f"Total Count      : {n}")
print(f"Sum              : {total_sum:.2f}")
print(f"Mean (Average)   : {mean_val:.2f}")
print(f"Minimum          : {min_val:.2f}")
print(f"Maximum          : {max_val:.2f}")

variance = np.var(arr)
std_dev = np.std(arr)

if std_dev > 10:
    insight = "High variation (values are widely spread out)."
else:
    insight = "Low variation (values are close to the mean)."

print("\n--- Spread & Variation Measures ---")
print(f"Variance (var)   : {variance:.2f}")
print(f"Std Deviation (std): {std_dev:.2f}")
print(f"Spread Insight   : {insight}")

above_mean = arr[arr > mean_val]

print("\n--- Values Above Mean ---")
print(f"Above-Mean Values : {above_mean}")
print(f"Count Above Mean  : {len(above_mean)}")
print("=========================================")