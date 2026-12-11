# this is tough and difficult 7/10
# Robert pride

class User:
    """A simple model of a user."""

    def __init__(self, first_name, last_name):
        """Initialize the user's name attributes."""
        self.first_name = first_name
        self.last_name = last_name
        self.login_attempts = 0

    def increment_login_attempts(self):
        """Increment the number of login attempts by one."""
        self.login_attempts += 1

    def reset_login_attempts(self):
        """Reset the number of login attempts to zero."""
        self.login_attempts = 0


user = User('Robert', 'Pride')

user.increment_login_attempts()
user.increment_login_attempts()
user.increment_login_attempts()
print(f"Login attempts: {user.login_attempts}")

user.reset_login_attempts()
print(f"Login attempts after reset: {user.login_attempts}")