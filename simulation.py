import random
from sklearn.cluster import KMeans
import matplotlib.pyplot as plot


class Location:
  def __init__(self, x, y):
    self.x = x
    self.y = y

  def as_list(self):
    return [self.x, self.y]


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


def generate_customers_at_locations(locations):
  """ Creates a customer for each location. Why? Because you want to reuse locations, with changing demands. """
  amount = len(locations)
  result = []

  for i in range(0, amount):
    id = "Customer " + str(i)

    customer = Customer(id, location)
    result.append(customer)

  return result


def get_random_location(max_x, max_y):
  """ Generates a location where the values of x and y are between zero and their respective max value """
  x = random.randint(0, area_size_x)
  y = random.randint(0, area_size_y)
  return Location(x, y)


# Program input
area_size_x = 100
area_size_y = 100
customer_amount = 10
hub_amount = 3

# Initialize simulation variables
locations = []
customer_locations = []
hubs = []
customers = []

# Generate random locations for our customers
for i in range(0, customer_amount):
  location = get_random_location(area_size_x, area_size_y)
  customer_locations.append(location)

# Create customer instances with the locations we just generated
customers = generate_customers_at_locations(customer_locations)

# Find kmeans-centroids for the customer locations we just generated
# In order to do so, the KMeans needs a list of lists of coordinates,
# i.e. [[3, 4], [6, 2], [1, 6]]
customer_locations_as_lists = []

for i in range(0, customer_amount):
  as_list = customer_locations[i].as_list()
  customer_locations_as_lists.append(as_list)

kmeans = KMeans(hub_amount).fit(customer_locations_as_lists)

# Create a hub for each kmeans-centroid we just determined
for i in range(0, hub_amount):
  centroid = kmeans.cluster_centers_[i]
  location = Location(centroid[0], centroid[1])
  hub = Hub(location)
  hubs.append(hub)


# Create a scatter plot
# We will have to do some data transformation to accomodate matplotlib

# Get customer location x and y coordinates as separate lists,
# i.e. one for the x-axis and one for the y-axis
customer_locations_x = []
customer_locations_y = []
for i in range(0, customer_amount):
  x = customer_locations[i].x
  y = customer_locations[i].y
  customer_locations_x.append(x)
  customer_locations_y.append(y)

# Same thing, but now for the hubs
hub_locations_x = []
hub_locations_y = []
for i in range(0, hub_amount):
  x = hubs[i].location.x
  y = hubs[i].location.y
  hub_locations_x.append(x)
  hub_locations_y.append(y)

# Plot the customers and hubs with separate colors and labels
fig, ax = plot.subplots()
plot.scatter(customer_locations_x, customer_locations_y, c="green", label="Customer")
plot.scatter(hub_locations_x, hub_locations_y, c="orange", label="Hub")

# Configure some generic plot settings
plot.xlabel("x")
plot.ylabel("y")
plot.legend()
plot.grid(True)
plot.show()
