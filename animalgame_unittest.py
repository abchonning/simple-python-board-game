# Author: Benny Lam
# GitHub username: abchonning
# Date: 06/05/2026
# Description: Contains unit tests for AnimalGame classes and methods. Updated to reflect progress in
#           the development of AnimalGame. Note that the unit tests testing win condition assumes
#           capturing Beluga results in a win intead of Quokka, which was not noticed until it was too late.

import unittest
from AnimalGame import AnimalGame, AnimalBoard, Beluga, Axolotl, Wombat, Quokka

class AnimalGameTest(unittest.TestCase):
    """ Tests for the AnimalGame class."""

    def setUp(self):
        """ Initializes a test Animal Game"""
        self.game = AnimalGame(True)


    def test_init_test_mode(self):
        """ Tests constructor of AnimalGame in Test mode. Test mode creates a board associated with
        the game but does not populate it. """
        game = self.game
        test_bo = game._gameboard

        self.assertEqual(game.get_color_to_move(), "TANGERINE")
        self.assertEqual(game.get_game_state(), "UNFINISHED")
        for r in range(test_bo._rows):
            for c in range(test_bo._cols):
                self.assertIsNone(test_bo.get_square(r, c))


    def test_init_normal(self):
        """ Tests constructor of AnimalGame in normal mode. AnimalGame should start with a Board.
        The board will populate itself with pieces according to the starting board position."""
        some_game = AnimalGame()
        test_bo = some_game._gameboard


        self.assertEqual(some_game.get_color_to_move(), "TANGERINE")
        self.assertEqual(some_game.get_game_state(), "UNFINISHED")

        self.assertIsInstance(test_bo.get_square(0, 0), Beluga)
        self.assertIsInstance(test_bo.get_square(0, 1), Axolotl)
        self.assertIsInstance(test_bo.get_square(6, 3), Quokka)



    def test_get_set_game_state(self):
        """ Simple test of get_game_state and set_game_state"""

        self.assertEqual(self.game.get_game_state(), "UNFINISHED")

        self.game._set_game_state("AMETHYST_WON")
        self.assertEqual(self.game.get_game_state(), "AMETHYST_WON")

        self.game._set_game_state("TANGERINE_WON")
        self.assertEqual(self.game.get_game_state(), "TANGERINE_WON")


    def test_new_game(self):
        """ Tests that new_game resets the game to its initial state."""
        game = self.game
        test_bo = game._gameboard

        game._color = "AMETHYST"
        game._game_state = "AMETHYST_WON"

        game.new_game()

        self.assertEqual(game.get_color_to_move(), "TANGERINE")
        self.assertEqual(game.get_game_state(), "UNFINISHED")

        self.assertIsInstance(test_bo.get_square(6, 0), Beluga)
        self.assertIsInstance(test_bo.get_square(6, 5), Axolotl)
        self.assertIsInstance(test_bo.get_square(6, 3), Quokka)


