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
  def __init__(self, location):
    self.location = location


class Customer:
  def __init__(self, id, location):
    self.id = id
    self.location = location


def set_seed(seed):
  random.seed(seed)

def generate_customers_at_locations(locations):
  """ Creates a customer for each location. Why? Because you want to reuse locations, with changing demands. """
  idCount = 0
  result = []

  for location in locations:
    idCount += 1
    id = "Customer " + str(idCount)

    customer = Customer(id, location)
    result.append(customer)

  return result

def get_random_location(max_x, max_y):
  """ Generates a location where the values of x and y are between zero and their respective max value """
  x = random.randint(0, max_x)
  y = random.randint(0, max_y)
  return Location(x, y)

def print_list_of_objects(list):
  for obj in list:
    print('{}'.format(obj))
