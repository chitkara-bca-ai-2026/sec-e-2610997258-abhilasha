import numpy as np

line = "=" * 49

print(line)
print("           DATA ANALYSIS & VARIATION TOOL")
print(line)

n = int(input("How many values do you want to analyze? "))

while n <= 0:
    n = int(input("Please enter a number greater than 0: "))

values = []
for i in range(n):
    value = float(input(f"Enter value {i + 1}: "))
    values.append(value)

data = np.array(values)

total = np.sum(data)
mean = np.mean(data)
minimum = np.min(data)
maximum = np.max(data)
variance = np.var(data)
std = np.std(data)

print("\n--- Dataset Summary ---")
print(f"Values Entered     : {data}")
print(f"Total Count        : {data.size}")
print(f"Sum                : {total:.2f}")
print(f"Mean (Average)     : {mean:.2f}")
print(f"Minimum            : {minimum:.2f}")
print(f"Maximum            : {maximum:.2f}")

print("\n--- Spread & Variation Measures ---")
print(f"Variance (var)     : {variance:.2f}")
print(f"Std Deviation (std): {std:.2f}")

if std < 10:
    print("Spread Insight     : Low variation (values stay close to the mean).")
else:
    print("Spread Insight     : High variation (values are widely spread out).")

above = data[data > mean]

print("\n--- Values Above Mean ---")
print(f"Above-Mean Values  : {above}")
print(f"Count Above Mean   : {above.size}")
print(line)
