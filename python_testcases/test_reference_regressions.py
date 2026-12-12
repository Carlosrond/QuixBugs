"""Check reference behavior without running these cases on the seeded faults."""
import pytest
from node import Node as FixtureNode

from correct_python_programs.node import Node
from correct_python_programs.shortest_path_length import shortest_path_length
from correct_python_programs.shortest_paths import shortest_paths
from correct_python_programs.wrap import wrap

pytestmark = pytest.mark.skipif(not pytest.use_correct, reason="reference checks only")


def test_shorter_route_changes_the_next_node():
    c = Node("C")
    d = Node("D", successors=[c])
    b = Node("B", successors=[d])
    a = Node("A", successors=[b, c, d])
    edges = {(a, b): 1, (a, c): 6, (a, d): 10, (b, d): 1, (d, c): 1}

    # Visiting B reduces D's distance from 10 to 2, ahead of C at 6.
    assert shortest_path_length(edges, a, c) == 3


def test_equal_distances_do_not_require_orderable_nodes():
    b, c = Node("B"), Node("C")
    a = Node("A", successors=[b, c])
    assert shortest_path_length({(a, b): 1, (a, c): 1}, a, c) == 1


def test_unreachable_vertex_with_only_outgoing_edges():
    edges = {("A", "B"): 1, ("C", "B"): 2}
    assert shortest_paths("A", edges) == {"A": 0, "B": 1, "C": float("inf")}


@pytest.mark.parametrize("node_type", [Node, FixtureNode])
def test_each_node_owns_its_default_lists(node_type):
    a, b = node_type("A"), node_type("B")
    for name in ("successors", "predecessors", "incoming_nodes", "outgoing_nodes"):
        assert getattr(a, name) is not getattr(b, name)


@pytest.mark.timeout(1)
def test_wrap_preserves_space_before_full_width_word():
    assert wrap("a bcd", 3) == ["a", " ", "bcd"]
