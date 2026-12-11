# sandwiches 
# robert pride 
# difficulty 7/10 - very hard 



def make_sandwich(*items):
    """Summarize the items on a sandwich order."""
    print("Making a sandwich with the following items:")
    for item in items:
        print(f"- {item}")
    print()


make_sandwich("ham", "cheese")
make_sandwich("turkey", "lettuce", "tomato")
make_sandwich("peanut butter", "jelly", "banana", "honey")
