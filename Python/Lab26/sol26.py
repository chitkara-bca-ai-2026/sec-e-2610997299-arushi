import numpy as np

print("=========================================")
print("        IMAGE DATA PROCESSING TOOL       ")
print("=========================================\n")

img = np.arange(10, 170, 10).reshape(4, 4)

print("--- 1. Original 4x4 Pixel Grid ---")
print(img)
print(f"Shape     : {img.shape}")
print(f"Dimensions: {img.ndim}\n")

print("--- 2. Pixel Indexing ---")
print(f"Top-left pixel [0, 0]   : {img[0, 0]}")
print(f"Bottom-right   [-1, -1] : {img[-1, -1]}")

r = int(input("Enter row index (0-3) to inspect   : "))
c = int(input("Enter column index (0-3) to inspect: "))
print(f"Pixel at [{r}, {c}] = {img[r, c]}\n")

print("--- 3. Slicing & Cropping ---")
col_idx = int(input("Enter column index (0-3) to extract full column: "))
print(f"Column {col_idx} pixels: {img[:, col_idx]}\n")

cropped = img[:2, :2].copy()
print("Cropped Top-Left 2x2 Region:")
print(cropped)

brightness = int(input("Enter brightness value to add to cropped patch (e.g., 25): "))
brightened = cropped + brightness

print("Brightened Crop:")
print(brightened)
print(f"Original Image Top-Left [0, 0] Still Unchanged: {img[0, 0]}\n")

print("--- 4. Reshaping & Orientation ---")
reshaped = img.reshape(2, 8)
print("Reshaped (2x8):")
print(reshaped)

transposed = img.T
print("Transposed (.T):")
print(transposed)

flattened = img.flatten()
print(f"Flattened Back to 1D: {flattened}")
print(f"Flattened Shape     : {flattened.shape}")
print("=========================================")