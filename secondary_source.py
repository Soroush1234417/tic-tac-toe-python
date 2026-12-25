import json
import os
import random
import sys
import time
from abc import ABC, abstractmethod


class GameBase(ABC):
    """Abstract base class defining the interface for starting the game flow."""

    @abstractmethod
    def run(self):
        pass


class PlayerBase(ABC):
    """Abstract base class for human and AI players."""

    @abstractmethod
    def make_move(self):
        pass


class Game_Menu(GameBase):
    """Handles main menu navigation, difficulty selection, and user setup."""

    __slots__ = [
        "__board_size",
        "__choice",
        "__cpu_char",
        "__game_mode",
        "__menu_data",
        "__movement",
        "__player1_char",
        "__player2_char",
        "__player_char",
        "__turn",
    ]

    def __init__(self):
        self.__choice = None
        self.__game_mode = None
        self.__board_size = None
        self.__player_char = None
        self.__cpu_char = None
        self.__player1_char = None
        self.__player2_char = None
        self.__turn = None
        self.__movement = 0
        self.__menu_data = {}

    def run(self):
        self.menu()
        self.select_level()
        self.collect_user_data()
        self.make_menu_data_dict()
        manager = Game_Manager(self.__menu_data)
        manager.start()

    def make_menu_data_dict(self):
        self.__menu_data["choice"] = self.__choice
        self.__menu_data["game_mode"] = self.__game_mode
        self.__menu_data["board_size"] = self.__board_size
        self.__menu_data["player_char"] = self.__player_char
        self.__menu_data["player1_char"] = self.__player1_char
        self.__menu_data["player2_char"] = self.__player2_char
        self.__menu_data["cpu_char"] = self.__cpu_char
        self.__menu_data["movement"] = self.__movement
        self.__menu_data["turn"] = self.__turn

    def menu(self):
        os.system("cls" if os.name == "nt" else "clear")
        print("\t" * 5, "TIC TAC TOE")
        print("GAME MENU\n--------")
        print("1- Continue previous game")
        print("2- Start new game")
        print("3- Exit")
        self.choice = input("Enter your choice: ")
        if self.__choice == "1":
            loader = file_operation()
            game = loader.load_game()
            if game:
                previous_story = Game_Manager(game, existing_board=game["Board"])
                previous_story.start()
                return
            else:
                print("No saved game found.")
                time.sleep(1.3)
                self.menu()
        elif self.choice == "2":
            return
        elif self.choice == "3":
            print("Game closed.")
            sys.exit()

    def select_level(self):
        os.system("cls" if os.name == "nt" else "clear")
        print("GAME LEVEL\n-------------")
        print("1- Easy")
        print("2- Medium")
        print("3- Hard")
        print("4- 1 v 1")
        print("5- Back")
        self.game_mode = input("Enter game level: ")
        if self.game_mode == "5":
            self.run()

    def collect_user_data(self):
        os.system("cls" if os.name == "nt" else "clear")
        print("START\n------")
        if self.game_mode == "4":
            self.player1_char = input("Enter Player 1 character (X/O): ").upper()
            self.__player2_char = "X" if self.player1_char == "O" else "O"
        else:
            self.player_char = input("Enter your character (X/O): ").upper()
            self.__cpu_char = "X" if self.player_char == "O" else "O"

        self.board_size = self.get_board_size()

    def get_board_size(self):
        board_size_input = input("Enter board size (min 3): ")
        while not board_size_input.isdigit() or int(board_size_input) < 3:
            print("Invalid input.")
            board_size_input = input("Enter board size (min 3): ")
        return int(board_size_input)

    @property
    def choice(self):
        return self.__choice

    @choice.setter
    def choice(self, user_choice):
        while user_choice not in ["1", "2", "3"]:
            print("Invalid input.")
            user_choice = input("Enter your choice: ")
        self.__choice = user_choice

    @property
    def game_mode(self):
        return self.__game_mode

    @game_mode.setter
    def game_mode(self, mode_input):
        while mode_input not in ["1", "2", "3", "4", "5"]:
            print("Invalid input.")
            mode_input = input("Enter game level: ")
        self.__game_mode = mode_input

    @property
    def board_size(self):
        return self.__board_size

    @board_size.setter
    def board_size(self, board_size_input):
        while not isinstance(board_size_input, int) or board_size_input < 3:
            print("Invalid board size.")
            board_size_input = int(input("Enter board size (min 3): "))
        self.__board_size = board_size_input

    @property
    def player_char(self):
        return self.__player_char

    @player_char.setter
    def player_char(self, selected_char):
        while selected_char not in ["X", "O"]:
            print("Invalid character.")
            selected_char = input("Enter your character (X/O): ").upper()
        self.__player_char = selected_char

    @property
    def cpu_char(self):
        return self.__cpu_char

    @property
    def player1_char(self):
        return self.__player1_char

    @player1_char.setter
    def player1_char(self, player1_input):
        while player1_input not in ["X", "O"]:
            print("Invalid character.")
            player1_input = input("Enter Player 1 character (X/O): ").upper()
        self.__player1_char = player1_input

    @property
    def player2_char(self):
        return self.__player2_char

    @property
    def movement(self):
        return self.__movement

    @property
    def menu_data(self):
        return self.__menu_data

    @property
    def turn(self):
        return self.__turn


