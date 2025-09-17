"""
This file contains the functions related to the player's merchant ship.

Do not change the function definitions, only the function bodies. You may add
additional functions if you wish.
"""

# enter any imports you feel are relevant here
import numpy
from config import GRID_SIZE

def get_new_enemy_position(enemy_position, player_position):
    """
    I've filled in this function for you, do not change it.
    This function computes the enemy's next position, based on where the player
    is. This doesn't actually move the enemy ship, just tells you where
    the enemy's next move should be.

    Note that it handles the positions as two integers, (row, column). i.e.
    down then across. If you have handled the coordinates differently in your
    code that's fine, but in your main code you may need to handle how you pass
    the positions to this function, and how you handle the results of this
    function. If you get it wrong you may see the pirates running away from the
    merchant ship :-)

    Also note: this code works whether you use a toroidal ("wraparound") grid
    or a bounded grid, but it may possibly affect the difficulty...

    There is a question about this function you should answer in your report.

    :param enemy_position: The enemy's position (row, column)
    :param player_position: The player's position (row, column)
    :return: The enemy's updated position (row, column)
    :rtype: tuple
    """

    # \ just allows us to split a statement over two lines
    row = \
        enemy_position[0] + numpy.sign(player_position[0] - enemy_position[0])
    column = \
        enemy_position[1] + numpy.sign(player_position[1] - enemy_position[1])
    new_enemy_position = (row, column)

    return new_enemy_position


def has_caught_player(enemy_position, player_position):
    """
    This function should determine whether the pirates have caught the
    merchant ship. It should return a boolean: True if caught, False if still
    safe. If the pirate ship is at the same position as the merchant ship, or
    any of the spaces *adjacent* to the merchant ship, then it has caught it.
    (For the purposes of this game, "adjacent" is all 8 spaces around the ship
    - so including diagonals).
    :param enemy_position:
    :param player_position:
    :return: whether the player is caught
    :rtype: bool
    """

    # your code here.
    x, y = player_position
    enemy_x, enemy_y = enemy_position
    
    adjacent_positions = [
        (x - 1, y),    # Left
        (x + 1, y),    # Right
        (x, y - 1),    # Up
        (x, y + 1),    # Down
        (x - 1, y - 1),# Up-Left
        (x - 1, y + 1),# Down-Left
        (x + 1, y - 1),# Up-Right
        (x + 1, y + 1) # Down-Right
    ]
    #should add logic if adjacent positons are out of bounds

    # Check if the enemy is in the same position
    if enemy_x == x and enemy_y == y:
        print("The Pirates captured you. YOU LOSE")
        return True
    
    # Check bounds and see if the enemy is in any of the adjacent positions
    # Put 10 in as grid is not a parameter
    for adj_x, adj_y in adjacent_positions:
        if 0 <= adj_x < GRID_SIZE and 0 <= adj_y < GRID_SIZE:
            if (adj_x, adj_y) == (enemy_x, enemy_y):
                print("The Pirates captured you.")
                return True

    return False

def move_enemy(grid, old_enemy_position, new_enemy_position):
    """
    This function should move the enemy; it can be done simply by removing "P"
    from the old position and putting it in the new position.

    The function doesn't need to return anything, as the grid can be updated
    "in place", but you can return the grid or anything else you need if
    you like.

    Tip: what this functions does is very similar to move_player, except with
    a "P" instead of an "M".

    :param grid: The 2D gameboard
    :type grid: list
    :param old_enemy_position: the enemy's current position (two integers)
    :type old_enemy_position: tuple
    :param new_enemy_position: the new enemy position (tuple of 2 integers)
    :type new_enemy_position: tuple
    :return:
    """

    # your code to move the pirates here
    old_x, old_y = old_enemy_position
    new_x, new_y = new_enemy_position
    grid[old_x][old_y] = "."
    grid[new_x][new_y] = "P"
 
    return grid, new_enemy_position


def kill_enemy(grid, old_enemy_position, new_enemy_position):
    """
    This function should 'kill' the enemy; it's actually very similar to moving
    the enemy: it can be done simply by removing "P" from the old position and
    putting "W" in the new position.

    The function doesn't need to return anything, as the grid can be updated
    "in place", but you can return the grid or anything else you need if
    you like.
    :param grid: The 2D gameboard
    :type grid: list
    :param old_enemy_position: the enemy's current position (two integers)
    :type old_enemy_position: tuple
    :param new_enemy_position: the new enemy position (tuple of 2 integers)
    :type new_enemy_position: tuple
    :return:
    """
    # your code to sink the pirates here

    old_x, old_y = old_enemy_position
    new_x, new_y = new_enemy_position

    #if lands on a rock or captured by pirate
    grid[old_x][old_y] = "."
    grid[new_x][new_y] = "."
    print("The Pirates hit a rock and sunk.")
    print("YOU WIN")
    
    return True
    
