
# Alpha-Beta Pruning with User Input

def alpha_beta(depth, node, maximizing, values, alpha, beta):

    # Leaf node condition
    if depth == 3:
        return values[node]

    if maximizing:
        best = float('-inf')

        for i in range(2):
            val = alpha_beta(depth + 1, node * 2 + i,
                             False, values, alpha, beta)

            best = max(best, val)
            alpha = max(alpha, best)

            if beta <= alpha:
                print("Pruned a branch")
                break

        return best

    else:
        best = float('inf')

        for i in range(2):
            val = alpha_beta(depth + 1, node * 2 + i,
                             True, values, alpha, beta)

            best = min(best, val)
            beta = min(beta, best)

            if beta <= alpha:
                print("Pruned a branch")
                break

        return best


# Main program
n = int(input("Enter number of leaf nodes: "))

if n != 8:
    print("Enter exactly 8 leaf nodes for a depth-3 binary tree.")

else:
    values = []

    print("Enter the leaf node values:")

    for i in range(n):
        value = int(input("Node " + str(i + 1) + ": "))
        values.append(value)

    result = alpha_beta(0, 0, True, values,
                        float('-inf'), float('inf'))

    print("Optimal value:", result)
