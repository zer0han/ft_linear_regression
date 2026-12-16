import csv
import math
# import os
import sys


def load_data():
	km = []
	prices = []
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
				km.append(float(row[0]))
				prices.append(float(row[1]))
				#print(row[0], row[1])
			if not km or not prices:
				raise ValueError("no values found")
	except FileNotFoundError:
		print("error: file not found")
		sys.exit(1)
	except ValueError:
		print("value error in the file")
		sys.exit(1)
	return (km, prices)

km, prices = load_data()

def load_thetas():
	try:
		with open("thetas.csv", "r") as theta_file:
			reader_theta = csv.reader(theta_file, delimiter=",")
			theta0 = None
			theta1 = None 
			for r in reader_theta:
				if (len(r) != 2):
					raise ValueError("Invalid thetas data")
				theta0 = float(r[0])
				theta1 = float(r[1])
				if not math.isfinite(theta0) or not math.isfinite(theta1):
					raise ValueError()
	except FileNotFoundError:
		print("error: thetas file not found")
		sys.exit(1)
	except ValueError:
		print("value error")
		sys.exit(1)
	return (theta0, theta1)

theta0, theta1 = load_thetas()

