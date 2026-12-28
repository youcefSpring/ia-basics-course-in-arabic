from scipy.optimize import linprog        # linprog : la fonction qui résout un PL

c = [-3, -2]                              # linprog fait un min : on change les signes
A = [[2, 1],                              # impression : 2 x1 +   x2
     [2, 3],                              # emballage  : 2 x1 + 3 x2
     [3, 1]]                              # encre      : 3 x1 +   x2
b = [18, 42, 24]                          # les limites : on a A x <= b

r = linprog(c, A_ub=A, b_ub=b)            # x1 >= 0 et x2 >= 0 : c'est le choix par défaut

print("x1 =", round(r.x[0], 4))           # nombre de lots de t-shirts
print("x2 =", round(r.x[1], 4))           # nombre de lots de mugs
print("Z  =", round(-r.fun, 4))           # on remet le bon signe
print("prix =", [round(float(-y), 4) + 0.0 for y in r.ineqlin.marginals])   # la solution du dual
