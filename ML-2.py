import csv
from itertools import product

def covers(h, x):
    return all(a == '?' or a == b for a, b in zip(h, x))

def more_general_or_equal(h1, h2):
    return all(
        a == '?' or a == b
        for a, b in zip(h1, h2)
    )

def remove_more_general(S):
    return [
        h for h in S
        if not any(
            h != other and more_general_or_equal(other, h)
            for other in S
        )
    ]

def remove_more_specific(G):
    return [
        h for h in G
        if not any(
            h != other and more_general_or_equal(h, other)
            for other in G
        )
    ]

def candidate_elimination(filename):
    with open(filename, newline='') as f:
        rows = list(csv.reader(f))

    examples = rows[1:]
    X = [row[:-1] for row in examples]
    y = [row[-1] for row in examples]

    domains = [
        sorted(set(row[i] for row in X))
        for i in range(len(X[0]))
    ]

    n = len(domains)
    S = {tuple('0' for _ in range(n))}
    G = {tuple('?' for _ in range(n))}

    for x, label in zip(X, y):

        if label == 'Yes':

            G = {g for g in G if covers(g, x)}

            new_S = set()

            for s in S:
                if covers(s, x):
                    new_S.add(s)
                else:
                    h = list(s)
                    for i in range(n):
                        if h[i] == '0':
                            h[i] = x[i]
                        elif h[i] != x[i]:
                            h[i] = '?'
                    new_S.add(tuple(h))

            S = {
                s for s in new_S
                if any(more_general_or_equal(g, s) for g in G)
            }

            S = set(remove_more_general(list(S)))

        else:

            S = {s for s in S if not covers(s, x)}

            new_G = set()

            for g in G:
                if not covers(g, x):
                    new_G.add(g)
                else:
                    for i in range(n):
                        if g[i] == '?':
                            for value in domains[i]:
                                if value != x[i]:
                                    h = list(g)
                                    h[i] = value
                                    h = tuple(h)

                                    if any(
                                        more_general_or_equal(h, s)
                                        for s in S
                                    ):
                                        new_G.add(h)

            G = set(remove_more_specific(list(new_G)))

        print("\nTraining example:", x, label)
        print("S =", sorted(S))
        print("G =", sorted(G))

    print("\nFinal Version Space Boundaries")
    print("Specific Boundary S:", sorted(S))
    print("General Boundary G:", sorted(G))

candidate_elimination('smart_home.csv')

