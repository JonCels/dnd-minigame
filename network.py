import networkx as nx
import matplotlib.pyplot as plt
import random

# --- Setup ---
n = 27
nodes = list(range(n))
values = [
    'Abjuration', 'Abjuration', 'Abjuration',
    'Conjuration', 'Conjuration', 'Conjuration',
    'Divination', 'Divination', 'Divination',
    'Enchantment', 'Enchantment', 'Enchantment',
    'Evocation', 'Evocation', 'Evocation',
    'Illusion', 'Illusion', 'Illusion',
    'Necromancy', 'Necromancy', 'Necromancy',
    'Transmutation', 'Transmutation', 'Transmutation',
    'Wildcard', 'Wildcard', 'Wildcard'
]

# --- Create directed graph with 2 in / 2 out per node ---
out_deg = [2] * n
in_deg = [2] * n

# Generate multigraph
G_multi = nx.directed_configuration_model(in_deg, out_deg, create_using=nx.DiGraph)

# Convert to simple DiGraph (remove parallel edges/self-loops)
G = nx.DiGraph()
G.add_edges_from(G_multi.edges())
G.remove_edges_from(nx.selfloop_edges(G))

# Make sure all nodes are included, even if isolated
G.add_nodes_from(range(n))

# Add node attributes (values)
for i, v in enumerate(values):
    G.nodes[i]['value'] = v

# --- Visualization settings ---
value_colors = {
    'Abjuration': '#FF6666',
    'Conjuration': '#FFCC66',
    'Divination': '#FFFF66',
    'Enchantment': '#99FF66',
    'Evocation': '#66FFFF',
    'Illusion': '#6699FF',
    'Necromancy': '#000000',
    'Transmutation': '#FF99CC',
    'Wildcard': '#CCCCCC'
}

node_colors = [value_colors[G.nodes[n]['value']] for n in G.nodes]

# --- Draw ---
plt.figure(figsize=(10, 10))
pos = nx.spring_layout(G, seed=42)  # reproducible layout

nx.draw_networkx_nodes(G, pos, node_color=node_colors, node_size=700, alpha=0.9)
labels = {n: f"{n}\n{G.nodes[n].get('value', '')}" for n in G.nodes}
nx.draw_networkx_labels(G, pos, labels=labels, font_size=6)
nx.draw_networkx_edges(G, pos, arrows=True, arrowstyle='-|>', arrowsize=15, alpha=0.6)

plt.title("Directed Graph (27 nodes, 2 in/out per node)")
plt.axis('off')
plt.tight_layout()
plt.show()

# --- Sanity check ---
print("Degree check (target: 2 in, 2 out):")
for node in G.nodes():
    print(f"Node {node:2}: in={G.in_degree(node)}, out={G.out_degree(node)}, value={G.nodes[node]['value']}")

# --- Save to txt files ---
with open("nodes.txt", "w") as f:
    for n in G.nodes():
        f.write(f"{n} {G.nodes[n]['value']}\n")

with open("edges.txt", "w") as f:
    for u, v in G.edges():
        f.write(f"{u} {v}\n")

print("✅ Nodes and edges saved as 'nodes.txt' and 'edges.txt'")