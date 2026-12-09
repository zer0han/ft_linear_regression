import numpy as np
import csv
#equation to use:  estimatePrice(mileage) = theta0 + (theata1 * mileage)
#set theta0 and theta1 to 0

try:
	while True:
		try:
			mileage = float(input("Enter your mileage: "))
			if (mileage >= 0):
				break
			print("Only positive numbers")
		except ValueError:
			print("Invalid arguement, only numbers accepted")

	
except:
	print("Invalid car price")

#theta0 is the base price of a car when km = 0
#theta1 is the change in the price for every +1 km it becomes -ive because every +1km = lower price
theta0 = 0.0
theta1 = 0.0

try:
	with open("thetas.csv", "r") as thetas:
		read = csv.reader(thetas, delimiter=",")
		for row in read:
			theta0 = float(row[0])
			theta1 = float(row[1])
except (FileNotFoundError, ValueError, IndexError):
	theta0 = 0.0
	theta1 = 0.0
	
def price_prediction():
	return theta0 + (theta1 * mileage)

estimatedPrice = price_prediction()
print(estimatedPrice)