### make_move False cases
    def test_make_move_empty_start(self):
        """ Test make_move on a square that doesn't contain a Piece"""
        game = self.game
        test_bo = game._gameboard

        before_start = test_bo._get_at_coord('c3')
        before_dest = test_bo._get_at_coord('c4')

        self.assertFalse(game.make_move('c3', 'c4'))
        self.assertIs(test_bo._get_at_coord('c3'), before_start)
        self.assertIs(test_bo._get_at_coord('c4'), before_dest)

        self.assertEqual(game.get_color_to_move(), "TANGERINE")     # turn cannot switch until
        self.assertEqual(game.get_game_state(), "UNFINISHED")       # the player has played a valid move.


    def test_make_move_wrong_color(self):
        """ Test make_move where the piece being moved does not belong to the moving player. """
        game = self.game
        test_bo = game._gameboard

        test_bo.place_piece(Beluga('AMETHYST'), 0, 0)

        self.assertFalse(game.make_move('a7', 'a5'))
        self.assertIsNone(test_bo._get_at_coord('a5'))
        self.assertIsInstance(test_bo._get_at_coord('a7'), Beluga)


    def test_make_move_beyond_range(self):
        """ Test make_move where the destination is beyond what the Piece can move to."""
        game = self.game
        test_bo = game._gameboard

        test_bo.place_piece(Beluga("TANGERINE"), 6, 0)      # a1

        before_start = test_bo._get_at_coord('a1')
        before_dest = test_bo._get_at_coord('a5')

        self.assertFalse(game.make_move('a1', 'a5'))
        self.assertIs(test_bo._get_at_coord('a1'), before_start)
        self.assertIs(test_bo._get_at_coord('a5'), before_dest)

        self.assertEqual(game.get_color_to_move(), "TANGERINE")
        self.assertEqual(game.get_game_state(), "UNFINISHED")



    ### Tests for moves not in valid destination set. Game and board state should not be changed.
    def test_make_move_ally_piece_jump(self):
        """ Test attempting to jump into a friendly piece. """
        game = self.game
        test_bo = game._gameboard

        test_bo.place_piece(Beluga("TANGERINE"), 6, 0)
        test_bo.place_piece(Beluga("TANGERINE"), 4, 0)

        before_start = test_bo._get_at_coord('a1')
        before_dest = test_bo._get_at_coord('a3')

        self.assertFalse(game.make_move('a1', 'a3'))

        self.assertIs(test_bo._get_at_coord('a1'), before_start)
        self.assertIs(test_bo._get_at_coord('a3'), before_dest)

        self.assertEqual(game.get_color_to_move(), "TANGERINE")
        self.assertEqual(game.get_game_state(), "UNFINISHED")


    def test_make_move_slide_ally_piece(self):
        """ Test attempting to slide into a friendly piece. """
        game = self.game
        test_bo = game._gameboard

        test_bo.place_piece(Quokka("TANGERINE"), 6, 0)
        test_bo.place_piece(Beluga("TANGERINE"), 4, 0)

        before_start = test_bo._get_at_coord('a1')
        before_dest = test_bo._get_at_coord('a3')

        self.assertFalse(game.make_move('a1', 'a3'))

        self.assertIs(test_bo._get_at_coord('a1'), before_start)
        self.assertIs(test_bo._get_at_coord('a3'), before_dest)

        self.assertEqual(game.get_color_to_move(), "TANGERINE")
        self.assertEqual(game.get_game_state(), "UNFINISHED")


    def test_make_move_slide_past_ally_piece(self):
        """ Test attempting to slide past friendly piece."""
        game = self.game
        test_bo = game._gameboard

        test_bo.place_piece(Quokka("TANGERINE"), 6, 0)
        test_bo.place_piece(Beluga("TANGERINE"), 4, 0)

        before_start = test_bo._get_at_coord('a1')
        before_friendly = test_bo._get_at_coord('a3')
        before_dest = test_bo._get_at_coord('a4')

        self.assertFalse(game.make_move('a1', 'a4'))

        self.assertIs(test_bo._get_at_coord('a1'), before_start)
        self.assertIs(test_bo._get_at_coord('a3'), before_friendly)
        self.assertIs(test_bo._get_at_coord('a4'), before_dest)

        self.assertEqual(game.get_color_to_move(), "TANGERINE")
        self.assertEqual(game.get_game_state(), "UNFINISHED")


    ### make_move True cases
    def test_make_move_jump_simple(self):
        """ A simple True case where a piece is moved to an empty square. """
        game = self.game
        test_bo = game._gameboard


        test_bo.place_piece(Beluga("TANGERINE"), 6, 3)      # d7

        self.assertTrue(game.make_move('d1', 'd3'))
        self.assertEqual(game.get_color_to_move(), "AMETHYST")      # successful moves = switch turns
        self.assertEqual(game.get_game_state(), "UNFINISHED")


    def test_make_move_short_slide(self):
        """ Tests make_move on a sliding piece moving less than their full range. """
        game = self.game
        test_bo = game._gameboard

        test_piece = Quokka("TANGERINE")
        test_bo.place_piece(test_piece, 6, 0)

        self.assertTrue(game.make_move('a1', 'a3'))

        self.assertIs(test_bo._get_at_coord('a3'), test_piece)

        self.assertEqual(game.get_color_to_move(), "AMETHYST")
        self.assertEqual(game.get_game_state(), "UNFINISHED")



    def test_make_move_full_slide(self):
        """ Tests make_move on a sliding piece moving their full range. """
        game = self.game
        test_bo = game._gameboard

        test_piece = Quokka("TANGERINE")
        test_bo.place_piece(test_piece, 6, 0)

        self.assertTrue(game.make_move('a1', 'a5'))

        self.assertIs(test_bo._get_at_coord('a5'), test_piece)

        self.assertEqual(game.get_color_to_move(), "AMETHYST")
        self.assertEqual(game.get_game_state(), "UNFINISHED")


    def test_make_move_capture(self):
        """ Tests make_move on a piece that is capturing a non-Beluga piece. """
        game = self.game
        test_bo = game._gameboard

        test_piece = Quokka("TANGERINE")
        test_bo.place_piece(test_piece, 6, 0)

        captured_piece = Quokka("AMETHYST")
        test_bo.place_piece(captured_piece, 3, 0)

        self.assertTrue(game.make_move('a1', 'a4'))     # Tang capture's Ame's Quokka

        self.assertIsNone(test_bo._get_at_coord('a1'))
        self.assertIs(test_bo._get_at_coord('a4'), test_piece)
        self.assertNotIn(captured_piece, test_bo.get_pieces())

        self.assertEqual(game.get_color_to_move(), "AMETHYST")
        self.assertEqual(game.get_game_state(), "UNFINISHED")



    def test_make_move_winning(self):
        """ Tests make_move on a piece that is capturing an opponent's Beluga. Further moves
        cannot be played if the someone has won the game. """

        game = self.game
        test_bo = game._gameboard

        test_piece = Quokka("TANGERINE")
        test_bo.place_piece(test_piece, 6, 0)

        captured_piece = Beluga("AMETHYST")
        test_bo.place_piece(captured_piece, 3, 0)

        self.assertTrue(game.make_move('a1', 'a4'))
        self.assertNotIn(captured_piece, test_bo.get_pieces())

        self.assertEqual(game.get_color_to_move(), "TANGERINE")
        self.assertEqual(game.get_game_state(), "TANGERINE_WON")

        self.assertFalse(game.make_move('a4', 'a5'))


    def test_make_move_multiple(self):
        """ Test make_move multiple times simulating multiple turns."""
        game = self.game
        test_bo = game._gameboard

        test_piece = Quokka("TANGERINE")
        test_bo.place_piece(test_piece, 6, 0)       # a1

        captured_piece = Quokka("AMETHYST")
        test_bo.place_piece(captured_piece, 0, 0)   # a7


        self.assertTrue(game.make_move('a1', 'a2'))
        self.assertEqual(game.get_color_to_move(), "AMETHYST")
        self.assertEqual(game.get_game_state(), "UNFINISHED")

        self.assertTrue(game.make_move('a7', 'a6'))
        self.assertEqual(game.get_color_to_move(), "TANGERINE")
        self.assertEqual(game.get_game_state(), "UNFINISHED")

        self.assertTrue(game.make_move('a2', 'a3'))
        self.assertEqual(game.get_color_to_move(), "AMETHYST")
        self.assertEqual(game.get_game_state(), "UNFINISHED")

        self.assertTrue(game.make_move('a6', 'a5'))
        self.assertEqual(game.get_color_to_move(), "TANGERINE")
        self.assertEqual(game.get_game_state(), "UNFINISHED")


    def test_make_move_fast_win(self):
        """ Tests make_move on a sequence that ends the game in 3 turns."""
        game = AnimalGame()

        self.assertTrue(game.make_move('a1', 'a3'))
        self.assertTrue(game.make_move('a7', 'a5'))
        self.assertTrue(game.make_move('a3', 'a5'))

        self.assertEqual(game.get_color_to_move(), "TANGERINE")
        self.assertEqual(game.get_game_state(), "TANGERINE_WON")


    def test_make_move_ameth_win(self):
        """ Tests make_move where Ametehyst wins."""
        game = self.game
        test_bo = game._gameboard

        test_piece = Beluga("TANGERINE")
        test_bo.place_piece(test_piece, 6, 0)       # a1

        captured_piece = Beluga("AMETHYST")
        test_bo.place_piece(captured_piece, 4, 0)   # a3

        game._color_to_move = "AMETHYST"

        self.assertTrue(game.make_move('a3', 'a1'))

        self.assertEqual(game.get_color_to_move(), "AMETHYST")
        self.assertEqual(game.get_game_state(), "AMETHYST_WON")

        self.assertFalse(game.make_move('a1', 'a3'))


