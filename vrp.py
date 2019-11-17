from model import Location, Hub, Customer, Vehicle
import model
import math
from ortools.constraint_solver import routing_enums_pb2, pywrapcp

def get_demands(customers, num_hubs):
  """ Returns a list of the demands of the customers, taking into account the empty demands for hubs/depots in the distance matrix """
  demands = [0] * (num_hubs + 1) # Pad out the demand for hubs/depots
  for customer in customers:
    demands.append(customer.demand)
  return demands
  
def get_capacities(vehicles):
  capacities = []
  for vehicle in vehicles:
    capacities.append(vehicle.capacity)
  return capacities

def distance(location, other_location):
  """ Returns the Euclidean distance between two locations """
  # Python 3.8 introduces `math.dist()`. But ORTools doesn't support 3.8 yet. Hence this solution.
  dx = location.x - other_location.x
  dy = location.y - other_location.y
  dist = math.sqrt(dx * dx + dy * dy)
  return round(dist)

def get_distance_matrix(dummy_depot, depot_location, hubs, customers):
  distance_matrix = []
  all_locations = [] # Collection of all entity locations (depot, hubs, customers)
  all_locations.append(depot_location) # First, add depot
  for hub in hubs:
    all_locations.append(hub.location) # Then add hubs
  for customer in customers:
    all_locations.append(customer.location) # Finally, add customers
    
  # model.print_list_of_objects(all_locations) # Print all locations for debugging

  all_locations_iterator = iter(all_locations)
  if dummy_depot is True:
    # Add zeroes for the first row of the distance_matrix
    next(all_locations_iterator)
    distance_matrix.append([0] * len(all_locations))

  for location in all_locations_iterator:
    distances = []
    for other_location in all_locations:
      dist = distance(location, other_location)
      distances.append(dist)
    distance_matrix.append(distances)
  return distance_matrix

def print_distance_matrix(matrix):
  i = 0
  for distances in matrix:
    joined_distances = ',\t\t'.join(str(dist) for dist in distances)
    print('{}:\t{}'.format(i, joined_distances))
    i += 1

def print_vrp_solution(vehicles, manager, routing, solution, distance_unit):
  max_route_distance = 0
  vehicle_id = 0
  for vehicle in vehicles:
    index = routing.Start(vehicle_id)
    plan_output = 'Route for {}:\n'.format(vehicle_id, vehicle)
    route_distance = 0
    while not routing.IsEnd(index):
      plan_output += ' {} -> '.format(manager.IndexToNode(index))
      previous_index = index
      index = solution.Value(routing.NextVar(index))
      route_distance += routing.GetArcCostForVehicle(
        previous_index, index, vehicle_id)

    plan_output += '{}\n'.format(manager.IndexToNode(index))
    plan_output += 'Distance of route: {}{}\n'.format(route_distance, distance_unit)
    print(plan_output)
    max_route_distance = max(route_distance, max_route_distance)
    vehicle_id += 1

  print('Maximum of the route distances: {}{}\n'.format(max_route_distance, distance_unit))

def print_vrp_solution_with_demand(vehicles, demands, manager, routing, solution, distance_unit):
  total_distance = 0
  total_load = 0
  vehicle_id = 0
  for vehicle in vehicles:
      index = routing.Start(vehicle_id)
      plan_output = 'Route for {}:\n'.format(vehicle)
      route_distance = 0
      route_load = 0
      while not routing.IsEnd(index):
          node_index = manager.IndexToNode(index)
          route_load += demands[node_index]
          plan_output += ' {} Load({}) -> '.format(node_index, route_load)
          previous_index = index
          index = solution.Value(routing.NextVar(index))
          route_distance += routing.GetArcCostForVehicle(
              previous_index, index, vehicle_id)
      plan_output += ' {} Load({})\n'.format(manager.IndexToNode(index),
                                                route_load)
      plan_output += 'Distance of the route: {}{}\n'.format(route_distance, distance_unit)
      plan_output += 'Load of the route: {}\n'.format(route_load)
      print(plan_output)
      total_distance += route_distance
      total_load += route_load
      vehicle_id += 1
  print('Total distance of all routes: {}{}'.format(total_distance, distance_unit))
  print('Total load of all routes: {}'.format(total_load))

def solve_vrp(dummy_depot, depot_location, hubs, customers, vehicles, vehicle_max_travel_dist, distance_unit):
  distance_matrix = get_distance_matrix(dummy_depot, depot_location, hubs, customers)
  num_locations = len(distance_matrix)
  num_vehicles = len(vehicles)
  num_hubs = len(hubs)
  demands = get_demands(customers, num_hubs)
  capacities = get_capacities(vehicles)
  starts = []
  ends = []
  print_distance_matrix(distance_matrix) # Print distance matrix for debugging

  def distance_callback(from_index, to_index):
    """ Returns the distance betweent the given nodes """
    from_node = manager.IndexToNode(from_index)
    to_node = manager.IndexToNode(to_index)
    return distance_matrix[from_node][to_node]
  
  def demand_callback(from_index):
    """ Returns the demand of the given node """
    from_node = manager.IndexToNode(from_index)
    return demands[from_node]

  # Determine start and end points
  for i in range(1, num_vehicles + 1):
    position = max(1, i % num_vehicles)
    ends.append(0) # Depot is always at the first index of the distance matrix
    starts.append(position) # Hubs always come after the depot in the distance matrix

  manager = pywrapcp.RoutingIndexManager(num_locations, num_vehicles, starts, ends)
  routing = pywrapcp.RoutingModel(manager)

  transit_callback_index = routing.RegisterTransitCallback(distance_callback)
  demand_callback_index = routing.RegisterUnaryTransitCallback(demand_callback)

  routing.SetArcCostEvaluatorOfAllVehicles(transit_callback_index)

  # Distance constraint
  dimension_name = 'Distance'
  routing.AddDimension(
    transit_callback_index,
    0, # Slack
    vehicle_max_travel_dist,
    True, # Start cumulative at zero
    dimension_name)
  distance_dimension = routing.GetDimensionOrDie(dimension_name)
  distance_dimension.SetGlobalSpanCostCoefficient(100)

  # Demand constraint
  routing.AddDimensionWithVehicleCapacity(
    demand_callback_index,
    0, # Slack
    capacities,
    True, # Start cumulative at zero
    'Capacity')

  search_parameters = pywrapcp.DefaultRoutingSearchParameters()
  search_parameters.first_solution_strategy = (
    routing_enums_pb2.FirstSolutionStrategy.PATH_CHEAPEST_ARC)

  solution = routing.SolveWithParameters(search_parameters)

  if solution:
    print_vrp_solution_with_demand(vehicles, demands, manager, routing, solution, distance_unit)
  else:
    print(""" Failed to find a VRP solution. Possible reasons are:
     - Vehicle capacity is too low to suit the demand
     - Vehicle max travel distance is too low
     - Solution took too long to find""")
    exit(-1)
