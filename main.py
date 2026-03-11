class parrot:
    species="bird"
    
    def __init__(self,name,age):
        self.name=name
        self.age=age
        
blu=parrot("blu",17)
bluey=parrot("bluey",4)

print("blu is a {}".format(blu.species))
print("bluey is a {}".format(bluey.species))

print("{} is {} years old".format(blu.name,blu.age))
print("{} is {} years old".format(bluey.name,bluey.age))
    