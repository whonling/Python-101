import random

HORIZONTAL = "ABCDE"

# This is player ship coordinates, using dictionary (Key: ship name, Value: list of coordinates)
# to call dictionary, use d[key]/d.get(key)

PLAYER_LAYOUTS = {
    1:  {"Cruiser": ["B2", "C2", "D2"],"Destroyer": ["A4", "A5"]},
    2:  {"Cruiser": ["C1", "C2", "C3"],"Destroyer": ["E4", "E5"]},
    3:  {"Cruiser": ["A3", "B3", "C3"],"Destroyer": ["D1", "E1"]},}

# this is computer coordinates

COMPUTER_LAYOUTS = {
    1: {"Cruiser": ["A1", "B1", "C1"],"Destroyer": ["E2", "E3"]},
    2: {"Cruiser": ["C3", "C4", "C5"],"Destroyer": ["A1", "A2"]},
    3: {"Cruiser": ["B5", "C5", "D5"],"Destroyer": ["E1", "E2"]},}

# Logic for board display, if shots = ship location then display x, if shots miss then display o
# if shot not in the board,then repeat the input.

def display_board(ships, shots, show_ships):
    print("  " + " ".join(HORIZONTAL))
    for i in range(1, 6):
        row = []
        for j in HORIZONTAL:
            position = j + str(i)
            ship = ""
            for name in ships:
                if position in ships[name]:
                    ship = name
            if position in shots:
                if ship:
                    row.append("x")
                else:
                    row.append("o")
            elif show_ships and ship:
                row.append("s")
            else:
                row.append(".")
         
        print(f"{i}" + " " + " ".join(row)) # this line print the row with the number and the row list
        
# display_board(PLAYER_LAYOUTS[player_layout], [], True) -> this one print the board with the ships

def player_shoot():
    while True:
        shot = str(input("Enter your shot (A1/B3/etc.): ").upper())
        if shot in [f"{letter}{number}" for letter in HORIZONTAL for number in range(1, 6)]:
            return shot

        else:
            print("Error: system will randomly choose a shot for yourself")
            shot = random.choice([f"{letter}{number}" for letter in HORIZONTAL for number in range(1, 6)])
            print(f"Your shot is: {shot}")
            return shot

def computer_shoot(previous_shots):
    available_shots = [
        f"{letter}{number}"
        for letter in HORIZONTAL
        for number in range(1, 6)
        if f"{letter}{number}" not in previous_shots
    ]
    shot = random.choice(available_shots)
    print(f"Computer shot is: {shot}")
    return shot

def computer_next_shot_if_hit(shot, previous_shots):
    row = int(shot[1])
    col = HORIZONTAL.index(shot[0]) + 1
    possible_shots = []
    
    if row > 1:
        possible_shots.append(f"{HORIZONTAL[col-1]}{row-1}")
    if row < 5:
        possible_shots.append(f"{HORIZONTAL[col-1]}{row+1}")
    if col > 1:
        possible_shots.append(f"{HORIZONTAL[col-2]}{row}")
    if col < 5:
        possible_shots.append(f"{HORIZONTAL[col]}{row}")

    available_shots = [cell for cell in possible_shots if cell not in previous_shots]
    return random.choice(available_shots) if available_shots else None

def check_if_hit(ships, shot, shooter):
    for name in ships:
        if shot in ships[name]:
            print(f"Hit! {shooter} hit the {name}.")
            return True
    print(f"{shooter} missed.")
    return False

def all_ships_sunk(ships, shots):
    return all(
        position in shots
        for ship_positions in ships.values()
        for position in ship_positions
    )

# call this line then it will check whether one side hit the other side's ship or not.

# TO call the game 
player_name = input("Enter your name: ")
print(f"Welcome, {player_name} to Battleship, let's the game begin!")

player_layout =random.choice(range(1,4))
computer_layout = int(input("Choose layout for computer (1, 2, or 3): "))

if computer_layout not in [1, 2, 3]:
    print("I will choose a random layout for the computer.")
    computer_layout = random.choice(range(1,4))

print(f"-----------{player_name}'s Board-----------")
display_board(PLAYER_LAYOUTS[player_layout], [], True)

def playing():
    player_shot_storage = []
    computer_shot_storage = []
    next_computer_shot = None

    while True:
        player_shot = player_shoot()
        if player_shot not in player_shot_storage:
            player_shot_storage.append(player_shot)
            check_if_hit(COMPUTER_LAYOUTS[computer_layout], player_shot, "You")
            print("-----------Computer's Board-----------")
            display_board(COMPUTER_LAYOUTS[computer_layout], player_shot_storage, False)
            if all_ships_sunk(
                COMPUTER_LAYOUTS[computer_layout], player_shot_storage
            ):
                print(f"{player_name} sank all the computer's ships. You win!")
                break
        else:
            print("You just hit the same location, no compensation for that!!!")

        # False means the computer's ship locations stay hidden.

        print(f"-----------{player_name}'s Board-----------")
        if next_computer_shot is None:
            computer_shot = computer_shoot(computer_shot_storage)
        else:
            computer_shot = next_computer_shot
            print(f"Computer shot is: {computer_shot}")

        computer_shot_storage.append(computer_shot)
        computer_hit = check_if_hit(
            PLAYER_LAYOUTS[player_layout], computer_shot, "Computer"
        )
        if computer_hit:
            next_computer_shot = computer_next_shot_if_hit(
                computer_shot, computer_shot_storage
            )
        else:
            next_computer_shot = None

        display_board(PLAYER_LAYOUTS[player_layout], computer_shot_storage, True)
        if all_ships_sunk(PLAYER_LAYOUTS[player_layout], computer_shot_storage):
            print("The computer sank all your ships. You lose!")
            break

if __name__ == "__main__": 
    playing()