class Game_Manager:
    """Manages the main game loop, turn switching, saving, and win/draw checks."""

    __slots__ = [
        "__board_size",
        "__choice",
        "__cpu_char",
        "__game_mode",
        "__movement",
        "__player1_char",
        "__player2_char",
        "__player_char",
        "__restart",
        "__turn",
        "board",
    ]

    def __init__(self, menu, existing_board=None):
        self.__game_mode = menu["game_mode"]
        self.__movement = menu["movement"]
        self.__turn = (
            menu["turn"]
            if menu["turn"]
            else (
                "User" if menu["game_mode"] == "4" else random.choice(["User", "Cpu"])
            )
        )
        self.__board_size = menu["board_size"]
        self.__choice = menu["choice"]
        if self.__game_mode == "4":
            self.__player_char = menu["player1_char"]
            self.__cpu_char = menu["player2_char"]
        else:
            self.__player_char = menu["player_char"]
            self.__cpu_char = menu["cpu_char"]
        self.board = BOARD(self.__board_size)
        if existing_board:
            # Restore the saved board state instead of initializing a fresh board
            self.board.New_Board = existing_board

    def start(self):
        self.board.display_board()
        while True:
            if self.__turn == "User":
                player = User_move(
                    self.__player_char,
                    self.board.New_Board,
                    self.__board_size,
                    self.__cpu_char,
                    self.__game_mode,
                    self.__turn,
                )
                action = player.make_move()
                if action == "save":
                    file_manager = file_operation()
                    file_manager.save(
                        self.__movement,
                        self.__player_char,
                        self.__cpu_char,
                        self.board.New_Board,
                        self.__game_mode,
                        self.__board_size,
                        self.__choice,
                        self.__turn,
                    )
                    if file_manager.result == "n":
                        self.board.display_board()
                        continue
                    else:
                        file_manager.user_choice()
                else:
                    self.board.display_board(action)
                    self.__movement += 1
                    self.__turn = "Cpu" if self.__game_mode != "4" else "User"
                    if self.__game_mode == "4":
                        self.__player_char, self.__cpu_char = (
                            self.__cpu_char,
                            self.__player_char,
                        )
                        time.sleep(0.35)

            elif self.__game_mode in ["1", "2", "3"]:
                cpu = AI_player(
                    self.__cpu_char,
                    self.board.New_Board,
                    self.__board_size,
                    self.__player_char,
                    self.__game_mode,
                    self.__movement,
                )
                cpu.make_move()
                self.board.display_board(cpu.Board_update)
                self.__turn = "User"
                self.__movement += 1

            if self.__movement >= 5:
                logic = Game_logic(
                    self.__player_char,
                    self.__cpu_char,
                    self.board.New_Board,
                    self.__board_size,
                    self.__game_mode,
                )
                winner = logic.check_winner()
                if winner:
                    if self.__game_mode == "4":
                        print(f"character {winner} won.")
                    else:
                        print("You Lost :(" if self.turn == "User" else "You Won :)")
                    self.end_game()
                elif self.__movement == self.__board_size**2:
                    print("Draw")
                    self.end_game()

    def end_game(self):
        self.restart = input("Return to menu(y/n) ? ")
        if self.__restart == "y":
            Game_Menu().run()
        else:
            print("Game closed.")
            sys.exit()

    @property
    def game_mode(self):
        return self.__game_mode

    @property
    def board_size(self):
        return self.__board_size

    @property
    def movement(self):
        return self.__movement

    @property
    def turn(self):
        return self.__turn

    @property
    def player_char(self):
        return self.__player_char

    @property
    def cpu_char(self):
        return self.__cpu_char

    @property
    def restart(self):
        return self.__restart

    @restart.setter
    def restart(self, new_story):
        while new_story not in ["y", "n"]:
            print("Invalid Input.")
            new_story = input("Return to menu(y/n) ? ")
        self.__restart = new_story


