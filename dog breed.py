class dogs:
    species="mammal"
    def __init__(self,name,age):
        self.name=name
        self.age=age
chow_chow=dogs("Chow Chow",5)
pomerian=dogs("Pomerian",7)
print("{} is a {}.".format(chow_chow.name,chow_chow.species))
print("{} is a {}.".format(pomerian.name,pomerian.species))
print("{} is {} years old.".format(chow_chow.name,chow_chow.age))
print("{} is {} years old.".format(pomerian.name,pomerian.age))