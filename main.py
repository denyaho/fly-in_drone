#! /usr/bin/env python3

from flyin.core.graph import Graph, Zone, Connection
from flyin.parser.parser import Parser
from flyin.solver.astar import AStarSolver

if __name__ == "__main__":
    parser = Parser()
    graph = Graph()
    try:
        parser.read_file("maps/easy/01_linear_path.txt", graph)
    except Exception as e:
        print(e)
    solver = AStarSolver(graph)

##    graph.display()
##    graph.solve()