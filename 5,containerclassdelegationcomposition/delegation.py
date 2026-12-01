#Delegation means one object passes a particular task or responsibility to another object.
#In simple words, instead of performing the task itself, one class uses another class's method.

class Engine :

    def start(self):
        print("engine is started")
              
class car:

    def __init__(self):
        self.engine=Engine()


    def start_car(self):
        return self.engine.start()


c1=car()

c1.start_car()
    