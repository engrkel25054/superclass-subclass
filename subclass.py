import datetime

# Superclass
class Person(object):

    def __init__(self, name):
        """Assumes name a string. Create a person"""
        self._name = name
        try:
            last_blank = name.rindex(" ")
            self._last_name = name[last_blank+1:]
        except:
            self._last_name = name
        self._birthday = None


    def get_name(self):
        """Returns self's full name"""
        return self._name


    def get_last_name(self):
        """Returns self's last name"""
        return self._last_name


    def set_birthday(self, birthdate):
        """Assumes birthdate is type of datetime.date
           Sets self's birthday to birthdate"""
        self._birthday = birthdate


    def get_age(self):
        """Returns self's current age in days"""
        if self._birthday == None:
            raise ValueError
        return (datetime.date.today() - self._birthday).days

    def __lt__(self, other):
        """Assume other a Person
           Returns True if self precedes other in alphabetical order,
           and False otherwise. Comparison is based on last names,
           but if these are the same full names are compared."""
        if self._last_name == other._last_name:
            return self._name < other._name
        return self._last_name < other._last_name


    def __str__(self):
        """Returns self's name"""
        return self._name


# Subclass, inherits from Person class
class Politician(Person):
    """A politician is a person who can belong to a political party."""
    def __init__(self, name, party = None):
        """Name and party are strings"""
        super().__init__(name)
        self._party = party


    def get_party(self):
        """Returns the party to which self belongs"""
        return self._party


    def might_agree(self, other):
        """Returns True if self and other belong to the same party; False otherwise
           or at least one of them does not belong to a party"""
        if self._party == None or other._party == None:
            return True
        return self._party == other._party


candidate_1 = Politician("Vico Sotto")
candidate_2 = Politician("Sara Duterte", "Hugpong ng Pagbabago")
candidate_3 = Politician("Martin Romualdez", "Lakas CMD")
candidate_4 = Politician("Bong Go", "Hugpong ng Pagbabago")


print(candidate_1.get_name() + "\'s party,", candidate_1.get_party())
print(candidate_2.get_name() + "\'s party,", candidate_2.get_party())
print(candidate_3.get_name() + "\'s party,", candidate_3.get_party())
print(candidate_4.get_name() + "\'s party,", candidate_4.get_party())

print(candidate_1.get_name(), "and", candidate_2.get_name(), "might agree?", candidate_1.might_agree(candidate_2))
print(candidate_2.get_name(), "and", candidate_3.get_name(), "might agree?", candidate_2.might_agree(candidate_3))
print(candidate_4.get_name(), "and", candidate_2.get_name(), "might agree?", candidate_4.might_agree(candidate_2))
