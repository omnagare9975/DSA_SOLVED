class animal:
    @staticmethod
    def welcome():
        return "Welcome to Home boys"
    @staticmethod
    def firstThing():
        return "First Thing First"
        
class live(animal):
    def __init__(self,name,sound):
        self.name = name
        self.sound = sound
        
       
class raptials(live):
    def __init__(self, name, sound):
        super().__init__(name, sound) 
    
    
    
class earth(raptials , animal):
    def __init__(self, name, sound):
        super().__init__(name, sound)



ps3 = earth("cat", "meaow")

print(ps3.firstThing())
print(ps3.name)





        