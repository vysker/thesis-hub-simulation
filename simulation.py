from model import Location, Hub, Customer, Vehicle
import model
import yaml
from sklearn.cluster import KMeans
import matplotlib.pyplot as plot

# Get simulation parameters
sim_params = {}

with open("parameters.yml", "r") as stream:
  try:
    sim_params = yaml.safe_load(stream)
  except yaml.YAMLError as e:
    print("Failed to load 'parameters.yml' file. Reason:")
    print(e)
    exit(-1)

# Optionally apply a user-defined seed.
# If set, the simulation should be deterministic, i.e. the outcome is identical.
if "random_seed" in sim_params:
  model.set_seed(sim_params["random_seed"])

# Initialize simulation data
locations = []
customer_locations = []
hubs = []
customers = []

# Generate random locations for our customers
for i in range(0, sim_params["customer_amount"]):
  location = model.get_random_location(sim_params["area_size_x"], sim_params["area_size_y"])
  customer_locations.append(location)

# Create customer instances with the locations we just generated
customers = model.generate_customers_at_locations(customer_locations)

# Find kmeans-centroids for the customer locations we just generated
# In order to do so, the KMeans needs a list of lists of coordinates,
# i.e. [[3, 4], [6, 2], [1, 6]]
customer_locations_as_lists = []

for i in range(0, sim_params["customer_amount"]):
  as_list = customer_locations[i].as_list()
  customer_locations_as_lists.append(as_list)

kmeans = KMeans(sim_params["hub_amount"]).fit(customer_locations_as_lists)

# Create a hub for each kmeans-centroid we just determined
for i in range(0, sim_params["hub_amount"]):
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
for i in range(0, sim_params["customer_amount"]):
  x = customer_locations[i].x
  y = customer_locations[i].y
  customer_locations_x.append(x)
  customer_locations_y.append(y)

# Same thing, but now for the hubs
hub_locations_x = []
hub_locations_y = []
for i in range(0, sim_params["hub_amount"]):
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
