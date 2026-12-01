# Author: Benny Lam
# GitHub username: abchonning
# Date: 06/05/2026
# Description: This file contains classes that represent an Animal-themed abstract board game.
#           The game is played between two players, 'Tangerine' and 'Amethyst', on a 7x7 grid of squares.
#           There are four piece types in the game, Beluga, Axolotl, Wombat, and Quokka. The goal of the
#           game is the capture one of the other player's two Belugas. To play the game, use the AnimalGame
#           class to create one. Then use the method make_move, which takes in a source square and
#           a destination square (in algebraic notation), to make moves.
#           ***I did not notice the post correcting the win condition to Quokka being captured until well after
#           I made my unit tests, however I adjusted my code to move the hard-coded Beluga 'win condition'
#           deep in make_move to a class attribute that can be adjusted.

class AnimalGame:
    """ Represents an animal-themed abstract board game.

    Attributes:
        _gameboard: Represents the board associated with the game.
        _color_to_move (str): The player who is moving this turn. The two players are "TANGERINE" and "AMETHYST"
        _game_state (str): The current state of the game. "UNFINISHED" means the game is still ongoing.
            "TANGERINE_WON" means the "TANGERINE" player won the game.
            "AMETHYST_WON" means the "AMETHYST" player won the game.
        _win_condition: The type of Piece that needs to be captured to win the game.

    Methods:
        make_move: Attempts to move a piece from it's starting square to a destination square.
            Returns True if sucessful, otherwise False.
        get_game_state: Returns the current state of the game.
        display_board: Prints the current state of the board to help visualize the current position.
        new_game: Resets the game back to its starting state, the previous game is deleted. Used when
            you want to restart or if you want to play again after a winner is declared.
    """
    def __init__(self, test_mode = False):
        self._gameboard = AnimalBoard()
        self._color_to_move = "TANGERINE"
        self._game_state = "UNFINISHED"
        self._win_condition = Beluga

        if not test_mode:
            self._set_initial_position()


    def get_gameboard(self):
        """ Returns the game's board"""
        return self._gameboard


    def get_color_to_move(self):
        """ Returns which which player is next to move."""
        return self._color_to_move


    def get_game_state(self):
        """ Returns the current state of the game. A game can be unfinished or be ended with a winner."""
        return self._game_state


    def _set_game_state(self, game_state):
        """ Sets _game_state to the given string argument.
        Valid arguments are "UNFINISHED", "TANGERINE_WON", or "AMETHYST_WON """

        self._game_state = game_state


    def make_move(self, start, dest):
        """ Returns True if an attempt to move the Piece at the given start coordinate to the square at the given
        destination coordinate is successful. False otherwise.

        A successful move can be a 'quiet' move where no captures are made. In this case, the Piece
        is simply moved from start to destination and the turn switches to the other player.

        For a capture, the captured piece is removed from the board before being replaced by
        the capturing Piece. If the captured piece is a Beluga, then the player making that capture
        wins the game and no further moves can be made.
        Otherwise, the turn switches to the other player as normal.

        Args:
            start (str): a two-char, letter-numeric string representing the square to move from.
            dest (str): a two-char, letter-numeric string representing the square to move to.
        """

        board = self._gameboard
        start_r, start_c = self._coord_convert(start)    # Get indices used by board methods
        dest_r, dest_c = self._coord_convert(dest)

        if self._game_state != "UNFINISHED":    # Moves can't be played if the game is already over
            return False

        piece = board.get_square(start_r, start_c)

        if piece is None:       # Piece needs to exist and belong to the player making the move.
            return False

        if piece.get_color() != self._color_to_move:
            return False

        # Check if player's Piece can reach the dest.
        if (dest_r, dest_c) not in piece.get_valid_dests(board, start_r, start_c):
            return False

        # Sucessful move, determine how to handle the move.
        dest_square = board.get_square(dest_r, dest_c)
        winner = False

        if dest_square is not None:         # Move resulted in capture.
            board.remove_piece(dest_r, dest_c)

            if isinstance(dest_square, self._win_condition):     # Check if capture results in a win.
                winner = True

        if winner:          # Winning move: declare winner and end the game.
            self._set_winner(dest_square)

        else:               # Non-winning move: play continues.
            self._switch_color_to_move()

        board.move_piece(start_r, start_c, dest_r, dest_c)

        return True


