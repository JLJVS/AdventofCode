from pathlib import Path

# filepaths
here = Path(__file__).resolve().parent
filepath = here.parent / "data" / "day02_input.txt"
testpath1 = here.parent / "test" / "day02_test1.txt"
testpath2 = here.parent / "test" / "day02_test2.txt"
testpath3 = here.parent / "test" / "day02_test3.txt"
testpath4 = here.parent / "test" / "day02_test4.txt"
testpath5 = here.parent / "test" / "day02_test5.txt"
testpath6 = here.parent / "test" / "day02_test6.txt"
testpath7 = here.parent / "test" / "day02_test7.txt"
testpath8 = here.parent / "test" / "day02_test8.txt"


def read_input_day02(filepath : Path):
    """
    
    """
    pattern = "" 
    with open(filepath) as f:
        pattern = f.readlines()
    return pattern[0]

def day02_part1(filepath : Path):
    """
    """
    pattern = read_input_day02(filepath)
    waypoints = "roygbv"
    
    distances = dict()
    for index, start in enumerate(waypoints):
        for end in waypoints:
            if start == end:
                distances[(start, end)] = 6
            else:
                working = waypoints[::] + waypoints[::]
                steps = 1
                while working[index+steps] != end:
                    steps += 1
                    
                distances[(start, end)] = steps

    current = 'r'
    steps = 0
    for destination in pattern:
        steps += distances[(current, destination)]
        current = destination
    print(f"The robot travels {steps} steps.")
    return steps

def day02_part2(filepath : Path):
    """
    """
    pattern = read_input_day02(filepath)
    waypoints = "roygbv"
    
    distances = dict()
    for index, start in enumerate(waypoints):
        for end in waypoints:
            if start == end:
                distances[(start, end)] = 6
            else:
                working = waypoints[::] + waypoints[::]
                steps = 1
                while working[index+steps] != end:
                    steps += 1
                    
                distances[(start, end)] = steps

    current = 'r'
    steps = 0

    # while we still have waypoints left we iterate
    while pattern:
        
        # first remove all our current way points
        new_pattern = ""
        if current in pattern:
            for p in pattern:
                if p == current:
                    steps += 6
                else:
                    new_pattern += p
            pattern = new_pattern

        # determine the furthest waypoint and move there
        else:
            furthest = 0
            furthest_pos = current
            for p in set(pattern):
                if distances[(current, p)] > furthest:
                    furthest = distances[(current, p)]
                    furthest_pos = p
                           
            # remove 6 because we don't remove it from pattern at this point
            steps += furthest - 6
            current = furthest_pos
            
        
    print(f"Rearranging the program yields {steps} steps.")
    return steps


def day02_part1_test():

    print("Tests for day02 part 1")
    assert day02_part1(testpath1) == 16
    print("Passed test case 1")
    assert day02_part1(testpath2) == 11
    print("Passed test case 2")
    assert day02_part1(testpath3) == 30
    print("Passed test case 3")
    assert day02_part1(testpath4) == 35
    print("Passed test case 4")

def day02_part2_test():

    print("Tests for day02 part 2")
    assert day02_part2(testpath5) == 32
    print("Passed test case 5")
    assert day02_part2(testpath6) == 33
    print("Passed test case 6")
    assert day02_part2(testpath7) == 55
    print("Passed test case 7")
    assert day02_part2(testpath8) == 103
    print("Passed test case 8")

day02_part1_test()
day02_part1(filepath)
day02_part2_test()
day02_part2(filepath)