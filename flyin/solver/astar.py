
from abc import ABC, abstractmethod
from flyin.core.graph import Graph, Zone, Connection, ZoneType

INF = float('inf')

class ReservationTable:

    def __init__(self):
        self._zone_table: dict[int, dict[str, int]] = {}
    
    def is_available(self, time: int, zone: Zone):
        count = self._zone_table.get(time, {}).get(zone.name, 0)
        return count < zone.max_drone
    
    def reserve(self, time: int, zone: Zone):
        if time not in self._zone_table:
            self._zone_table[time] = {}
        self._zone_table[time][zone.name] = self._zone_table[time].get(zone.name, 0) + 1

class Solver(ABC):

    @abstractmethod
    def solve(self, graph: Graph):
        pass

class AStarSolver(Solver):
    def __init__(self, graph: Graph):
        self.graph = graph
        self.calc_distance_to_goal()

    def calc_distance_to_goal(self):
        goal = self.graph.goal_zone
        start = self.graph.start_zone
        gx, gy = goal.x, goal.y
        for zone in self.graph.zones.values():
            if start is zone:
                zone.distance_to_goal = 0
                continue
            zx, zy = zone.x, zone.y
            distance = ((gx - zx) ** 2 + (gy - zy) ** 2)
            zone.distance_to_goal = distance

    def solve(self, graph: Graph):
        print("Solving with A* algorithm...")
        table = ReservationTable()
        for drone in range(1, graph.nb_drones + 1):
            time = 0
            dist = self.dist_init(graph)
            visited = []
            for _ in range(len(graph.zones)):
                min_dist = INF
                min_zone = None
                for zone in graph.zones.values():
                    if table.is_available(time, zone) and dist[zone] < min_dist:
                        min_dist = dist[zone]
                        min_zone = zone
                if min_zone is None:
                    time += 1
                    continue
                for connection in graph.adj[min_zone.name]:
                    if connection.end in visited:
                        continue
                    next_zone = connection.end
                    if next_zone.zone_type == "blocked":
                        continue
                    if next_zone.zone_type == "restricted":
                        cost = 2
                    if next_zone.zone_type == "priority":
                        cost = 0.5
                    if next_zone.zone_type == "normal":
                        cost = 1
                    if dist[next_zone] > dist[min_zone] + cost + next_zone.distance_to_goal:
                        dist[next_zone] = dist[min_zone] + cost + next_zone.distance_to_goal
                table.reserve(time, min_zone)
                time += 1 
                visited.append(min_zone)

    def dist_init(self, graph: Graph):
        dist = {}
        for zone in graph.zones.values():
            if zone is graph.start_zone:
                dist[zone] = 0
            else:
                dist[zone] = INF
        return dist
        # Implement A* algorithm here
        
