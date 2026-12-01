# portfolio-project

This is an implementation of a simple animal-themed abstract board game, described below. Part of this description has been taken from the original project requirements.

The game takes place on a 7x7 grid. Locations on the board will be specified using "algebraic notation", with columns labeled a-g and rows labeled 1-7.

One side's pieces are called 'tangerine' and the other side 'amethyst'. The tangerine player moves first.


**Piece movements**: The table below gives the names and movements for each piece (like the colors of the two sides, the names of the pieces don't affect the game and are just to make talking about them easier).
* The _distance_ is the number of squares a piece can move in its given direction.
* The _locomotion_ is either sliding or jumping. A sliding piece can move any (nonzero) number of squares up to its distance in a straight line, but is blocked if a piece is in the way. A jumping piece must move its full number of squares in a straight line, but it cannot be blocked. It technically doesn't matter if a piece with distance 1 is sliding or jumping.
* The _direction_ a piece moves is either orthogonal or diagonal (orthogonal just means vertical or horizontal). However, any diagonal-moving piece can also move 1 square orthogonally **instead of** its normal move and any orthogonal-moving piece can also move 1 square diagonally **instead of** its normal move. It technically doesn't matter if a piece with distance 1 is orthogonal or diagonal.
    * For example, an **orthogonal jumping** piece with a distance of **2** could either move 2 squares orthogonally or 1 square diagonally, but could not move 1 square orthogonally.
* If a piece moves to a square that contains an enemy piece, it captures that piece by replacing it on the square and removing the captured piece from the board.
* A piece cannot move to a square that contains a friendly piece.

| Name | Direction | Distance | Locomotion |
|---|---|---|---|
| beluga | orthogonal | 2 | jumping |
| axolotl | diagonal | 1 | jumping |
| wombat | diagonal | 3 | sliding |
| quokka | orthogonal | 4 | sliding |

**Starting position**: The tangerine player's pieces start in row 1 and the amethyst player's pieces start in row 7. The order of pieces in the row (for both players) is as follows:

| beluga | axolotl | wombat | quokka |  wombat | axolotl | beluga |
|---|---|---|---|---|---|---|

 The pieces are placed in the order given, with the first piece in the row placed in column a, the second piece in column b, etc.


