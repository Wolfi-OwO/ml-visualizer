import pytest

from server import redirect_target


@pytest.mark.parametrize(
    ("path", "query", "target"),
    [
        ("/de", "", "/?lang=de"),
        ("/de/", "", "/?lang=de"),
        ("/fr/perceptron", "", "/perceptron?lang=fr"),
        ("/de/neural-network/", "", "/neuronal-net?lang=de"),
        ("/it/k-nearest-neighbors", "", "/knn-visualize?lang=it"),
        ("/es", "lang=de&x=1", "/?lang=es&x=1"),
    ],
)
def test_language_paths_redirect(path, query, target):
    assert redirect_target(path, query) == target


@pytest.mark.parametrize(
    "path",
    ["/", "/gradient-descent", "/design", "/de//evil.example", "/de/\\evil.example", "/de/a/b"],
)
def test_other_paths_are_left_alone(path):
    assert redirect_target(path, "") is None
