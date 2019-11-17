from model import Location, Hub, Customer, Vehicle
import model
import vrp
import visualization
import yaml
from sklearn.cluster import KMeans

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
depot_location = sim_params["depot_location"]
depot_location = Location(depot_location[0], depot_location[1])
hubs = []
customers = []
vehicles = model.generate_vehicles(sim_params["vehicle_amount"], sim_params["vehicle_capacity"])

# Generate random locations for our customers
for i in range(0, sim_params["customer_amount"]):
  location = model.get_random_location(sim_params["area_size_x"], sim_params["area_size_y"])
  customer_locations.append(location)

# Create customer instances with the locations we just generated
customers = model.generate_customers_at_locations(customer_locations, sim_params["customer_demand_variance"])

model.print_list_of_objects(customers) # Print customers for debugging

# Find kmeans-centroids for the customer locations we just generated
# In order to do so, the KMeans needs a list of lists of coordinates,
# i.e. [[3, 4], [6, 2], [1, 6]]
customer_locations_as_lists = []

for location in customer_locations:
  as_list = location.as_list()
  customer_locations_as_lists.append(as_list)

kmeans = KMeans(sim_params["hub_amount"]).fit(customer_locations_as_lists)

# Create a hub for each kmeans-centroid we just determined
for centroid in kmeans.cluster_centers_:
  location = Location(centroid[0], centroid[1])
  hub = Hub(location)
  hubs.append(hub)
  
dummy_depot = sim_params["dummy_depot"]
vehicle_max_travel_dist = sim_params["vehicle_maximum_travel_distance"]
distance_unit = sim_params["distance_unit"]

vrp.solve_vrp(
  dummy_depot,
  depot_location,
  hubs,
  customers,
  vehicles,
  vehicle_max_travel_dist,
  distance_unit)

# Visualize the state of the simulation
# visualization.scatter_plot(customers, hubs)
