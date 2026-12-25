from solutions.get_inputs import read_inputs


def run_1(inputs):
    return _run(inputs, sort_fn=_sort_counts_desc)


def run_2(inputs):
    return _run(inputs, sort_fn=_sort_counts_asc)


def _run(inputs, sort_fn):
    counts = {}
    for line in inputs:
        if int(line) not in counts:
            counts[int(line)] = 1
        else:
            counts[int(line)] += 1

    sorted_counts = sort_fn(counts)
    result = 1
    for item, _ in sorted_counts[:3]:
        result *= item
    return result


def _sort_counts_desc(counts: dict[int, int]) -> list[tuple[int, int]]:
    return sorted(((k, v) for (k, v) in counts.items()), key=lambda tup: tup[1], reverse=True)


def _sort_counts_asc(counts: dict[int, int]) -> list[tuple[int, int]]:
    return sorted(((k, v) for (k, v) in counts.items()), key=lambda tup: tup[1], reverse=False)


def run_tests():
    test_inputs = """
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
    """.strip().split('\n')

    result_1 = run_1(test_inputs)
    if result_1 != 186276:
        raise Exception(f"Test 1 did not pass, got {result_1}")

    result_2 = run_2(test_inputs)
    if result_2 != 193050:
        raise Exception(f"Test 2 did not pass, got {result_2}")


if __name__ == "__main__":
    run_tests()

    input = read_inputs(1)

    result_1 = run_1(input)
    print(f"Finished 1 with result {result_1}")

    result_2 = run_2(input)
    print(f"Finished 2 with result {result_2}")
