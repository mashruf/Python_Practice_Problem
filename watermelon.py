# Pete and Billy bought a watermelon that weighs w kilos. They want to cut it into two parts such that:

# Each part has a positive even weight (like 2, 4, 6, ...).

# Can they do it?

# Input:
# An integer w (1 ≤ w ≤ 100) — the weight of the watermelon.

# Output:
# Print YES if it's possible to split it as described, otherwise print NO.

# Example:
# Input:
# 8
# Output:
# YES

# Explanation:
# They can split it into 2 kg and 6 kg — both even and positive.


def split(weight):
    if weight % 2 == 0:
        return "Yes"
    else: 
        return "No"
    

try:
    weight_in_kg = int(input("Enter the weight of the watermelon(1-100): "))    
except ValueError:
    print("Input is not an integer!")
else:
    if weight_in_kg >= 1 and weight_in_kg <= 100:
        print(split(weight_in_kg))
    else:
        print("Weight is out of limit!")