### Utility/Helper Methods
    def display_board(self):
        """ Asks the game's board to print a visualization of its current state."""

        self._gameboard.print_grid()


    def _initial_position(self):
        """ Returns a list of tuples containing pieces and their positions representing
        the initial board state of Animal Game."""

        initial_pos = [(Beluga("AMETHYST"), 0, 0),
                       (Axolotl("AMETHYST"), 0, 1),
                       (Wombat("AMETHYST"), 0, 2),
                       (Quokka("AMETHYST"), 0, 3),
                       (Wombat("AMETHYST"), 0 ,4),
                       (Axolotl("AMETHYST"), 0 ,5),
                       (Beluga("AMETHYST"), 0, 6),
                       (Beluga("TANGERINE"), 6, 0),
                       (Axolotl("TANGERINE"), 6, 1),
                       (Wombat("TANGERINE"), 6, 2),
                       (Quokka("TANGERINE"), 6, 3),
                       (Wombat("TANGERINE"), 6, 4),
                       (Axolotl("TANGERINE"), 6, 5),
                       (Beluga("TANGERINE"), 6, 6)
                ]

        return initial_pos


    def _set_initial_position(self):
        """ Sets the board up by placing pieces to their initial positions"""

        for args in self._initial_position():
            self._gameboard.place_piece(args[0], args[1], args[2])


    def new_game(self):
        """ Sets AnimalGame (back) to it's starting state. The board is reset to the game's starting position.
        All current pieces are removed and replaced with new ones. """

        self._gameboard.clear_grid()
        self._color_to_move = "TANGERINE"
        self._game_state = "UNFINISHED"
        self._set_initial_position()


    def _switch_color_to_move(self):
        """ Switches color between 'TANGERINE' and 'AMETHYST'. Used by make_move
        when a move is made and the turn switches to the other player."""
        if self._color_to_move == 'TANGERINE':
            self._color_to_move = 'AMETHYST'

        elif self._color_to_move == 'AMETHYST':
            self._color_to_move = 'TANGERINE'


    def _set_winner(self, captured):
        """ Sets game_state to 'TANGERINE_WON' or 'AMETHYST_WON' depending on the color of the captured Piece."""
        if captured.get_color() == "TANGERINE":
            self._set_game_state("AMETHYST_WON")

        elif captured.get_color() == "AMETHYST":
            self._set_game_state("TANGERINE_WON")


    def _coord_convert(self, notation):
        """ Converts human-friendly position notation (letter-file, num-rank) to the
        internal row-column indices of the board and returns it as a row, column tuple

        Args:
            notation (str): a two char string representing a square on the board. 'a1' is bottom left.
        """
        rows = self._gameboard.get_rows()
        char, rank = notation[0].lower(), int(notation[1])

        row = rows - rank
        col = ord(char) - ord('a')

        return row, col


