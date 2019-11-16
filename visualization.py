import matplotlib.pyplot as plot

def scatter_plot(customers, hubs):
  """ Creates a scatter plot that renders customer and hub locations """
  # We will have to do some data transformation to accomodate matplotlib

  # Get customer location x and y coordinates as separate lists,
  # i.e. one for the x-axis and one for the y-axis
  customer_locations_x = []
  customer_locations_y = []
  for customer in customers:
    x = customer.location.x
    y = customer.location.y
    customer_locations_x.append(x)
    customer_locations_y.append(y)

  # Same thing, but now for the hubs
  hub_locations_x = []
  hub_locations_y = []
  for hub in hubs:
    x = hub.location.x
    y = hub.location.y
    hub_locations_x.append(x)
    hub_locations_y.append(y)

  # Plot the customers and hubs with separate colors and labels
  # fig, ax = plot.subplots()
  plot.scatter(customer_locations_x, customer_locations_y, c="green", label="Customer")
  plot.scatter(hub_locations_x, hub_locations_y, c="orange", label="Hub")

  # Configure some generic plot settings
  plot.xlabel("x")
  plot.ylabel("y")
  plot.legend()
  plot.grid(True)
  plot.show()
