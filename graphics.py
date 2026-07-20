from tkinter import Tk, BOTH, Canvas
import time
import random



class Window:
    def __init__(self, width, height):
        self.__root = Tk()
        self.__root.title("Maze Solver")
        self.__canvas = Canvas(self.__root, width=width, height=height)
        self.__canvas.pack(fill=BOTH, expand=True)
        self.__running = False
        self.__root.protocol("WM_DELETE_WINDOW", self.close)

    def redraw(self):
            self.__root.update_idletasks()
            self.__root.update()

    def wait_for_close(self):
            self.__running = True
            while self.__running:
                self.redraw()
            
    def close(self):
            self.__running = False

    def draw_line(self, line, fill_color="black"):
            line.draw(self.__canvas, fill_color=fill_color)
        

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y


class Line:
    def __init__(self, start: Point, end: Point):
        self.start = start
        self.end = end
    
    def draw(self, canvas, fill_color="black"):
        canvas.create_line(self.start.x, self.start.y, self.end.x, self.end.y, fill=fill_color, width=2)



class Cell():
     def __init__(self, win = None):
        self.visited = False

        self.has_left_wall = True
        self.has_right_wall = True
        self.has_top_wall = True
        self.has_bottom_wall = True

        self.__x1 = -1.0
        self.__x2 = -1.0
        self.__y1 = -1.0
        self.__y2 = -1.0
        self.__win = win

     def draw(self, x1, y1, x2, y2):

        self.__x1 = x1
        self.__x2 = x2
        self.__y1 = y1
        self.__y2 = y2

        if self.__win is None:
            return

        line = Line(Point(self.__x1, self.__y1), Point(self.__x1, self.__y2))
        if self.has_left_wall:
            self.__win.draw_line(line)
        else:
            self.__win.draw_line(line, fill_color="white")  

        line = Line(Point(self.__x2, self.__y1), Point(self.__x2, self.__y2))
        if self.has_right_wall:
            self.__win.draw_line(line)
        else:
            self.__win.draw_line(line, fill_color="white")

        line = Line(Point(self.__x1, self.__y1), Point(self.__x2, self.__y1))
        if self.has_top_wall:
            self.__win.draw_line(line)
        else:
            self.__win.draw_line(line, fill_color="white")

        line = Line(Point(self.__x1, self.__y2), Point(self.__x2, self.__y2))
        if self.has_bottom_wall:
            self.__win.draw_line(line)
        else:
            self.__win.draw_line(line, fill_color="white")
     

     
     def draw_move(self, to_cell: "Cell", undo: bool = False) -> None:
        if undo:
            fill_color = "gray"
        else:
            fill_color = "red"

        start_center = Point((self.__x1 + self.__x2) / 2, (self.__y1 + self.__y2) / 2)
        end_center = Point((to_cell.__x1 + to_cell.__x2) / 2, (to_cell.__y1 + to_cell.__y2) / 2) 
        line = Line(start_center, end_center)
        self.__win.draw_line(line, fill_color=fill_color)



