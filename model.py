import random

class Location:
  """ Represents an x and y coordinate in an arbitray space. So, technically a vector """

  def __init__(self, x, y):
    self.x = x
    self.y = y

  def as_list(self):
    return [self.x, self.y]

  def __str__(self):
    return '<x:{}, y:{}>'.format(self.x, self.y)


class Hub:
  def __init__(self, location):
    self.location = location


class Vehicle:
  def __init__(self, id, location, capacity):
    self.id = id
    self.location = location
    self.capacity = capacity

  def __str__(self):
    return '<{}, capacity: {}, {}>'.format(self.id, self.capacity, self.location)


class Customer:
  def __init__(self, id, location, demand):
    self.id = id
    self.location = location
    self.demand = demand

  def __str__(self):
    return '<{}, demand: {}, {}>'.format(self.id, self.demand, self.location)


def set_seed(seed):
  random.seed(seed)

def generate_customers_at_locations(locations, demand_variance):
  """ Creates a customer for each location. Why? Because you want to reuse locations, with changing demands. """
  result = []
  idCount = 0
  for location in locations:
    idCount += 1
    id = "Customer " + str(idCount)
    demand = random.randint(demand_variance[0], demand_variance[1])
    customer = Customer(id, location, demand)
    result.append(customer)
  return result

def generate_vehicles(amount, capacity):
  result = []
  idCount = 0
  for i in range(0, amount):
    idCount += 1
    id = "Vehicle " + str(idCount)
    location = Location(0, 0) # Irrelevant at this moment
    vehicle = Vehicle(id, location, capacity)
    result.append(vehicle)
  return result

def get_random_location(max_x, max_y):
  """ Generates a location where the values of x and y are between zero and their respective max value """
  x = random.randint(0, max_x)
  y = random.randint(0, max_y)
  return Location(x, y)

def print_list_of_objects(list):
  for obj in list:
    print('{}'.format(obj))
