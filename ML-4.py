
data = [
    ['High', 'Adult', 'Positive', 'Yes', 'Yes'],
    ['High', 'Adult', 'Positive', 'No', 'Yes'],
    ['Low', 'Teen', 'Negative', 'Yes', 'No'],
    ['High', 'Adult', 'Negative', 'Yes', 'Yes'],
    ['Low', 'Adult', 'Positive', 'No', 'No']
]

def covers(h, x):
    return all(a == '?' or a == b for a, b in zip(h, x))

def more_general(h1, h2):
    return all(a == '?' or a == b for a, b in zip(h1, h2))

def candidate_elimination(data):

    n = len(data[0]) - 1

    domains = [
        sorted(set(row[i] for row in data))
        for i in range(n)
    ]

    S = {tuple(['0'] * n)}
    G = {tuple(['?'] * n)}

    for example in data:

        x = example[:-1]
        label = example[-1]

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
                if any(more_general(g, s) for g in G)
            }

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
                                        more_general(h, s)
                                        for s in S
                                    ):
                                        new_G.add(h)

            G = {
                g for g in new_G
                if not any(
                    g != other and more_general(g, other)
                    for other in new_G
                )
            }

        print("\nTraining Example:", example)
        print("Specific Boundary:", S)
        print("General Boundary:", G)

    print("\nFinal Specific Boundary (S):")
    print(S)

    print("\nFinal General Boundary (G):")
    print(G)


candidate_elimination(data)
