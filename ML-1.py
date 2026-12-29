
import matplotlib.pyplot as plt

data = [
    ['Heavy', 'Morning', 'Clear', 'Highway', 'High', 'Yes'],
    ['Heavy', 'Morning', 'Clear', 'Highway', 'Medium', 'Yes'],
    ['Light', 'Morning', 'Clear', 'Highway', 'High', 'No'],
    ['Heavy', 'Evening', 'Clear', 'Highway', 'High', 'Yes'],
    ['Heavy', 'Morning', 'Rainy', 'Highway', 'High', 'Yes']
]
hypothesis = ['0'] * 5

print("Initial Hypothesis:", hypothesis)

positive_count = 0
generalized_count = []

# FIND-S Algorithm
for example in data:

    if example[-1] == 'Yes':

        positive_count += 1

        for i in range(len(hypothesis)):

            if hypothesis[i] == '0':
                hypothesis[i] = example[i]

            elif hypothesis[i] != example[i]:
                hypothesis[i] = '?'

        generalized_count.append(hypothesis.count('?'))

        print("After positive example", positive_count, ":", hypothesis)

    else:
        print("Negative example ignored:", example)

print("\nFinal Most Specific Hypothesis:")
print(hypothesis)

plt.figure(figsize=(8, 5))

plt.plot(
    range(1, positive_count + 1),
    generalized_count,
    marker='o',
    linestyle='-',
    linewidth=2,
    markersize=8
)

plt.title("FIND-S Algorithm - Hypothesis Generalization")
plt.xlabel("Positive Training Examples")
plt.ylabel("Number of Generalized Attributes (?)")

plt.xticks(range(1, positive_count + 1))
plt.yticks(range(0, max(generalized_count) + 1))

plt.grid(True)
plt.tight_layout()
plt.show()
