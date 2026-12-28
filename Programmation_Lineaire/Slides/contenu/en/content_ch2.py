"""Chapter 2: geometry."""
from fractions import Fraction as F
from figures import BOUT, SERV
from kit import *

TITLE = "Geometry of linear programming"
SUB = "Drawing the problem to see the solution"
GOALS = [T("compute a rank and solve a system;"), T("recognize a convex set, a polyhedron, an extreme point;"), T("solve a problem with two variables with a drawing.")]
NB = ["printing", "packing", "ink"]
D = (F(3), F(12))
SLIDES = [
    BD("Why draw?",
       "There are **too many choices**.\nWe cannot try them all.", G(P(f="triste", c="menthe"), TERM(10, "(0,0) (1,0)", "(1,1) (2,5)"), R("I test everything?\nIt never ends!")),
       "A **drawing** shows\nthat only the corners count.", G(P(c="menthe"), TERM(10, "5 corners", "the best: D"), S("Five tests,\nand it is finished!")),
       note="the best choice is on a **corner** of the drawing.", decor="classe"),
    PART(1, "A little calculation", "vectors, rank, systems"),
    PONT("Lesson 1: the vector", ["float u[2] = {[c:2], [c:1]};", "float v[2] = {[m:1], [m:2]};"], [r"u=({\color{corail}2,1})", r"v=({\color{menthe!70!black}1,2})"], "an array of numbers, in an order: it is a **vector**.", "I know: C", "In mathematics"),
    SOL("Lesson 1: linear combination", "Compute $3u+v$ with $u=(2,1)$ and $v=(1,2)$.", ("3u", r"=(3\cdot 2,\ 3\cdot 1)=(6,3)", "each cell times 3"), ("3u+v", "=(6+1,\\ 3+2)=(7,5)", "cell by cell"), note="vectors multiplied by numbers, then added."),
    FIG("Lesson 1: the same calculation, drawn", "combinaison", "three steps $u$, then one step $v$: I arrive at $(7,5)$."),
    TOI(1, "Compute $2u-v$.", "$(4,2)-(1,2)=(3,0)$"),
    DEF("Lesson 2: independent vectors", "Vectors are **independent** if we cannot make any of them with the others.", r"\alpha_1u_1+\dots+\alpha_ku_k=0\ \Rightarrow\ \alpha_1=\dots=\alpha_k=0", "$(2,1)$ and $(6,3)$ are **dependent**: the second one is 3 times the first one."),
    TXT("Lesson 2: the basis", "A **basis** of $\\R^m$: $m$ independent vectors.", "Every vector is then written with them, in only one way.", "Remember this word: the simplex changes the basis at each step.", pic=VIG("menthe", "(1,0) (0,1)", "a basis", "Independent,\nin the plane.")),
    DEF("Lesson 3: the rank", "The **rank** counts the really useful rows of a matrix.", r"\operatorname{rank}(A)=\text{maximum number of independent rows}", "To find it: make zeros (Gauss method), then count the nonzero rows."),
    STEPS("Lesson 3: the Gauss method", ("prune", "I look", "the first number\nof row 1"), ("rose", "I erase", "I make 0s\nbelow it"), ("soleil", "I move on", "row 2,\nI start again"), ("menthe", "I count", "the nonzero\nrows"), note="how much to subtract? The number to erase, divided by the pivot."),
    SOL("Lesson 3: an example", r"$A=\left(\begin{smallmatrix}1&1&2\\2&3&5\\1&2&3\end{smallmatrix}\right)$: what is its rank?", ("L_2-2L_1", "=(2-2,\\ 3-2,\\ 5-4)=(0,1,1)", "a 0 under the first 1"), ("L_3-L_1", "=(1-1,\\ 2-1,\\ 3-2)=(0,1,1)", "the same"), ("L_3'-L_2'", "=(0,\\ 1-1,\\ 1-1)=(0,0,0)", "a useless row"), (r"\operatorname{rank}(A)", "=2", "2 rows are left")),
    TOI(3, r"What is the rank of $\left(\begin{smallmatrix}1&2\\3&6\end{smallmatrix}\right)$?", "$L_2-3L_1=(0,0)$: the rank is 1."),
    SOL("Lesson 4: solving a system", "6 parcels of 1 kg or 3 kg, 12 kg in total: $x_1+x_2=6$ and $x_1+3x_2=12$", ("(x_1+3x_2)-(x_1+x_2)", "=12-6", "row 2 minus row 1"), ("2x_2", "=6", "$x_1$ disappears"), ("x_2", "=3", "I divide by 2"), ("x_1", "=6-3=3", "I substitute in row 1"), note="I check: $3+3\\cdot 3=12$."),
    TAB("Lesson 4: how many solutions?", ["If...", "then", "Example with $x_1+x_2=6$"], ["rank $A$ smaller than rank $(A|b)$", "none", "and $2x_1+2x_2=20$"], ["both ranks are $n$", "only one", "and $x_1+3x_2=12$"], ["equal ranks, smaller than $n$", "infinitely many", "and $2x_1+2x_2=12$"], widths=[.42, .18, .34]),
    SOL("Lesson 5: too many unknowns?", "$x_1+x_2+x_3=6$ and $x_1+3x_2+x_4=12$: 4 unknowns, 2 equations.", ("x_1=x_2=0", r"\ \Rightarrow\ x_3=6,\ x_4=12", "two variables at zero"), ("x_3=x_4=0", r"\ \Rightarrow\ x_1=3,\ x_2=3", "two others at zero"), note="a **basic solution**: the other variables are zero."),
    # ---- 2
    PART(2, "The shapes", "half-plane, convex set, polyhedron, corner"),
    FIG("Lesson 6: a constraint cuts the sheet", "droite", "I test $(0,0)$: $0\\leq 18$ is true, so I keep its side."),
    TAB("Lesson 6: the words", ["Word", "Formula", "On a sheet"], ["Hyperplane", "$a_1x_1+\\dots+a_nx_n=\\beta$", "a line"], ["Half-space", "$a_1x_1+\\dots+a_nx_n\\leq\\beta$", "one side of the line"], widths=[.24, .42, .28]),
    TOI(6, "Does the point $(4,5)$ satisfy $2x_1+3x_2\\leq 20$?", "$8+15=23$, bigger than 20: no."),
    DEF("Lesson 7: the segment", "Between $B$ and $A$, each point is a **mix** of the two.", r"x=\lambda A+(1-\lambda)B,\qquad 0\leq\lambda\leq 1", "$\\lambda=0$: I am at $B$. $\\lambda=1$: I am at $A$. $\\lambda=\\frac12$: in the middle."),
    FIG("Lesson 7: an example", "segment", "$\\lambda=\\frac14$: I am at one quarter of the way, at $(3,3)$.", 52),
    FIG("Lesson 7: convex or not?", "convexes", "**convex**: every segment between two points stays inside.", 42),
    TOI(7, "Is a ring convex? And a solid ball?", "The ring: no, a segment crosses the hole. The ball: yes."),
    TXT("Lesson 8: the polyhedron", "Each constraint keeps one side: a half-space, convex.", "We keep the common part: it is convex too.", "A **polyhedron** = the common part of a finite number of half-spaces.", pic=VIG("menthe", "3 limits", "5 corners", "The green zone\nof the shop!")),
    FIG("Lesson 8: the simplex, the simplest shape", "simplexes", "$n+1$ corners in dimension $n$. The simplex **algorithm** is something else!", 36),
    FIG("Lesson 9: the extreme point", "extremes", "a **corner**: never inside a segment of the set.", 42),
    # ---- 3
    PART(3, "Solving with a drawing", "the shop, click by click"),
    MAP("The plan of the method", "Solving with\na drawing", ("Draw", "one constraint:\none line, 2 points", "prune"), ("Keep", "the right side:\nI test $(0,0)$", "rose"), ("Compute", "the corners:\n2 lines, 2 equations", "soleil"), ("Compare", "$Z$ at each corner", "menthe")),
    GRAPHE("Drawing the shop", BOUT, NB, 16, 18,
           (1, {}, "$2x_1+x_2=18$ goes through $(0,18)$ and $(9,0)$. I keep the side of $(0,0)$."),
           (2, {}, "I add packing: $2x_1+3x_2\\leq 42$. The zone becomes smaller."),
           (3, {}, "I add ink: $3x_1+x_2\\leq 24$. The green zone: **all the possible plans**."),
           (3, dict(points=True), "The corners: where two lines cross, and in the green zone. There are **5** of them.")),
    TAB("Which corner, which lines?", ["Corner", "It is where these cross", "Two equalities"], ["$(8,0)$", "the bottom axis and ink", "$x_2=0$, $3x_1+x_2=24$"], ["$(6,6)$", "ink and printing", "$3x_1+x_2=24$, $2x_1+x_2=18$"], ["$(3,12)$", "printing and packing", "$2x_1+x_2=18$, $2x_1+3x_2=42$"], ["$(0,14)$", "the left axis and packing", "$x_1=0$, $2x_1+3x_2=42$"], widths=[.14, .4, .4]),
    SOL("The corners on the axes", "On an axis, one variable is 0. Only one unknown is left.", ("x_2=0", r":\ 3x_1=24", "ink, on the bottom axis"), ("x_1", r"=24\div 3=8", "the corner $(8,0)$"), ("x_1=0", r":\ 3x_2=42", "packing, on the left axis"), ("x_2", r"=42\div 3=14", "the corner $(0,14)$")),
    SOL("The corner $(6,6)$", "Ink and printing: $3x_1+x_2=24$ and $2x_1+x_2=18$", ("(3x_1+x_2)-(2x_1+x_2)", "=24-18", "$x_2$ disappears"), ("x_1", "=6", "I compute"), ("x_2", r"=18-2\cdot 6=6", "I substitute in printing")),
    SOL("Computing a corner", "Printing and packing: $2x_1+x_2=18$ and $2x_1+3x_2=42$", ("(2x_1+3x_2)-(2x_1+x_2)", "=42-18", "$x_1$ disappears"), ("2x_2", "=24", "I compute"), ("x_2", "=12", "I divide by 2"), ("x_1", r"=\frac{18-12}{2}=3", "I substitute in the first one"), note="this corner is $D=(3,12)$."),
    GRAPHE("Pushing the gain line", BOUT, NB, 16, 18,
           (3, dict(z=(3, 2), niveaux=[(12, "rose")]), "All the points of the pink line earn 12."),
           (3, dict(z=(3, 2), niveaux=[(12, "rose"), (24, "rose")]), "Gain 24: a **parallel** line, higher."),
           (3, dict(z=(3, 2), niveaux=[(12, "rose"), (24, "rose"), (33, "soleil")], points=True, best=D), "Gain 33: the line touches one last point, the corner $(3,12)$. **This is the maximum.**")),
    DEF("The big result", "If a problem has an optimal solution and a corner, then...", r"\text{at least one \textbf{corner} is optimal}", "We only have to try the corners!"),
    TAB("Trying the corners", ["Corner", "$Z=3x_1+2x_2$", "Gain"], ["$(8,0)$", "$24+0$", "24"], ["$(6,6)$", "$18+12$", "30"], ["$(3,12)$", "$9+24$", "**33**"], ["$(0,14)$", "$0+28$", "28"], widths=[.25, .4, .25]),
    SOL("A minimum: the corners of the servers", "“At least”: $x_1+x_2\\geq 4$ and $x_1+3x_2\\geq 6$. I keep the top.", ("x_1=0", r":\ x_2\geq 4,\ x_2\geq 2", "the strongest is 4: $(0,4)$"), ("x_2=0", r":\ x_1\geq 4,\ x_1\geq 6", "the strongest is 6: $(6,0)$"), ("2x_2", r"=6-4=2\ \Rightarrow\ x_2=1", "crossing: row 2 minus row 1"), ("x_1", "=4-1=3", "the corner $(3,1)$")),
    GRAPHE("A minimum: the servers", SERV, ["cores", "memory"], 8, 6,
           (2, dict(pas=(1, 1), points=True), "$\\geq$ constraints: we keep the upper side. Corners: $(0,4)$, $(3,1)$, $(6,0)$."),
           (2, dict(pas=(1, 1), points=True, z=(2, 3), obj="W", niveaux=[(15, "rose")]), "We push the line $2x_1+3x_2$ **down**."),
           (2, dict(pas=(1, 1), points=True, z=(2, 3), obj="W", niveaux=[(15, "rose"), (9, "soleil")], best=(F(3), F(1))), "The last point: $(3,1)$, for 9 thousand DA.")),
    # ---- 4
    PART(4, "The four cases", "one, infinitely many, without end, none"),
    CARDS("Four possible answers", ("menthe", "faMapMarker", "One solution", "only one corner\nwins"), ("prune", "faGripLines", "Infinitely many", "a whole edge\nwins"), ("soleil", "faArrowUp", "Without end", "$Z$ always\ngrows"), ("corail", "faBan", "None", "the limits\ncontradict each other")),
    FIG("Infinitely many solutions", "plusieurs", "two products with the same gain: the line is **parallel** to an edge."),
    FIG("Without end: unbounded", "infini", "digital products, no stock. Often, we **forgot a constraint**."),
    FIG("No solution", "vide", "a 2-ton truck, a 3-ton order: impossible."),
    TOI(10, "E-books ($x_1$, no stock) and books ($x_2\\leq 3$). $\\max Z=x_1$: which case?", "Nothing limits $x_1$: unbounded, no optimal solution."),
    MAP("Remember", "The region\nof an LP", ("Convex", "a segment stays inside", "prune"), ("Polyhedron", "common part\nof half-spaces", "menthe"), ("Corners", "a corner is optimal,\nif there is an optimum", "soleil"), note="with 50 variables, no drawing: we need the **simplex**."),
]
