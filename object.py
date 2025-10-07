class Father:
    hair_color= 'white'
    def music(self):
        print("Kuthu paatu!")
class Mother:
    hair_color = 'black'
    eye_color="blue"
    def music(self):
        print("Melody paatu!")
class Child (Father, Mother):
    no_of_legs = 2
child = Child()
child.music()
