# this is tough and difficult 7/10
# Robert pride

class restaurant:
    """A simple attempt to model a restaurant."""

    def __init__(self, restaurant_name, food_type, location, price_range):
        """Initialize name + cuisine type attributes."""
        self.restaurant_name = restaurant_name
        self.food_type = food_type
        self.location = location
        self.price_range = price_range

    def describe_restaurant(self):
        """Display a summary of the restaurant."""
        print(f'The restaurant name is {self.restaurant_name} and the food type is {self.food_type}.')

    def can_you_take_a_date(self):
        if self.price_range < 30:
            print("You'll need more money than that, sir or ma'am.")
        else:
            print("Right this way, sir or ma'am; we have a table ready for you.")


class IceCreamStand(restaurant):
    """A restaurant that specializes in ice cream."""

    def __init__(self, restaurant_name, food_type, location, price_range,
                 flavors):
        """Initialize the restaurant and its ice cream flavors."""
        super().__init__(restaurant_name, food_type, location, price_range)
        self.flavors = flavors

    def display_flavors(self):
        """Display the available ice cream flavors."""
        print("Available ice cream flavors:")
        for flavor in self.flavors:
            print(f"- {flavor}")


python_cafe = restaurant('Python Cafe', 'Italian', 'Main Street', 25)

print(f"Robert's restaurant is {python_cafe.restaurant_name}")
print(f"Robert's restaurant serves {python_cafe.food_type} cuisine.")
print(f"Robert's restaurant is located at {python_cafe.location}.")
print(f"Robert's restaurant has a price range of {python_cafe.price_range}.")
python_cafe.describe_restaurant()
python_cafe.can_you_take_a_date()

ice_cream_stand = IceCreamStand(
    'Robert\'s Ice Cream Stand', 'Ice Cream', 'Main Street', 15,
    ['Vanilla', 'Chocolate', 'Strawberry'])
ice_cream_stand.display_flavors()