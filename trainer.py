import numpy as np
import matplotlib.pyplot as plt
import csv as csv
import sys

data = []

with open("data.csv", "r") as file:
    reader = csv.reader(file, delimiter=",")
    header = next(reader)
    for row in reader:
        data.append(list(map(int, row)))
print(data)
    
