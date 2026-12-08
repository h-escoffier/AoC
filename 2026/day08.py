# Day8 - AoC 2026

from tqdm import tqdm 
import pandas as pd
import numpy as np 
import math
import matplotlib.pyplot as plt


def readInput(path): 
    with open(path) as f: 
        content = [line.strip() for line in f.readlines()]
    return content[0]


# Part1
def runPart1(): 
    seed = "bvprqkfh"
    # seed = "abcde"
    start = 1316 
    # start = 60
    length = 16
    # length = 8

    new = seed
    i = 1
    step = 0
    while len(new) <= start + length: 
        # print(len(new))
        # print(new)
        add = new[step:step + i]
        # print(add)
        new += add[::-1]
        # print(new)
        step += 1 
        i += 1

        # if i == 4: 
            # break 
    # print(new)
    print(new[start - 1: start + length - 1])


# Part2
def solve_real_quadratic(a, b, c):
    d = b**2 - 4*a*c
    
    if d > 0:
        r1 = (-b + math.sqrt(d)) / (2 * a)
        r2 = (-b - math.sqrt(d)) / (2 * a)
        return (r1, r2)
    elif d == 0:
        r = -b / (2 * a)
        return (r,)
        

def getIterationFromIndex(idx, seed): 
    r1, _ = solve_real_quadratic(1, 1, + 1 - 2*(idx - len(seed)))
    return math.floor(r1) + 1 


def getPosition(n, seed, idx):
    nb_step = (n * (n + 1)) / 2
    minIdx = nb_step - n + len(seed) + 1
    # maxIdx = nb_step + len(seed)
    offset = idx - minIdx

    return int(offset)


def getIndexFromIteration(n, offset, seed): 
    # get idx for n 
    # n characters
    idx_min = n
    idx_max = 2 * n - 1 
    step = 0
    for i in range(idx_max, idx_min - 1, -1): 
        if step == offset:
            return i 
        step += 1 


def getLetter(idx, seed):  
    while idx >= len(seed) + 1: 
        n = getIterationFromIndex(idx, seed)
        offset = getPosition(n, seed, idx)
        idx = getIndexFromIteration(n, offset, seed)
    return seed[idx - 1]


def runPart2():
    seed = "bvprqkfh"
    # seed = "abcde"
    start = 1316 + 100000000000000
    # start = 60   + 100000000000000
    length = 16
    # length = 8

    password = ''
    for idx in range(start, start + length): 
        letter = getLetter(idx, seed)
        password += letter

    print(password)


if __name__ == '__main__': 
    print('start')
    runPart1()
    runPart2()
    print('end')


# --- Legacy --- 

def visualize():
    # seed = "bvprqkfh"
    seed = "abcde"
    df = pd.DataFrame(columns=['a', 'b', 'c', 'd', 'e'])
    df.loc[1] = [np.array(1), np.array(1), np.array(1), np.array(1), np.array(1)]
    # df.loc[1] = [1, 1, 1, 1, 1]
    # start = 1316 
    start = 1000000
    # length = 16
    length = 8

    new = seed
    i = 1
    step = 0
    while len(new) <= start + length: 
        print(f"STEP {i}")
        print(len(new))
        add = new[step:step + i]
        # print(add)
        new += add[::-1]
        # print(new)
        step += 1 
        i += 1

        dict_letter = {}
        idx = 1
        for char in new: 
            if char in dict_letter.keys(): 
                list_idx = dict_letter[char]
                list_idx.append(idx)
                dict_letter.update({char: list_idx})
            else: 
                dict_letter.update({char: [idx]})
            idx += 1
        # print(dict_letter)
        len_values = []
        for key, values in dict_letter.items(): 
            xdiff = [values[n]-values[n-1] for n in range(1,len(values))]
            # print(key, xdiff)
            # len_values.append(len(values))
            # len_values.append(values)
            df.loc[i, key] = np.array(values)
            # print(key, values)
        
        # df.loc[i] = np.array(len_values)
        
        if i == 20: 
            break 
    # print(new)
    # print(new[start - 1: start + length - 1])

    # df.plot()

    legend_handles = []
    colors = plt.cm.Set1.colors
    desired_columns = df.columns
    for column, color in zip(desired_columns, colors):
        for ind, cell in df[column].items():
            if isinstance(cell, (list, np.ndarray)) and np.ndim(cell) > 0 and len(cell) > 0:
                plotted, = plt.plot([ind] * len(cell), cell, '.', color=color)
        legend_handles.append(plotted)
        # break 
    plt.legend(legend_handles, desired_columns)
    plt.show()

    # for key, values in dict_letter.items(): 
    #     print(key)
    #     xdiff = [values[n]-values[n-1] for n in range(1,len(values))]
    #     print(xdiff)


