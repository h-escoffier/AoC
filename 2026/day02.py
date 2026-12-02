# Day2 - AoC 2026


def readInput(path): 
    with open(path) as f: 
        content = [line.strip() for line in f.readlines()]
    return content[0]


def calculDist(start, end):
    pattern = ['r', 'o', 'y', 'g', 'b', 'v', 'r', 'o', 'y', 'g' ,'b', 'v']
    step, adv = 0, False
    for color in pattern: 
        if color == end and adv == True: 
            return step
        if color == start: 
            adv = True
        if adv: 
            step += 1


def runRobot(program): 
    position = 'r'
    distance = 0 
    for color in program: 
        # print(position, color)
        distance += calculDist(position, color)
        position = color 
    return distance


# Part1
def runPart1(path): 
    program = readInput(path)
    distance = runRobot(program)
    print(distance)

        
# 3935 Too high 
# 2985 Too low 


# Part2
def rearrangeColor(program): 
    new_prog = ''
    pos = 'r'
    while len(program) > 0: 
        if pos in program: 
            program = program.replace(pos, '', 1)
            new_prog += pos
            continue
        pos = 'v'
        if pos in program: 
            program = program.replace(pos, '', 1)
            new_prog += pos
            continue
        pos = 'b'
        if pos in program: 
            program = program.replace(pos, '', 1)
            new_prog += pos
            continue
        pos = 'g'
        if pos in program: 
            program = program.replace(pos, '', 1)
            new_prog += pos
            continue
        pos = 'y'
        if pos in program: 
            program = program.replace(pos, '', 1)
            new_prog += pos
            continue
        pos = 'o'
        if pos in program: 
            program = program.replace(pos, '', 1)
            new_prog += pos
            continue
    return new_prog


def runPart2(path): 
    program = readInput(path)
    new_program = rearrangeColor(program)
    distance = runRobot(new_program)
    print(distance)

    
# 5688 too low


if __name__ == '__main__': 
    print('start')
    input_path = '2026/data/input_day02.txt'
    # input_path = '2026/data/input_test.txt'
    runPart1(input_path)
    runPart2(input_path)
    print('end')

