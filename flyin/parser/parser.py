#! /usr/bin/env python3

from flyin.core.graph import Graph, Zone, Connection, ZoneType
import re
from enum import Enum


class Parser:
    def __init__(self):
        self.nb_drones_pattern = re.compile(r'nb_drones:\s*(\d+)$')
        self.start_hub_pattern = re.compile(r'start_hub:\s*(\w+)\s+(\d+)\s+(\d+)\s+\[color=(\w+)\]$')
        self.end_hub_pattern = re.compile(r'end_hub:\s*(\w+)\s+(\d+)\s+(\d+)\s+\[color=(\w+)\]$')
        self.hub_pattern = re.compile(r'hub:\s*(\w+)\s+(\d+)\s+(\d+)\s+\[(.*)\]$')
        self.connection_pattern = re.compile(r'connection:\s*(\w+)-(\w+)(\s*\[(.*)\])?$')

    def read_file(self, file_path, graph):
        try:
            with open(file_path, 'r') as f:
                self.parse(f, graph)
        except FileNotFoundError:
            raise FileNotFoundError(f"file is not found: {file_path}")
        except PermissionError:
            raise PermissionError(f"cannot read file due to permission error: {file_path}")
        except ValueError as e:
            raise ValueError(e)
        except Exception as e:
            raise Exception(f"An error occurred: {e}") 
        
    def parse(self, lines, graph):
        for number, line in enumerate(lines):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            self._process_line(number, line, graph)

    def _process_line(self, number, line, graph):
        
        nb_drones_pattern_match = self.nb_drones_pattern.match(line)

        start_hub_match = self.start_hub_pattern.match(line)

        end_hub_match = self.end_hub_pattern.match(line)

        hub_match = self.hub_pattern.match(line)

        connection_match = self.connection_pattern.match(line)
        if nb_drones_pattern_match:
            graph.nb_drones = int(nb_drones_pattern_match.group(1))
        elif start_hub_match:
            name = start_hub_match.group(1)
            x, y = int(start_hub_match.group(2)), int(start_hub_match.group(3))
            color = start_hub_match.group(4)
            start_zone = Zone(name, x, y, 0, color=color)
            graph.add_zone(start_zone)
            graph.start_zone = start_zone
        
        elif end_hub_match:
            name = end_hub_match.group(1)
            x, y = int(end_hub_match.group(2)), int(end_hub_match.group(3))
            color = end_hub_match.group(4)
            end_zone = Zone(name, x, y, 0, color=color)
            graph.add_zone(end_zone)
            graph.goal_zone = end_zone
        
        elif hub_match:
            option = hub_match.group(4)
            zone_type, color, max_drones = self._parse_options(option)
            x, y = int(hub_match.group(2)), int(hub_match.group(3))
            name = hub_match.group(1)
            graph.add_zone(Zone(name, x, y, max_drones, zone_type, color))
        
        elif connection_match:
            self._parse_connection(connection_match, graph)
        elif not line or line.startswith("#"):
            pass
        else:
            raise ValueError(f"Line {number}: Unrecognized line format: '{line}'")

    def _parse_options(self, option_str):
        zone_pattern = r'zone=(\w+)'
        match_zone = re.search(zone_pattern, option_str)
        raw_zone = match_zone.group(1) if match_zone else "normal"
        zone_type = ZoneType.from_str(raw_zone)
        color_pattern = r'color=(\w+)'
        match_color = re.search(color_pattern, option_str)
        if match_color:
            color = match_color.group(1)
        else:
            color = None
        drone_pattern = r'max_drones=(\d+)'
        max_drones = 1
        match_drone = re.search(drone_pattern, option_str)
        if match_drone:
            max_drones = int(match_drone.group(1))
        return zone_type, color, max_drones
    
    def _parse_connection(self, match, graph):
        start, end = match.group(1), match.group(2)
        option_str = match.group(4) if match.group(4) else ""
        capacity_pattern = r'max_link_capacity=(\d+)'
        match_capacity = re.search(capacity_pattern, option_str)
        capacity = int(match_capacity.group(1)) if match_capacity else 1
        graph.add_connection(start, end, capacity)
    