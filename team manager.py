class Team:
    def __init__(self):
        self.Name = []
        self.Pos = []
        self.Number = []
        self.Age = []

    def add_player (self, name, pos, number, age):
        self.Name.append(name)
        self.Pos.append(pos)
        self.Number.append(number)
        self.Age.append(age)

    def view_team(self):
        for i in range(len(self.Name)):
            print(f"\nPlayer {i+1}: {self.Name[i]}, Position: {self.Pos[i]}, Number: {self.Number[i]}, Age: {self.Age[i]}")

    def search(self, name):
        if name in self.Name:
            index = self.Name.index(name)
            return index
        else:
            return -1

    def remove_player(self, name):
        if name in self.Name:
            index = self.Name.index(name)
            self.Name.pop(index)
            self.Pos.pop(index)
            self.Number.pop(index)
            self.Age.pop(index)

            print(f"{name} has been removed from the team.")

        else:
            print ("Player Not found.")

def validinput(prompt, input_type=str, min_val=None, max_val=None):
    while True:
        value = input(prompt)
        try:

      
            
            if input_type != str:
                value = input_type(value)

            if min_val is not None and value < min_val:
                print(f"Value must be at least {min_val}.")
                continue
            if max_val is not None and value > max_val:
                print(f"Value cant be greater than {max_val}.")
                continue
            return value
        except ValueError:
                print(f"Pleas enter a valid {input_type.__name__}.")


team = Team()
while True:
    print ("\n---Team Manager---")
    print ("1. Add player")
    print ("2. View Team")
    print ("3. Remove player")
    print ("4. Search player")
    print ("5. Quit")

    choice = validinput("Choose an option 1-5: ", 1, 5)

    if choice == 1:
        name = validinput("Enter players name: ", str)
        while name.strip() == "":
            print ("Name cannot be empty")

        position = validinput("Enter the players position: ", str)
        number = validinput("Enter players jearsey number: ",int, 1, 99)
        age = validinput("Enter the players current age: ",int, 0, 99)

        team.add_player(name, position, number, age)
        print (f"{name} has been added")
    
    elif choice == 2:
        team.view_team

    elif choice == 3:
        name = validinput("Enter players name you want to remove: ", str)
        team.remove_player(name)

    elif choice == 4:
        name = validinput("Enter the players name you want to remove: ", str)
        index = team.search(name)
        if index != -1:
            print (f"Player found: {team.Name[index]}, position: {team.pos[index]}, Number: {team.Number[index]}, Age: {team.Age[index]}")
        else:
            print ("Player not found")

    elif choice == 5:
        print ('Exiting team manager.')
        break