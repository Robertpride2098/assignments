# user profile
# robert pride
# difficulty 1/10 easy as pie 





def make_car(manufacturer, model, **options):
    """Store information about a car in a dictionary."""
    car = {
        "manufacturer": manufacturer,
        "model": model,
    }
    car.update(options)
    return car
car = make_car("Subaru", "Frontback", color="Green", tow_package=False)
print(car)