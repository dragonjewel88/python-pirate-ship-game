"""
This file contains the functions that setup the game: creating a grid, placing
rocks and ships. You will need to finish these functions.

Do not change the function definitions, only the function bodies. You may add
additional functions if you wish.
"""

# enter any imports you feel are relevant here
import random


def create_grid(size):
    """
    This function creates a square grid where each side is as long as 'size'.
    The grid should be held in a two-dimensional list 10x10 : that is, a
    list-of-lists. Each item in the outer list will be another list of the same
    size. The outer list holds the rows, the inner list holds each cell in a
    row. At the end of the function, this grid should be returned.

    :param size: the size of a side of the square grid
    :type size: int
    :return: a two-dimensional list representing the game grid
    :rtype: list
    """
    # put your code to create the grid here

    #grid holds the number of rows
    #the nested list row holds the cells
    grid = []
    for i in range(size):
        row = []
        for j in range(size):
            row.append(".")
        grid.append(row)

    return grid


def add_rocks(grid, difficulty):
    """
    This functions adds rocks(*) to the grid, then returns the updated grid.
    The number of rocks should be: 15 minus the difficulty level. For
    example, at difficulty 10 there would only be 5 rocks. The rocks should be
    randomly placed.
    :param grid: A 2D list that represents the game board
    :type grid: list
    :param difficulty: The game difficulty
    :type difficulty: int
    :return: The updated 2D game board
    :rtype: list
    """
    # put your code here:

    #basic input validation
    if difficulty <= 10:
        #calc no of rocks per level
        rocks = 15 - difficulty
    else:
        print("Invalid input")

    #forloop to randomly append rocks
    for i in range(rocks):
        #randint() used to randomly choose a row and column
        x = random.randint(0, 9)
        y = random.randint(0, 9)
        grid[x][y] = "*"
    
    # return the updated grid:
    return grid
    


def place_player(grid):
    """
    This function places the merchant ship ("M") at a random position in the
    grid, then returns the updated grid and the player position. Remember the
    ship should not be placed on the same square as a rock or the pirates.
    The player position should be returned as two integers in a tuple.
    :param grid: The 2D gameboard
    :type grid: list
    :return: The updated 2D gameboard, and player oposition.
    :rtype: list, tuple
    """

    # your code for placing the player here

    #set to false so that when found it will be true
    space_found = False 
    #keep in tuple to clean u code
    full_cell = ("*", "P", "M")
    player_position = None


    while not space_found:
        #iterate for a random (x, y) tuple
        x = random.randint(0, 9)
        y = random.randint(0, 9)
        
        # print(f"Trying 'M' position ({x}, {y})")

        #check tuple is not a rock, P or M
        #if not can place player down
        if grid[x][y] not in full_cell:
            grid[x][y] = "M"
            space_found = True
            player_position = (x, y)
            print(f"Player position: {player_position}")
            #f strings to check return values are working

    # returns two values, the updated grid and the player_position:
    return grid, player_position
  


def place_enemy(grid):
    """
    This function places the pirate ship ("P") at a random position in the
    grid, then returns the updated grid and the pirate position. Remember the
    ship should not be placed on the same square as a rock or the merchant
    ship. The pirate position should be returned as two integers in a tuple.

    Optional Note: does this function do anything similar to place_player and
    add_rocks? Is there any duplicate code that could be moved out to an
    additional function?

    :param grid: The 2D gameboard
    :type grid: list
    :return: The updated 2D gameboard, and enemy position.
    :rtype: list, tuple
    """

    # your code for placing the enemy here
    spaceFound = False 
    fullCell = ("*", "M","P")
    enemy_position = None
    
    while not spaceFound:
        x = random.randint(0, 9)
        y = random.randint(0, 9)       
        # print(f"Trying 'P' position ({x}, {y})")

        if grid[x][y] not in fullCell:
            grid[x][y] = "P"
            spaceFound = True
            enemy_position = (x, y)
            print(f"Enemy position: {enemy_position}")

    # returns two values, the updated grid and the enemy_position:
    return grid, enemy_position



def print_grid(grid):
    """
    Prints the grid. You'll need to call this function several times throughout
    the game. This function doesn't need to return anything, just print out to
    command line.
    :param grid: The 2D gameboard
    :type grid: list
    :return: None
    """  
    # your code for printing the grid here

    #create for loop to iterate in printing every row
    for row in grid:
        for cell in row:
            print(cell, end =" ")
        #stars to print on a new row as outside the cell for loop
        print("")