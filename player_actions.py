"""
This file contains the functions related to the player's merchant ship.

Do not change the function definitions, only the function bodies. You may add
additional functions if you wish.
"""

# enter any imports you feel are relevant here
import sys

def get_user_direction():
    """
    This function should ask the user for a direction to move in
    ("N"/"E"/"S"/"W"), and return it.
    :return: The direction the user chose (a single character string).
    :rtype: string
    """

    # your code here for getting the user direction
    valid_directions = ["N", "E", "S", "W"]

    #loop so that any invalid choice allows question to be re-prompted to user
    while True:
        direction = input("Enter a direction (N/E/S/W): ").upper()
        
        if direction in valid_directions:
            return direction
        elif direction == "Q":
            print("Game over. Thanks for playing!")
            sys.exit()       
        else:
            print("Invalid direction. Please enter N, E, S, or W.")
            

def get_new_player_position(player_position, direction, grid):
    """
    This function should calculate what will be the new position of the
    merchant ship, based on its current position and the direction the user
    chose. Note that this function shouldn't move the player, just work out
    where their new position will be (so you can use this new position to work
    out whether they will hit a rock, or the pirate etc).

    Note: most "human" coordinates read across (x axis) then up (y axis).
    Depending on how you created the grid, this may not always be the case when
    we access the 2D lists :-)

    Note2: You should handle the ship attempting to move off the edge of the
    grid. You can make the movement behave as if the grid is toroidal
    ('wraparound'), OR you can make the edges 'bounded' so the player cannot
    move off them. There's a question in the report about how you handle this.

    :param player_position: The player's current position
    :type player_position: tuple
    :param direction: The direction the player wants to move in (N/E/S/W)
    :type direction: string
    :param grid: The 2D game board
    :type grid: list
    :return: The player's updated position (tuple of two integers)
    :rtype: tuple
    """

    # your code to calculate the new position here
   

    #using list to store coordinates
    #unpack the tuple
    x, y = player_position 
    
    grid_size = len(grid)  # Assuming the grid is square

    # Calculate new position based on direction
    # Difference is as grid is a 2D array
    # changing the 'y' value changes the 'x' coordinate
    if direction == "N":
        new_y = y
        new_x = x - 1
    elif direction == "E":
        new_x = x 
        new_y = y + 1
    elif direction == "S":
        new_y = y 
        new_x = x + 1
    elif direction == "W":
        new_x = x 
        new_y = y - 1
    else:
        return player_position  # Invalid direction, don't move

    # Check if new position is within bounds
    if 0 <= new_x < grid_size and 0 <= new_y < grid_size:
        return (new_x, new_y)
    else:
        return player_position  # Out of bounds, don't move
    
    #check if new position is
    


def move_player(grid, old_player_position, new_player_position):
    """
    This function should move the player; it can be done simply by removing "M"
    from the old position and putting it in the new position.

    The function doesn't need to return anything, as the grid can be updated
    "in place", but you can return the grid or anything else you need if
    you like.

    :param grid: The 2D gameboard
    :type grid: list
    :param old_player_position: the player's current position (two integers)
    :type old_player_position: tuple
    :param new_player_position: the new player position (tuple of 2 integers)
    :type new_player_position: tuple
    :return:
    """
    # your code to move the player here

    # Unpack the position tuples
    old_x, old_y = old_player_position
    new_x, new_y = new_player_position

    # Remove the player from the old position
    grid[old_x][old_y] = "."

    # Place the player at the new position
    grid[new_x][new_y] = "M"
    
    return grid, new_player_position

 
    

def kill_player(grid, old_player_position, new_player_position):
    """
    This function should 'kill' the player; it's actually very similar to
    moving the player: it can be done simply by removing "M" from the old
    position and putting "X" in the new position.

    The function doesn't need to return anything, as the grid can be updated
    "in place", but you can return the grid or anything else you need if
    you like.

    :param grid: The 2D gameboard
    :type grid: list
    :param old_player_position: the player's current position
    :type old_player_position: tuple
    :param new_player_position: the new player position
    :return:
    """

    #your code to kill the player here
   
    #unpack tuples
    old_x, old_y = old_player_position
    new_x, new_y = new_player_position

    #if lands on a rock or captured by pirate
    if grid[new_x][new_y] == "*":
        grid[old_x][old_y] = "."
        grid[new_x][new_y] = "."
        print("Your ship hit a rock and sunk.")
        print("YOU LOSE")
    else:
        #pirate capturing
        print("YOU LOSE")
    
    return True
    
    