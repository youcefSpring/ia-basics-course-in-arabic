from scipy.optimize import linprog        # linprog: the function that solves an LP

c = [-3, -2]                              # linprog does a min: we change the signs
A = [[2, 1],                              # printing : 2 x1 +   x2
     [2, 3],                              # packing  : 2 x1 + 3 x2
     [3, 1]]                              # ink      : 3 x1 +   x2
b = [18, 42, 24]                          # the limits: we have A x <= b

r = linprog(c, A_ub=A, b_ub=b)            # x1 >= 0 and x2 >= 0: this is the default choice

print("x1 =", round(r.x[0], 4))           # number of batches of t-shirts
print("x2 =", round(r.x[1], 4))           # number of batches of mugs
print("Z  =", round(-r.fun, 4))           # we put the right sign back
print("prices =", [round(float(-y), 4) + 0.0 for y in r.ineqlin.marginals])   # the solution of the dual
