# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Drone pathfinding simulator. Multiple drones must navigate from a start hub to an end hub through a graph of zones, respecting capacity constraints.

## Commands

Makefile targets are stubs — fill them in as needed:

```bash
python main.py          # Run the simulator
```

## Architecture

**Data flow:** Map file (`.txt`) → `Parser` → `Graph` → `Solver` → simulation output

### Core modules

- `flyin/core/graph.py` — `ZoneType` (NORMAL/BLOCKED/RESTRICTED/PRIORITY), `Zone`, `Connection`, `Graph` (undirected adjacency list)
- `flyin/parser/parser.py` — Regex-based parser for map files; builds a `Graph` from text
- `flyin/solver/a-star.py` — Abstract `Solver` base class + `AStarSolver`; Euclidean distance heuristic already implemented in `calc_distance_to_goal()`
- `flyin/core/drone.py` — Drone state (empty, to be implemented)
- `flyin/simulator/engine.py` — Simulation engine (empty, to be implemented)

### Map file format

```
nb_drones: 2
start_hub: start 0 0 [color=green]
hub: waypoint1 1 0 [zone=normal color=blue max_drones=3]
end_hub: goal 3 0 [color=red]
connection: start-waypoint1 [max_link_capacity=2]
```

Zone types affect traversal cost: `normal=1 turn`, `restricted=2 turns`. Blocked zones are impassable.

### Map difficulty levels

`maps/easy/`, `maps/medium/`, `maps/hard/`, `maps/challenger/` — progressively complex topologies testing dead ends, loops, capacity constraints, and zone-type optimization.
