# Day1 - AoC 2026


def read_input(path): 
    with open(path) as f: 
        content = [int(line.strip()) for line in f.readlines()]
    return content


# Part1
def run_part1(path): 
    content = read_input(path)
    nb, count = [], []

    for elm in content: 
        if elm in nb: 
            i = nb.index(elm)
            count[i] += 1
        else: 
            nb.append(elm)
            count.append(1) 
    
    max1, max2, max3 = sorted(count, reverse=True)[:3]
    
    print(max1, max2, max3) # 🦆 ties

    product = 1
    seen = []
    
    for i in range(len(count)):
        if count[i] == max1 or count[i] == max2 or count[i] == max3: 
            if nb[i] not in seen: 
                seen.append(nb[i])
                product *= nb[i]
    
    print(product)
    

# Part2
def run_part2(path): 
    content = read_input(path)
    nb, count = [], []

    for elm in content: 
        if elm in nb: 
            i = nb.index(elm)
            count[i] += 1
        else: 
            nb.append(elm)
            count.append(1) 
    
    min1, min2, min3 = sorted(count)[:3]
    
    product = 1
    seen = []
        
    for i in range(len(count)):
        if count[i] == min1 or count[i] == min2 or count[i] == min3: 
            if nb[i] not in seen: 
                seen.append(nb[i])
                product *= nb[i]
        
    print(product)


if __name__ == '__main__': 
    print('start')
    input_path = '2026/data/input_day1.txt'
    # input_path = '2026/data/input_test.txt'
    run_part1(input_path)
    run_part2(input_path)
    print('end')

