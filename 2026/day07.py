# Day7 - AoC 2026


import csv
import highspy
from highspy import HighsVarType
import matplotlib.pyplot as plt


# Note for 2027: I should use Z3 instead of highspy


def readInput(path): 
    with open(path) as f: 
        content = [line.strip('\n') for line in f.readlines()]
    return content

# Part1
def parseInst(inst): 
    if 'at' in inst: 
        name = inst.split(' ')[0]
        coords = inst.split(' ')[3]
        x, y = coords.split(',')
        return 'at', name, '', '', int(x), int(y)
    if 'between' in inst: 
        name = inst.split(' ')[0]
        t1 = inst.split(' ')[3]
        t2 = inst.split(' ')[5]
        return 'between', name, t1, t2, '', ''
    if 'from' in inst: 
        name = inst.split(' ')[0]
        t = inst.split(' ')[4]
        coords = inst.split(' ')[2]
        x, y = coords.split(',')
        return 'from', name, t, '', int(x), int(y)



def runPart1(path): 
    instructions = readInput(path)
    parse_inst = []
    for inst in instructions: 
        type_inst, name, t1, t2, x, y = parseInst(inst)
        parse_inst.append([type_inst, name, t1, t2, x, y])
    all_process = False
    process_inst = []
    still_inst = parse_inst.copy()
    dict_points = {}
    while not all_process: 
        for inst in still_inst: 
            if inst[0] == 'at': 
                dict_points.update({inst[1]: (inst[4], inst[5])})
                process_inst.append(inst)
            if inst[0] == 'from': 
                if inst[2] in dict_points.keys(): 
                    xt, yt = dict_points[inst[2]]
                    x = xt + inst[4]
                    y = yt + inst[5]
                    dict_points.update({inst[1]: (x, y)})
                    process_inst.append(inst)
            if inst[0] == 'between': 
                if inst[2] in dict_points.keys() and inst[3] in dict_points.keys(): 
                    xt1, yt1 = dict_points[inst[2]]
                    xt2, yt2 = dict_points[inst[3]]
                    x = int((xt1 + xt2) / 2)
                    y = int((yt1 + yt2) / 2)
                    dict_points.update({inst[1]: (x, y)})
                    process_inst.append(inst)
        all_process = True 
        still_inst = []
        for inst in parse_inst:
            if inst in process_inst: 
                continue
            else: 
                still_inst.append(inst)
                all_process =  False 
        if 'SHOVEL' in dict_points: 
            break
    print(dict_points['SHOVEL'])


# Part2
def plotPoints(dict_points): 
    lst_pts = []
    for _, value in dict_points.items(): 
        lst_pts.append(value)

    x, y = zip(*lst_pts)

    print(len(lst_pts))

    plt.scatter(*zip(*lst_pts))
    plt.show()


