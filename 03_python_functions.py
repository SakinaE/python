def calculate_statistics(data):
    mean = sum(data) / len(data)
    maximum = max(data)
    minimum = min(data)

    return mean, maximum, minimum

values = [12, 25, 30, 45, 60]

mean, maximum, minimum = calculate_statistics(values)

print("Mean:", mean)
print("Maximum:", maximum)
print("Minimum:", minimum)