class BoardTest(unittest.TestCase):
    """ Contains unit tests for the Board Class."""
    def setUp(self):
        self.game = AnimalGame(True)


    def test_get_attr(self):
        """ Tests the attribute getter methods."""
        test_bo = self.game._gameboard

        self.assertEqual(test_bo.get_rows(), 7)
        self.assertEqual(test_bo.get_cols(), 7)


    def test_get_square(self):
        """ Tests get_square properly retrieves the value of a 'square' on the board"""
        test_bo = self.game._gameboard

        test_beluga = Beluga("TANGERINE")
        test_wombat = Wombat("TANGERINE")
        test_quokka = Quokka("TANGERINE")


        test_bo.place_piece(test_beluga, 3, 3)
        test_bo.place_piece(test_wombat, 0, 0)
        test_bo.place_piece(test_quokka, 0, 3)

        self.assertEqual(test_bo.get_square(3 ,3), test_beluga)
        self.assertEqual(test_bo.get_square(0, 0), test_wombat)
        self.assertEqual(test_bo.get_square(0, 3), test_quokka)


    def test_clear_grid(self):
        """ Tests whether the clear_grid method empties the board."""
        test_bo = self.game._gameboard

        test_bo.place_piece(Beluga("TANGERINE"), 3, 3)
        test_bo.clear_grid()


        self.assertEqual(test_bo.get_pieces(), set())
        for r in range(test_bo.get_rows()):
            for c in range(test_bo.get_cols()):
                self.assertIsNone(test_bo.get_square(r, c))


    ### Tests for place_piece
    def test_place_beluga_tan(self):
        """ Tests place_piece adding a Beluga belonging to Tangerine"""
        test_bo = self.game._gameboard

        test_beluga = Beluga("TANGERINE")
        test_bo.place_piece(test_beluga, 2, 2)

        self.assertEqual(test_bo.get_square(2, 2), test_beluga)
        self.assertIn(test_bo.get_square(2, 2), test_bo.get_pieces())


    def test_place_beluga_ame(self):
        """ Tests place_piece adding a Beluga belonging to Amethyst"""
        test_bo = self.game._gameboard

        test_beluga = Beluga("AMETHYST")
        test_bo.place_piece(test_beluga, 4, 2)

        self.assertEqual(test_bo.get_square(4, 2), test_beluga)
        self.assertIn(test_bo.get_square(4, 2), test_bo.get_pieces())


    def test_place_axolotl_tan(self):
        """ Tests place_piece adding an Axolotl belonging to Tangerine to a corner"""
        test_bo = self.game._gameboard

        test_axolotl = Axolotl("TANGERINE")
        test_bo.place_piece(test_axolotl, 6, 6)

        self.assertEqual(test_bo.get_square(6, 6), test_axolotl)
        self.assertIn(test_bo.get_square(6, 6), test_bo.get_pieces())


    def test_place_Axolotl_ame(self):
        """ Tests place_piece adding an Axolotl belonging to Amethyst to an edge"""
        test_bo = self.game._gameboard

        test_axolotl = Axolotl("AMETHYST")
        test_bo.place_piece(test_axolotl, 0, 3)

        self.assertEqual(test_bo.get_square(0, 3), test_axolotl)
        self.assertIn(test_bo.get_square(0, 3), test_bo.get_pieces())


    ### Tests for move_piece
    def test_move_piece_central(self):
        """ Tests move_piece on a centrally-positioned Piece. """

        test_bo = self.game._gameboard

        test_beluga = Beluga("AMETHYST")
        test_bo.place_piece(test_beluga, 4, 2)

        test_bo.move_piece(4, 2, 0, 0)
        self.assertIsNone(test_bo.get_square(4, 2))
        self.assertEqual(test_bo.get_square(0, 0), test_beluga)

        self.assertIn(test_bo.get_square(0 ,0), test_bo.get_pieces())


    def test_move_piece_edge(self):
        """ Tests move_piece on a edge-positioned Piece. """

        test_bo = self.game._gameboard

        test_beluga = Beluga("AMETHYST")
        test_bo.place_piece(test_beluga, 6, 0)

        test_bo.move_piece(6, 0, 6, 2)

        self.assertIsNone(test_bo.get_square(6, 0))
        self.assertEqual(test_bo.get_square(6, 2), test_beluga)

        self.assertIn(test_bo.get_square(6 ,2), test_bo.get_pieces())


    def test_move_piece_corner(self):
        """ Tests move_piece on a corner-positioned Piece. """
        test_bo = self.game._gameboard

        test_beluga = Beluga("AMETHYST")
        test_bo.place_piece(test_beluga, 0, 0)

        test_bo.move_piece(0, 0, 1, 1)

        self.assertIsNone(test_bo.get_square(0, 0))
        self.assertEqual(test_bo.get_square(1, 1), test_beluga)

        self.assertIn(test_bo.get_square(1, 1), test_bo.get_pieces())


    ### Tests for remove_piece
    def test_remove_piece_central(self):
        """ Tests remove_piece on a centrally-positioned Piece. """
        test_bo = self.game._gameboard

        test_beluga = Beluga("AMETHYST")
        test_bo.place_piece(test_beluga, 3, 3)
        test_bo.remove_piece(3, 3)

        self.assertIsNone(test_bo.get_square(3, 3))
        self.assertNotIn(test_beluga, test_bo.get_pieces())
        self.assertEqual(test_bo.get_pieces(), set())


    def test_remove_piece_edge(self):
        """ Tests remove_piece on a edge-positioned Piece. """
        test_bo = self.game._gameboard

        test_beluga = Beluga("AMETHYST")
        test_bo.place_piece(test_beluga, 2, 6)
        test_bo.remove_piece(2, 6)

        self.assertIsNone(test_bo.get_square(2, 6))
        self.assertNotIn(test_beluga, test_bo.get_pieces())
        self.assertEqual(test_bo.get_pieces(), set())



    def test_remove_piece_corner(self):
        """ Tests remove_piece on a corner-positioned Piece. """
        test_bo = self.game._gameboard

        test_beluga = Beluga("AMETHYST")
        test_bo.place_piece(test_beluga, 0, 0)
        test_bo.remove_piece(0, 0)

        self.assertIsNone(test_bo.get_square(0, 0))
        self.assertNotIn(test_beluga, test_bo.get_pieces())
        self.assertEqual(test_bo.get_pieces(), set())


    def test_remove_piece_two_pieces(self):
        """ Tests remove_piece on a board with multiple pieces. remove_piece should remove only the piece
        at the given indices"""
        test_bo = self.game._gameboard

        test_beluga = Beluga("AMETHYST")
        test_wombat = Wombat("AMETHYST")
        test_bo.place_piece(test_beluga, 3, 3)
        test_bo.place_piece(test_wombat, 3, 4)
        test_bo.remove_piece(3, 3)

        self.assertIsNone(test_bo.get_square(3, 3))
        self.assertNotIn(test_beluga, test_bo.get_pieces())
        self.assertIn(test_wombat, test_bo.get_pieces())

        self.assertEqual(test_bo.get_square(3, 4), test_wombat)
        self.assertEqual(test_bo.get_pieces(), {test_wombat})



