import csv
import math
# import os
import sys
import matplotlib.pyplot as plt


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
	return (km, prices)

km, prices = load_data()

def load_thetas():
	try:
		with open("thetas.csv", "r") as theta_file:
			reader_theta = csv.reader(theta_file, delimiter=",")
			row = next(reader_theta, None)
			if row is None or len(row) != 2:
				raise ValueError("Invalid thetas data")
			if next(reader_theta, None) is not None:
				raise ValueError("Too many rows in thetas.csv")
			theta0 = float(row[0])
			theta1 = float(row[1])
			if not math.isfinite(theta0) or not math.isfinite(theta1):
				raise ValueError()
	except OSError:
		print("error: thetas file not found")
		sys.exit(1)
	except ValueError:
		print("value error")
		sys.exit(1)
	return (theta0, theta1)

theta0, theta1 = load_thetas()

def prediction_generation():
	m = len(km)
	mean_price = sum(prices) / m

	abs_error = []
	sq_error = []
	total_sq = []
	predictions = []

	for i in range(m):
		predicted = theta0 + (theta1 * km[i])
		predictions.append(predicted)
		error = prices[i] - predicted
		abs_error.append(abs(error))
		sq_error.append(error ** 2)
		total_sq.append((prices[i] - mean_price) ** 2)
	mae = sum(abs_error) / m
	mse = sum(sq_error) / m
	rmse = math.sqrt(mse)

	ss_total = sum(total_sq)
	r2 = 1 - (sum(sq_error) / ss_total) if ss_total != 0 else 0.0
	print(f"Mean Absolute Error: {mae:.2f}")
	print(f"Root Mean Squared Error: {rmse:.2f}")
	print(f"Coefficient of Determination: {r2:.4f} ({r2 * 100:.2f}%)")
	return predictions

predictions = prediction_generation()

x_endpoints = [min(km), max(km)]
y_endpoints = [theta0 + (theta1 * min(km)), theta0 + (theta1 * max(km))]
plt.scatter(km, prices, label="Car data")
plt.plot(x_endpoints, y_endpoints, color="red", label="Regression line")
plt.vlines(km, prices, predictions, colors="black", linestyles="dashed", label="Errors")
plt.xlabel("km")
plt.ylabel("prices")
plt.title("Car Prices based on KM driven")
plt.legend()
plt.show()