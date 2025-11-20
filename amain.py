import random


class Field:
    def __init__(self, size, ships):
        self.size = size
        self.grid = []
        for _ in range(size):
            self.grid.append([None] * size)
        self.ships_alive = ships

    def display(self, show_ships=False):
        letters = "ABCDEFGHIJ"
        letter_string = "    "
        for letter in letters:
            letter_string += letter + " "

        print(letter_string)
        for i, row in enumerate(self.grid):
            display_row = ""
            for cell in row:
                if cell is None or (cell is not None and not show_ships):
                    display_row += "O "
                else:
                    display_row += "■ "
            if i + 1 != 10:
                print(i + 1, " ", display_row)
            else:
                print(i + 1, "", display_row)


class BattleshipGame:
    def __init__(self):
        self.size = 10
        self.ships = 5

        self.player_field = Field(self.size, self.ships)
        self.computer_field = Field(self.size, self.ships)

    def place_ships_randomly(self, field, num_ships):
        for _ in range(num_ships):
            placed = False
            while not placed:
                coords = (random.randint(0, self.size - 1), random.randint(0, self.size - 1))
                if self.is_valid_ship_placement(field, coords):
                    field.grid[coords[0]][coords[1]] = "S"
                    placed = True

    def is_valid_ship_placement(self, field, coords, ship_length=1, ):
        x, y = coords

        for i in range(ship_length + 2):
            for j in range(-1, 2):
                for k in range(-1, 2):
                    new_x, new_y = x + j, y + k
                    if 0 <= new_x < self.size and 0 <= new_y < self.size and field.grid[new_x][new_y] == "S":
                        return False
        return True

 def player_turn(self, x, y):
        hit = self.computer_field.check_hit(x, y)
        if hit:
            print("Вы попали!")
        else:
            print("Вы промазали")

    def computer_turn(self):
        valid_shot = False
        while not valid_shot:
            x = random.randint(0, self.size - 1)
            y = random.randint(0, self.size - 1)
            if self.player_field.grid[x][y] is None:
                valid_shot = True
        hit = self.player_field.check_hit(x, y)
        if hit:
            print("Игорь попал")
        else:
            print("Игорь промазал.")

def play(self):
    print("Расстановка кораблей компьютера:")
    self.place_ships_randomly(self.computer_field, self.ships )
    self.computer_field.display()

    print("Расстановка ваших кораблей:")
    self.place_ships_randomly(self.computer_field, self.ships )
    self.computer_field.display()

    while True:
        try:
            coordinates = input("Ваши координаты (буква строки и номер столбца, например B5): ").strip().upper()
            x = int(coordinates[1:]) - 1
            y = ord(coordinates[0]) - ord('A')
        except (ValueError, IndexError):
            print("Неверные координаты, повторите попытку.")
            continue

        if self.computer_field.ships_alive == 0:
            print("я растроен ты выиграл")
            break

        self.computer_turn()
        if self.player_field.ships_alive == 0:
            print("я рад ты проиграл")
            break


if __name__ == "__main__":
    game = BattleshipGame()
    game.play()