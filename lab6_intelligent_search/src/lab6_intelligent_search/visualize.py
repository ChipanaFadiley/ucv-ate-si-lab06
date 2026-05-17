from pathlib import Path
import matplotlib.pyplot as plt
import networkx as nx
from lab6_intelligent_search.bayesian.disease_network import model
from lab6_intelligent_search.graph.graph_builder import build_graph
from lab6_intelligent_search.services.search_service import find_route
OUTPUT_DIR = Path("outputs")

def save_and_show(file_name: str):
    OUTPUT_DIR.mkdir(exist_ok=True)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / file_name)
    plt.show()

def draw_graph():
    graph = build_graph()
    pos = nx.spring_layout(graph, seed=42)
    nx.draw(
        graph,
        pos,
        with_labels=True,
        node_color="lightblue",
        node_size=2000,
        font_size=10
    )
    labels = nx.get_edge_attributes(graph, "weight")
    nx.draw_networkx_edge_labels(graph, pos, edge_labels=labels)
    plt.title("Grafo de busqueda")
    save_and_show("graph.png")

def draw_route(start: str = "A", goal: str = "F"):
    graph = build_graph()
    result = find_route(start, goal)
    path = result["path"]
    route_edges = list(zip(path, path[1:]))
    pos = nx.spring_layout(graph, seed=42)
    nx.draw(
        graph,
        pos,
        with_labels=True,
        node_color="lightgray",
        edge_color="gray",
        node_size=2000,
        font_size=10
    )
    nx.draw_networkx_nodes(
        graph,
        pos,
        nodelist=path,
        node_color="lightgreen",
        node_size=2200
    )
    nx.draw_networkx_edges(
        graph,
        pos,
        edgelist=route_edges,
        edge_color="red",
        width=3
    )
    labels = nx.get_edge_attributes(graph, "weight")
    nx.draw_networkx_edge_labels(graph, pos, edge_labels=labels)
    plt.title(f"Ruta {start} -> {goal} | Costo: {result['cost']}")
    save_and_show("route.png")

def draw_bayesian_network():
    graph = nx.DiGraph()
    graph.add_edges_from(model.edges())
    pos = nx.spring_layout(graph, seed=42)
    nx.draw(
        graph,
        pos,
        with_labels=True,
        node_color="lightyellow",
        edge_color="black",
        node_size=2600,
        font_size=10,
        arrows=True,
        arrowsize=20
    )
    plt.title("Red bayesiana")
    save_and_show("bayesian_network.png")
