from src import main


def test_transform_adds_value_x2():
    rows = [{"id": 1, "value": 3}]
    out = main.transform(rows)
    assert out[0]["value_x2"] == 6
