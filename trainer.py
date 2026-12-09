import numpy as np
import matplotlib.pyplot as plt
import csv
import sys

km = []
prices = []
#opening, reading, cleaning the csv file  here
with open("data.csv", "r") as file:
	reader = csv.reader(file, delimiter=",")
	header = next(reader)
	for row in reader:
		km.append(float(row[0]))
		prices.append(float(row[1]))
		#print(row[0], row[1])

#normalizing the km so that the gradiant formula doesnt make the numbers explode and overflow
#shrinking every km into a range of 1.0 and 0.0 to keep the gradiant descent loop stable
#after training reverse the scaling on theta0 and theta1 so it still works with normal km numbers
#only normalizing kms because it is enough to keep gradient descent stable and makes converting theta0 and theta1 back to normal simpler
def normalize(values):
	norm_values = []
	min_val = min(values)
	max_val = max(values)
	for val in values:
		norm_values.append((val - min_val)/(max_val - min_val))
	return (norm_values, min_val, max_val)

norm_km, min_km, max_km = normalize(km)
#print (norm_km, min_km, max_km)

def train(norm_km, prices):
	learning_rate = 0.1
	iterations = 1000
	theta0 = 0.0
	theta1 = 0.0
	km_len = len(norm_km)
	for _ in range(iterations):
		sum0 = 0.0
		sum1 = 0.0
		for i in range(km_len):
			prediction = theta0 + (theta1 * norm_km[i])
			error = prediction - prices[i]
			sum0 += error
			sum1 += error * norm_km[i]
		temp_theta0 = learning_rate * (sum0 / km_len)
		temp_theta1 = learning_rate * (sum1 / km_len)
		theta0 = theta0 - temp_theta0
		theta1 = theta1 - temp_theta1
	return (theta0, theta1)
trained_data = train(norm_km, prices)
print(trained_data)