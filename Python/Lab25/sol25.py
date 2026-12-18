print("="*50)
print("        SCIENTIFIC DATA PROCESSING TOOL")
print("="*50)

import numpy as np
n=int(input("How many readings do you want to enter?"))
Reading=[]
for i in range(n):
    value=float(input(f"Enter reading {i+1}:"))
    Reading.append(value)
array=np.array(Reading)
print("\n---Array Details---")
print("original Readings:",array)
print("Dimension(ndim):",array.ndim)
print("Shape:",array.shape)
print("Total items(size):",array.size)
print("Data Type (dtype):",array.dtype)

baseline=np.zeros(array.shape)
print("Baseline (Zeros):",baseline)

print("\n---Adjusted Reading---")
offset=float(input("Enter adjustment values to add (e.g.,2.5):"))
multiplier=float(input("Enter multiplier values to scale (e.g.,2.5):"))
adjusted_add=array+offset
adjusted_multiplier=array*multiplier
print("\n---Adjusted Array---")
print(f"After adding {offset}:",adjusted_add)
print(f"After multiplier by {multiplier}:",adjusted_multiplier)