# Day6 - AoC 2026


import networkx as nx 
import pandas as pd


def readInput(path): 
    with open(path) as f: 
        content = [line.strip('\n').split('-') for line in f.readlines()]
    return content


# Part1
def splitSecond(lights): 
    return lights.split(',')


def runPart1(path): 
    grid = readInput(path)

    G = nx.Graph()
    nodes = []

    for lights in grid: 
        in_light = lights[0]
        out_light = lights[1].split(',')
        if in_light not in nodes: 
            G.add_node(in_light)
        for out in out_light: 
            if out not in nodes: 
                G.add_node(in_light)
            G.add_edge(in_light, out)
    closeness = nx.closeness_centrality(G)
    max = 0
    best = ''
    for key, value in closeness.items(): 
        if value >= max: 
            max = value
            best = key
    # print(closeness)
    print(best, value)

        
# 1045 too high 


# Part2

def identifyCorners(G): 
    corners = []
    for node in list(G.nodes): 
        # print(G.edges(node))
        if len(G.edges(node)) == 2: 
            corners.append(node)
    return corners


def identifyBorders(G): 
    borders = []
    for node in list(G.nodes): 
        # print(G.edges(node))
        if len(G.edges(node)) == 3: 
            borders.append(node)
    return borders


def stratifyGrpah(G, corners, borders): 
    # exit()
    point = corners[0]
    list_border = [point]
    while point not in corners[1:]: 
        connected = list(G.neighbors(point))
        # print(connected)
        # print(connected)
        if len(connected) == 2:
            point = connected[0] # End of the border
            list_border.append(point)
        # elif len(connected) == 2: 
        #     point = connected[0]
        #     list_border.append(point)
        else: # connected to 3 
            for next_p in connected: 
                if (next_p in borders or next_p in corners) and next_p not in list_border: 
                    point = next_p
                    list_border.append(point)
                    break
        # print(list_border)
    return list_border


def createNextLine(G, all_rows, process_nodes, borders, corners): 
    last_row = all_rows[-1]
    
    # find start point 
    connected = list(G.neighbors(last_row[0]))
    for point in connected: 
        if point not in process_nodes: 
            start = point
            break 

    point = start
    new_row = [point]

    # rm point from borders or corners
    connected = list(G.neighbors(point))

    if len(connected) == 3: 
        borders.remove(point)
        line_type = 'border'
    elif len(connected) == 2: 
        corners.remove(point)
        line_type = 'corner'
    else: 
        print('error')
        exit()

    # if len(new_row) == len(last_row): 
    if line_type == 'border':         
        while point not in borders:
            connected = list(G.neighbors(point))
            # print(point, connected)
            find = False
            for n_point in connected: 
                if n_point in process_nodes: 
                    continue
                else: 
                    n_connected = list(G.neighbors(n_point))
                    for future_co in n_connected: 
                        if future_co in process_nodes:
                            # print('selected: ', n_point, ' process_node: ', process_nodes) 
                            process_nodes.append(point)
                            point = n_point
                            find = True 
                            break
                    if find: 
                        new_row.append(point)
                        break 
    
    # last lign
    if line_type == 'corner': 
        # print(process_nodes)
        # exit() 
        while point not in corners:
            # print(point)
            connected = list(G.neighbors(point))
            # print(point, connected, process_nodes)
            find = False
            for n_point in connected: 
                if n_point in process_nodes: 
                    continue
                else: 
                    n_connected = list(G.neighbors(n_point))
                    for future_co in n_connected: 
                        if future_co in process_nodes: 
                            process_nodes.append(point)
                            point = n_point
                            find = True 
                            break
                    if find: 
                        new_row.append(point)
                        break 

    return new_row, process_nodes, borders, corners
            

def runPart2(path):
    grid = readInput(path)
    G = nx.Graph()
    nodes = []

    for lights in grid: 
        in_light = lights[0]
        out_light = lights[1].split(',')
        if in_light not in nodes: 
            G.add_node(in_light)
        for out in out_light: 
            if out not in nodes: 
                G.add_node(in_light)
            G.add_edge(in_light, out)

    # reconstruct 
    corners = identifyCorners(G)
    borders = identifyBorders(G)

    row = stratifyGrpah(G, corners, borders)
    all_rows = [row]
    process_nodes = row.copy()

    # print(row)
    # exit()

    # print(row)

    while len(all_rows) * len(all_rows[0]) != G.number_of_nodes(): 
        # print('row ', row)
        # print(all_rows)
        new_line, process_nodes, borders, corners = createNextLine(G, all_rows, process_nodes, borders, corners)
        process_nodes += new_line
        all_rows.append(new_line)
        row = new_line
        # print('new line:', row)

        # print(len(all_rows) * len(all_rows[0]), G.number_of_nodes())
    # printGraph(all_rows) 

    df = pd.DataFrame(all_rows)
    df.to_csv('2026/day06.csv', index=False, header=False)
    # Final step have been done manually


def printGraph(all_rows): 
    for row in all_rows: 
        print(row)


if __name__ == '__main__': 
    print('start')
    input_path = '2026/data/input_day06.txt'
    # input_path = '2026/data/input_test.txt'
    # runPart1(input_path)
    runPart2(input_path)
    print('end')