class BelugaTest(unittest.TestCase):
    """ Contains unit tests for the Beluga Piece."""
    def setUp(self):
        self.game = AnimalGame(True)        # creates new game with empty board


    def test_init(self):
        """ Tests initialization and placement of Beluga. """
        testg = self.game
        board = testg._gameboard
        board.place_piece(Beluga("TANGERINE"), 3, 3)
        also_a_beluga = Beluga("AMETHYST")


        self.assertIsNotNone(board._get_at_coord('d4'))
        self.assertIsNotNone(board.get_square(3,3))
        self.assertEqual(type(board.get_square(3,3)), type(also_a_beluga))


    ### Isolated Piece tests
    def test_valid_dests_empty_center(self):
        """ Tests Beluga get_valid_dests for: Beluga in the middle of the board."""
        testg = self.game
        board = testg._gameboard
        test_piece = Beluga("TANGERINE")
        board.place_piece(Beluga("TANGERINE"), 3, 3)

        expected = {(5, 3), (1, 3), (3, 5), (3, 1), (4, 2), (4, 4), (2, 4), (2, 2)}

        self.assertEqual(test_piece.get_valid_dests(board, 3, 3), expected)


    def test_valid_dests_empty_edge(self):
        """ Tests Beluga get_valid_dests for: Beluga is at edge of the board."""
        testg = self.game
        board = testg._gameboard
        test_piece = Beluga("TANGERINE")
        board.place_piece(Beluga("TANGERINE"), 6, 3)        #bottom edge

        expected = {(6, 1), (6, 5), (4, 3), (5, 2), (5, 4)}

        self.assertEqual(test_piece.get_valid_dests(board, 6, 3), expected)


    def test_valid_dests_empty_corner(self):
        """ Tests Beluga get_valid_dests for: Beluga is at a corner"""
        testg = self.game
        board = testg._gameboard
        test_piece = Beluga("TANGERINE")
        board.place_piece(Beluga("TANGERINE"), 6, 0)        #bottom-left corner

        expected = {(6, 2), (4, 0), (5, 1)}

        self.assertEqual(test_piece.get_valid_dests(board, 6, 0), expected)



    ### Tests with friendly pieces on the board.
    def test_valid_dests_fully_blocked(self):
        """ Tests Beluga get_valid_dests for: Beluga's dest squares are all occupied"""
        testg = self.game
        board = testg._gameboard
        test_piece = Beluga("TANGERINE")
        board.place_piece(test_piece, 6, 0)

        blockers = [(5, 3), (1, 3), (3, 5), (3, 1), (4, 2), (4, 4), (2, 4), (2, 2)]

        for r, c in blockers:
            board.place_piece(Wombat('TANGERINE'), r, c)

        expected = set()

        self.assertEqual(test_piece.get_valid_dests(board, 3, 3), expected)

    def test_valid_dests_initial_pos(self):
        """ Tests Beluga get_valid_dests where Beluga is at one of its starting squares.
        Tests partial block (the Beluga only has 2 moves)."""
        testg = self.game
        testg.new_game()
        board = testg._gameboard
        test_piece = board.get_square(6,0)

        expected = {(4,0), (5, 1)}

        self.assertEqual(test_piece.get_valid_dests(board, 6, 0), expected)


    ### Tests with opponent pieces on the board.
    def test_valid_dests_opponent(self):
        """ Tests Beluga get_valid_dests where an opponent occupies a potential destination"""
        testg = self.game
        board = testg._gameboard
        test_piece = Beluga("TANGERINE")
        board.place_piece(test_piece, 3, 3)
        board.place_piece(Wombat("AMETHYST"), 5, 3)

        expected = {(5, 3), (1, 3), (3, 5), (3, 1), (4, 2), (4, 4), (2, 4), (2, 2)}

        self.assertEqual(test_piece.get_valid_dests(board, 3, 3), expected)



