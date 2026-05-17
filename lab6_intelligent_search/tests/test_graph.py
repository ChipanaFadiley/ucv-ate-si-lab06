from lab6_intelligent_search.graph.graph_builder import build_graph
from lab6_intelligent_search.graph.heuristic import heuristics


def test_build_graph():
    graph = build_graph()

    assert graph.number_of_nodes() == 6
    assert graph.number_of_edges() == 6
    assert graph['A']['B']['weight'] == 1
    assert graph['E']['F']['weight'] == 1


def test_heuristics():
    assert heuristics['A'] == 6
    assert heuristics['F'] == 0
