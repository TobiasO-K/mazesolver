import unittest

from graphics import Maze


class Tests(unittest.TestCase):
    def test_maze_create_cells(self):
        num_cols = 12
        num_rows = 10
        m1 = Maze(0, 0, num_rows, num_cols, 10, 10)
        
        self.assertEqual(
            len(m1._Maze__cells),
            num_cols,
        )
        self.assertEqual(
            len(m1._Maze__cells[0]),
            num_rows,
        )


    def test_maze_break_entrance_and_exit(self):
        num_cols = 12
        num_rows = 10
        m1 = Maze(0, 0, num_rows, num_cols, 10, 10)
        
        entrance_cell = m1._Maze__cells[0][0]
        self.assertFalse(entrance_cell.has_top_wall)

        exit_cell = m1._Maze__cells[num_cols - 1][num_rows - 1]
        self.assertFalse(exit_cell.has_bottom_wall)

    
    def test_visited_cells_reset(self):
        num_cols = 12
        num_rows = 10
        m1 = Maze(0, 0, num_rows, num_cols, 10, 10)

        # Check that all cells are unvisited after maze generation
        for col in getattr(m1, "_Maze__cells"):
            for cell in col:
                self.assertEqual(
                    cell.visited,
                    False,
                )

if __name__ == "__main__":
    unittest.main()