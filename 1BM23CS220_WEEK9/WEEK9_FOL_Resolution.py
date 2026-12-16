
# Resolution in Propositional Logic

# Knowledge Base:
# 1. If it rains, the ground is wet. (Rain -> Wet)
# 2. It is raining. (Rain)
# Query: Is the ground wet? (Wet)

# Convert statements into CNF:
# Rain -> Wet = ~Rain OR Wet
# Rain = Rain

# Knowledge Base in CNF
clauses = [
    {"~Rain", "Wet"},
    {"Rain"}
]

# Function to perform resolution
def resolve(c1, c2):
    new_clauses = set()

    for literal in c1:
        if literal.startswith("~"):
            opposite = literal[1:]
        else:
            opposite = "~" + literal

        if opposite in c2:
            new_clause = (c1 - {literal}) | (c2 - {opposite})
            new_clauses.add(frozenset(new_clause))

    return new_clauses


# Resolution algorithm
def resolution(clauses, query):

    # Negate the query and add it to KB
    negated_query = "~" + query
    clauses.append({negated_query})

    print("Initial Clauses:", clauses)

    while True:
        new = set()

        for i in range(len(clauses)):
            for j in range(i + 1, len(clauses)):

                resolvents = resolve(clauses[i], clauses[j])

                for clause in resolvents:
                    print("Resolvent:", clause)

                    # Empty clause means contradiction
                    if len(clause) == 0:
                        print("\nQuery is PROVED using Resolution")
                        return True

                    new.add(clause)

        # If no new clauses are generated
        if new.issubset(set(map(frozenset, clauses))):
            print("\nQuery cannot be proved")
            return False

        for clause in new:
            if clause not in set(map(frozenset, clauses)):
                clauses.append(set(clause))


# Main program
query = "Wet"

resolution(clauses, query)