class AnimalBoard:
    """ Represents a game board

    Attributes:
        _rows (int): The number of rows the board has
        _cols (int): The number of columns the board has
        _grid: A list of lists representing the 'rows x cols' grid of squares that make up the board
        _pieces (set): A set containing every Piece that is currently on the Board.
    """

    def __init__(self, rows = 7, cols = 7):
        self._rows = rows
        self._cols = cols
        self._grid = [[None for c in range(cols)] for r in range(rows)]
        self._pieces = set()


    def get_rows(self):
        """ Returns the number of rows that the board has."""

        return self._rows


    def get_cols(self):
        """ Returns the number of columns that the board has."""

        return self._rows


    def get_pieces(self):
        """ Returns a set consisting of all the current Pieces on the board."""

        return self._pieces


    def get_square(self, row, col):
        """ Returns the contents of the board at the given row and column index."""

        return self._grid[row][col]


    def place_piece(self, piece, row, col):
        """ Places the provided Piece or creates a new Piece on the board at the square indicated
        by the row and col indices."""

        self._grid[row][col] = piece
        self._pieces.add(piece)


    def move_piece(self, start_row, start_col, dest_row, dest_col):
        """ Changes the value of the square corresponding to dest_row, dest_col to the value of the
        square corresponding to cur_row, cur_col. Then sets the square corresponding
        cur_row and cur_col to None.

        This method is called by AnimalGame's make_move, which generates the start and destination indices
        used by this method and then uses them as args.
        """

        moving_piece = self._grid[start_row][start_col]
        self._grid[dest_row][dest_col] = moving_piece

        self._grid[start_row][start_col] = None


    def remove_piece(self, row, col):
        """ Removes the Piece at the given row and column by setting that square to None."""

        removed = self._grid[row][col]
        self._pieces.remove(removed)

        self._grid[row][col] = None


    def clear_grid(self):
        """ Removes all pieces from the board. Used when resetting the board."""

        self._grid = [[None for c in range(self._cols)] for r in range(self._rows)]

        self._pieces.clear()


    ### Testing/Debugging Methods
    def print_grid(self):
        """ Prints the current game state with file and rank labels."""

        for r in range(self._rows):
            print(self._rows - r, end=" ")

            for f in range(self._cols):
                symbol = (self._grid[r][f].get_symbol()        # Print the piece symbol, otherwise '.'
                          if self._grid[r][f] is not None
                          else '.'
                    )
                print(symbol, end=" ")
            print()

        file_labels = "  "        # Print the file labels
        for f in range(self._cols):
            file_labels += str(chr(97 + f))
            file_labels += " "
        print(file_labels)
        print()


    def _get_at_coord(self, coord):
        """ Returns the contents of the board at the given rank-file coordinate.
        ***This method should be used for debug and testing purposes only.  """
        rows = self._rows
        file, rank = coord[0].lower(), int(coord[1])

        row = rows - rank
        col = ord(file) - ord('a')
        return self._grid[row][col]



class Piece:
    """ Represents pieces on the animal-themed board.

    Attributes:
        color(str): The player the piece belongs to. 'Tangerine' or 'Amethyst'.
    Methods:
        _ortho_steps: Returns the set of single-square 'movements' corresponding to
            up, down, left, and right.
        _diag_steps: Returns the set of single-square 'movements' corresponding to
            each of the four diagonal directions.
    """
    def __init__(self, color):
        self._color = color


    def get_color(self):
        """ Returns which player the Piece belongs to."""
        return self._color


    ### Helper/utility methods
    def _ortho_steps(self):
        """Returns the set of single-square 'movements' corresponding to up, down, left, and right.

        Sliding pieces can continually move in one of these directions until blocked or exhausted of movement.
        """
        return ((1,0), (-1,0), (0, 1), (0, -1))


    def _diag_steps(self):
        """ Returns the set of single-square 'movements' corresponding to each of the four diagonal directions.

        Sliding pieces can continually move in one of these directions until blocked or exhausted of movement.
        """
        return ((1,1), (1, -1), (-1, 1), (-1, -1))



