#! /usr/bin/env python3

from enum import Enum

class ZoneType(Enum):
    NORMAL = "normal"
    BLOCKED = "blocked"
    RESTRICTED = "restricted"
    PRIORITY = "priority"
    

    @classmethod
    def from_str(cls, zone_type):
        try:
            return cls(zone_type.lower())
        except ValueError:
            print(f"Unknown zone type: {zone_type}. Defaulting to NORMAL.")
            return cls.NORMAL

class Zone:

    def __init__(self, name, x, y, max_drone=1, zone_type=ZoneType.NORMAL, color=None, distance_to_goal=0):
        self.name = name
        self.zone_type = zone_type
        self.x = x
        self.y = y
        self.max_drone = max_drone
        self.capacity = max_drone
        self.status = "empty"
        self.color = color
        self.distance_to_goal = distance_to_goal


class Connection:
    def __init__(self, start: Zone, end: Zone, capacity=1):
        self.start = start
        self.end = end
        self.capacity = capacity

class Graph:
    def __init__(self):
        self.start_zone = None
        self.goal_zone = None
        self.nb_drones = 0
        self.zones = {}
        self.adj = {}
    
    def add_zone(self, zone: Zone):
        self.zones[zone.name] = zone
        if zone.name not in self.adj:
            self.adj[zone.name] = []

    def add_connection(self, start_name, end_name, capacity=1):
        if start_name in self.zones and end_name in self.zones:
            conn1 = Connection(self.zones[start_name], self.zones[end_name], capacity)
            conn2 = Connection(self.zones[end_name], self.zones[start_name], capacity)
            self.adj[start_name].append(conn1)
            self.adj[end_name].append(conn2)

    def display(self):
        print("Zones:")
        for zonename, zone in self.zones.items():
            print(f"  {zonename}: ({zone.x}, {zone.y}), type: {zone.zone_type}, max_drones: {zone.max_drone}, color: {zone.color}")
        print("Connections:")
        for start, connections in self.adj.items():
            for conn in connections:
                print(f"  {conn.start.name} -> {conn.end.name}, capacity: {conn.capacity}")