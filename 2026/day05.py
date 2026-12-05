# Day5 - AoC 2026


import math
import itertools


def readInput(path): 
    with open(path) as f: 
        content = [line.strip('\n').split(' ') for line in f.readlines()]
    return content[0]


# Part1
def clearInstructions(instruction): 
    n_instructions = []
    for inst in instruction: 
        n_inst = inst[1:-1]
        n_instructions.append(n_inst)
    return n_instructions


def identifyAB(inst): 
    a, b = '', ''
    find = False
    for letter in inst: 
        if letter == '-' or letter == '>': 
            find = True
        elif not find: 
            a += letter
        else: 
            b += letter
    return a, b


def doInstructions(inst, current_nb): 
    if inst.isdigit(): #[A]
        if current_nb == '0': 
            current_nb = inst
        else: 
            current_nb = str(current_nb) + inst
        return current_nb
    elif inst[0] == '*': 
        current_nb = int(current_nb) * int(inst[1:])
        return current_nb
    elif inst[0] == '/': 
        current_nb = math.floor(int(current_nb) / int(inst[1:])) 
        return current_nb
    elif '->' in inst: 
        a, b = identifyAB(inst)
        new_current = ''
        for letter in str(current_nb): 
            if letter == a: 
                new_current += b
            else: 
                new_current += letter
        return new_current
    elif inst == 'oct': 
        current_nb = str(oct(int(current_nb))[2:])
        return current_nb
    elif inst == 'bksp': 
        if len(str(current_nb)) == 1: 
            current_nb = 0 
            return current_nb
        else: 
            return str(current_nb)[:-1]


def createCombi(instructions): 
    all_pos = []
    for i in range(1, 4): 
        possibilities = list(itertools.product(instructions, repeat=i))
        all_pos = all_pos + possibilities
    return all_pos


def runPart1(path): 
    instructions = readInput(path)
    instructions = clearInstructions(instructions)
    possibilities = createCombi(instructions)

    nbs = []
    for pos in possibilities: 
        number = '0' 
        for inst in pos: 
            number = doInstructions(inst, number)
        nbs.append(int(number))
    print(sum(list(set(nbs))))


# 20343 too low
# 24168 too high 


# Part2
def explore(instructions):
    all_values = {0: instructions}
    is_finish = False
    while not is_finish:
        is_finish = True 
        new_all_values = all_values.copy()
        for key, instru in all_values.items(): 
            if len(instru) != 0: # already process
                for inst in instru: 
                    new_value = doInstructionsAdvanced(inst, key)
                    if new_value not in new_all_values.keys(): 
                        is_finish = False
                        new_all_values.update({new_value: instructions})
                new_all_values.update({key: []})
        all_values = new_all_values.copy()         
    return all_values



def doInstructionsAdvanced(inst, current_nb): 
    if inst.isdigit(): #[A]
        if current_nb == '0': 
            current_nb = inst
        else: 
            if len(str(current_nb)) < 4: 
                current_nb = str(current_nb) + inst
        return str(current_nb)
    elif inst[0] == '*': 
        n_current = int(current_nb) * int(inst[1:])
        if len(str(n_current)) > 4: 
            return str(current_nb)
        return str(n_current)
    elif inst[0] == '/': 
        current_nb = math.floor(int(current_nb) / int(inst[1:])) 
        return str(current_nb)
    elif '->' in inst: 
        a, b = identifyAB(inst)
        new_current = ''
        for letter in str(current_nb): 
            if letter == a: 
                new_current += b
            else: 
                new_current += letter
        return str(new_current)
    elif inst == 'oct': 
        # print(oct(int(current_nb)), oct(int(current_nb))[2:])
        n_current = str(oct(int(current_nb))[2:])
        if len(str(n_current)) > 4: 
            return str(current_nb)
        return str(n_current)
    elif inst == 'bksp': 
        if len(str(current_nb)) == 1: 
            current_nb = 0 
            return str(current_nb)
        else: 
            return str(current_nb)[:-1]


def runPart2(path):
    instructions = readInput(path)
    instructions = clearInstructions(instructions)
    output = explore(instructions)
    total = [] 
    for key in output.keys():  
        total.append(int(key)) 
    # it seems to have an issue with '09' / '9' -> set for a dirty solution
    print(sum(list(set(total))))


if __name__ == '__main__': 
    print('start')
    input_path = '2026/data/input_day05.txt'
    # input_path = '2026/data/input_test.txt'
    runPart1(input_path)
    runPart2(input_path)
    print('end')


# 36795102 too low

# 41811222 correct

# 61889216 too high 
# 34271098570 too high 