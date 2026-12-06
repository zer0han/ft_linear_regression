import numpy as np
import matplotlib.pyplot as plt
import csv
import sys

mileages = []
prices = []

with open("data.csv", "r") as file:
	reader = csv.reader(file, delimiter=",")
	header = next(reader)
	for row in reader:
		mileages.append(float(row[0]))
		prices.append(float(row[1]))
		print(row[0], row[1])
		
def normalize(values):
	values = []
	min_val = min(mileages)
	max_val = max(mileages)
	for 



			