def runPart2(path): 
    instructions = readInput(path)
    parse_inst = []
    for inst in instructions: 
        type_inst, name, t1, t2, x, y = parseInst(inst)
        parse_inst.append([type_inst, name, t1, t2, x, y])
    all_process = False
    process_inst = []
    still_inst = parse_inst.copy()
    dict_points = {}
    while not all_process: 
        for inst in still_inst: 
            if inst[0] == 'at': 
                dict_points.update({inst[1]: (inst[4], inst[5])})
                process_inst.append(inst)
            if inst[0] == 'from': 
                if inst[2] in dict_points.keys(): 
                    xt, yt = dict_points[inst[2]]
                    x = xt + inst[4]
                    y = yt + inst[5]
                    dict_points.update({inst[1]: (x, y)})
                    process_inst.append(inst)
            if inst[0] == 'between': 
                if inst[2] in dict_points.keys() and inst[3] in dict_points.keys(): 
                    xt1, yt1 = dict_points[inst[2]]
                    xt2, yt2 = dict_points[inst[3]]
                    x = int((xt1 + xt2) / 2)
                    y = int((yt1 + yt2) / 2)
                    dict_points.update({inst[1]: (x, y)})
                    process_inst.append(inst)
        all_process = True 
        still_inst = []
        for inst in parse_inst:
            if inst in process_inst: 
                continue
            else: 
                still_inst.append(inst)
                all_process =  False 
        if len(still_inst) == 571:
            break

    # create the problem
    variable_in_pb = []

    h = highspy.Highs()
    h.setOptionValue("output_flag", False)

    # create the constraints for the points I know 
    for key, value in dict_points.items(): 
        x, y = value
        var_string = f'x_{key} = h.addVariable(lb = {x}, ub = {x}, type=HighsVarType.kInteger)'
        exec(var_string)
        var_string = f'y_{key} = h.addVariable(lb = {y}, ub = {y}, type=HighsVarType.kInteger)'
        exec(var_string)
        variable_in_pb.append(key)

    for inst in still_inst: 
        if inst[0] == 'from': 
            # add the missing variable 
            if inst[1] not in variable_in_pb: 
                key = inst[1]
                var_string = f'x_{key} = h.addVariable(type=HighsVarType.kInteger)'
                exec(var_string)
                var_string = f'y_{key} = h.addVariable(type=HighsVarType.kInteger)'
                exec(var_string)
                variable_in_pb.append(key)
            if inst[2] not in variable_in_pb:
                key = inst[2]
                var_string = f'x_{key} = h.addVariable(type=HighsVarType.kInteger)'
                exec(var_string)
                var_string = f'y_{key} = h.addVariable(type=HighsVarType.kInteger)'
                exec(var_string)
                variable_in_pb.append(key)

            # integrate cte 
            factor_x = inst[4]
            factor_y = inst[5]

            new_cte = f'h.addConstr(x_{inst[1]} == {factor_x} + x_{inst[2]})'
            exec(new_cte)
            new_cte = f'h.addConstr(y_{inst[1]} == {factor_y} + y_{inst[2]})'
            exec(new_cte)

        if inst[0] == 'between': 
             # add the missing variable 
            if inst[1] not in variable_in_pb: 
                key = inst[1]
                var_string = f'x_{key} = h.addVariable()'
                exec(var_string)
                var_string = f'y_{key} = h.addVariable()'
                exec(var_string)
                variable_in_pb.append(key)
            if inst[2] not in variable_in_pb:
                key = inst[2]
                var_string = f'x_{key} = h.addVariable()'
                exec(var_string)
                var_string = f'y_{key} = h.addVariable()'
                exec(var_string)
                variable_in_pb.append(key)
            if inst[3] not in variable_in_pb:
                key = inst[3]
                var_string = f'x_{key} = h.addVariable()'
                exec(var_string)
                var_string = f'y_{key} = h.addVariable()'
                exec(var_string)
                variable_in_pb.append(key)

            new_cte = f'h.addConstr(2 * x_{inst[1]} == (x_{inst[2]} + x_{inst[3]}))'
            exec(new_cte)
            new_cte = f'h.addConstr(2 * y_{inst[1]} == (y_{inst[2]} + y_{inst[3]}))'
            exec(new_cte)

    obj_string = f'h.minimize(x_X)'
    exec(obj_string)
    h.run()
    info = h.getInfo()
    x = info.objective_function_value

    obj_string = f'h.minimize(y_X)'
    exec(obj_string)
    h.run()
    info = h.getInfo()
    y = info.objective_function_value
    
    print(f"({int(x)}, {int(y)})")


if __name__ == '__main__': 
    print('start')
    input_path = '2026/data/input_day07.txt'
    # input_path = '2026/data/input_test.txt'
    runPart1(input_path)
    runPart2(input_path)
    print('end')


# Test & Old approaches
# def runPart2(path): 
#     instructions = readInput(path)
#     parse_inst = []
#     for inst in instructions: 
#         type_inst, name, t1, t2, x, y = parseInst(inst)
#         parse_inst.append([type_inst, name, t1, t2, x, y])
#     all_process = False
#     process_inst = []
#     still_inst = parse_inst.copy()
#     dict_points = {}
#     while not all_process: 
#         print(len(still_inst))
#         # print(still_inst)
#         # print(dict_points)
#         for inst in still_inst: 

#             if inst[1] in dict_points.keys() or inst[2] in dict_points.keys() or inst[3] in dict_points.keys(): 
#                 if inst[1] in dict_points.keys() and inst[2] in dict_points.keys(): 
#                     print('here')
#                 if inst[1] in dict_points.keys() and inst[3] in dict_points.keys(): 
#                     print('here')
#                 if inst[2] in dict_points.keys() and inst[3] in dict_points.keys(): 
#                     print('here')

#             if inst[0] == 'at': 
#                 dict_points.update({inst[1]: (inst[4], inst[5])})
#                 process_inst.append(inst)

