import random
import time

"""This program plays a game of Rock, Paper, Scissors between two Players,
and reports both Player's scores each round."""

moves = ['rock', 'paper', 'scissors']

"""The Player class is the parent class for all of the Players
in this game"""


def print_pause(message_to_print, pause=2):
    print(message_to_print)
    time.sleep(pause)


class Player:
    def move(self):
        return 'rock'

    def learn(self, my_move, their_move):
        pass


class AllRockPlayer(Player):
    def move(self):
        return "rock"


class RandomPlayer(Player):
    def move(self):
        move = random.choice(moves)
        return move


class HumanPlayer(Player):
    def move(self):
        while True:
            choice = input("Rock, Paper or Scissors?\n").lower()
            if choice in moves:
                return choice


class ReflectPlayer(Player):
    def __init__(self):
        self.last_move = None

    def move(self):
        if self.last_move is None:
            return random.choice(moves)
        return self.last_move

    def learn(self, my_move, their_move):
        self.last_move = their_move


class CyclePlayer(Player):
    def __init__(self):
        self.last_move = None

    def move(self):
        if self.last_move is None:
            return "rock"
        if self.last_move == "rock":
            return "paper"
        elif self.last_move == "paper":
            return "scissors"
        else:
            return "rock"

    def learn(self, my_move, their_move):
        self.last_move = my_move


def beats(one, two):
    return ((one == 'rock' and two == 'scissors') or
            (one == 'scissors' and two == 'paper') or
            (one == 'paper' and two == 'rock'))


class Game:

    def __init__(self, p1, p2):
        self.p1 = p1
        self.p2 = p2
        self.score1 = 0
        self.score2 = 0

    def play_round(self):
        move1 = self.p1.move()
        move2 = self.p2.move()
        print_pause(f"Player 1: {move1}  Player 2: {move2}")

        if move1 == move2:
            print_pause("It's a tie!")
        elif beats(move1, move2):
            print_pause("Player 1 wins the round!")
            self.score1 += 1
        else:
            print_pause("Player 2 wins the round!")
            self.score2 += 1

        self.p1.learn(move1, move2)
        self.p2.learn(move2, move1)

        print_pause(f"Player 1 Score: {self.score1}")
        print_pause(f"Player 2 Score: {self.score2}")

    def play_game(self):
        print_pause("Game start!")
        for round in range(1, 4):
            print_pause(f"Round {round}:")
            self.play_round()
        print_pause("Game over!")
        if self.score1 > self.score2:
            print_pause("Player 1 wins!")
        elif self.score1 < self.score2:
            print_pause("Player 2 wins!")
        else:
            print_pause("It's a draw!")


def select_difficulty():
    players = {
        "1": ("Beginner", AllRockPlayer),
        "2": ("Easy", CyclePlayer),
        "3": ("Normal", RandomPlayer),
        "4": ("Hard", ReflectPlayer),
    }

    print("Choose your difficulty: ")
    for key, (name, _) in players.items():
        print_pause(f"{key}: {name}")

    while True:
        choice = input("Enter the number of your choice: \n")
        if choice in players:
            return players[choice][1]()


if __name__ == '__main__':
    difficulty = select_difficulty()
    game = Game(HumanPlayer(), difficulty)
    game.play_game()