class AxolotlTest(unittest.TestCase):
    """ Contains unit tests for the Axolotl Piece."""
    def setUp(self):
        self.game = AnimalGame(True)        # creates new game with empty board


    def test_init(self):
        """ Tests initialization and placement of Axolotl. """
        testg = self.game
        board = testg._gameboard
        board.place_piece(Axolotl("TANGERINE"), 3, 3)
        also_a_Axolotl = Axolotl("AMETHYST")


        self.assertIsNotNone(board._get_at_coord('d4'))
        self.assertIsNotNone(board.get_square(3,3))
        self.assertEqual(type(board.get_square(3,3)), type(also_a_Axolotl))


    ### Isolated Piece tests
    def test_valid_dests_empty_center(self):
        """ Tests Axolotl get_valid_dests for: Axolotl in the middle of the board."""
        testg = self.game
        board = testg._gameboard
        test_piece = Axolotl("TANGERINE")
        board.place_piece(Axolotl("TANGERINE"), 3, 3)

        expected = {(3, 2), (2, 2), (2, 3), (2, 4), (3, 4), (4, 4), (4, 3), (4, 2)}

        self.assertEqual(test_piece.get_valid_dests(board, 3, 3), expected)


    def test_valid_dests_empty_edge(self):
        """ Tests Axolotl get_valid_dests for: Axolotl is at edge of the board."""
        testg = self.game
        board = testg._gameboard
        test_piece = Axolotl("TANGERINE")
        board.place_piece(Axolotl("TANGERINE"), 6, 3)        #bottom edge

        expected = {(6, 2), (5, 2), (5 ,3), (5, 4), (6, 4)}

        self.assertEqual(test_piece.get_valid_dests(board, 6, 3), expected)


    def test_valid_dests_empty_corner(self):
        """ Tests Axolotl get_valid_dests for: Axolotl is at a corner"""
        testg = self.game
        board = testg._gameboard
        test_piece = Axolotl("TANGERINE")
        board.place_piece(Axolotl("TANGERINE"), 6, 0)        #bottom-left corner

        expected = {(5, 0), (5, 1), (6, 1)}

        self.assertEqual(test_piece.get_valid_dests(board, 6, 0), expected)



    ### Tests with friendly pieces on the board.
    def test_valid_dests_fully_blocked(self):
        """ Tests Axolotl get_valid_dests for: Axolotl's dest squares are all occupied"""
        testg = self.game
        board = testg._gameboard
        test_piece = Axolotl("TANGERINE")
        board.place_piece(test_piece, 6, 0)

        blockers = [(3, 2), (2, 2), (2, 3), (2, 4), (3, 4), (4, 4), (4, 3), (4, 2)]

        for r, c in blockers:
            board.place_piece(Wombat('TANGERINE'), r, c)

        expected = set()

        self.assertEqual(test_piece.get_valid_dests(board, 3, 3), expected)

    def test_valid_dests_initial_pos(self):
        """ Tests Axolotl get_valid_dests where Axolotl is at one of its starting squares.
        Tests partial block (the Axolotl only has 2 moves)."""
        testg = self.game
        testg.new_game()
        board = testg._gameboard
        test_piece = board.get_square(6,0)

        expected = {(4,0), (5, 1)}

        self.assertEqual(test_piece.get_valid_dests(board, 6, 0), expected)


    ### Tests with opponent pieces on the board.
    def test_valid_dests_opponent(self):
        """ Tests Axolotl get_valid_dests where an opponent Piece occupies a potential destination"""
        testg = self.game
        board = testg._gameboard
        test_piece = Axolotl("TANGERINE")

        board.place_piece(test_piece, 3, 3)
        board.place_piece(Wombat("AMETHYST"), 3, 2)

        expected = {(3, 2), (2, 2), (2, 3), (2, 4), (3, 4), (4, 4), (4, 3), (4, 2)}

        self.assertEqual(test_piece.get_valid_dests(board, 3, 3), expected)
    

    ### Test where opponent and friendly pieces are present
    def test_valid_dests_mixed(self):
        testg = self.game
        board = testg._gameboard
        test_piece = Axolotl("TANGERINE")

        board.place_piece(test_piece, 3, 3)
        board.place_piece(Wombat("TANGERINE"), 3, 2)
        board.place_piece(Wombat("AMETHYST"), 2, 2)

        expected = {(3, 2), (2, 2), (2, 3), (2, 4), (3, 4), (4, 4), (4, 3), (4, 2)}


