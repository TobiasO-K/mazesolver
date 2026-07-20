import sys

from graphics import Cell, Maze, Window, Point, Line


def main():
    window = Window(1200, 1600)
    sys.setrecursionlimit(10000)

    maze = Maze(
        x1=50,
        y1=50,
        num_rows=10,
        num_cols=15,
        cell_size_x=50,
        cell_size_y=50,
        win=window
    )
    
    print("Maze generated. Solving...")
    is_solveabe = maze.solve()
    if not is_solveabe:
        print("Maze is not solvable.")
    else:
        print("Maze solved!")
    



    window.wait_for_close()




main()