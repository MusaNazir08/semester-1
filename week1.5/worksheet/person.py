# Worksheet 1.5: Person class

from datetime import date

class Person:
    """
    A Person, with a name and a date of birth.
    """
    def __init__(self, name, birth):
        """Creates a Person with a name and date of birth."""
        if type(name) != str or type(birth) != date:
            raise TypeError 

        if name == "":
            raise ValueError

        self.name = name
        self.birth = birth

    # Write a constructor here to create and initialize name and
    # birth fields (see README.md for further details)

    # Implement methods initials() and is_birthday() here
    def initials(self):
        ''' Returns a persons initials'''
        return "".join(part[0].upper() for part in self.name.split())

    def is_birthday(self):
        """Returns True if today is the person's birthday."""
        today = date.today()
        return self.birth.day == today.day and self.birth.month == today.month

    # (see README.md for further details)
