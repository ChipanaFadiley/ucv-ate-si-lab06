from pathlib import Path

import matplotlib

matplotlib.use('Agg')

from lab6_intelligent_search.visualize import (  # noqa: E402
    draw_bayesian_network,
    draw_graph,
    draw_route,
)


def test_visualizations_create_files(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    draw_graph()
    draw_route('A', 'F')
    draw_bayesian_network()

    assert Path('outputs/graph.png').exists()
    assert Path('outputs/route.png').exists()
    assert Path('outputs/bayesian_network.png').exists()