def runPart2Old(): 
    # seed = "bvprqkfh"
    seed = "abcde"
    # start = 1316 + 100000000000000
    start = 60   + 100000000000000
    # start = 100
    length = 8

    df = pd.DataFrame(columns=['a', 'b', 'c', 'd', 'e'])
    df.loc[1] = [np.array(1), np.array(1), np.array(1), np.array(1), np.array(1)]

    # df = pd.DataFrame(columns=['b', 'v', 'p', 'r', 'q', 'k', 'f', 'h'])
    # df.loc[1] = [[1], [1], [1], [1], [1], [1], [1], [1]]

    new = seed
    generate_characters = len(seed)
    i = 1
    step = 0

    # pbar = tqdm(total = start+1)

    while generate_characters <= start + length: 

        # df.loc[1] = [[1], [1], [1], [1], [1], [1], [1], [1]]

        print(f"STEP {i}")
        # print("string:", new)
        add = new[:i]
        # print("add:", add)
        new += add[::-1]
        # print("string before rm:", new)
        step += 1 
        new = new[1:]
        # print("string after rm:", new)
        i += 1
        generate_characters += len(add)

        # dict_letter = {}
        # idx = 1
        # for char in new: 
        #     if char in dict_letter.keys(): 
        #         list_idx = dict_letter[char]
        #         list_idx.append(idx)
        #         dict_letter.update({char: list_idx})
        #     else: 
        #         dict_letter.update({char: [idx]})
        #     idx += 1

        # dict_letter = {key: value for key, value in sorted(dict_letter.items())}
        # # print(dict_letter)

        # len_values = []
        # for key, values in dict_letter.items(): 
        #     xdiff = [values[n]-values[n-1] for n in range(1,len(values))]
        #     # print(key, xdiff)
        #     len_values.append(values)
        #     # len_values.append(len(values))
        #     # print(key, values)

        #     print(i, np.array(values))

        #     df.loc[i, key] = np.array(values)
        
        if i == 14142135: 
            break 
    
    # df.plot()

    # print(df)

    # legend_handles = []
    # colors = plt.cm.Set1.colors
    # desired_columns = df.columns
    # for column, color in zip(desired_columns, colors):
    #     for ind, cell in df[column].items():
    #         if isinstance(cell, (list, np.ndarray)) and np.ndim(cell) > 0 and len(cell) > 0:
    #             plotted, = plt.plot([ind] * len(cell), cell, '.', color=color)
    #     legend_handles.append(plotted)
    #     # break 
    # plt.legend(legend_handles, desired_columns)
    # plt.show()

        
    # print(new)
    first_idx_str = generate_characters - len(new)
    # print(first_idx_str)
    new_start = start - first_idx_str
    # print(new_start)
    new_end = start + length - first_idx_str
    # print(new_end)
    print(new[new_start - 1: new_end - 1])


# a [1, 6,  13, 19, 26, 27, 36, 46, 51, 57, 63, 69, 76,  82, 90, 96, 97,  98, 105]
# b [2, 8,  17, 24, 32, 41, 42, 53, 65, 78, 85, 92, 100, 107]
# c [3, 7,  11, 12, 18, 21, 25, 28, 29, 33, 37, 38, 47,  48, 52, 58, 59,  61, 64, 70, 71, 74, 77, 83, 84, 88,  91,  99,  103, 106]
# d [4, 10, 15, 22, 30, 34, 39, 44, 49, 55, 60, 67, 73,  80, 87, 94, 102, 109]
# e [5, 9,  14, 16, 20, 23, 31, 35, 40, 43, 45, 50, 54,  56, 62, 66, 68,  72, 75, 79, 81, 86, 89, 93, 95, 101, 104, 108, 110]


# 123456789
# 123456789 1
# 123456789 1 32
# 123456789 1 32 543
# 123456789 1 32 543 7654
# 123456789 1 32 543 7654 98765
# 123456789 1 32 543 7654 98765 319876
# 123456789 1 32 543 7654 98765 319876 5231987
# 123456789 1 32 543 7654 98765 319876 5231987 34523198
# 123456789 1 32 543 7654 98765 319876 5231987 34523198 673452319
# 123456789 1 32 543 7654 98765 319876 5231987 34523198 673452319 4567345231
# 123456789 1 32 543 7654 98765 319876 5231987 34523198 673452319 4567345231 89456734523

# 123456789132543765498765319876523198734523198673452319456734523189456734523678945673452
# 1234567891325437654987653198765231987345231986734523194567345231894567345236789456734523567894567345
# 123456789132543765498765319876523198734523198673452319456734523189456734523678945673452356789456734591356789456734