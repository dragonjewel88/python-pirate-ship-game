"""
This file contains the function calls to execute the game.
This should be the only place you have code outside of functions, and the more
code within functions the better. You should call the functions defined in the
other modules (setup_game, player_actions, enemy_actions). You are free to
define additional functions and modules if needed, but these should be in
addition to existing functions, rather than replacements.

Note: to call functions from other modules, you need to
include the module name; e.g. setup_game.create_grid()
"""
import sys
import config

from setup_game import create_grid, print_grid, add_rocks, place_player, place_enemy
from player_actions import get_user_direction, get_new_player_position, move_player, kill_player
from enemy_actions import get_new_enemy_position, has_caught_player, move_enemy, kill_enemy
from config import GRID_SIZE

if __name__ == "__main__":
    # this is where the code should go that runs the game.
    # Game Intro
    print("\n" + "=" * 50)
    print("Welcome to Pirate Game!")
    print("=" * 50)

    # GRID SIZE is a global variable in config.py 
    config.GRID_SIZE = int(input("Enter the size of grid size (l x w): "))
    print("=" * 50)

    difficulty = int(input("Enter the difficulty level (1-10): "))
    print("=" * 50)

    # Game setup
    gameGrid = create_grid(GRID_SIZE)
    gameGrid = add_rocks(gameGrid, difficulty)
    gameGrid, player_position = place_player(gameGrid)
    gameGrid, enemy_position = place_enemy(gameGrid)
    print_grid(gameGrid)

    # Game Loop

    while True:
        direction = get_user_direction()
        print("=" * 50)  
        # print(f"You chose to move: {direction}")
        # print(f"Current position: {player_position}")
        #     
        new_player_position = get_new_player_position(player_position, direction, gameGrid)
        # print(f"New position would be: {new_player_position}")

        new_enemy_position = get_new_enemy_position(enemy_position, player_position)
        # print(f"New Enemy position would be: ")
        # print(int(new_enemy_position[0]), int(new_enemy_position[1]))
        
        # Checks if the new position is different, if not then it was an invalid input
        if new_player_position != player_position:
            new_x, new_y = new_player_position
            new_enemy_x, new_enemy_y = new_enemy_position

            # Rocks kill both player and enemy
            # Opportunity for a helper function to implement this logic in main
            # However size of this game is not necessary
            if gameGrid[new_x][new_y] == "*":
                kill_player(gameGrid, player_position, new_player_position)
                sys.exit()
            if gameGrid[new_enemy_x][new_enemy_y] == "*":
                kill_enemy(gameGrid, enemy_position, new_enemy_position)
                sys.exit()

            # Movement
            move_player(gameGrid, player_position, new_player_position)
            move_enemy(gameGrid, enemy_position, new_enemy_position)
            # print(f"Moved to: {new_player_position}")
            # print("Moved enemy to: ")
            # print(int(new_enemy_position[0]), int(new_enemy_position[1]))

            # Checks if the pirate caught the player
            if has_caught_player(new_enemy_position, new_player_position):
                kill_player(gameGrid, player_position, new_player_position)
                sys.exit()
            
            # Updates the player and enemy positions for the next game loop
            player_position = new_player_position
            enemy_position = new_enemy_position

        else:
            print("No movement")

        # Prints new grid for next loop (with updated positions)
        print_grid(gameGrid)
