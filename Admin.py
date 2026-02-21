class Admin:
    def __init__(self, user):
        self.user = user
        self.privileges = []

    def __str__(self):
        return self.user

    def show_privileges(self):
        if self.user.lower() in ["admin", "root"]:
            self.privileges.append("You are eligible to edit, delete, and add.")
        else:
            self.privileges.append("Sorry, you are not eligible as a root user.")
        print(self.privileges)


# Create an instance
user = Admin("Admin")

# Print the user name
print(user)

# Call the method
user.show_privileges()
