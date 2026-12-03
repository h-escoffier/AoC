# Day3 - AoC 2026


def readInput(path): 
    with open(path) as f: 
        content = [line.strip() for line in f.readlines()]
    return content


# Part1
def isSquare(i, j, x, y): 
    # I should read properly the problem... 
    if abs(i - y) == abs(j - x) and abs(i - x) == (j - y):
        return True 
    return False

def noDuplicates(i, j, x, y): 
    if (i, j) == (x, y): 
        return False
    if (i, j) == (x, j): 
        return False
    if (i, y) == (x, j): 
        return False
    if (i, y) == (i, j): 
        return False
    return True 


def isRectangle(pos, forest, squares_coord): 
    i, j = pos
    for x in range(len(forest[j])): 
        if forest[j][x] == "#" and x != i: 
            for y in range(len(forest[i])): 
                if forest[y][i] == "#" and forest[y][x] == "#": 
                    coords = sorted([(i, j), (x, j), (i, y), (x, y)])
                    if isSquare(i, j, x, y): 
                        if not noDuplicates(i, j, x, y): 
                            continue
                        if coords in squares_coord: 
                                continue 
                        squares_coord.append(coords)
    return squares_coord


def runPart1(path): 
    forest = readInput(path)
    squares_coord = []

    for j in range(len(forest)): 
        for i in range(len(forest[0])): 
            pos = (i, j)
            if forest[j][i] == '#': 
                squares_coord = isRectangle(pos, forest, squares_coord)

    print(len(squares_coord))


# 27208 too high 
# 3379 too high 
# 346 too high 


# Part2
def isSquareAdvanced(pos, forest, squares_coord): 
    x1, y1 = pos
    for x2 in range(len(forest)): 
        for y2 in range(len(forest[0])): 
            if forest[x2][y2] == '#': 
                squares_coord = findOtherPoints(x1, y1, x2, y2, forest, squares_coord)
    return squares_coord


def findOtherPoints(y1, x1, y2, x2, forest, squares_coord): 
    delta_x = abs(x1 - x2)
    delta_y = abs(y1 - y2)

    # Still in the grid 
    if 0 <= x1 - delta_y < len(forest) and 0 <= y1 - delta_x < len(forest) and 0 <= x2 - delta_y  < len(forest) and 0 <= y2 - delta_x  < len(forest): 
        # Trees exits
        if forest[y1 - delta_x][x1 - delta_y] == "#" and forest[y2 - delta_x][x2 - delta_y] == "#": 
            # Avoid diamond
            if areDiagonalEqual(x1, y1, x2, y2, x1 - delta_y, y1 - delta_x, x2 - delta_y, y2 - delta_x): 
                coords = sorted([(x1, y1), (x2, y2), (x1 - delta_y, y1 - delta_x), (x2 - delta_y, y2 - delta_x)])
                # Extra check 
                if coords[0] != coords[1] and coords[1] != coords[2] and coords[2] != coords[3]: 
                    if coords not in squares_coord: 
                        squares_coord.append(coords)
    return squares_coord
                

def areDiagonalEqual(x1, y1, x2, y2, x3, y3, x4, y4): 
    dist1 = ((x1 - x4)**2 + (y1 - y4)**2)**(1/2)
    dist2 = ((x2 - x3)**2 + (y2 - y3)**2)**(1/2)
    if dist1 == dist2: 
        return True 
    return False


def runPart2(path): 
    forest = readInput(path)
    squares_coord = []

    for x1 in range(len(forest)): 
        for y1 in range(len(forest[0])): 
            pos = (x1, y1)
            if forest[x1][y1] == '#': 
                squares_coord = isSquareAdvanced(pos, forest, squares_coord)
    
    print(len(squares_coord))
    


if __name__ == '__main__': 
    print('start')
    input_path = '2026/data/input_day03.txt'
    # input_path = '2026/data/input_test.txt'
    runPart1(input_path)
    runPart2(input_path)
    print('end')