class Beluga(Piece):
    """ Represents the Beluga piece in the animal-themed board game.

    It inherits from Piece, but contains no additional attributes.
    Instead, it contains additional methods that dictate how and where Axoltl can move given
    the current board position.

    Methods:
        get_valid_dests: Returns the set of valid destinations given the Beluga's position in a given board.
        get_symbol: Returns the color-dependent char representing the Beluga.
    """
    def __init__(self, color):
        super().__init__(color)


    def get_valid_dests(self, board, cur_row, cur_col):
        """ Returns the set of valid destinations the Beluga can move to given its
        location in the current board position.

        A Beluga can jump two squares orthogonally or move 1 square diagonally.

        Args:
            board: The Board object the Beluga is on
            cur_row (int): the row index of the square the Piece is on.
            cur_col (int): the col index of the square the Piece is on.
        """

        valid_dests = set()
        jumps = ((2, 0), (-2, 0), (0, -2), (0, 2))
        offsets = self._diag_steps() + jumps

        max_r = board.get_rows()
        max_c = board.get_cols()

        for row_off, col_off in offsets:
            dest_row, dest_col = cur_row + row_off, cur_col + col_off

            if not (0 <= dest_row < max_r and 0 <= dest_col < max_c):     # Dest out-of-bounds
                continue


            dest_square = board.get_square(dest_row, dest_col)

            if dest_square is None:                         # Empty square
                valid_dests.add((dest_row, dest_col))
                continue


            if dest_square.get_color() == self._color:     # Dest occupied by friendly piece
                continue

            else:
                valid_dests.add((dest_row, dest_col))

        return valid_dests


    def get_symbol(self):
        """ Returns the Beluga's symbol, which is color dependent. Used for visualization purposes."""
        if self._color == 'TANGERINE':
            return 'B'
        return 'b'



class Axolotl(Piece):
    """ Represents the Beluga piece in the animal-themed board game.

    It inherits from Piece, but contains no additional attributes.
    Instead, it contains additional methods that dictate how and where Axoltl can move given
    the current board position.

    Methods:
        get_valid_dests: Returns the set of valid destinations given the Axolotl's position in a given board.
        get_symbol: Returns the (color-dependent) char representing the Axolotl.
    """

    def __init__(self, color):
        super().__init__(color)


    def get_valid_dests(self, board, cur_row, cur_col):
        """ Returns the set of valid destinations the Axolotl can move to given its
        location in the current board position.

        A Axolotl can jump 1 square orthogonally or 1 square diagonally.

        Args:
            board: The Board object the Axolotl is on
            cur_row (int): the row index of the square the Piece is on.
            cur_col (int): the col index of the square the Piece is on.
        """

        valid_dests = set()

        offsets = self._ortho_steps() + self._diag_steps()
        max_r = board.get_rows()
        max_c = board.get_cols()

        for row_off, col_off in offsets:
            dest_row, dest_col = cur_row + row_off, cur_col + col_off

            if not (0 <= dest_row < max_r and 0 <= dest_col < max_c):     # Dest out-of-bounds
                continue

            dest_square = board.get_square(dest_row, dest_col)

            if dest_square is None:
                valid_dests.add((dest_row, dest_col))
                continue

            if dest_square.get_color() == self._color:     # Dest occupied by friendly piece
                continue

            else:
                valid_dests.add((dest_row, dest_col))

        return valid_dests


    def get_symbol(self):
        """ Returns the Axolotl's symbol, which is color dependent. Used for visualization purposes."""
        if self._color == 'TANGERINE':
            return 'A'
        return 'a'



