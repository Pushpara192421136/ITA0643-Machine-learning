import csv

# Load training data
with open('trainingdata.csv') as f:
    data = list(csv.reader(f))

# Initialize hypothesis
hypothesis = ['0'] * (len(data[0]) - 1)

for row in data:
    if row[-1] == 'Yes':  # Positive example
        for i in range(len(hypothesis)):
            if hypothesis[i] == '0':
                hypothesis[i] = row[i]
            elif hypothesis[i] != row[i]:
                hypothesis[i] = '?'

print("Final Hypothesis:", hypothesis)