from find_common_items import find_common_items


def test_find_common_items_with_common_elements():
    assert find_common_items([10, 20, 30], [20, 30, 40]) == [20, 30]


def test_find_common_items_with_no_common_elements():
    assert find_common_items(["x", "y", "z"], ["a", "b", "c"]) == []


def test_find_common_items_with_empty_list():
    assert find_common_items([], [1, 2, 3]) == []


def test_find_common_items_with_duplicates_and_negative_numbers():
    assert find_common_items([-3, -3, -1, 2], [-1, 4, -3, -3]) == [-3, -1]


def test_find_common_items_supports_unhashable_values():
    assert find_common_items([[1], [1], [2]], [[2], [1]]) == [[1], [2]]
    assert find_common_items([[1]], [1]) == []
