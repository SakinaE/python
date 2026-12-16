import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May"]
sales = [120, 150, 180, 140, 200]

plt.plot(months, sales, marker="o")

plt.title("Monthly Sales Analysis")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.grid(True)

plt.show()
