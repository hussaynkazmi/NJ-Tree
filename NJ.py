# --- NEIGHBOR-JOINING TREE FROM DISTANCE MATRIX (with visualization) ---
from Bio.Phylo.TreeConstruction import DistanceTreeConstructor, DistanceMatrix
from Bio import Phylo
import matplotlib.pyplot as plt
import sys
import io

# === Define your distance matrix ===
names = ["A", "B", "C", "D"]
matrix = [
    [0],
    [4, 0],
    [6, 6, 0],
    [8, 8, 11, 0]
]

# Create a DistanceMatrix object
dm = DistanceMatrix(names, matrix)

# Construct NJ tree
constructor = DistanceTreeConstructor()
nj_tree = constructor.nj(dm)

# === Visualize the tree ===
plt.figure(figsize=(8,6))
Phylo.draw(
    nj_tree,
    do_show=False,
    branch_labels=lambda c: f"{c.branch_length:.2f}" if (getattr(c, 'branch_length', None) is not None) else ""
)
plt.title("Neighbor-Joining (Unrooted) Tree", fontsize=14, fontweight='bold')
# Save figure to file (so running non-interactively doesn't hang)
plt.savefig('NJ_tree.png', bbox_inches='tight', dpi=200)
plt.show()

# === Print the tree ===
print("\nNeighbor-Joining Tree (Newick format):")
# Print Newick to stdout and save to file
buf = io.StringIO()
Phylo.write(nj_tree, buf, "newick")
newick = buf.getvalue().strip()
print(newick)
with open('NJ_tree.newick', 'w') as fh:
    fh.write(newick + "\n")
