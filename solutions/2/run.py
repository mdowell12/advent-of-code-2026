from solutions.get_inputs import read_inputs

WAYPOINTS = "roygbv"
# WAYPOINTS = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"


def run_1(inputs):
    targets = list(inputs[0])
    next_i = 0
    distance = 0
    for target in targets:
        next_i = _next_i(next_i, WAYPOINTS)
        next_value = WAYPOINTS[next_i]
        while next_value != target:
            next_i = _next_i(next_i, WAYPOINTS)
            next_value = WAYPOINTS[next_i]
            distance += 1
        distance += 1
        # print(f"Found {target} at pos {next_i} total dist is {distance}")

    return distance


def _next_i(current, inputs):
    return current + 1 if current + 1 < len(inputs) else 0


def run_2(inputs):
    instructions = list(inputs[0])
    next_i = 0
    distance = 0
    while instructions:
        next_distance, next_instruction = _best_next(next_i, instructions)
        next_i = (next_i + next_distance) % len(WAYPOINTS)
        distance += next_distance
        instructions.remove(next_instruction)
        # print(f"picked {next_instruction} and traveled {next_distance} to index {next_i} total {distance} remaining are {instructions}")

    return distance


def _best_next(current, instructions):
    possibilities = set(instructions)
    max_distance, best_next = 0, None
    for target in possibilities:
        distance = 0
        next_i = _next_i(current, WAYPOINTS)
        next_value = WAYPOINTS[next_i]
        while next_value != target:
            next_i = _next_i(next_i, WAYPOINTS)
            next_value = WAYPOINTS[next_i]
            distance += 1
        distance += 1
        if distance > max_distance:
            max_distance = distance
            best_next = target
    return max_distance, best_next


def run_tests():
    test_inputs = """
    obbvb
    """.strip().split('\n')

    result_1 = run_1(test_inputs)
    if result_1 != 16:
        raise Exception(f"Test 1 did not pass, got {result_1}")

    test_inputs = """
    roygbv
        """.strip().split('\n')
    
    result_1 = run_1(test_inputs)
    if result_1 != 11:
        raise Exception(f"Test 1b did not pass, got {result_1}")

    test_inputs = """
    vbgyor
        """.strip().split('\n')
    
    result_1 = run_1(test_inputs)
    if result_1 != 30:
        raise Exception(f"Test 1c did not pass, got {result_1}")

    test_inputs = """
    vvvvvv
        """.strip().split('\n')
    
    result_1 = run_1(test_inputs)
    if result_1 != 35:
        raise Exception(f"Test 1d did not pass, got {result_1}")

    test_inputs = """
rybryb
""".strip().split('\n')

    result_2 = run_2(test_inputs)
    if result_2 != 32:
        raise Exception(f"Test 2 did not pass, got {result_2}")

    test_inputs = """
    vrvbvg
    """.strip().split('\n')
    
    result_2 = run_2(test_inputs)
    if result_2 != 33:
        raise Exception(f"Test 2a did not pass, got {result_2}")

    test_inputs = """
    groovyyoyo
    """.strip().split('\n')
    
    result_2 = run_2(test_inputs)
    if result_2 != 55:
        raise Exception(f"Test 2b did not pass, got {result_2}")

    test_inputs = """
    roygbvroygbvroygbv
    """.strip().split('\n')
    
    result_2 = run_2(test_inputs)
    if result_2 != 103:
        raise Exception(f"Test 2c did not pass, got {result_2}")


if __name__ == "__main__":
    run_tests()

    input = read_inputs(2)

    result_1 = run_1(input)
    print(f"Finished 1 with result {result_1}")

    result_2 = run_2(input)
    # 3240 too low
    print(f"Finished 2 with result {result_2}")
