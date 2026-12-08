import re
from AdventOfCodeUtils.args_module import parse_arguments
from AdventOfCodeUtils.input_module import parse_input
from collections import deque, namedtuple
from enum import Enum, auto, unique
from z3 import Real,Solver,sat

class TYPE(Enum):
    AT = auto()
    FROM = auto()
    BETWEEN = auto()

class Instruction:
    def __init__(self,name,instruction_type,arg1,arg2):
        self.name = name
        self.instruction_type = instruction_type
        self.arg1 = arg1
        self.arg2 = arg2
    
    def __str__(self):
        return f'{self.name}: {self.instruction_type.name} -> ({self.arg1}, {self.arg2})'

def parse_instructions(input):
    instructions = []
    locations = set()
    for line in input:
        match input:
            case _ if (m := re.match(r"(\w+) is at (\d+),(\d+)",line)):
                name = m.group(1)
                instruction_type = TYPE.AT
                x = int(m.group(2))
                y = int(m.group(3))
                instructions.append(Instruction(name, instruction_type, x, y))
                locations.add(name)
            case _ if (m := re.match(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)",line)):
                name = m.group(1)
                instruction_type = TYPE.FROM
                from_loc = m.group(4)
                x = int(m.group(2))
                y = int(m.group(3))
                instructions.append(Instruction(name, instruction_type, from_loc, (x,y)))
                locations.add(name)
                locations.add(from_loc)
            case _ if (m := re.match(r"(\w+) is between (\w+) and (\w+)",line)):
                name = m.group(1)
                instruction_type = TYPE.BETWEEN
                loc1 = m.group(2)
                loc2 = m.group(3)
                instructions.append(Instruction(name, instruction_type, loc1, loc2))
                locations.add(name)
                locations.add(loc1)
                locations.add(loc2)
            case _:
                raise ValueError("Invalid instruction")
    return instructions,locations

def predecessors_exist(node,instructions,locations):
    instruction = next((i for i in instructions if i.name == node), None)
    match instruction.instruction_type:
        case TYPE.FROM:
            return instruction.arg1 in locations
        case TYPE.BETWEEN:
            return instruction.arg1 in locations and instruction.arg2 in locations
        case TYPE.AT:
            return True

def calculate_position(node,instructions,locations):
    instruction = next((i for i in instructions if i.name == node), None)
    match instruction.instruction_type:
        case TYPE.FROM:
            loc = locations[instruction.arg1]
            dist = instruction.arg2
            return tuple(x+y for x,y in zip(loc, dist))
        case TYPE.BETWEEN:
            pos1 = locations[instruction.arg1]
            pos2 = locations[instruction.arg2]
            return tuple(((x+y)//2) for x,y in zip(pos1, pos2))
        case TYPE.AT:
            return (instruction.arg1, instruction.arg2)

#Traverse the graph of instructions to find all nodes that are relevant to the location of the start node with BFS
def do_bfs(instructions, start_node):
    relevant_nodes = set([start_node])
    nodes_list = deque([start_node])
    while nodes_list:
        node = nodes_list.popleft()
        instruction = next((l for l in instructions if l.name == node), None)
        match instruction.instruction_type:
            case TYPE.FROM:
                from_node = instruction.arg1
                if from_node not in relevant_nodes:
                    relevant_nodes.add(from_node)
                    nodes_list.append(from_node)
            case TYPE.BETWEEN:
                node1 = instruction.arg1
                node2 = instruction.arg2
                if node1 not in relevant_nodes:
                    relevant_nodes.add(node1)
                    nodes_list.append(node1)
                if node2 not in relevant_nodes:
                    relevant_nodes.add(node2)
                    nodes_list.append(node2)
    return relevant_nodes

#Now that the traversal is done, we can rebuild the location of SHOVEL
#remove all nodes with a location from relevant_nodes
#Pull a node from the relevant_nodes set and check if its predecessor(s) are in locations
    #See if there's a deterministic way to do this. Maybe based on instruction type.
#If yes, calculate its location based on the instruction type, add it to locations, and remove it from relevant_nodes
#If not, return it to relevant_nodes and pick a different node
def parse_node_locations(nodes, instructions):
    locations = {}
    while nodes:
        node = next((i for i in nodes if predecessors_exist(i, instructions, locations)), None)
        if node is None:
            raise ValueError("No node found with predecessors in locations")
        location = calculate_position(node, instructions, locations)
        locations[node] = location
        nodes.remove(node)
    return locations

def solve_constraints(instructions, locations, target):
    Location = namedtuple('Location', 'x y')
    location_var = { name:Location(Real(f"{name}_x"),Real(f"{name}_y")) for name in locations }
    s = Solver()

    for l in location_var.values():
        s.add(l.x >= 0, l.y >= 0)

    for instruction in instructions:
        match instruction.instruction_type:
            case TYPE.AT:
                s.add(location_var[instruction.name].x == instruction.arg1)
                s.add(location_var[instruction.name].y == instruction.arg2)
            case TYPE.FROM:
                s.add(location_var[instruction.name].x == location_var[instruction.arg1].x + instruction.arg2[0])
                s.add(location_var[instruction.name].y == location_var[instruction.arg1].y + instruction.arg2[1])
            case TYPE.BETWEEN:
                s.add(2*location_var[instruction.name].x == location_var[instruction.arg1].x + location_var[instruction.arg2].x)
                s.add(2*location_var[instruction.name].y == location_var[instruction.arg1].y + location_var[instruction.arg2].y)

    if s.check() != sat:
        print("No solution found!")
        exit(1)
    
    m = s.model()
    x = m.eval(location_var[target].x).as_long()
    y = m.eval(location_var[target].y).as_long()
    return f'{x},{y}'

def puzzle1(input):
    end_node = 'SHOVEL'
    instructions,locations = parse_instructions(input)
    relevant_nodes = do_bfs(instructions, end_node)
    locations = parse_node_locations(relevant_nodes, instructions)
    #print(locations)
    print(locations[end_node])
    return

def puzzle2(input):
    end_node = 'X'
    instructions,locations = parse_instructions(input)
    coord = solve_constraints(instructions, locations, end_node)
    print(coord)
    return

def main():
    args = parse_arguments()
    parse_input(puzzle1, puzzle2, puzzle=args.puzzle, test=args.test, style="line")
    

if __name__ == "__main__":
    main()