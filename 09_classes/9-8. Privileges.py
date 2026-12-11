
class Privileges:
    """A class to represent a user's privileges."""

    def __init__(self, privileges=None):
        """Initialize the privileges."""
        if privileges is None:
            self.privileges = []
        else:
            self.privileges = privileges

    def show_privileges(self):
        """Display the privileges."""
        print("Privileges:")
        for privilege in self.privileges:
            print(f"- {privilege}")


class Admin:
    """A class to represent an administrator."""

    def __init__(self, first_name, last_name, privileges=None):
        """Initialize an administrator."""
        self.first_name = first_name
        self.last_name = last_name
        self.privileges = Privileges(privileges)


admin = Admin(
    "Ada",
    "Lovelace",
    ["can add posts", "can delete posts", "can ban users"],
)
admin.privileges.show_privileges()