class User_move(PlayerBase):
    """Handles human player input, move validation, and save triggers."""

    __slots__ = [
        "__board",
        "__board_size",
        "__cpu_char",
        "__game_mode",
        "__move",
        "__player_char",
        "__turn",
        "message",
    ]

    def __init__(self, player_char, board, board_size, cpu_char, game_mode, turn):
        self.__player_char = player_char
        self.__board = board
        self.__board_size = board_size
        self.__cpu_char = cpu_char
        self.__game_mode = game_mode
        self.__turn = turn
        self.__move = None

    def make_move(self):
        self.message = (
            "enter your move ( 0 => save ) : "
            if self.game_mode in ["1", "2", "3"]
            else f"character {self.player_char} turn( 0 => save ) : "
        )

        self.move = input(self.message)
        if self.__move == "0":
            return "save"
        index = int(self.__move) - 1
        row, col = index // self.__board_size, index % self.__board_size
        if self.__board[row][col] not in ["X", "O"]:
            self.__board[row][col] = self.__player_char
            return self.__board
        else:
            print("Invalid move.")
            return self.make_move()

    @property
    def board(self):
        return self.__board

    @property
    def board_size(self):
        return self.__board_size

    @property
    def cpu_char(self):
        return self.__cpu_char

    @property
    def game_mode(self):
        return self.__game_mode

    @property
    def turn(self):
        return self.__turn

    @property
    def move(self):
        return self.__move

    @property
    def player_char(self):
        return self.__player_char

    @move.setter
    def move(self, move_input):
        max_cell = self.board_size**2
        while not move_input.isdigit() or int(move_input) > max_cell:
            print(f"Invalid input. Max allowed is {max_cell}.")
            move_input = input(self.message)
        self.__move = move_input


class AI_player(PlayerBase):
    """AI opponent supporting Easy (random), Medium (defensive), and Hard (offensive + defensive) modes."""

    __slots__ = [
        "__Board",
        "__Board_size",
        "__cpu_char",
        "__game_mode",
        "__movement",
        "__player_char",
    ]
    Board_update = None

    def __init__(self, cpu_char, board, board_size, player_char, game_mode, movement):
        self.__cpu_char = cpu_char
        self.__Board = board
        self.__Board_size = board_size
        self.__player_char = player_char
        self.__game_mode = game_mode
        self.__movement = movement

    def easy_mode(self):
        time.sleep(0.5)
        combined_list = []
        for row in self.__Board:
            combined_list.extend(row)
        combined_list = [
            item
            for item in combined_list
            if item not in [self.__player_char, self.__cpu_char]
        ]
        cpu_movement = random.choice(combined_list)
        index = int(cpu_movement) - 1
        row_Board = index // int(self.__Board_size)
        col_Board = index % int(self.__Board_size)
        self.__Board[row_Board][col_Board] = self.__cpu_char
        AI_player.Board_update = self.__Board

    def medium_mode(self):
        if self.__movement >= 3:
            for r in range(self.__Board_size):
                for c in range(self.__Board_size):
                    if self.__Board[r][c] not in ["X", "O"]:
                        original = self.__Board[r][c]
                        self.__Board[r][c] = self.__player_char
                        if Game_logic(
                            self.__player_char,
                            self.__cpu_char,
                            self.__Board,
                            self.__Board_size,
                            self.__game_mode,
                        ).check_winner():
                            self.__Board[r][c] = self.__cpu_char
                            time.sleep(0.65)
                            AI_player.Board_update = self.__Board
                            return
                        self.__Board[r][c] = original
        self.easy_mode()

    def hard_mode(self):
        if self.__movement >= 3:
            for r in range(self.__Board_size):
                for c in range(self.__Board_size):
                    if self.__Board[r][c] not in ["X", "O"]:
                        original = self.__Board[r][c]
                        self.__Board[r][c] = self.__cpu_char
                        if Game_logic(
                            self.__player_char,
                            self.__cpu_char,
                            self.__Board,
                            self.__Board_size,
                            self.__game_mode,
                        ).check_winner():
                            time.sleep(0.8)
                            AI_player.Board_update = self.__Board
                            return
                        self.__Board[r][c] = original
        self.medium_mode()

    def make_move(self):
        if self.__game_mode == "1":
            self.easy_mode()
        elif self.__game_mode == "2":
            self.medium_mode()
        elif self.__game_mode == "3":
            self.hard_mode()


