import csv

with open('trainingdata.csv') as f:
    data = list(csv.reader(f))

S = ['0'] * (len(data[0]) - 1)
G = [['?'] * (len(data[0]) - 1)]

for row in data:
    if row[-1] == 'Yes':
        for i in range(len(S)):
            if S[i] == '0':
                S[i] = row[i]
            elif S[i] != row[i]:
                S[i] = '?'
        G = [g for g in G if all(g[i] == '?' or g[i] == S[i] for i in range(len(S)))]
    else:
        new_G = []
        for g in G:
            for i in range(len(g)):
                if g[i] == '?':
                    new_h = g.copy()
                    new_h[i] = S[i]
                    new_G.append(new_h)
        G = new_G

print("Specific Hypothesis:", S)
print("General Hypothesis:", G)