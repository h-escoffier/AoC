# Day4 - AoC 2026


import itertools
import numpy as np


def readInput(path): 
    with open(path) as f: 
        content = [line.strip() for line in f.readlines()]
    return content


# Part1
def findMinSeq(barcode): 
    # https://cs.stackexchange.com/questions/79182/im-looking-for-an-algorithm-to-find-unknown-patterns-in-a-string
    d={}
    patterns = []
    for sublen in range(1, int(len(barcode)/1) + 1):
        for i in range(0,len(barcode)-sublen + 1):
            sub = barcode[i:i+sublen]
            cnt = barcode.count(sub)
            if cnt >= 1 and sub not in d:
                d[sub] = cnt
            if sub not in patterns: 
                patterns.append(sub)            
    return patterns


def isMissing(barcode): 
    for letter in barcode: 
        if letter == '?': 
            return True
    return False


def gapfillPattern(pattern): 
    colors = ['r', 'g', 'b', 'o', 'y', 'v']
    repl = pattern.count('?')
    possibilities = list(itertools.product(colors, repeat=repl))
    generate_patterns = []
    for possibility in possibilities: 
        n_pattern = ''
        i = 0 
        for letter in pattern: 
            if letter == '?': 
                n_pattern += possibility[i]
                i += 1
            else: 
                n_pattern += letter
        generate_patterns.append(n_pattern)
    return generate_patterns
                
        
def findCost(patterns, barcode):
    for pattern in patterns: 
        i = 1
        if isMissing(pattern): 
            new_patterns = gapfillPattern(pattern)
            for new_pattern in new_patterns: 
                augmented_pattern = new_pattern*100
                i = 1
                for letter_p ,letter in zip(augmented_pattern, barcode): 
                    if letter == letter_p or letter == '?': 
                        if i == len(barcode): 
                            return int(len(augmented_pattern) / 100)
                        i += 1
                        continue
                    else: 
                        break 
                    
        else: 
            augmented_pattern = pattern*100
            for letter_p ,letter in zip(augmented_pattern, barcode): 
                if letter == letter_p or letter == '?': 
                    if i == len(barcode): 
                        return int(len(augmented_pattern) / 100)
                    i += 1
                    continue
                else: 
                    break 
    
    print('Error')

    
def runPart1(path): 
    barcodes = readInput(path)
    total = 0 

    for barcode in barcodes: 
        if list(set(barcode)) == ['?']: 
            cost = 1
        else: 
            patterns = findMinSeq(barcode)
            cost = findCost(patterns, barcode)
        total += cost 
    print(total)

         
 # 8173 too high 


# Part2
def chunks(barcode, size): 
    new = ''
    i = 0  
    chunks = []
    for color in barcode: 
        new += color
        i += 1
        if i == size: 
            chunks.append(new)
            new = ''
            i = 0
    chunks.append(new)
    return chunks
         

def foldingString(barcode): 
    for i in range(2, len(barcode) + 1): 
        valid = True
        fold_strings = chunks(barcode, i)
        for j in range(len(fold_strings[0])): 
            color = fold_strings[0][j]
            for fold in fold_strings: 
                if j >= len(fold): 
                    continue
                elif fold[j] == color or fold[j] == '?' or color == '?': 
                    continue 
                else: 
                    valid = False
                    break 
        if valid: 
            return i

    
def runPart2(path): 
    barcodes = readInput(path)
    long_barcode = ''
    for barcode in barcodes: 
        long_barcode += barcode
    i = foldingString(long_barcode)
    print(i)


if __name__ == '__main__': 
    print('start')
    input_path = '2026/data/input_day04.txt'
    # input_path = '2026/data/input_test.txt'
    runPart1(input_path)
    runPart2(input_path)
    print('end')