class BOARD:
    """Generates and renders the dynamic N x N game board in the terminal."""

    __slots__ = ["Board_size", "New_Board"]

    def __init__(self, size):
        self.Board_size = size
        self.New_Board = []
        cell = 1
        for _ in range(size):
            row = []
            for _ in range(size):
                row.append(str(cell))
                cell += 1
            self.New_Board.append(row)

    def display_board(self, board=None):
        os.system("cls" if os.name == "nt" else "clear")
        print("BOARD\n-----")
        board = board if board else self.New_Board
        for row in board:
            print(" | ".join(f"{cell:^5}" for cell in row))
            print()


class Game_logic:
    """Evaluates rows, columns, and both diagonals to detect a winner."""

    __slots__ = ["board", "board_size", "cpu_char", "game_mode", "player_char"]

    def __init__(self, player_char, cpu_char, board, board_size, game_mode):
        self.player_char = player_char
        self.cpu_char = cpu_char
        self.board = board
        self.board_size = board_size
        self.game_mode = game_mode

    def check_winner(self):
        for row in self.board:
            if len(set(row)) == 1:
                return row[0] if self.game_mode == "4" else True

        for col in range(self.board_size):
            column = [self.board[row][col] for row in range(self.board_size)]
            if all(c == self.player_char for c in column):
                return self.player_char if self.game_mode == "4" else True
            elif all(c == self.cpu_char for c in column):
                return self.cpu_char if self.game_mode == "4" else True

        diag1 = [self.board[i][i] for i in range(self.board_size)]
        diag2 = [self.board[i][self.board_size - 1 - i] for i in range(self.board_size)]
        if all(c == self.player_char for c in diag1) or all(
            c == self.player_char for c in diag2
        ):
            return self.player_char if self.game_mode == "4" else True
        if all(c == self.cpu_char for c in diag1) or all(
            c == self.cpu_char for c in diag2
        ):
            return self.cpu_char if self.game_mode == "4" else True

        return False


class file_operation:
    """Handles serializing and loading game state using a local JSON file."""

    __slots__ = ["__path", "__restart", "game_data", "result"]

    def __init__(self):
        self.__path = os.path.join(os.getcwd(), "tic_tac_toe_save.json")
        self.result = None
        self.game_data = {}

    def save(
        self,
        movement,
        player_char,
        cpu_char,
        board,
        game_mode,
        board_size,
        choice,
        turn,
    ):
        self.result = input("Do you want to save the game? (y/n): ")
        while self.result not in ["y", "n"]:
            print("Invalid input.")
            self.result = input("Do you want to save the game? (y/n): ")
        self.game_data = {
            "movement": movement,
            "Board": board,
            "turn": turn,
            "game_mode": game_mode,
            "board_size": board_size,
            "choice": choice,
        }
        if self.game_data["game_mode"] == "4":
            self.game_data["player1_char"] = player_char
            self.game_data["player2_char"] = cpu_char
        else:
            self.game_data["player_char"] = player_char
            self.game_data["cpu_char"] = cpu_char

    def user_choice(self):
        with open(self.__path, "w") as file:
            json.dump(self.game_data, file)
        print("\nGame saved.\n")
        self.restart = input("Return to menu? (y/n): ")
        while self.__restart not in ["y", "n"]:
            print("Invalid input.")
            self.__restart = input("Return to menu? (y/n): ")
        if self.__restart == "y":
            self.__restart = Game_Menu()
            self.__restart.run()
        else:
            print("Game closed.\n")
            sys.exit()

    def load_game(self):
        try:
            with open(self.__path, "r") as file:
                data = json.load(file)
                print("Game loaded successfully.")
                time.sleep(0.7)
                return data
        except FileNotFoundError:
            return False

    @property
    def path(self):
        return self.__path

    @property
    def restart(self):
        return self.__restart

    @restart.setter
    def restart(self, user_choice):
        while user_choice not in ["y", "n"]:
            print("Invalid Input.")
            user_choice = input("Return to menu? (y/n): ")
        self.__restart = user_choice