class WombatTest(unittest.TestCase):
    """ Contains unit tests for the Wombat Piece."""
    def setUp(self):
        self.game = AnimalGame(True)        # creates new game with empty board

    def test_init(self):
        """ Tests initialization and placement of Wombat. """
        testg = self.game
        board = testg._gameboard
        board.place_piece(Wombat("TANGERINE"), 3, 3)
        also_a_wombat = Wombat("AMETHYST")

        self.assertIsNotNone(board._get_at_coord('d4'))
        self.assertIsNotNone(board.get_square(3, 3))
        self.assertEqual(type(board.get_square(3, 3)), type(also_a_wombat))


    ### Isolated Piece tests
    def test_valid_dests_empty_center(self):
        """ Tests Wombat get_valid_dests for: Wombat in the middle of the board."""
        testg = self.game
        board = testg._gameboard
        test_piece = Wombat("TANGERINE")
        board.place_piece(Wombat("TANGERINE"), 3, 3)

        valid_dests = test_piece.get_valid_dests(board, 3, 3)

        self.assertIn((4, 4), valid_dests)
        self.assertIn((5, 5), valid_dests)
        self.assertIn((6, 6), valid_dests)
        self.assertNotIn((0, 1), valid_dests)

    def test_valid_dests_empty_edge(self):
        """ Tests Wombat get_valid_dests for: Wombat is at edge of the board."""
        testg = self.game
        board = testg._gameboard
        test_piece = Wombat("TANGERINE")
        board.place_piece(Wombat("TANGERINE"), 6, 3)  # bottom edge

        valid_dests = test_piece.get_valid_dests(board, 6, 3)

        self.assertIn((5, 3), valid_dests)
        self.assertIn((5, 2), valid_dests)
        self.assertIn((4, 1), valid_dests)
        self.assertIn((3, 0), valid_dests)
        self.assertNotIn((4, 3), valid_dests)       # wombat cannot slide >1 square orthgonally


    def test_valid_dests_empty_corner(self):
        """ Tests Wombat get_valid_dests for: Wombat is at a corner"""
        testg = self.game
        board = testg._gameboard
        test_piece = Wombat("TANGERINE")
        board.place_piece(Wombat("TANGERINE"), 0, 0)  # bottom-left corner

        valid_dests = test_piece.get_valid_dests(board, 0, 0)

        self.assertIn((1, 1), valid_dests)
        self.assertIn((2, 2), valid_dests)
        self.assertIn((3, 3), valid_dests)
        self.assertNotIn((4, 4), valid_dests)
        self.assertNotIn((5, 5), valid_dests)


    ### Tests with friendly pieces on the board.
    def test_valid_dests_smothered(self):
        """ Tests Wombat get_valid_dests for: Wombat is smothered by friendly pieces."""
        testg = self.game
        board = testg._gameboard
        test_piece = Wombat("TANGERINE")
        board.place_piece(test_piece, 6, 0)

        board.place_piece(Beluga("TANGERINE"), 6, 1)
        board.place_piece(Beluga("TANGERINE"), 5, 1)
        board.place_piece(Beluga("TANGERINE"), 5, 0)

        valid_dests = test_piece.get_valid_dests(board, 6, 0)

        self.assertEqual(valid_dests, set())


    def test_valid_dests_blocked(self):
        """ Tests Wombat get_valid_dests for: Wombat full range restricted by a friendly Piece. """
        testg = self.game
        board = testg._gameboard
        test_piece = Wombat("TANGERINE")
        board.place_piece(test_piece, 0, 0)

        board.place_piece(Beluga("TANGERINE"), 2, 2)

        valid_dests = test_piece.get_valid_dests(board, 0, 0)

        self.assertIn((1, 1), valid_dests)
        self.assertNotIn((2, 2), valid_dests)
        self.assertNotIn((3, 3), valid_dests)

        self.assertIn((0, 1), valid_dests)       # Wombat can also move 1 square orthogonally


    def test_valid_dests_initial_pos(self):
        """ Tests Wombat get_valid_dests at the initial board position"""
        testg = self.game
        testg.new_game()
        board = testg._gameboard
        test_piece = board.get_square(6, 2)

        valid_dests = test_piece.get_valid_dests(board, 6, 2)

        self.assertIn((5, 3), valid_dests)
        self.assertIn((4, 4), valid_dests)
        self.assertIn((3, 5), valid_dests)
        self.assertNotIn((2, 6), valid_dests)       # Wombat range is only 3 squares.

        self.assertNotIn((6, 1), valid_dests)       # Blocked by friendly pieces
        self.assertNotIn((6, 3), valid_dests)

        self.assertIn((5, 2), valid_dests)          # Wombat can also move 1 square orthogonally


    ### Tests with opponent pieces on the board.
    def test_valid_dest_opponent(self):
        """ Tests Wombat get_valid_dests where an opponent Piece occupies a potential destination"""
        testg = self.game
        board = testg._gameboard

        test_piece = Wombat("TANGERINE")
        board.place_piece(test_piece, 3, 3)

        board.place_piece(Wombat("AMETHYST"), 1, 1)

        valid_dests = test_piece.get_valid_dests(board, 3, 3)

        self.assertIn((2, 2), valid_dests)
        self.assertIn((1, 1), valid_dests)
        self.assertNotIn((0, 0), valid_dests)


    ### Test where both opponent and friendly pieces are present
    def test_valid_dests_mixed(self):
        testg = self.game
        board = testg._gameboard
        test_piece = Wombat("TANGERINE")

        board.place_piece(test_piece, 3, 3)
        board.place_piece(Wombat("TANGERINE"), 1, 1)
        board.place_piece(Wombat("AMETHYST"), 5, 5)

        valid_dests = test_piece.get_valid_dests(board, 3, 3)

        self.assertIn((4, 4), valid_dests)  # Slide toward opponent piece but not past
        self.assertIn((5, 5), valid_dests)
        self.assertNotIn((6, 6), valid_dests)

        self.assertIn((2, 2), valid_dests)  # Slide towards friendly piece
        self.assertNotIn((1, 1), valid_dests)


    
