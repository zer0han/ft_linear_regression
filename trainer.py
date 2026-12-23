import matplotlib.pyplot as plt
import csv
import math
import sys

km = []
prices = []
#opening, reading, cleaning the csv file  here
try:
	with open("data.csv", "r") as file:
		reader = csv.reader(file, delimiter=",")
		header = next(reader, None)
		if header != ["km" ,"price"]:
			raise ValueError()
		for row in reader:
			if (len(row) != 2):
				raise ValueError("Invalid row")
			k = float(row[0])
			p = float(row[1])
			if not math.isfinite(k) or not math.isfinite(p):
				raise ValueError()
			km.append(k)
			prices.append(p)
			#print(row[0], row[1])
		if not km or not prices:
			raise ValueError("no values found")
except OSError:
	print("error: file not found")
	sys.exit(1)
except ValueError:
	print("value error in the file")
	sys.exit(1)


#normalizing the km so that the gradiant formula doesnt make the numbers explode and overflow
#shrinking every km into a range of 1.0 and 0.0 to keep the gradiant descent loop stable
#after training reverse the scaling on theta0 and theta1 so it still works with normal km numbers
#only normalizing kms because it is enough to keep gradient descent stable and makes converting theta0 and theta1 back to normal simpler
def normalize(values):
	norm_values = []
	min_val = min(values)
	max_val = max(values)
	if (max_val == min_val):
		print ("maximum and minimum values cannot be equal")
		sys.exit(1)
	for val in values:
		norm_values.append((val - min_val)/(max_val - min_val))
	return (norm_values, min_val, max_val)

norm_km, min_km, max_km = normalize(km)
# print (norm_km, min_km, max_km)

#learning rate is for changing the price by x% to get as close as possible to the real price in the csv file
#iterations dictate the number of times the loop will run to avoid going into an infinite loop since a straight line will never match the 24 cars
#there will always be some difference the goal is to get as close as possible to 0
#temp_thetas and thetas are subrtacted to move towards the real price
def train(norm_km, prices):
	learning_rate = 0.1
	iterations = 4200
	theta0 = 0.0
	theta1 = 0.0
	m = len(norm_km)
	for _ in range(iterations):
		sum0 = 0.0
		sum1 = 0.0
		for i in range(m):
			prediction = theta0 + (theta1 * norm_km[i])
			error = prediction - prices[i]
			sum0 += error
			sum1 += error * norm_km[i]
		temp_theta0 = learning_rate * (sum0 / m)
		temp_theta1 = learning_rate * (sum1 / m)
		theta0 = theta0 - temp_theta0
		theta1 = theta1 - temp_theta1
	real_theta1 = (theta1) / (max_km - min_km)
	real_theta0 = theta0 - (real_theta1 * min_km)
	return (real_theta0, real_theta1)
theta0, theta1 = train(norm_km, prices)
# print(theta0, theta1)

#writing the real values of theta0 and 1 for price predictor to read and give the result
try:
	with open("thetas.csv", "w") as file1:
		file1.write(str(theta0))
		file1.write(",")
		file1.write(str(theta1))
except OSError:
	print("Error: Thetas file error")
	sys.exit(1)

#making the graph
x_endpoints = [min_km, max_km]
y_endpoints = [(theta0 + (theta1 * min_km)), (theta0 + (theta1 * max_km))]
plt.scatter(km, prices, label="Car data")
plt.plot(x_endpoints, y_endpoints, color="red", label="Regression line")
plt.xlabel("km")
plt.ylabel("prices")
plt.title("Car Prices based on KM driven")
plt.legend()
plt.show()