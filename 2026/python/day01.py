from pathlib import Path

# filepaths
here = Path(__file__).resolve().parent
filepath = here.parent / "data" / "day01_input.txt"
testpath = here.parent / "test" / "day01_test.txt"

def read_input_day01(filepath : Path) -> list[int]: 
    """
    Reads the input for day01: 
    input consists of one int per line
    Returns a list of ints
    """
    nums = []
    with open(filepath) as f:
        nums = f.readlines()

    nums = [int(num.strip()) for num in nums]
    return nums

def find_top_three_ids(id_list: list[int]) -> list[int]:

    id_counts = dict()
    for id in id_list:
        if id in id_counts:
            id_counts[id] += 1
        else:
            id_counts[id] = 1

    top_three = list(id_counts.items())
    top_three.sort(key=lambda x: x[1], reverse=True)
    return [x[0] for x in top_three[:3]]

def find_least_three_ids(id_list: list[int]) -> list[int]:

    id_counts = dict()
    for id in id_list:
        if id in id_counts:
            id_counts[id] += 1
        else:
            id_counts[id] = 1

    top_three = list(id_counts.items())
    top_three.sort(key=lambda x: x[1], reverse=False)
    return [x[0] for x in top_three[:3]]

def day01_part1(filepath: Path):
    """
    """

    ids = read_input_day01(filepath)
    top_three_ids = find_top_three_ids(ids)
    result = top_three_ids[0]*top_three_ids[1]*top_three_ids[2]
    
    print(f"The product of the top three IDs is {result}.")
    return result

def day01_part2(filepath: Path):
    """
    """

    ids = read_input_day01(filepath)
    least_three_ids = find_least_three_ids(ids)
    result = least_three_ids[0]*least_three_ids[1]*least_three_ids[2]
    
    print(f"The product of the least three IDs is {result}.")
    return result

def day01_part1_test(filepath : Path =testpath):
    assert day01_part1(filepath)==186276
    print("Passes the test case in day 1 part 1")

def day01_part2_test(filepath : Path =testpath):
    assert day01_part2(filepath)==193050
    print("Passes the test case in day 1 part 2")

if __name__ == "__main__":
    day01_part1_test()
    day01_part1(filepath)
    day01_part2_test()
    day01_part2(filepath)
