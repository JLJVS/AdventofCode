from pathlib import Path

#filepaths
here = Path(__file__).resolve().parent
filepath = here.parent / "data" / "day03_input.txt"
testpath01 = here.parent / "test" / "day03_test01.txt"
testpath02 = here.parent / "test" / "day03_test02.txt"
testpath03 = here.parent / "test" / "day03_test03.txt"
testpath04 = here.parent / "test" / "day03_test04.txt"
testpath05 = here.parent / "test" / "day03_test05.txt"
testpath06 = here.parent / "test" / "day03_test06.txt"
testpath07 = here.parent / "test" / "day03_test07.txt"
testpath08 = here.parent / "test" / "day03_test08.txt"
testpath09 = here.parent / "test" / "day03_test09.txt"
testpath10 = here.parent / "test" / "day03_test10.txt"

def read_input_day03(filepath : Path):
    """
    
    """
    grid = []
    with open(filepath) as f:
        grid = f.readlines()
    grid = [[c.strip() for c in line] for line in grid]
    return grid

def count_squares(grid):
    """
    
    """
    N = len(grid)
    square_count = 0
    for x_left, row in enumerate(grid):
        for y_top, col in enumerate(row):
            for side_length in range(1, N):
                x_right = x_left + side_length
                y_bot = y_top + side_length
                if (x_right >= N or y_bot >= N):
                    continue
                elif (grid[x_left][y_top] == grid[x_left][y_bot] == grid[x_right][y_top] == grid[x_right][y_bot] == "#"):
                    square_count += 1

    return square_count

def day03_part1(filepath : Path):
    '''
    
    '''

    grid = read_input_day03(filepath)
    square_count = count_squares(grid)
    print(square_count)
    return square_count

def day03_part1_test():
    '''
    
    '''
    
    testpaths = [testpath01, testpath02, testpath03, testpath04, testpath05,
                 testpath06, testpath07, testpath08, testpath09, testpath10 ]
    expected_results = [1, 1, 1, 1, 2, 2, 2, 2, 5, 30]

    print("Starting tests for day 03 part 1")
    for i in range(10):
        assert day03_part1(testpaths[i]) == expected_results[i]
        print(f"Succesfully passed test{i+1:02d}")

    
day03_part1_test()
day03_part1(filepath)