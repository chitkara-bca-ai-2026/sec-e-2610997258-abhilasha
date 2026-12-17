import numpy as np

line = "=" * 49

print(line)
print("           IMAGE DATA PROCESSING TOOL")
print(line)

image = np.arange(10, 170, 10).reshape(4, 4)

print("\n--- 1. Original 4x4 Pixel Grid ---")
print(image)
print(f"Shape     : {image.shape}")
print(f"Dimensions: {image.ndim}")

print("\n--- 2. Pixel Indexing ---")
print(f"Top-left pixel  [0, 0]  : {image[0, 0]}")
print(f"Bottom-right    [-1, -1]: {image[-1, -1]}")

row = int(input("Enter row index (0-3) to inspect   : "))
col = int(input("Enter column index (0-3) to inspect: "))

if 0 <= row <= 3 and 0 <= col <= 3:
    print(f"Pixel at ({row}, {col}) = {image[row, col]}")
else:
    print("Invalid index. Row and column must be from 0 to 3.")

print("\n--- 3. Slicing & Cropping ---")
col = int(input("Enter column index (0-3) to extract full column: "))

if 0 <= col <= 3:
    print(f"Column {col} pixels: {image[:, col]}")
else:
    print("Invalid index. Column must be from 0 to 3.")

crop = image[0:2, 0:2].copy()
print("\nCropped Top-Left 2x2 Region:\n", crop)

value = int(input("Enter brightness value to add to cropped patch (e.g., 25): "))
crop = np.clip(crop + value, 0, 255)

print("Brightened Crop:\n", crop)
print(f"Original Image Top-Left [0, 0] Still Unchanged: {image[0, 0]}")

print("\n--- 4. Reshaping & Orientation ---")
print("Reshaped (2x8):\n", image.reshape(2, 8))
print("Transposed (.T):\n", image.T)

flat = image.flatten()
print(f"Flattened Back to 1D: {flat}")
print(f"Flattened Shape     : {flat.shape}")
print(line)
