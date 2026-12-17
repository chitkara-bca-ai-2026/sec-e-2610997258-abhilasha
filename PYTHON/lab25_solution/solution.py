import numpy as np

line = "=" * 49

print(line)
print("         SCIENTIFIC DATA PROCESSING TOOL")
print(line)

n = int(input("How many readings do you want to enter? "))

values = []
for i in range(n):
    value = float(input(f"Enter reading {i + 1}: "))
    values.append(value)

readings = np.array(values)
baseline = np.zeros(n)

print("\n--- Array Details ---")
print(f"Original Readings : {readings}")
print(f"Dimensions (ndim) : {readings.ndim}")
print(f"Shape             : {readings.shape}")
print(f"Total Items (size): {readings.size}")
print(f"Data Type (dtype) : {readings.dtype}")
print(f"Baseline (Zeros)  : {baseline}")

print("\n--- Adjust Readings ---")
offset = float(input("Enter adjustment value to add (e.g., 2.5): "))
factor = float(input("Enter multiplier value to scale (e.g., 1.5): "))

added = readings + offset
multiplied = readings * factor

print("\n--- Adjusted Arrays ---")
print(f"After adding {offset}     : {added}")
print(f"After multiplying by {factor}: {multiplied}")
print(line)