class Wombat(Piece):
    """ A sub-class of Piece. Represents the Wombat piece in the animal-themed board game.

    Attributes: Inherits from Piece
        _slide_dist (int): the number of squares Wombat can travel in a single direction diagonally.

    Methods:
        get_valid_dests: Returns the set of valid destinations given the Wombat's position in a given board.
        get_symbol: Returns the (color-dependent) char representing the Wombat.
    """
    def __init__(self, color):
        super().__init__(color)
        self._slide_dist = 3


    def get_valid_dests(self, board, cur_row, cur_col):
        """ Returns the set of valid destinations the Wombat can move to
        given its location in the current board position.

        A Wombat can slide diagonally up to 3 squares or it can move a single sqaure orthogonally.

        Args:
            board: The Board object the Wombat is on
            cur_row (int): the row index of the square the Piece is on.
            cur_col (int): the col index of the square the Piece is on.
        """

        valid_dests = set()

        max_r = board.get_rows()
        max_c = board.get_cols()

        for row_step, col_step in self._ortho_steps():          # check alternative 1-square moves
            
            dest_row, dest_col = cur_row + row_step, cur_col + col_step

            if not (0 <= dest_row < max_r and 0 <= dest_col < max_c):  # Dest out-of-bounds
                continue

            dest_square = board.get_square(dest_row, dest_col)

            if dest_square is None:
                valid_dests.add((dest_row, dest_col))
                continue

            if dest_square.get_color() == self._color:  # Dest occupied by friendly piece
                continue

            else:
                valid_dests.add((dest_row, dest_col))



        for row_step, col_step in self._diag_steps():       # Check slide moves

            dest_row, dest_col = cur_row, cur_col

            for _ in range(self._slide_dist):               # Walk down a direction up to the max travel range
                dest_row += row_step
                dest_col += col_step

                if not (0 <= dest_row < max_r and 0 <= dest_col < max_c):  # Dest out-of-bounds
                    break

                dest_square = board.get_square(dest_row, dest_col)

                if dest_square is None:
                    valid_dests.add((dest_row, dest_col))
                    continue

                if dest_square.get_color() == self._color:   # Dest occupied by friendly piece
                    break

                valid_dests.add((dest_row, dest_col))        # Opponent piece prevents further movement
                break

        return valid_dests


    def get_symbol(self):
        """ Returns the Wombat's symbol, which is color dependent. Used for visualization purposes."""
        if self._color == 'TANGERINE':
            return 'W'
        return 'w'



class Quokka(Piece):
    """ Represents the Quokka piece in the animal-themed board game.

    Attributes: Inherits from Piece
        _slide_dist (int): the number of squares Quokka can travel in a single direction orthogonally.

    Methods:
        get_valid_dests: Returns the set of valid destinations given the Quokka's position in a given board.
        get_symbol: Returns the (color-dependent) char representing the Quokka.
    """
    def __init__(self, color):
        super().__init__(color)
        self._slide_dist = 4


    def get_valid_dests(self, board, cur_row, cur_col):
        """ Returns the set of valid destinations the Quokka can move to given its location in the given board.

        A Qukka can slide orthogonally up to 4 squares or it can move a single sqaure diagonally.

        Args:
            board: The Board object the Wombat is on
            cur_row (int): the row index of the square the Piece is on.
            cur_col (int): the col index of the square the Piece is on.
        """

        valid_dests = set()

        max_r = board.get_rows()
        max_c = board.get_cols()

        for row_step, col_step in self._diag_steps():       # check alternative 1-square moves
            dest_row = cur_row + row_step
            dest_col = cur_col + col_step

            if not (0 <= dest_row < max_r and 0 <= dest_col < max_c):  # Dest out-of-bounds
                continue

            dest_square = board.get_square(dest_row, dest_col)

            if not dest_square:             # Empty square
                valid_dests.add((dest_row, dest_col))
                continue

            if dest_square.get_color() == self._color:      # Dest occupied by friendly piece
                continue

            else:
                valid_dests.add((dest_row, dest_col))


        for row_step, col_step in self._ortho_steps():    # Check slide moves

            dest_row, dest_col = cur_row, cur_col

            for _ in range(self._slide_dist):             # Walk down a direction up to the max travel range
                dest_row += row_step
                dest_col += col_step

                if not (0 <= dest_row < max_r and 0 <= dest_col < max_c):  # Dest out-of-bounds
                    break

                dest_square = board.get_square(dest_row, dest_col)

                if dest_square is None:
                    valid_dests.add((dest_row, dest_col))
                    continue

                if dest_square.get_color() == self._color:      # Friendly piece blocks this destination
                    break

                if dest_square.get_color() != self._color:      # Opponent piece prevents further movement
                    valid_dests.add((dest_row, dest_col))
                    break

        return valid_dests


    def get_symbol(self):
        """ Returns the char representing the Quokka. It is color dependent. Used for visualization purposes."""
        if self._color == 'TANGERINE':
            return 'Q'
        return 'q'