class Maze:
    def __init__(
               self,
               x1: int,
               y1: int,
               num_rows: int,
               num_cols: int,
               cell_size_x: float,
               cell_size_y: float,
               win: Window = None,
               seed: int = None
     ) -> None:
        self.__x1 = x1
        self.__y1 = y1
        self.__num_rows = num_rows
        self.__num_cols = num_cols
        self.__cell_size_x = cell_size_x
        self.__cell_size_y = cell_size_y
        self.__win = win

        if seed:
            random.seed(seed)

        self.__cells = []
        self.__create_cells()
        self.__break_entrance_and_exit()
        self.__break_walls_r(0, 0)
        self.__reset_cells_visited()


    def __create_cells(self) -> None:
        for column in range(self.__num_cols):
            column_cells = []

            for row in range(self.__num_rows):
              column_cells.append(Cell(self.__win))

            self.__cells.append(column_cells)  

        for i in range(self.__num_cols):
            for j in range(self.__num_rows):
                self.__draw_cell(i, j)

        
    def __draw_cell(self, i, j) -> None:
        x1 = self.__x1 + i * self.__cell_size_x
        y1 = self.__y1 + j * self.__cell_size_y
        x2 = x1 + self.__cell_size_x
        y2 = y1 + self.__cell_size_y

        cell = self.__cells[i][j]
        cell.draw(x1, y1, x2, y2)



    def __break_entrance_and_exit(self) -> None:
        entrance_cell = self.__cells[0][0]
        entrance_cell.has_top_wall = False

        exit_cell = self.__cells[self.__num_cols - 1][self.__num_rows - 1]
        exit_cell.has_bottom_wall = False

        self.__draw_cell(0, 0)
        self.__draw_cell(self.__num_cols - 1, self.__num_rows - 1)
    

    def __break_walls_r(self, i, j) -> None:
        self.__cells[i][j].visited = True
        while True:
            next_index_list = []

            # check left
            if i > 0 and not self.__cells[i - 1][j].visited:
                next_index_list.append((i - 1, j))

            # check right
            if i < self.__num_cols - 1 and not self.__cells[i + 1][j].visited:
                next_index_list.append((i + 1, j))

            # check top
            if j > 0 and not self.__cells[i][j - 1].visited:
                next_index_list.append((i, j - 1))

            # check bottom
            if j < self.__num_rows - 1 and not self.__cells[i][j + 1].visited:
                next_index_list.append((i, j + 1))

            # nowhere to go, return
            if len(next_index_list) == 0:
                self.__draw_cell(i, j)
                return
            
            # choose random next cell
            direction_index = random.randrange(len(next_index_list))
            next_index = next_index_list[direction_index]

            # break wall between current cell and next cell
            # right
            if next_index[0] == i + 1:
                self.__cells[i][j].has_right_wall = False
                self.__cells[next_index[0]][next_index[1]].has_left_wall = False
            # left
            elif next_index[0] == i - 1:
                self.__cells[i][j].has_left_wall = False
                self.__cells[next_index[0]][next_index[1]].has_right_wall = False
            # bottom
            elif next_index[1] == j + 1:
                self.__cells[i][j].has_bottom_wall = False
                self.__cells[next_index[0]][next_index[1]].has_top_wall = False
            # top
            elif next_index[1] == j - 1:
                self.__cells[i][j].has_top_wall = False
                self.__cells[next_index[0]][next_index[1]].has_bottom_wall = False

            self.__break_walls_r(next_index[0], next_index[1])

    
    def __reset_cells_visited(self) -> None:
        for col in self.__cells:
            for cell in col:
                cell.visited = False



    def _solve_r(self, i: int, j: int) -> bool:
        self.__animate()

        # visit the current cell
        self.__cells[i][j].visited = True

        # check if we reached the exit
        if i == self.__num_cols - 1 and j == self.__num_rows - 1:
            return True
        
        # move to the next cell in the order: left, right, up and down
        # left
        if (
            i > 0
            and not self.__cells[i][j].has_left_wall
            and not self.__cells[i - 1][j].visited
        ):
            self.__cells[i][j].draw_move(self.__cells[i - 1][j])
            if self._solve_r(i - 1, j):
                return True
            else:
                self.__cells[i][j].draw_move(self.__cells[i - 1][j], True)
        
        # right
        if (
            i < self.__num_cols - 1
            and not self.__cells[i][j].has_right_wall
            and not self.__cells[i + 1][j].visited
        ):
            self.__cells[i][j].draw_move(self.__cells[i + 1][j])
            if self._solve_r(i + 1, j):
                return True
            else:
                self.__cells[i][j].draw_move(self.__cells[i + 1][j], True)

        # up
        if (
            j > 0
            and not self.__cells[i][j].has_top_wall
            and not self.__cells[i][j - 1].visited
        ):
            self.__cells[i][j].draw_move(self.__cells[i][j - 1])
            if self._solve_r(i, j - 1):
                return True
            else:
                self.__cells[i][j].draw_move(self.__cells[i][j - 1], True)
        
        # down
        if (
            j < self.__num_rows - 1
            and not self.__cells[i][j].has_bottom_wall
            and not self.__cells[i][j + 1].visited
        ):
            self.__cells[i][j].draw_move(self.__cells[i][j + 1])
            if self._solve_r(i, j + 1):
                return True
            else:
                self.__cells[i][j].draw_move(self.__cells[i][j + 1], True)
        
        # nowhere to go, return False
        return False
    
    # solve the maze starting from the entrance cell
    def solve(self) -> bool:
        return self._solve_r(0, 0)



    def __animate(self) -> None:
        if self.__win is None:
            return

        self.__win.redraw()
        time.sleep(0.05)
