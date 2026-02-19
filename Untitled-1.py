names = ["jenny","alexus","sam","grace"]
heights = [61,70,67,64]

names_and_heights = list(zip(names, heights))
print(names_and_heights)

for name, height in names_and_heights:
    print(f"{name} is {height} inches tall.")