import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import io
import random
import json
from networkx.algorithms import isomorphism
from networkx.algorithms.approximation import traveling_salesman_problem
import os
import base64

# Attempt to read theory from .docx files (if python-docx is installed)
try:
    from docx import Document
    DOCX_AVAILABLE = True
except Exception:
    DOCX_AVAILABLE = False

st.set_page_config(
    page_title="Graph Theory Lab",
    page_icon="🔷",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Inter:wght@300;400;600;700&display=swap');

html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
.main { background-color: #0d0f1a; }

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #111320 0%, #0d0f1a 100%);
    border-right: 1px solid #1e2340;
}

.hero-banner {
    background: linear-gradient(135deg, #0f1535 0%, #1a1040 50%, #0f2535 100%);
    border: 1px solid #2a3060;
    border-radius: 16px;
    padding: 2rem 2.5rem;
    margin-bottom: 1.5rem;
    position: relative;
    overflow: hidden;
}
.hero-banner::before {
    content: '';
    position: absolute;
    top: -50%; left: -50%;
    width: 200%; height: 200%;
    background: radial-gradient(ellipse at 30% 50%, rgba(100,80,255,0.08) 0%, transparent 60%),
                radial-gradient(ellipse at 70% 50%, rgba(0,200,255,0.06) 0%, transparent 60%);
    pointer-events: none;
}
.hero-title {
    font-family: 'Space Mono', monospace;
    font-size: 2.2rem; font-weight: 700;
    background: linear-gradient(90deg, #a78bfa, #38bdf8, #34d399);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;
    margin: 0 0 0.4rem 0; letter-spacing: -1px;
}
.hero-header-row {
    display: flex;
    align-items: center;
    gap: 1rem;
}
.hero-logo {
    width: 90px;
    height: 90px;
    object-fit: contain;
    border-radius: 14px;
    background: rgba(255,255,255,0.04);
    padding: 0.25rem;
}
.hero-sub { color: #8892b0; font-size: 1rem; font-weight: 300; margin: 0; letter-spacing: 0.05em; }

.exp-number {
    font-family: 'Space Mono', monospace; font-size: 0.75rem;
    color: #6366f1; letter-spacing: 0.15em; text-transform: uppercase;
}
.exp-title { font-size: 1.4rem; font-weight: 700; color: #e2e8f0; margin: 0.15rem 0; }
.exp-date { color: #4a5278; font-size: 0.8rem; font-family: 'Space Mono', monospace; }

.theory-box {
    background: linear-gradient(135deg, #0f1535 0%, #111830 100%);
    border-left: 3px solid #6366f1;
    border-radius: 0 10px 10px 0;
    padding: 1.2rem 1.5rem;
    margin: 1rem 0 1.5rem 0;
    color: #c8d3e8; font-size: 0.93rem; line-height: 1.7;
}
.theory-box h4 {
    color: #a78bfa; font-family: 'Space Mono', monospace;
    font-size: 0.8rem; text-transform: uppercase; letter-spacing: 0.12em;
    margin: 0 0 0.7rem 0;
}

.output-box {
    background: #080b15; border: 1px solid #1a2040; border-radius: 10px;
    padding: 1rem 1.4rem; font-family: 'Space Mono', monospace;
    font-size: 0.82rem; color: #4ade80; line-height: 1.8;
    white-space: pre-wrap; margin-top: 0.5rem;
}

.conclusion-box {
    background: linear-gradient(135deg, #0a1a0f, #0d1a1a);
    border: 1px solid #1a4030; border-left: 3px solid #34d399;
    border-radius: 0 10px 10px 0;
    padding: 1.2rem 1.5rem; margin-top: 1.5rem;
    color: #a7f3d0; font-size: 0.92rem; line-height: 1.7;
}
.conclusion-box h4 {
    color: #34d399; font-family: 'Space Mono', monospace;
    font-size: 0.8rem; text-transform: uppercase; letter-spacing: 0.12em;
    margin: 0 0 0.7rem 0;
}

.badge {
    display: inline-block;
    background: rgba(99,102,241,0.15); border: 1px solid #4f46e5;
    color: #a78bfa; border-radius: 20px;
    padding: 0.18rem 0.75rem; font-size: 0.75rem;
    font-family: 'Space Mono', monospace;
    margin-right: 0.4rem; margin-bottom: 0.4rem;
}

.stButton > button {
    background: linear-gradient(135deg, #4f46e5, #7c3aed) !important;
    color: white !important; border: none !important;
    border-radius: 8px !important; padding: 0.55rem 2rem !important;
    font-family: 'Space Mono', monospace !important;
    font-size: 0.9rem !important; font-weight: 700 !important;
    letter-spacing: 0.05em !important;
}
.stButton > button:hover {
    background: linear-gradient(135deg, #6366f1, #8b5cf6) !important;
    box-shadow: 0 4px 20px rgba(99,102,241,0.5) !important;
}

div[data-testid="stMetricValue"] {
    font-family: 'Space Mono', monospace; color: #a78bfa !important;
}

.section-label {
    font-family: 'Space Mono', monospace; font-size: 0.72rem;
    color: #4a5278; text-transform: uppercase; letter-spacing: 0.12em;
    margin-bottom: 0.4rem; margin-top: 1rem;
}
</style>
""", unsafe_allow_html=True)

# ─── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="text-align:center; padding:1rem 0 1.5rem 0;">
        <div style="font-family:'Space Mono',monospace; font-size:1.4rem; font-weight:700;
                    background:linear-gradient(90deg,#a78bfa,#38bdf8);
                    -webkit-background-clip:text; -webkit-text-fill-color:transparent; background-clip:text;">
            GT LAB
        </div>
        <div style="color:#4a5278; font-size:0.75rem; letter-spacing:0.15em; margin-top:2px;">GRAPH THEORY</div>
    </div>
    """, unsafe_allow_html=True)

    experiments = {
        "🔷  Exp 1  —  Graph Types":          "exp1",
        "🔗  Exp 2  —  Isomorphism":           "exp2",
        "🧩  Exp 3  —  Subgraphs":             "exp3",
        "📋  Exp 4  —  Degree Sequence":       "exp4",
        "📐  Exp 5  —  Line Graph":            "exp5",
        "🌲  Exp 6  —  Min Spanning Tree":     "exp6",
        "🗺️  Exp 7  —  Dijkstra SSSP":         "exp7",
        "🔄  Exp 8  —  Walk / Trail / Path":   "exp8",
        "⭕  Exp 9  —  Eulerian Graph":         "exp9",
        "🏁  Exp 10 —  Hamiltonian Graph":     "exp10",
        "🎨  Exp 11 —  Graph Coloring":        "exp11",
    }

    selected_label = st.radio("Select Experiment", list(experiments.keys()), label_visibility="collapsed")
    selected = experiments[selected_label]

    st.markdown("<hr style='border-color:#1e2340; margin:1.5rem 0;'>", unsafe_allow_html=True)
    st.markdown("<div style='color:#4a5278; font-size:0.72rem; letter-spacing:0.1em; text-align:center;'>BUILT WITH NETWORKX + STREAMLIT</div>", unsafe_allow_html=True)

# ─── Helpers ───────────────────────────────────────────────────────────────────
def render_fig(fig):
    fig.patch.set_facecolor('#0d0f1a')
    for ax in fig.get_axes():
        ax.set_facecolor('#111320')
        ax.tick_params(colors='#8892b0')
        for spine in ax.spines.values():
            spine.set_edgecolor('#1e2340')
    buf = io.BytesIO()
    fig.savefig(buf, format='png', dpi=130, bbox_inches='tight', facecolor='#0d0f1a', edgecolor='none')
    buf.seek(0)
    plt.close(fig)
    return buf

NC = ['#6366f1','#38bdf8','#34d399','#f472b6','#fbbf24','#a78bfa','#fb923c','#4ade80']

# ─── Experiment metadata ───────────────────────────────────────────────────────
META = {
    "exp1":  {"num":"01","title":"Types of Graphs","date":"3 Feb 2026",
              "badges":["Null Graph","Complete","Path","Bipartite","Cycle","Wheel"],
              "theory":"\nWhat is a Graph?\nA graph is a mathematical structure used to represent relationships between different objects. In graph theory, a graph is denoted as ( G = (V, E) ), where \"V\" represents a set of vertices (also called nodes) and \"E\" represents a set of edges that connect pairs of vertices. Graphs are widely used in computer science, data structures, networking, social network analysis, transport",
              "aim":"Aim: To implement basic graph such as null graph, complete graph, cycle graph, path graph, complete bipartite graph and wheel graph.",
              "conclusion":"implemented basic graph such as complete graph, cycle graph, path graph and complete bipartite graph."},
    "exp2":  {"num":"02","title":"Graph Isomorphism","date":"10 Feb 2026",
              "badges":["Isomorphism","VF2 Algorithm","Bijection","Degree Sequence"],
              "theory":"\nProperties of Isomorphic Graphs\n1. Equal number of vertices\nFor two graphs to be isomorphic, both must contain the same number of vertices. This is because a one-to-one correspondence must be created between the vertices of the two graphs. If one graph has more vertices than the other, such a mapping cannot exist, and therefore the graphs cannot be isomorphic.\n\n2. Equal number of edges\nIsomorphic",
              "aim":"Aim: To implement graph isomorphism verification inorder to compare structural equivalence between the graphs.",
              "conclusion":"Implemented graph isomorphism verification in order to compare graph structural equivalence between two graphs."},
    "exp3":  {"num":"03","title":"Subgraphs","date":"17 Feb 2026",
              "badges":["Spanning Subgraph","Induced Subgraph","Edge-Induced"],
              "theory":"\nSubgraph\nA subgraph is a graph that is formed from another graph by selecting some of its vertices and edges. If G = (V, E) is a graph, then a graph H = (V₁, E₁) is called a subgraph of G if V₁ ⊆ V and E₁ ⊆ E. This means the vertices and edges of the subgraph must come from the original graph. A subgraph cannot contain any new vertices or edges that are not present in the main graph.Subgraphs are",
              "aim":"Aim: To implement generations of various subgraphs such as induced subgraph, spanning subgraph and edge deleted subgraph.",
              "conclusion":"Implemented generation of various subgraphs such as induced subgraphs, spanning subgraphs and edge-deleted subgraphs"},
    "exp4":  {"num":"04","title":"Degree Sequence & Graph Construction","date":"23 Feb 2026",
              "badges":["Degree Sequence","Erdős–Gallai","Graph Realization"],
              "theory":"\nTo build a graph from a given degree sequence, vertices are first assigned according to the sequence and edges are added so that each vertex achieves the required degree. One common technique used for this purpose is the Havel–Hakimi method. In this approach, the sequence is first arranged in decreasing order. The vertex with the largest degree is then connected to the next set of vertices equal ",
              "aim":"Aim: To implement construction of a graph for  a given degree sequence, verifying the sequence is graphical.",
              "conclusion":"Implemented construction of a graph for a given degree sequence in order to realize there is a graphical sequence using Havel-Hakimi algorithm. "},
    "exp5":  {"num":"05","title":"Line Graph Construction","date":"10 Mar 2026",
              "badges":["Line Graph","Whitney's Theorem","Edge Adjacency"],
              "theory":"Let G=(V,E) be a simple graph, where V is the set of vertices and E is the set of edges. The line graph of G, denoted by L(G), is a graph formed from G in such a way that each edge of GGG becomes a vertex in L(G).\n\nIn the line graph L(G), two vertices are connected if their corresponding edges in the original graph G share a common vertex. In simple words, if two edges in G are touching or inciden",
              "aim":"Aim:  Convert  the original graph into its line graph, where each edge of the original graph becomes the vertex in the new graph, and adjacency is defined by shared endpoints in the original graph.",
              "conclusion":"implemented conversion of a given graph into a line graph where each vertex represents an edge of the original graph, and adjacency reflects shared endpoints. "},
    "exp6":  {"num":"06","title":"Minimum Spanning Tree (Kruskal's)","date":"24 Mar 2026",
              "badges":["MST","Kruskal's Algorithm","Greedy","Union-Find"],
              "theory":"A Minimum Spanning Tree (MST) of a connected, undirected, weighted graph is a tree that connects all the vertices of the graph with the minimum possible total edge weight and without forming any cycles. A spanning tree of a graph with nnn vertices always contains n−1n-1n−1 edges.\nKruskal's Algorithm is a greedy algorithm used to find the MST of a graph. It works by selecting edges in increasing or",
              "aim":"Aim:   To implement Krushval's algorith to generate MST,ensuring all vertices  are connected with minimum possible total edge weight and within cycles.",
              "conclusion":" implemented finding the minimum spanning tree for a given graph using Kruskal's algorithm, ensuring all vertices are connected with the minimum possible total edge weight and without forming cycles."},
    "exp7":  {"num":"07","title":"Dijkstra's Shortest Path (SSSP)","date":"31 Mar 2026",
              "badges":["Dijkstra","SSSP","Priority Queue","Non-negative Weights"],
              "theory":"\nA Shortest Path in a connected, weighted graph is a path between two vertices such that the sum of the edge weights is minimum. It does not necessarily include all vertices, unlike a spanning tree. The goal is to find the minimum distance from a source vertex to all other vertices in the graph. Dijkstra's Algorithm is a greedy algorithm used to find the shortest path from a source vertex to all o",
              "aim":"Aim: To implement shortest path algorithm in order to compute the shortest path between vertices in a weighted graph",
              "conclusion":" implemented shortest path algorithm in order to compute shortest path from the source vertex to all the vertices in a weighted graph."},
    "exp8":  {"num":"08","title":"Walk, Trail & Path","date":"7 April 2026",
              "badges":["Closed Walk","Closed Trail","Closed Path","Traversal"],
              "theory":"\nA walk in G is defined as a finite alternating sequence of vertices and edges of the form\nW = v₀, e₁, v₁, e₂, v₂, …, eₖ, vₖ,\nwhere each edge eᵢ = (vᵢ₋₁, vᵢ) ∈ E for i = 1, 2, …, k. The integer k is called the length of the walk, which represents the number of edges in the sequence. In a walk, both vertices and edges may be repeated any number of times. Walks are the most general type of traversal",
              "aim":"Aim: To implement the generation of closed walks, trails and path in a connected graph",
              "conclusion":"implemented generation of closed walks, trails and paths in a connected graph. "},
    "exp9":  {"num":"09","title":"Eulerian Graph","date":"28 April 2026",
              "badges":["Eulerian Circuit","Eulerian Trail","Hierholzer's Algorithm"],
              "theory":"\nLet G = (V, E) be a finite, connected, undirected graph, where V is the set of vertices and E is the set of edges.\nAn Eulerian circuit in G is defined as a closed trail represented by the sequence:\nv₀, e₁, v₁, e₂, v₂, …, eₘ, vₘ\nsuch that the following conditions are satisfied:\nv₀ = vₘ, which means the circuit starts and ends at the same vertex, forming a closed loop.\n\nFor each i = 1, 2, …, m, the",
              "aim":"Aim: To implement Algorithm that check existence on a Eulerian circuit and constructs a circuit that transverses every edge of the graph exactly once  ",
              "conclusion":" implemented an algorithm that checks for the existence of an Eulerian circuit and construct a circuit that traverses every edge of the graph exactly once"},
    "exp10": {"num":"10","title":"Hamiltonian Graph","date":"05 May 2026",
              "badges":["Hamiltonian Cycle","TSP Approximation","NP-Complete","Dirac's Theorem"],
              "theory":"\nLet G = (V, E) be a finite, connected, undirected graph, where V is the set of vertices and E is the set of edges.\n\nA Hamiltonian circuit in G is defined as a closed cycle represented by the sequence:\nv₀, v₁, v₂, …, vₙ₋₁, vₙ\nsuch that the following conditions are satisfied:\n1. v₀ = vₙ, which means the circuit starts and ends at the same vertex, forming a closed loop.\n2. For each i = 1, 2, …, n, t",
              "aim":"Aim: To implement a method that determines whether a graph contains a Hamiltonian Circuit that is a cycle that visits every vertex exactly once except the  starting vertex.",
              "conclusion":" implemented a method that determines whether a graph contains a Hamiltonian circuit i.e. a cycle that visits every vertex exactly once. "},
    "exp11": {"num":"11","title":"Graph Coloring","date":"12 May 2026",
              "badges":["Chromatic Number","Greedy Coloring","Four Color Theorem","Largest-First"],
              "theory":"Graph coloring is a method of assigning colors to the vertices of a graph such that no two adjacent vertices have the same color.\n\nLet a graph be represented as:\nG = (V, E)\nwhere:\nV = set of vertices\nE = set of edges\nA vertex coloring of a graph is a function: C : V → {1,2,3,...,k}\nsuch that : C(u) ≠ C(v)    ∀ (u,v) ∈ E\nThis means that if two vertices are connected by an edge, then they must be as",
              "aim":"Aim: To implement graph coloring algorithm that assign colour to the vertices such that no two adjacent vertices share the same color with minimum chromatic number.",
              "conclusion":"implemented the greedy graph coloring that assigns colors to the vertices such that no two adjacent vertices share the same color with minimal chromatic number. "},
}

def show_theory_and_aim(exp_id):
    """Display theory and aim from extracted content"""
    m = META[exp_id]
    # Prefer full theory text from a corresponding .docx if available
    theory = m.get('theory', '')
    docx_text = None
    if DOCX_AVAILABLE:
        try:
            doc_map = {
                'exp1': 'gt1.docx','exp2': 'gt2.docx','exp3': 'gt3.docx','exp4': 'gt4.docx',
                'exp5': 'gt5.docx','exp6': 'gt6.docx','exp7': 'gt7.docx','exp8': 'gt8.docx',
                'exp9': 'gt9.docx','exp10':'gt10.docx','exp11':'gt11.docx'
            }
            p = doc_map.get(exp_id)
            if p and os.path.exists(p):
                doc = Document(p)
                parts = [para.text for para in doc.paragraphs if para.text and para.text.strip()]
                if parts:
                    docx_text = "\n\n".join(parts)
        except Exception:
            docx_text = None

    if docx_text:
        theory = docx_text
    aim = m.get('aim', '')
    theory_display = theory.replace('\n', '<br>') if theory else "Theory not available"
    aim_display = aim.replace('\n', '<br>') if aim else "Aim not available"
    st.markdown(f"""<div class="theory-box"><h4>🎯 Aim</h4>{aim_display}<br><br><h4>📖 Theory</h4>{theory_display}</div>""", unsafe_allow_html=True)


def show_logo():
        """Return the GEC logo markup for the header as an <img> tag with a data URI.
        If no local image is found, return an inline SVG string.
        """
        candidates = ['gecLogo.jpeg', 'gec_logo.png', 'gec_logo.jpg', 'gec_logo.webp', 'logo.png', 'gecLogo.png']
        for fn in candidates:
                if os.path.exists(fn):
                        try:
                                with open(fn, 'rb') as f:
                                        data = f.read()
                                b64 = base64.b64encode(data).decode('utf-8')
                                mime = 'jpeg' if fn.lower().endswith(('jpg','jpeg')) else fn.split('.')[-1]
                                data_uri = f'data:image/{mime};base64,{b64}'
                                return f'<img class="hero-logo" src="{data_uri}" alt="GEC Logo" />'
                        except Exception:
                                break

        return '''<svg width="96" height="96" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
            <defs>
                <linearGradient id="g" x1="0" x2="1">
                    <stop offset="0%" stop-color="#6366f1"/>
                    <stop offset="100%" stop-color="#34d399"/>
                </linearGradient>
            </defs>
            <rect rx="18" ry="18" width="100" height="100" fill="#0f1535"/>
            <circle cx="50" cy="40" r="26" fill="url(#g)" opacity="0.95"/>
            <text x="50" y="58" font-family="Space Mono, monospace" font-size="24" fill="#071023" font-weight="700" text-anchor="middle">GEC</text>
        </svg>'''

def show_header(exp_id):
    m = META[exp_id]
    st.markdown(f"""
    <div class="exp-header">
      <div>
        <div class="exp-number">Experiment {m['num']}</div>
        <div class="exp-title">{m['title']}</div>
        <div class="exp-date">📅 Date of Experiment: {m['date']}</div>
      </div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown(" ".join(f'<span class="badge">{b}</span>' for b in m['badges']), unsafe_allow_html=True)

# ─── Load Experiment Codes ───────────────────────────────────────────────────
def load_experiment_codes():
    try:
        with open('experiment_codes.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

EXPERIMENT_CODES = load_experiment_codes()

def show_code_tabs(exp_id):
    """Display code in tabs - with/without NetworkX and sudoku for exp11"""
    codes = EXPERIMENT_CODES.get(exp_id, {})
    
    # Determine tabs based on experiment
    if exp_id == "exp11":
        # Exp11 has three tabs including sudoku
        tab1, tab2, tab3 = st.tabs(["🔧 Using NetworkX", "⚙️ Without NetworkX Built-ins", "🎮 Sudoku Solver"])
        
        with tab1:
            if "with_networkx" in codes:
                st.markdown('<div class="section-label">NetworkX Implementation</div>', unsafe_allow_html=True)
                st.code(codes["with_networkx"], language="python")
            else:
                st.info("Code not available")
        
        with tab2:
            if "without_networkx" in codes:
                st.markdown('<div class="section-label">Manual Implementation</div>', unsafe_allow_html=True)
                st.code(codes["without_networkx"], language="python")
            else:
                st.info("Code not available")
        
        with tab3:
            if "sudoku" in codes:
                st.markdown('<div class="section-label">Sudoku Graph Coloring Solver</div>', unsafe_allow_html=True)
                st.code(codes["sudoku"], language="python")
            else:
                st.info("Code not available")
    else:
        # Other experiments have two tabs
        tab1, tab2 = st.tabs(["🔧 Using NetworkX", "⚙️ Without NetworkX Built-ins"])
        
        with tab1:
            if "with_networkx" in codes:
                st.markdown('<div class="section-label">NetworkX Implementation</div>', unsafe_allow_html=True)
                st.code(codes["with_networkx"], language="python")
            else:
                st.info("Code not available")
        
        with tab2:
            if "without_networkx" in codes:
                st.markdown('<div class="section-label">Manual Implementation</div>', unsafe_allow_html=True)
                st.code(codes["without_networkx"], language="python")
            else:
                st.info("Code not available")

def show_conclusion(exp_id):
    st.markdown(f"""
    <div class="conclusion-box">
        <h4>✅ Conclusion</h4>
        {META[exp_id]['conclusion']}
    </div>
    """, unsafe_allow_html=True)

# try to show gec logo (if present in workspace)
logo_html = show_logo()

st.markdown(f"""
<div class="hero-banner">
    <div class="hero-header-row">
        {logo_html}
        <div class="hero-title">(CMP226) Graph Theory And Combinatorics Lab 🔷</div>
    </div>
</div>
""", unsafe_allow_html=True)

# EXP 1 — Types of Graphs
if selected == "exp1":
    show_header("exp1")
    show_theory_and_aim("exp1")

    show_code_tabs("exp1")

    if st.button("▶  Execute Experiment 1", key="run1"):
        G_null = nx.empty_graph(5)
        G_complete = nx.complete_graph(6)
        G_path = nx.path_graph(5)
        G_bipartite = nx.complete_bipartite_graph(3, 4)
        G_cycle = nx.cycle_graph(8)
        G_wheel = nx.wheel_graph(6)

        graphs = [
            (G_null,      nx.spring_layout(G_null,seed=1),    "Null Graph N₅",     NC[0]),
            (G_complete,  nx.spring_layout(G_complete,seed=2),"Complete Graph K₆",  NC[1]),
            (G_path,      {i:(i,0) for i in range(5)},        "Path Graph P₅",     NC[2]),
            (G_bipartite, nx.bipartite_layout(G_bipartite,nodes=range(3)),"Bipartite K₃,₄",NC[3]),
            (G_cycle,     nx.circular_layout(G_cycle),        "Cycle Graph C₈",    NC[4]),
            (G_wheel,     nx.shell_layout(G_wheel),           "Wheel Graph W₆",    NC[5]),
        ]

        fig, axes = plt.subplots(2, 3, figsize=(14, 8))
        for ax, (G, pos, title, color) in zip(axes.flat, graphs):
            nx.draw(G, pos, ax=ax, with_labels=True, node_color=color,
                    node_size=600, font_color='white', font_size=9, edge_color='#4a5278', width=1.5)
            ax.set_title(title, color='#c8d3e8', fontsize=11, fontweight='bold', pad=10)
        plt.tight_layout()
        st.image(render_fig(fig))

       
        st.markdown(f'<div class="output-box">'
                    f'Null Graph N₅    : 5 nodes, 0 edges\n'
                    f'Complete K₆      : 6 nodes, {nx.number_of_edges(G_complete)} edges\n'
                    f'Path P₅          : 5 nodes, {nx.number_of_edges(G_path)} edges\n'
                    f'Bipartite K₃,₄   : {G_bipartite.number_of_nodes()} nodes, {G_bipartite.number_of_edges()} edges\n'
                    f'Cycle C₈         : 8 nodes, {nx.number_of_edges(G_cycle)} edges\n'
                    f'Wheel W₆         : 6 nodes, {nx.number_of_edges(G_wheel)} edges'
                    f'</div>', unsafe_allow_html=True)
        show_conclusion("exp1")

# ══════════════════════════════════════════════════════════════════════════════
# EXP 2 — Graph Isomorphism
# ══════════════════════════════════════════════════════════════════════════════
elif selected == "exp2":
    show_header("exp2")
    show_theory_and_aim("exp2")

    show_code_tabs("exp2")

    if st.button("▶  Execute Experiment 2", key="run2"):
        G1 = nx.Graph()
        G1.add_edges_from([('A','B'),('B','F'),('B','H'),('F','H'),('H','I'),
                           ('I','C'),('C','A'),('C','G'),('C','D'),('G','D'),
                           ('D','A'),('G','E'),('D','E'),('E','F'),('G','I')])
        pos1 = {'A':(1.18,3.8),'B':(3.7,3.4),'F':(2.6,2),'H':(3,0),'I':(1,0),
                'C':(0,2),'G':(1.01,1.734),'D':(1,2.5),'E':(1.6,2.04)}

        G2 = nx.Graph()
        G2.add_edges_from([(1,2),(2,5),(5,8),(8,9),(1,3),(3,4),(9,7),(7,4),(4,1),
                           (1,6),(2,6),(3,2),(3,5),(7,8),(6,9)])
        pos2 = {1:(2,4),2:(4,4),5:(4.1,3.27),8:(4,1.7),9:(2.7,1.24),
                7:(1.9,1.5),4:(1.4,3.01),3:(2.7,3.6),6:(2.7,2.6)}

        GM = isomorphism.GraphMatcher(G1, G2)
        is_iso = GM.is_isomorphic()

        fig, axes = plt.subplots(1, 2, figsize=(12, 5))
        nx.draw(G1, pos1, ax=axes[0], with_labels=True, node_color=NC[0],
                node_size=900, font_color='white', edge_color='#4a5278', width=1.5)
        axes[0].set_title("Graph 1", color='#c8d3e8', fontsize=13, fontweight='bold')
        nx.draw(G2, pos2, ax=axes[1], with_labels=True, node_color=NC[1],
                node_size=900, font_color='white', edge_color='#4a5278', width=1.5)
        axes[1].set_title("Graph 2", color='#c8d3e8', fontsize=13, fontweight='bold')
        plt.tight_layout()
        st.image(render_fig(fig))

        rc = "#4ade80" if is_iso else "#f87171"
        rt = "✅ ISOMORPHIC" if is_iso else "❌ NOT ISOMORPHIC"
        st.markdown(f'<div class="output-box">Result : <span style="color:{rc};font-weight:bold;">{rt}</span>\n\n'
                    f'Nodes  G1 : {G1.number_of_nodes()}  |  Nodes  G2 : {G2.number_of_nodes()}\n'
                    f'Edges  G1 : {G1.number_of_edges()}  |  Edges  G2 : {G2.number_of_edges()}\n'
                    f'Deg seq G1: {sorted([d for _,d in G1.degree()],reverse=True)}\n'
                    f'Deg seq G2: {sorted([d for _,d in G2.degree()],reverse=True)}</div>', unsafe_allow_html=True)

        if is_iso:
            mapping = GM.mapping
            ms = "\n".join(f"  {k}  →  {v}" for k,v in mapping.items())
            st.markdown(f'<div class="output-box">Bijection Mapping (G1 → G2):\n{ms}</div>', unsafe_allow_html=True)
        show_conclusion("exp2")

# ══════════════════════════════════════════════════════════════════════════════
# EXP 3 — Subgraphs
# ══════════════════════════════════════════════════════════════════════════════
elif selected == "exp3":
    show_header("exp3")
    show_theory_and_aim("exp3")

    show_code_tabs("exp3")

    if st.button("▶  Execute Experiment 3", key="run3"):
        G = nx.Graph()
        G.add_nodes_from(range(1,9))
        G.add_edges_from([(1,6),(1,5),(1,4),(2,7),(2,6),(2,5),(3,8),(3,7),(3,6),
                          (4,8),(4,7),(5,8),(1,2),(2,3),(3,4),(4,5),(5,6),(6,7),(7,8),(8,1)])
        pos = {1:(0,0),2:(1,0),3:(1.5,0.5),8:(-0.5,0.5),7:(-0.5,1),4:(1.5,1),5:(1,1.5),6:(0,1.5)}

        spanning = G.edge_subgraph([(1,2),(2,3),(3,4),(4,5),(5,6),(6,7),(7,8)])
        induced = G.subgraph([1,2,5,6])
        edge_induced = G.edge_subgraph([(1,2),(2,5),(1,6),(6,5)])

        fig, axes = plt.subplots(2, 2, figsize=(12, 10))
        configs = [(G,NC[0],"Original Graph"),(spanning,NC[1],"Spanning Subgraph"),
                   (induced,NC[2],"Induced Subgraph {1,2,5,6}"),(edge_induced,NC[3],"Edge-Induced Subgraph")]
        for ax, (Gh, color, title) in zip(axes.flat, configs):
            nx.draw(Gh, pos, ax=ax, with_labels=True, node_color=color,
                    node_size=700, font_color='white', edge_color='#8892b0', width=2)
            ax.set_title(title, color='#c8d3e8', fontsize=11, fontweight='bold')
        plt.tight_layout()
        st.image(render_fig(fig))

        st.markdown(f'<div class="output-box">'
                    f'Original      : {G.number_of_nodes()} nodes, {G.number_of_edges()} edges\n'
                    f'Spanning      : {spanning.number_of_nodes()} nodes, {spanning.number_of_edges()} edges\n'
                    f'Induced       : {induced.number_of_nodes()} nodes, {induced.number_of_edges()} edges\n'
                    f'Edge-Induced  : {edge_induced.number_of_nodes()} nodes, {edge_induced.number_of_edges()} edges'
                    f'</div>', unsafe_allow_html=True)
        show_conclusion("exp3")

# ══════════════════════════════════════════════════════════════════════════════
# EXP 4 — Degree Sequence
# ══════════════════════════════════════════════════════════════════════════════
elif selected == "exp4":
    show_header("exp4")
    show_theory_and_aim("exp4")

    show_code_tabs("exp4")

    if st.button("▶  Execute Experiment 4", key="run4"):
        G_final = nx.Graph()
        G_final.add_edges_from([(1,2),(1,3),(4,5),(4,6),(2,3),(5,6)])
        pos = nx.circular_layout(G_final)

        steps = [
            ([(1,2),(1,3)],               NC[0], "Step 1\n[2,2,2,2,2,2] → process node 1"),
            ([(1,2),(1,3),(4,5),(4,6)],   NC[1], "Step 2\nProcess node 4"),
            ([(1,2),(1,3),(4,5),(4,6),(2,3)], NC[2], "Step 3\nProcess node 2"),
            ([(1,2),(1,3),(4,5),(4,6),(2,3),(5,6)], NC[3], "Final Graph\nDeg seq realized ✓"),
        ]

        fig, axes = plt.subplots(2, 2, figsize=(12, 10))
        for ax, (edges, color, title) in zip(axes.flat, steps):
            Gs = nx.Graph(); Gs.add_nodes_from(range(1,7)); Gs.add_edges_from(edges)
            nx.draw(Gs, pos, ax=ax, with_labels=True, node_color=color,
                    node_size=800, font_color='white', edge_color='#8892b0', width=2)
            ax.set_title(title, color='#c8d3e8', fontsize=10, fontweight='bold')
        plt.tight_layout()
        st.image(render_fig(fig))

        deg_seq = sorted([d for _,d in G_final.degree()], reverse=True)
        st.markdown(f'<div class="output-box">'
                    f'Final Degree Sequence  : {deg_seq}\n'
                    f'Is Graphical (E-G thm) : {nx.is_graphical(deg_seq)}\n'
                    f'Total Edges            : {G_final.number_of_edges()}\n'
                    f'Sum of Degrees         : {sum(deg_seq)}  (= 2 × edges ✓)'
                    f'</div>', unsafe_allow_html=True)
        show_conclusion("exp4")

# ══════════════════════════════════════════════════════════════════════════════
# EXP 5 — Line Graph
# ══════════════════════════════════════════════════════════════════════════════
elif selected == "exp5":
    show_header("exp5")
    show_theory_and_aim("exp5")

    show_code_tabs("exp5")

    if st.button("▶  Execute Experiment 5", key="run5"):
        G = nx.Graph()
        edges_raw = [('0','1','e1'),('0','7','e2'),('7','1','e3'),('1','2','e4'),
                     ('7','8','e5'),('7','6','e6'),('2','8','e7'),('6','8','e8'),
                     ('6','5','e9'),('2','5','e10'),('2','3','e11'),('5','4','e12'),('3','4','e13')]
        for u,v,label in edges_raw:
            G.add_edge(u, v, label=label)

        L = nx.line_graph(G)
        pos_G = {'0':(0,1.5),'1':(0.5,2),'7':(0.5,0.7),'8':(1.4,1.5),'6':(1.4,0.7),
                 '2':(1.4,2),'5':(2,0.7),'3':(2,2),'4':(2.5,1.5)}
        pos_L = nx.spring_layout(L, seed=42, k=0.7)

        fig, axes = plt.subplots(1, 2, figsize=(14, 6))
        nx.draw(G, pos_G, ax=axes[0], with_labels=True, node_color=NC[0],
                node_size=700, font_color='white', edge_color='#8892b0', width=1.5)
        nx.draw_networkx_edge_labels(G, pos_G,
            edge_labels={(u,v):d['label'] for u,v,d in G.edges(data=True)},
            ax=axes[0], font_color='#fbbf24', font_size=7)
        axes[0].set_title("Original Graph G", color='#c8d3e8', fontsize=12, fontweight='bold')

        nx.draw(L, pos_L, ax=axes[1], with_labels=True, node_color=NC[1],
                node_size=600, font_color='white', font_size=8, edge_color='#8892b0', width=1.5)
        axes[1].set_title("Line Graph L(G)", color='#c8d3e8', fontsize=12, fontweight='bold')
        plt.tight_layout()
        st.image(render_fig(fig))

        st.markdown(f'<div class="output-box">'
                    f'Original G   : {G.number_of_nodes()} vertices, {G.number_of_edges()} edges\n'
                    f'Line Graph L : {L.number_of_nodes()} vertices (= |E(G)|), {L.number_of_edges()} edges\n\n'
                    f'Mapping: each node in L(G) represents an edge of G.\n'
                    f'Two nodes adjacent in L(G) iff their edges share a vertex in G.'
                    f'</div>', unsafe_allow_html=True)
        show_conclusion("exp5")

# ══════════════════════════════════════════════════════════════════════════════
# EXP 6 — Minimum Spanning Tree
# ══════════════════════════════════════════════════════════════════════════════
elif selected == "exp6":
    show_header("exp6")
    show_theory_and_aim("exp6")

    show_code_tabs("exp6")

    if st.button("▶  Execute Experiment 6", key="run6"):
        matrix = [[0,34,32,40,17,41],[34,0,3,19,11,44],[32,3,0,42,4,27],
                  [40,19,42,0,30,26],[17,11,4,30,0,16],[41,44,0,26,16,0]]
        labels = ['A','B','C','D','E','F']
        G = nx.Graph()
        for i in range(6):
            for j in range(i+1,6):
                if matrix[i][j]: G.add_edge(labels[i], labels[j], weight=matrix[i][j])

        mst = nx.minimum_spanning_tree(G)
        pos = {'A':(0,1),'B':(1,1.5),'C':(2,1),'D':(2,0),'E':(1,-0.5),'F':(0,0)}

        fig, axes = plt.subplots(1, 2, figsize=(13, 5))
        nx.draw(G, pos, ax=axes[0], with_labels=True, node_color=NC[0],
                node_size=1000, font_color='white', edge_color='#4a5278', width=1.5)
        nx.draw_networkx_edge_labels(G, pos, edge_labels=nx.get_edge_attributes(G,'weight'),
                                      ax=axes[0], font_color='#fbbf24', font_size=8)
        axes[0].set_title("Original Weighted Graph", color='#c8d3e8', fontsize=12, fontweight='bold')

        nx.draw(mst, pos, ax=axes[1], with_labels=True, node_color=NC[2],
                node_size=1000, font_color='white', edge_color='#f87171', width=3)
        nx.draw_networkx_edge_labels(mst, pos, edge_labels=nx.get_edge_attributes(mst,'weight'),
                                      ax=axes[1], font_color='#fbbf24', font_size=8)
        axes[1].set_title("Minimum Spanning Tree (Kruskal's)", color='#c8d3e8', fontsize=12, fontweight='bold')
        plt.tight_layout()
        st.image(render_fig(fig))

        total = sum(d['weight'] for _,_,d in mst.edges(data=True))
        es = "\n".join(f"  {u} ─── {v}   weight: {d['weight']}"
                       for u,v,d in sorted(mst.edges(data=True), key=lambda x:x[2]['weight']))
        st.markdown(f'<div class="output-box">MST Edges (sorted by weight):\n{es}\n\n'
                    f'Total MST Weight  : {total}\n'
                    f'Original |E|      : {G.number_of_edges()}\n'
                    f'MST |E|           : {mst.number_of_edges()} (= n−1 = {len(labels)-1} ✓)'
                    f'</div>', unsafe_allow_html=True)
        show_conclusion("exp6")

# ══════════════════════════════════════════════════════════════════════════════
# EXP 7 — Dijkstra SSSP
# ══════════════════════════════════════════════════════════════════════════════
elif selected == "exp7":
    show_header("exp7")
    show_theory_and_aim("exp7")

    show_code_tabs("exp7")

    if st.button("▶  Execute Experiment 7", key="run7"):
        G = nx.DiGraph()
        edges = [(0,1,4),(0,7,5),(1,7,11),(1,2,8),(2,3,7),(2,8,2),(2,5,4),
                 (3,4,9),(3,5,14),(4,5,10),(5,6,2),(6,7,1),(6,8,6),(7,8,7)]
        G.add_weighted_edges_from(edges)
        pos = {0:(0,2),1:(1,3),2:(2.96,3.04),3:(5.02,2.94),4:(6.15,1.84),
               5:(4.91,-0.04),6:(3,0.20),7:(0.98,0.16),8:(3.01,1.63)}

        paths = nx.single_source_dijkstra_path(G, 0)
        distances = nx.single_source_dijkstra_path_length(G, 0)
        highlight = [(path[i], path[i+1]) for path in paths.values() for i in range(len(path)-1)]

        fig, ax = plt.subplots(figsize=(10, 6))
        nx.draw(G, pos, ax=ax, with_labels=True, node_color=NC[0],
                node_size=1200, font_color='white', edge_color='#4a5278', width=1.2, arrows=True)
        nx.draw_networkx_edges(G, pos, edgelist=highlight, edge_color='#f87171', width=3, ax=ax, arrows=True)
        nx.draw_networkx_edge_labels(G, pos, edge_labels=nx.get_edge_attributes(G,'weight'),
                                      ax=ax, font_color='#fbbf24', font_size=8)
        ax.set_title("Dijkstra SSSP from Node 0  (red = shortest-path tree)", color='#c8d3e8', fontsize=12, fontweight='bold')
        plt.tight_layout()
        st.image(render_fig(fig))

        out = "Shortest Paths from Source 0\n" + "─"*48
        for node in sorted(paths):
            out += f"\n  0 → {node}:  Path = {' → '.join(map(str,paths[node]))}   Cost = {distances[node]}"
        st.markdown(f'<div class="output-box">{out}</div>', unsafe_allow_html=True)
        show_conclusion("exp7")

# ══════════════════════════════════════════════════════════════════════════════
# EXP 8 — Walk / Trail / Path
# ══════════════════════════════════════════════════════════════════════════════
elif selected == "exp8":
    show_header("exp8")
    show_theory_and_aim("exp8")

    show_code_tabs("exp8")

    if st.button("▶  Execute Experiment 8", key="run8"):
        G1 = nx.Graph()
        for u,v,e in [("V1","V2","e1"),("V2","V3","e2"),("V3","V4","e3"),("V4","V1","e4"),
                      ("V1","V5","e8"),("V2","V5","e7"),("V3","V5","e6"),("V4","V5","e5")]:
            G1.add_edge(u, v, label=e)

        G2 = nx.Graph()
        for u,v,e in [("V1","V2","e1"),("V1","V3","e4"),("V2","V4","e2"),("V2","V3","e3"),
                      ("V3","V4","e7"),("V4","V5","e8"),("V1","V5","e5"),("V5","V3","e6"),
                      ("V5","V6","e10"),("V4","V6","e9")]:
            G2.add_edge(u, v, label=e)

        def get_cycle_path(G):
            cycles = nx.cycle_basis(G)
            return (cycles[0] + [cycles[0][0]]) if cycles else None

        def convert(G, path):
            result = [path[0]]
            for i in range(len(path)-1):
                u, v = path[i], path[i+1]
                result.append(G[u][v].get('label','?'))
                result.append(v)
            return " → ".join(result)

        fig, axes = plt.subplots(1, 2, figsize=(12, 5))
        for ax, (Gh, title, color) in zip(axes, [(G1,"Graph (a)",NC[0]),(G2,"Graph (b)",NC[1])]):
            p = nx.spring_layout(Gh, seed=42)
            nx.draw(Gh, p, ax=ax, with_labels=True, node_color=color,
                    node_size=800, font_color='white', edge_color='#4a5278', width=1.5)
            nx.draw_networkx_edge_labels(Gh, p, edge_labels=nx.get_edge_attributes(Gh,'label'),
                                          ax=ax, font_color='#fbbf24', font_size=7)
            ax.set_title(title, color='#c8d3e8', fontsize=12, fontweight='bold')
        plt.tight_layout()
        st.image(render_fig(fig))

        for name, Gh in [("Graph (a)", G1),("Graph (b)", G2)]:
            cp = get_cycle_path(Gh)
            cp_str = convert(Gh, cp) if cp else "None"
            deg = ", ".join(f"{v}:{d}" for v,d in Gh.degree())
            st.markdown(f'<div class="output-box"><b style="color:#a78bfa;">{name}</b>\n'
                        f'Closed Path  : {cp_str}\nDegrees      : {deg}\n'
                        f'Nodes        : {list(Gh.nodes())}\nEdges        : {Gh.number_of_edges()}'
                        f'</div>', unsafe_allow_html=True)
        show_conclusion("exp8")

# ══════════════════════════════════════════════════════════════════════════════
# EXP 9 — Eulerian Graph
# ══════════════════════════════════════════════════════════════════════════════
elif selected == "exp9":
    show_header("exp9")
    show_theory_and_aim("exp9")

    show_code_tabs("exp9")

    if st.button("▶  Execute Experiment 9", key="run9"):
        G1 = nx.Graph()
        G1.add_edges_from([("V1","V2"),("V2","V3"),("V3","V4"),("V4","V1"),
                           ("V1","V5"),("V2","V5"),("V3","V5"),("V4","V5")])
        G2 = nx.Graph()
        G2.add_edges_from([("V1","V2"),("V1","V3"),("V2","V4"),("V2","V3"),
                           ("V3","V4"),("V4","V5"),("V1","V5"),("V5","V3"),
                           ("V5","V6"),("V4","V6")])

        fig, axes = plt.subplots(1, 2, figsize=(12, 5))
        for ax, (Gh, title, color) in zip(axes, [
            (G1,"Graph (a) — Eulerian Circuit",NC[0]),
            (G2,"Graph (b) — Eulerian Trail",NC[1])]):
            p = nx.spring_layout(Gh, seed=42)
            nx.draw(Gh, p, ax=ax, with_labels=True, node_color=color,
                    node_size=1000, font_color='white', edge_color='#8892b0', width=2)
            ax.set_title(title, color='#c8d3e8', fontsize=11, fontweight='bold')
        plt.tight_layout()
        st.image(render_fig(fig))

        for name, Gh in [("GRAPH (a)", G1),("GRAPH (b)", G2)]:
            odd = [v for v,d in Gh.degree() if d % 2 != 0]
            if nx.is_eulerian(Gh):
                circuit = list(nx.eulerian_circuit(Gh))
                path_str = " → ".join([circuit[0][0]] + [v for _,v in circuit])
                status = "✅ Eulerian Circuit EXISTS"
            elif nx.has_eulerian_path(Gh):
                trail = list(nx.eulerian_path(Gh))
                path_str = " → ".join([trail[0][0]] + [v for _,v in trail])
                status = "⚡ Eulerian Trail EXISTS (not circuit)"
            else:
                path_str, status = "—", "❌ No Eulerian Trail or Circuit"

            deg_str = ", ".join(f"{v}:{d}" for v,d in Gh.degree())
            st.markdown(f'<div class="output-box"><b style="color:#a78bfa;">{name}</b>\n'
                        f'Status          : {status}\n'
                        f'Degrees         : {deg_str}\n'
                        f'Odd-Degree Nodes: {odd if odd else "None (all even)"}\n'
                        f'Path            : {path_str}'
                        f'</div>', unsafe_allow_html=True)
        show_conclusion("exp9")

# ══════════════════════════════════════════════════════════════════════════════
# EXP 10 — Hamiltonian Graph
# ══════════════════════════════════════════════════════════════════════════════
elif selected == "exp10":
    show_header("exp10")
    show_theory_and_aim("exp10")

    show_code_tabs("exp10")

    if st.button("▶  Execute Experiment 10", key="run10"):
        G1 = nx.Graph()
        G1.add_edges_from([("V1","V2"),("V2","V3"),("V3","V4"),("V4","V1"),
                           ("V1","V5"),("V2","V5"),("V3","V5"),("V4","V5")])
        pos_G1 = {"V1":(0,1),"V2":(1,2),"V3":(2,1),"V4":(1,0),"V5":(1,1)}

        G2 = nx.Graph()
        G2.add_edges_from([("V1","V2"),("V1","V3"),("V1","V4"),("V2","V3"),("V2","V5"),
                           ("V3","V4"),("V4","V5"),("V5","V3"),("V5","V6"),("V4","V6")])
        pos_G2 = {"V1":(0,2),"V2":(2,2),"V3":(1,1),"V4":(0,0),"V5":(2,0),"V6":(1,-1)}

        cycle1 = traveling_salesman_problem(G1, cycle=True)
        cycle2 = traveling_salesman_problem(G2, cycle=True)

        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        for ax, Gh, pos, title, color in [
            (axes[0,0], G1, pos_G1, "Graph 1 — Original", NC[0]),
            (axes[1,0], G2, pos_G2, "Graph 2 — Original", NC[1])]:
            nx.draw_networkx(Gh, pos, ax=ax, node_size=1000, node_color=color,
                              font_color='white', edge_color='#4a5278', width=1.5)
            ax.set_title(title, color='#c8d3e8', fontsize=11, fontweight='bold'); ax.axis('off')

        for ax, Gh, pos, cycle, title in [
            (axes[0,1], G1, pos_G1, cycle1, "Graph 1 — Hamiltonian Cycle"),
            (axes[1,1], G2, pos_G2, cycle2, "Graph 2 — Hamiltonian Cycle")]:
            nx.draw_networkx(Gh, pos, ax=ax, node_size=1000, node_color='#fbbf24',
                              font_color='#0d0f1a', edge_color='#4a5278', width=1.5)
            nx.draw_networkx_edges(Gh, pos, edgelist=list(zip(cycle,cycle[1:])),
                                   edge_color='#f87171', width=4, ax=ax)
            ax.set_title(title, color='#c8d3e8', fontsize=11, fontweight='bold'); ax.axis('off')

        plt.tight_layout()
        st.image(render_fig(fig))

        st.markdown(f'<div class="output-box">'
                    f'Graph 1 Hamiltonian Cycle:\n  {" → ".join(cycle1)}\n\n'
                    f'Graph 2 Hamiltonian Cycle:\n  {" → ".join(cycle2)}'
                    f'</div>', unsafe_allow_html=True)
        show_conclusion("exp10")

# ══════════════════════════════════════════════════════════════════════════════
# EXP 11 — Graph Coloring
# ══════════════════════════════════════════════════════════════════════════════
elif selected == "exp11":
    show_header("exp11")
    show_theory_and_aim("exp11")

    show_code_tabs("exp11")

    # Create three columns for execute buttons
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("▶ NetworkX", key="run11_nx", use_container_width=True):
            G2 = nx.MultiGraph()
            G2.add_nodes_from(["A","B","C","D","E","F"])
            G2.add_edges_from([("A","B"),("A","B"),("A","C"),("B","C"),("A","D"),("B","F"),
                               ("C","D"),("C","E"),("C","E"),("C","F"),("D","E"),("E","F"),("D","F")])
            pos2 = {"A":(0,2),"B":(0,0),"C":(2,1),"D":(4,2),"E":(5,1),"F":(4,0)}

            coloring = nx.coloring.greedy_color(G2, strategy="largest_first")
            chromatic_number = max(coloring.values()) + 1

            palette = ['#6366f1','#38bdf8','#34d399','#f472b6','#fbbf24','#fb923c']
            color_map = [palette[coloring[node] % len(palette)] for node in G2.nodes()]

            fig, ax = plt.subplots(figsize=(10, 6))
            nx.draw_networkx_nodes(G2, pos2, node_color=color_map, node_size=1200,
                                    edgecolors='white', linewidths=2, ax=ax)
            nx.draw_networkx_labels(G2, pos2, ax=ax, font_size=14, font_color='white', font_weight='bold')

            straight = [("A","C"),("B","C"),("A","D"),("B","F"),("C","D"),("C","F"),("D","F"),("D","E"),("E","F")]
            nx.draw_networkx_edges(G2, pos2, edgelist=straight, width=2, ax=ax, edge_color='#8892b0')
            for rad in [0.35, -0.35]:
                nx.draw_networkx_edges(G2, pos2, edgelist=[("A","B")],
                                       connectionstyle=f"arc3,rad={rad}", width=2, ax=ax, edge_color='#8892b0')
            for rad in [0.3, -0.3]:
                nx.draw_networkx_edges(G2, pos2, edgelist=[("C","E")],
                                       connectionstyle=f"arc3,rad={rad}", width=2, ax=ax, edge_color='#8892b0')

            ax.set_title(f"Graph Coloring — Chromatic Number χ = {chromatic_number}",
                         color='#c8d3e8', fontsize=13, fontweight='bold')
            ax.axis('off')
            legend_patches = [mpatches.Patch(color=palette[i], label=f"Color {i}") for i in range(chromatic_number)]
            ax.legend(handles=legend_patches, loc='lower right',
                      facecolor='#111320', edgecolor='#1e2340', labelcolor='#c8d3e8', fontsize=10)
            plt.tight_layout()
            st.image(render_fig(fig))

            color_str = "\n".join(f"  {v}  →  Color {coloring[v]}" for v in sorted(coloring))
            st.markdown(f'<div class="output-box">'
                        f'Chromatic Number χ(G) = {chromatic_number}\n\n'
                        f'Vertex Coloring (Largest-First strategy):\n{color_str}'
                        f'</div>', unsafe_allow_html=True)
            show_conclusion("exp11")

    with col2:
        if st.button("▶ Manual", key="run11_manual", use_container_width=True):
            G2 = nx.MultiGraph()
            G2.add_nodes_from(["A","B","C","D","E","F"])
            G2.add_edges_from([("A","B"),("A","B"),("A","C"),("B","C"),("A","D"),("B","F"),
                               ("C","D"),("C","E"),("C","E"),("C","F"),("D","E"),("E","F"),("D","F")])
            pos2 = {"A":(0,2),"B":(0,0),"C":(2,1),"D":(4,2),"E":(5,1),"F":(4,0)}

            coloring = {}
            for node in G2.nodes():
                used_colors = set()
                for neighbor in G2.neighbors(node):
                    if neighbor in coloring:
                        used_colors.add(coloring[neighbor])
                color = 0
                while color in used_colors:
                    color += 1
                coloring[node] = color

            chromatic_number = max(coloring.values()) + 1
            colors_dict = {0: "#7BAFD4", 1: "#C0C0C0", 2: "#6DBF9E", 3: "#F5D76E"}
            node_colors = [colors_dict[coloring[node]] for node in G2.nodes()]

            fig, ax = plt.subplots(figsize=(10, 6))
            nx.draw_networkx_nodes(G2, pos2, node_size=1400, node_color=node_colors,
                                   edgecolors='black', linewidths=1.5, ax=ax)
            nx.draw_networkx_labels(G2, pos2, font_size=14, font_weight='bold', ax=ax)

            straight = [("A","C"),("B","C"),("A","D"),("B","F"),("C","D"),("C","F"),("D","F"),("D","E"),("E","F")]
            nx.draw_networkx_edges(G2, pos2, edgelist=straight, width=2, ax=ax, edge_color='white')
            for rad in [0.35, -0.35]:
                nx.draw_networkx_edges(G2, pos2, edgelist=[("A","B")],
                                       connectionstyle=f"arc3,rad={rad}", width=2, ax=ax, edge_color='white')
            for rad in [0.3, -0.3]:
                nx.draw_networkx_edges(G2, pos2, edgelist=[("C","E")],
                                       connectionstyle=f"arc3,rad={rad}", width=2, ax=ax, edge_color='white')

            ax.set_title(f"Graph Coloring — Chromatic Number χ = {chromatic_number}",
                         color='#c8d3e8', fontsize=13, fontweight='bold')
            ax.axis('off')
            plt.tight_layout()
            st.image(render_fig(fig))

            color_str = "\n".join(f"  {v}  →  Color {coloring[v]}" for v in sorted(coloring))
            st.markdown(f'<div class="output-box">'
                        f'Chromatic Number χ(G) = {chromatic_number}\n\n'
                        f'Vertex Coloring (Manual Greedy):\n{color_str}'
                        f'</div>', unsafe_allow_html=True)
            show_conclusion("exp11")

    with col3:
        if st.button("▶ Sudoku", key="run11_sudoku", use_container_width=True):
            sudoku = [[2, 0, 0, 0],
                      [0, 0, 2, 0],
                      [0, 0, 0, 0],
                      [0, 2, 0, 0]]

            SIZE = 4
            SUBGRID = 2
            G = nx.sudoku_graph(2)
            steps = []

            def is_safe(board, row, col, num):
                for x in range(SIZE):
                    if board[row][x] == num:
                        return False
                for x in range(SIZE):
                    if board[x][col] == num:
                        return False
                start_row = (row // SUBGRID) * SUBGRID
                start_col = (col // SUBGRID) * SUBGRID
                for r in range(start_row, start_row + SUBGRID):
                    for c in range(start_col, start_col + SUBGRID):
                        if board[r][c] == num:
                            return False
                return True

            def solve(board):
                for row in range(SIZE):
                    for col in range(SIZE):
                        if board[row][col] == 0:
                            for num in range(1, SIZE + 1):
                                if is_safe(board, row, col, num):
                                    steps.append(f"Pick cell ({row+1},{col+1}) → Assign {num}")
                                    board[row][col] = num
                                    if solve(board):
                                        return True
                                    board[row][col] = 0
                                    steps.append(f"Backtrack cell ({row+1},{col+1})")
                            return False
                return True

            st.markdown('<div class="section-label">Initial Sudoku Board</div>', unsafe_allow_html=True)
            initial_display = "\n".join([str(row) for row in sudoku])
            st.code(initial_display, language="text")

            solve(sudoku)

            st.markdown('<div class="section-label">Solving Steps (First 10)</div>', unsafe_allow_html=True)
            steps_display = "\n".join(steps[:10])
            st.code(steps_display, language="text")

            st.markdown('<div class="section-label">Solved Sudoku Board</div>', unsafe_allow_html=True)
            solved_display = "\n".join([str(row) for row in sudoku])
            st.code(solved_display, language="text")

            colors_list = ["#FF6B6B", "#4ECDC4", "#45B7D1", "#FFA07A"]
            node_colors = []
            labels = {}
            pos = {}

            for i in range(SIZE):
                for j in range(SIZE):
                    node = i * SIZE + j
                    labels[node] = sudoku[i][j]
                    node_colors.append(colors_list[sudoku[i][j] - 1])
                    pos[node] = (j, -i)

            image_path = os.path.join('exp11', 'sudoku_graph.png')
            if os.path.exists(image_path):
                st.image(image_path, use_container_width=True)
            else:
                st.info("The saved Sudoku graph image is not available yet.")



            #footer 
            # ─── Footer ────────────────────────────────────────────────────────────────
st.markdown("""
<hr style="border-color:#1e2340; margin-top:40px;">

<div style="
    text-align:center;
    padding:15px;
    color:#8892b0;
    font-size:14px;
    font-family:'Space Mono', monospace;
">
     <b>Rachana Gaonkar</b> | 24B-CO-507 | Semester 4
</div>
""", unsafe_allow_html=True)