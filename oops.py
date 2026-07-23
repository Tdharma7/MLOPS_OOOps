class employee:
  #special method , constructor
  def __init__(self): # --> used to define our attributes
    self.id=123
    self.salary=25000
    self.designation="Manager"

#create an obj/instance of the class

sam=employee()

# we can also call the attributes inside the class using object (
print(sam.id)
# it will print 123
print (sam.salary)
#it will print 25000

# if we define a function inside a class it is called method:

def travel(self,destination):
  print("f"Employee is now travelling to {destination}")

print(sam.travel(jangaon))
# it will print Employee is now travelling to jangaon.

# we can also call a method using object(Sam)
#here init method will be executing automatically just after you initialte the object 
# use of constructor
-- They instanty create or initializes them selves -- like when u connect instagram ( it automatically connects to internet and other clouds those can be defined in 
constructors.


when u print(type(sam))
# output as class main employee






