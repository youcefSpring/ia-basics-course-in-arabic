"""Chapter 1: modeling."""
from kit import *

TITLE = "General introduction"
SUB = "Turning an everyday problem into mathematics"
GOALS = [T("say what a linear program is;"), T("tell its story in four dates;"), T("go from a text to formulas, in four steps.")]
SLIDES = [
    BD("Why this course?",
       "A shop produces **at random**.\nIt earns little.", G(P(f="triste"), TERM(10, "T-shirts: 5?", "Mugs: 5?"), R("How many of each?\nI don't know.")),
       "We write the problem **in math**.\nThe calculation chooses.", G(P(), TERM(10, "max Z = 3x1+2x2", "x1=3  x2=12"), S("The best choice,\nand it is proved!")),
       note="a **linear program**: a goal and limits."),
    # ---- 1
    PART(1, "A problem, some formulas", "the online shop"),
    TAB("The shop: one week", ["", "1 batch of t-shirts", "1 batch of mugs", "Available"], ["Printing (h)", "2", "1", "18"], ["Packing (h)", "2", "3", "42"], ["Ink (cartridges)", "3", "1", "24"], ["Gain (thousand DA)", "3", "2", "as much as possible"]),
    SOL("Test: 5 batches and 5 batches", "Is it possible? How much do I earn?", (r"\text{printing}", r"2\cdot 5+1\cdot 5=15", r"$15\leq 18$: yes"), (r"\text{packing}", r"2\cdot 5+3\cdot 5=25", r"$25\leq 42$: yes"), (r"\text{ink}", r"3\cdot 5+1\cdot 5=20", r"$20\leq 24$: yes"), (r"\text{gain}", r"3\cdot 5+2\cdot 5=25", "25 thousand DA"), note="possible does not mean **the best**."),
    TOI(1, ["Try 3 batches of t-shirts and 12 batches of mugs.", "Is it possible? What is the gain?"], "Printing 18, packing 42, ink 21: possible. Gain $9+24=33$."),
    STEPS("Four steps, always the same", ("prune", "Variables", "what do\nI choose?"), ("rose", "Objective", "the biggest or\nthe smallest?"), ("soleil", "Constraints", "what are\nthe limits?"), ("menthe", "Signs", "negative,\nis it possible?"), note="always in this order."),
    MAP("Where to look in the text?", "I read\nthe problem", ("Variables", "“how many...?”", "prune"), ("Objective", "gain: $\\max$\npay: $\\min$", "rose"), ("Constraints", "“at most”,\n“at least”", "soleil"), ("Signs", "a quantity:\nnever negative", "menthe"), note="each step has its **clue words** in the text."),
    PONT("Lesson 2: you already know how to write it in C", ["float [c:x1], [c:x2];", "", "Z = [m:3*x1 + 2*x2];", "", "if ([b:2*x1 + x2 <= 18])"], [r"{\color{corail}x_1,\ x_2}", r"{\color{menthe!70!black}Z=3x_1+2x_2}", r"{\color{bleu!85!black}2x_1+x_2\leq 18}"], "in red the **variables**, in green the **objective**, in blue a **constraint**.", "I know: C", "In mathematics"),
    TXT("Step 1: the variables", "I give a name **and a unit** to what I choose.", "$x_1$ = number of batches of t-shirts", "$x_2$ = number of batches of mugs", pic=VIG("soleil", "x1: batches", "x2: batches", "No unit:\nI get lost!")),
    TXT("Step 2: the objective", "One batch of t-shirts earns 3, so $x_1$ batches earn $3x_1$.", "$x_2$ batches of mugs earn $2x_2$.", "I want the biggest total: $\\max Z=3x_1+2x_2$.", pic=VIG("soleil", "max Z =", "3x1 + 2x2", "I want to earn\nthe most!")),
    TXT("Step 3: the constraints", "A batch of t-shirts: 2 h, a batch of mugs: 1 h, I have 18 h. $2x_1+x_2\\leq 18$", "Packing: 2 h, then 3 h, and I have 42 h. $2x_1+3x_2\\leq 42$", "Ink: 3 cartridges, then 1, and I have 24. $3x_1+x_2\\leq 24$", pic=VIG("soleil", "18 h, 42 h", "24 cartridges", "One table row,\none constraint.")),
    TXT("Step 4: the signs", "We do not make $-3$ batches of mugs.", "So $x_1\\geq 0$ and $x_2\\geq 0$.", pic=VIG("soleil", "x1 >= 0", "x2 >= 0", "Minus 3 mugs?\nImpossible!")),
    DEF("The linear program of the shop", "A **goal** and **limits**, with only additions.", [r"\max\ Z=3x_1+2x_2", r"2x_1+x_2\leq 18,\quad 2x_1+3x_2\leq 42,\quad 3x_1+x_2\leq 24", r"x_1\geq 0,\ x_2\geq 0"], "This problem stays with us for the whole course."),
    MAP("The shop, in short", "The\nshop", ("Variables", "$x_1$: t-shirts\n$x_2$: mugs", "prune"), ("Objective", "$\\max 3x_1+2x_2$", "rose"), ("Constraints", "18 h, 42 h,\n24 cartridges", "soleil"), ("Signs", "$x_1\\geq 0$, $x_2\\geq 0$", "menthe")),
    # ---- 2
    PART(2, "The words", "feasible, optimal, linear"),
    TAB("Three words not to mix up", ["The word", "It means", "In the shop"], ["Feasible solution", "respects **all** the limits", "$(5,5)$"], ["Feasible region", "all these solutions together", "all the possible plans"], ["Optimal solution", "the **best** of the feasible ones", "we are looking for it"], widths=[.27, .4, .27]),
    TAB("Linear or not?", ["Formula", "Linear?", "Why"], ["$3x_1+2x_2\\leq 18$", "yes", "numbers times variables, additions"], ["$x_1\\,x_2\\leq 10$", "no", "two variables multiplied"], ["$x_1^2+x_2\\leq 5$", "no", "a square"], widths=[.3, .2, .44]),
    TOI(2, "$5x_1-7x_2=0$: linear? And $2x_1+\\sqrt{x_2}\\leq 4$?", "The first one: yes. The second one: no, because of the root."),
    STEPS("A little history", ("prune", "1939", "Kantorovich:\nplanning\na factory"), ("rose", "1947", "Dantzig:\n**the simplex**"), ("menthe", "1947", "von Neumann:\n**duality**"), ("soleil", "1975", "Nobel Prize\nin economics"), note="“program” means “plan”, not “code”."),
    # ---- 3
    PART(3, "Modeling", "four examples, four steps"),
    CARDS("And today, in e-commerce?", ("prune", "faTruck", "Delivery", "which depot serves\nwhich city"), ("rose", "faServer", "Website", "renting the\ncheapest servers"), ("menthe", "faBullhorn", "Advertising", "sharing\na budget"), ("soleil", "faWarehouse", "Stock", "filling the warehouse\nwith the right products"), ("corail", "faBox", "Packing", "the packs that\nearn the most"), ("prune", "faHeadset", "Customer service", "placing the agents\nat the right hours")),
    TAB("Which sign?", ["In the text", "Sign", "Example"], ["“at most”, “we have”", "$\\leq$", "we have 18 hours"], ["“at least”, “we need”", "$\\geq$", "we need 4 cores"], ["“exactly”, “in total”", "$=$", "deliver exactly 15 parcels"], widths=[.42, .14, .38]),
    TAB("Example: the servers of the shop", ["", "Small machine", "Big machine", "We need"], ["Cores", "1", "1", "at least 4"], ["Memory (GB)", "1", "3", "at least 6"], ["Price (thousand DA)", "2", "3", "the lowest"]),
    SOL("The servers: the solution", "$x_1$ = small machines, $x_2$ = big machines.", (r"\min W", "=2x_1+3x_2", "the total price"), (r"x_1+x_2", r"\geq 4", "the cores"), (r"x_1+3x_2", r"\geq 6", "the memory"), (r"x_1,\ x_2", r"\geq 0", "the signs"), note="**minimum** and “at least” often go together."),
    MAP("The servers, in short", "The\nservers", ("Variables", "$x_1$: small\n$x_2$: big", "prune"), ("Objective", "$\\min 2x_1+3x_2$", "rose"), ("Constraints", "at least 4 cores,\nat least 6 GB", "soleil"), ("Signs", "$x_1\\geq 0$, $x_2\\geq 0$", "menthe")),
    TOI(3, ["Ad budget: 100. Instagram ($x_1$): 5 visitors for 1, at most 60.", "Facebook ($x_2$): 3 visitors for 1, at least 20."], "$\\max 5x_1+3x_2$ with $x_1+x_2\\leq 100$, $x_1\\leq 60$, $x_2\\geq 20$, $x_1\\geq 0$."),
    TAB("Example: delivering parcels", ["Price of a parcel", "Oran", "Constantine", "Béjaïa", "Parcels"], ["Algiers", "4", "5", "3", "30"], ["Sétif", "7", "2", "2", "20"], ["Demand", "15", "20", "15", "50"]),
    DEF("The parcels: one variable per path", "2 depots and 3 cities: $2\\times 3=6$ variables $x_{ij}$.", [r"\min\ 4x_{11}+5x_{12}+3x_{13}+7x_{21}+2x_{22}+2x_{23}", r"x_{11}+x_{12}+x_{13}=30,\quad x_{21}+x_{22}+x_{23}=20", r"x_{11}+x_{21}=15,\quad x_{12}+x_{22}=20,\quad x_{13}+x_{23}=15"], "$x_{12}$: parcels from depot 1 (Algiers) to city 2 (Constantine). One row = one depot, one column = one city."),
    SOL("A division that becomes linear", "Sorting 100 photos. Human: 2 errors. AI: 10. At most 5 on average.", (r"\frac{2x_1+10x_2}{x_1+x_2}", r"\leq 5", "the average: not linear"), (r"2x_1+10x_2", r"\leq 5(x_1+x_2)", "I multiply by $x_1+x_2$, positive"), (r"2x_1+10x_2", r"\leq 5x_1+5x_2", "I expand"), (r"-3x_1+5x_2", r"\leq 0", "I move to the left: linear!")),
    TOI(4, ["$x_1$ new products and $x_2$ used ones.", "New ones are at least 40 % of the sale. Write the constraint."], "$x_1\\geq 0.4(x_1+x_2)$, so $60x_1-40x_2\\geq 0$, so $3x_1-2x_2\\geq 0$."),
    MAP("Remember", "A linear\nprogram", ("Variables", "with their unit", "prune"), ("Objective", "max or min", "rose"), ("Constraints", "at most, at least,\nequal", "soleil"), ("Signs", "$x_j\\geq 0$", "menthe"), note="next chapter: we **draw** the shop."),
]
