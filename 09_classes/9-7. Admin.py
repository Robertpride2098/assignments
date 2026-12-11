# users
# robert pride
# difficulty 5/10 easy as pie


class User:
    """Represent a user profile."""

    def __init__(self, first_name, last_name, username, email, location):
        self.first_name = first_name
        self.last_name = last_name
        self.username = username
        self.email = email
        self.location = location
        self.login_attempts = 0

    def describe_user(self):
        """Print a summary of the user's information."""
        print(f"Name: {self.first_name} {self.last_name}")
        print(f"Username: {self.username}")
        print(f"Email: {self.email}")
        print(f"Location: {self.location}")

    def greet_user(self):
        """Print a personalized greeting."""
        print(f"Hello, {self.first_name}! Welcome back.")

    def increment_login_attempts(self):
        """Increment the number of login attempts by one."""
        self.login_attempts += 1

    def reset_login_attempts(self):
        """Reset the number of login attempts to zero."""
        self.login_attempts = 0


class Admin(User):
    """Represent an administrator with special privileges."""

    def __init__(self, first_name, last_name, username, email, location):
        super().__init__(first_name, last_name, username, email, location)
        self.privileges = [
            "can add post",
            "can delete post",
            "can ban user",
        ]

    def show_privileges(self):
        """List the administrator's privileges."""
        print("Administrator privileges:")
        for privilege in self.privileges:
            print(f"- {privilege}")


user_1 = User("Alice", "Johnson", "ajohnson", "alice@example.com", "Seattle")
user_2 = User("Marco", "Reyes", "mreyes", "marco@example.com", "Austin")
user_3 = User("Priya", "Shah", "pshah", "priya@example.com", "Boston")

for user in (user_1, user_2, user_3):
    user.describe_user()
    user.greet_user()
    print()

user_1.increment_login_attempts()
user_1.increment_login_attempts()
user_1.increment_login_attempts()
print(f"Login attempts: {user_1.login_attempts}")

user_1.reset_login_attempts()
print(f"Login attempts after reset: {user_1.login_attempts}")