class QuokkaTest(unittest.TestCase):
    """ Contains unit tests for the Quokka Piece."""
    def setUp(self):
        self.game = AnimalGame(True)        # creates new game with empty board

    def test_init(self):
        """ Tests initialization and placement of Quokka. """
        testg = self.game
        board = testg._gameboard
        board.place_piece(Quokka("TANGERINE"), 3, 3)
        also_a_Quokka = Quokka("AMETHYST")

        self.assertIsNotNone(board._get_at_coord('d4'))
        self.assertIsNotNone(board.get_square(3, 3))
        self.assertEqual(type(board.get_square(3, 3)), type(also_a_Quokka))


    ### Isolated Piece tests
    def test_valid_dests_empty_center(self):
        """ Tests Quokka get_valid_dests for: Quokka in the middle of the board."""
        testg = self.game
        board = testg._gameboard
        test_piece = Quokka("TANGERINE")
        board.place_piece(Quokka("TANGERINE"), 3, 3)

        valid_dests = test_piece.get_valid_dests(board, 3, 3)

        self.assertIn((0, 3), valid_dests )
        self.assertIn((4, 4), valid_dests )
        self.assertIn((6, 3), valid_dests )


    def test_valid_dests_empty_edge(self):
        """ Tests Quokka get_valid_dests for: Quokka is at edge of the board."""
        testg = self.game
        board = testg._gameboard
        test_piece = Quokka("TANGERINE")
        board.place_piece(Quokka("TANGERINE"), 6, 3)  # bottom edge

        valid_dests = test_piece.get_valid_dests(board, 6, 3)

        self.assertIn((2, 3), valid_dests)
        self.assertIn((6, 0), valid_dests)
        self.assertIn((6, 6), valid_dests)
        self.assertIn((5, 2), valid_dests)


    def test_valid_dests_empty_corner(self):
        """ Tests Quokka get_valid_dests for: Quokka is at a corner"""
        testg = self.game
        board = testg._gameboard
        test_piece = Quokka("TANGERINE")
        board.place_piece(Quokka("TANGERINE"), 6, 0)  # bottom-left corner

        valid_dests = test_piece.get_valid_dests(board, 6, 0)

        self.assertIn((6, 4), valid_dests)
        self.assertIn((6, 3), valid_dests)
        self.assertIn((2, 0), valid_dests)
        self.assertIn((3, 0), valid_dests)
        self.assertIn((5, 1), valid_dests)


    ### Tests with friendly pieces on the board.
    def test_valid_dests_smothered(self):
        """ Tests Quokka get_valid_dests for: Quokka is smothered by friendly pieces."""
        testg = self.game
        board = testg._gameboard
        test_piece = Quokka("TANGERINE")
        board.place_piece(test_piece, 6, 0)

        board.place_piece(Beluga("TANGERINE"), 6, 1)
        board.place_piece(Beluga("TANGERINE"), 5, 1)
        board.place_piece(Beluga("TANGERINE"), 5, 0)

        valid_dests = test_piece.get_valid_dests(board, 6, 0)

        self.assertEqual(valid_dests, set())


    def test_valid_dests_blocked(self):
        """ Tests Quokka get_valid_dests for: Quokka full range restricted by a friendly Piece. """
        testg = self.game
        board = testg._gameboard
        test_piece = Quokka("TANGERINE")
        board.place_piece(test_piece, 5, 3)         # Quooka can slide from (5,3) to (1,3)

        board.place_piece(Beluga("TANGERINE"), 3, 3)

        valid_dests = test_piece.get_valid_dests(board, 5, 3)

        self.assertIn((4, 3), valid_dests)
        self.assertNotIn((3, 3), valid_dests)
        self.assertNotIn((2, 3), valid_dests)
        self.assertNotIn((1, 3), valid_dests)


    def test_valid_dests_initial_pos(self):
        """ Tests Quokka get_valid_dests at the initial board position"""
        testg = self.game
        testg.new_game()
        board = testg._gameboard
        test_piece = board.get_square(6, 3)

        valid_dests = test_piece.get_valid_dests(board, 6, 3)

        self.assertIn((5,3), valid_dests)
        self.assertIn((3,3), valid_dests)
        self.assertNotIn((6, 2), valid_dests)
        self.assertNotIn((6, 4), valid_dests)
        self.assertNotIn((6, 5), valid_dests)

    ### Tests with opponent pieces on the board.
    def test_valid_dest_opponent(self):
        """ Tests Quokka get_valid_dests where an opponent Piece occupies a potential destination"""
        testg = self.game
        board = testg._gameboard
        test_piece = Quokka("TANGERINE")

        board.place_piece(test_piece, 5, 3)
        board.place_piece(Wombat("AMETHYST"), 3, 3)

        valid_dests = test_piece.get_valid_dests(board, 5, 3)

        self.assertIn((4, 3), valid_dests)
        self.assertIn((3, 3), valid_dests)
        self.assertNotIn((2, 3), valid_dests)
        self.assertNotIn((1, 3), valid_dests)



    ### Test where both opponent and friendly pieces are present
    def test_valid_dests_mixed(self):
        testg = self.game
        board = testg._gameboard
        test_piece = Quokka("TANGERINE")

        board.place_piece(test_piece, 5, 3)
        board.place_piece(Wombat("TANGERINE"), 5, 1)
        board.place_piece(Wombat("AMETHYST"), 3, 3)

        valid_dests = test_piece.get_valid_dests(board, 5, 3)


        self.assertIn((4, 3), valid_dests)      # Slide toward opponent piece
        self.assertIn((3, 3), valid_dests)
        self.assertNotIn((2, 3), valid_dests)
        self.assertNotIn((1, 3), valid_dests)

        self.assertIn((5, 2), valid_dests)   # Slide towards friendly piece
        self.assertNotIn((5, 1), valid_dests)
        self.assertNotIn((5, 0), valid_dests)