#             if inst[0] == 'from': 
#                 if inst[2] in dict_points.keys(): 
#                     xt, yt = dict_points[inst[2]]
#                     x = xt + inst[4]
#                     y = yt + inst[5]
#                     dict_points.update({inst[1]: (x, y)})
#                     process_inst.append(inst)
#                 if inst[1] in dict_points.keys(): 
#                     xt, yt = dict_points[inst[1]]
#                     x = xt - inst[4]
#                     y = yt - inst[5]
#                     dict_points.update({inst[2]: (x, y)})
#                     process_inst.append(inst)
            
#             if inst[0] == 'between': 
#                 if inst[2] in dict_points.keys() and inst[3] in dict_points.keys(): 
#                     xt1, yt1 = dict_points[inst[2]]
#                     xt2, yt2 = dict_points[inst[3]]
#                     x = int((xt1 + xt2) / 2)
#                     y = int((yt1 + yt2) / 2)
#                     dict_points.update({inst[1]: (x, y)})
#                     process_inst.append(inst)
#                 if inst[1] in dict_points.keys() and inst[3] in dict_points.keys(): 
#                     xt1, yt1 = dict_points[inst[3]]
#                     xt2, yt2 = dict_points[inst[1]]
#                     delta_x = (xt1 - xt2) 
#                     delta_y = (yt1 - yt2) 
#                     x = xt2 + delta_x
#                     y = yt2 + delta_y
#                     dict_points.update({inst[2]: (x, y)})
#                     process_inst.append(inst)
#                 if inst[1] in dict_points.keys() and inst[2] in dict_points.keys(): 
#                     xt1, yt1 = dict_points[inst[2]]
#                     xt2, yt2 = dict_points[inst[1]]
#                     delta_x = (xt1 - xt2) 
#                     delta_y = (yt1 - yt2) 
#                     x = xt2 + delta_x
#                     y = yt2 + delta_y
#                     dict_points.update({inst[3]: (x, y)})
#                     process_inst.append(inst)
                                
#         all_process = True 
#         still_inst = []
#         for inst in parse_inst:
#             if inst in process_inst: 
#                 continue
#             else: 
#                 still_inst.append(inst)
#                 all_process =  False 
#         if 'X' in dict_points: 
#             break
#         if len(still_inst) == 507: 
#         # if len(still_inst) == 1: 
#             break 

#     points_counter = {}
#     for inst in still_inst: 
#         pts1, pts2, pts3 = inst[1], inst[2], inst[3]
#         if pts1 in points_counter: 
#             ct = points_counter[pts1]
#             points_counter.update({pts1 : ct + 1})
#         else: 
#             points_counter.update({pts1 : 1})
#         if pts2 in points_counter: 
#             ct = points_counter[pts2]
#             points_counter.update({pts2 : ct + 1})
#         else: 
#             points_counter.update({pts2 : 1})
#         if pts3 in points_counter: 
#             ct = points_counter[pts3]
#             points_counter.update({pts3 : ct + 1})
#         else: 
#             points_counter.update({pts3 : 1})

#     print({k: v for k, v in sorted(points_counter.items(), key=lambda item: item[1])})

#     plotPoints(dict_points)

    # for inst in still_inst: 
    #     pts1, pts2, pts3 = inst[1], inst[2], inst[3]
    #     if pts1 == 'VD' or pts2 == 'VD' or pts3 == 'VD': 
    #         print(inst)

    # with open("2026/dict_points.csv", "w", newline="") as f:
    #     w = csv.DictWriter(f, dict_points.keys())
    #     w.writeheader()
    #     w.writerow(dict_points)

    # for inst in still_inst: 
    #     pts1, pts2, pts3 = inst[1], inst[2], inst[3]
    #     if pts1 in dict_points or pts2 in dict_points or pts3 in dict_points: 
    #         if points_counter[pts1] >= 2 or points_counter[pts2] >= 2 or points_counter[pts3] >= 2: 
    #             print(pts1, points_counter[pts1])
    #             print(pts2, points_counter[pts2])   
    #             print(pts3, points_counter[pts3])   
    #             print(inst)  
    # # print(dict_points['X'])
    # # print(dict_points)

    # print('------')

    # for inst in still_inst: 
    #     pts1, pts2, pts3 = inst[1], inst[2], inst[3]
    #     if pts1 == 'DPG' or pts2 == 'DPG' or pts3 == 'DPG':
    #         print(inst) 