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
testpath11 = here.parent / "test" / "day03_test11.txt"
testpath12 = here.parent / "test" / "day03_test12.txt"
testpath13 = here.parent / "test" / "day03_test13.txt"
testpath14 = here.parent / "test" / "day03_test14.txt"
testpath15 = here.parent / "test" / "day03_test15.txt"
testpath16 = here.parent / "test" / "day03_test16.txt"
testpath17 = here.parent / "test" / "day03_test17.txt"
testpath18 = here.parent / "test" / "day03_test18.txt"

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

def count_rotated_squares(grid):
    """
    
    """
    N = len(grid)
    square_count = 0
    
    # we start with one top corner
    for x_start, row in enumerate(grid):
        for y_start, col in enumerate(row):
            for side_length_1 in range(1, N):
                for side_length_2 in range(1, N):
                    corner_1 = (x_start, y_start)
                    corner_2 = (x_start+side_length_1, y_start +side_length_2)
                    corner_3 = (x_start - side_length_2, y_start + side_length_1)
                    corner_4 = (x_start - side_length_2 + side_length_1, y_start + side_length_1 + side_length_2)
                    # check if the new corners are not out of bound
                    if (corner_2[0] >= N or corner_2[1] >= N or corner_3[0] >= N or corner_3[1] >= N or corner_4[0] >= N or corner_4[1] >= N):
                        continue
                    
                    elif (corner_2[0] < 0 or corner_2[1] < 0 or corner_3[0] < 0 or corner_3[1] < 0 or corner_4[0] < 0 or corner_4[1] < 0):
                        continue

                    # check if all corners match
                    elif (grid[corner_1[0]][corner_1[1]] == grid[corner_2[0]][corner_2[1]] == grid[corner_3[0]][corner_3[1]] == grid[corner_4[0]][corner_4[1]]== "#"):
                        square_count += 1

    return square_count


def day03_part1(filepath : Path):
    '''
    
    '''

    grid = read_input_day03(filepath)
    square_count = count_squares(grid)
    print(f"There are {square_count} squares in our grid.")
    return square_count

def day03_part2(filepath : Path):
    '''
    
    '''

    grid = read_input_day03(filepath)
    square_count = count_squares(grid)
    square_count += count_rotated_squares(grid)
    print(f"There are {square_count} squares in our grid.")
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
    print("Passed all tests for Part 1\n")

def day03_part2_test():
    '''
    
    '''
    
    testpaths = [testpath11, testpath12, testpath13, testpath14,
                 testpath15, testpath16, testpath17, testpath18]
    expected_results = [1, 1, 1, 1, 6, 6, 5, 196]

    print("Starting tests for day 03 part 2")
    for i in range(8):
        assert day03_part2(testpaths[i]) == expected_results[i]
        print(f"Succesfully passed test{i+9:02d}")
    print("Passed all tests for Part 2\n")
    

    
day03_part1_test()
day03_part1(filepath)
day03_part2_test()
day03_part2(filepath)