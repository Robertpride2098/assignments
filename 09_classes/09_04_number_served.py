# this is tough and difficult 7/10
# Robert pride

class Restaurant:
    """A simple attempt to model a restaurant."""

    def __init__(self, restaurant_name, food_type, location, price_range):
        """Initialize name + cuisine type attributes."""
        self.restaurant_name = restaurant_name
        self.food_type = food_type
        self.location = location
        self.price_range = price_range
        self.number_served = 0

    def describe_restaurant(self):
        """Display a summary of the restaurant."""
        print(f'The restaurant name is {self.restaurant_name} and the food type is {self.food_type}.')

    def set_number_served(self, number_served):
        """Set the number of customers that have been served."""
        self.number_served = number_served

    def increment_number_served(self, additional_customers):
        """Add to the number of customers that have been served."""
        self.number_served += additional_customers

    def can_you_take_a_date(self):
        if self.price_range < 30:
            print("You'll need more money than that, sir or ma'am.")
        else:
            print("Right this way, sir or ma'am; we have a table ready for you.")


python_cafe = Restaurant('Python Cafe', 'Italian', 'Main Street', 25)

print(f"Robert's restaurant is {python_cafe.restaurant_name}")
print(f"Robert's restaurant serves {python_cafe.food_type} cuisine.")
print(f"Robert's restaurant is located at {python_cafe.location}.")
print(f"Robert's restaurant has a price range of {python_cafe.price_range}.")
python_cafe.describe_restaurant()
python_cafe.can_you_take_a_date()