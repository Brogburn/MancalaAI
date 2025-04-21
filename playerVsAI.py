from games import *

import random

class Mancala(Game):
    def __init__(self, pits_per_player, stones_per_pit):
        """
        The constructor for the Mancala class defines several instance variables:

        pits_per_player: This variable stores the number of pits each player has.
        stones_per_pit: It represents the number of stones each pit contains at the start of any game.
        current_player: This variable takes the value 1 or 2, as it's a two-player game, indicating which player's turn it is.
        p1_pits_index: A list containing two elements representing the start and end indices of player 1's pits in the board data structure.
        p2_pits_index: Similar to p1_pits_index, it contains the start and end indices for player 2's pits on the board.
        p1_mancala_index and p2_mancala_index: These variables hold the indices of the Mancala pits on the board for players 1 and 2, respectively.
        """
        board = [stones_per_pit] * ((pits_per_player+1) * 2)
        self.pits_per_player = pits_per_player
        self.players = 2
        self.p1_pits_index = [0, self.pits_per_player-1]
        self.p1_mancala_index = self.pits_per_player
        self.p2_pits_index = [self.pits_per_player+1, len(board)-1-1]
        self.p2_mancala_index = len(board)-1
        
        # Zeroing the Mancala for both players
        board[self.p1_mancala_index] = 0
        board[self.p2_mancala_index] = 0

        #initial state for mancala game
        self.initial = GameState(to_move=1, utility=0, board= board, moves= [1,2,3,4,5,6])


    def display(self, state):
        """
        Displays the board in a user-friendly format
        """
        player_1_pits = state.board[self.p1_pits_index[0]: self.p1_pits_index[1]+1]
        player_1_mancala = state.board[self.p1_mancala_index]
        player_2_pits = state.board[self.p2_pits_index[0]: self.p2_pits_index[1]+1]
        player_2_mancala = state.board[self.p2_mancala_index]

        print('P1               P2')
        print('     ____{}____     '.format(player_2_mancala))
        for i in range(self.pits_per_player):
            if i == self.pits_per_player - 1:
                print('{} -> |_{}_|_{}_| <- {}'.format(i+1, player_1_pits[i], 
                        player_2_pits[-(i+1)], self.pits_per_player - i))
            else:    
                print('{} -> | {} | {} | <- {}'.format(i+1, player_1_pits[i], 
                        player_2_pits[-(i+1)], self.pits_per_player - i))
            
        print('         {}         '.format(player_1_mancala))
        turn = 'P1' if state.to_move == 1 else 'P2'
        print('Turn: ' + turn)
        
    def valid_move(self, board, player, pit):
        """
        Function to check if the pit chosen by the current_player is a valid move.
        """
        
        # write your code here

        #value to return to check if valid
        valid = True

        #player 1 valid move
        if player == 1:
            #check in range
            if pit-1 not in range (0, self.pits_per_player):
            #not valid move, prompt picking new move
                valid = False
                
            #check if pit not empty
            if board[pit-1] == 0 :
                #not valid move, prompt picking new move
                valid = False

        #player 2 valid move
        else:
            if pit-1 not in range(self.pits_per_player+1, len(board)-1):
            #not valid move, prompt picking new move
                valid = False
            
            #check if pit not empty
            if board[pit-1] == 0:
                #not valid move, prompt picking new move
                valid = False

        return valid
        
    
    def result(self, state, pit):
        """
        This function simulates a single move made by a specific player using their selected pit. It primarily performs three tasks:
        1. It checks if the chosen pit is a valid move for the current player. If not, it prints "INVALID MOVE" and takes no action.
        2. It verifies if the game board has already reached a winning state. If so, it prints "GAME OVER" and takes no further action.
        3. After passing the above two checks, it proceeds to distribute the stones according to the specified Mancala rules.

        Finally, the function then switches the current player, allowing the other player to take their turn.
        """
        
        # write your code here
        board = state.board.copy()
        
        #check player turn
        
        if state.to_move == 2:
            pit = pit + self.pits_per_player + 1
        
        if self.valid_move(board, state.to_move, pit) == 1:
            move = (state.to_move, pit)
            #print (move)
            if self.terminal_test(state) ==  False:
                stones = board[pit - 1] #amount of stones to move
                      
                board[pit -1] = 0 #empty current pit
                pit_insert = pit - 1 #pit to insert into
                for i in range (stones): #iteration for each stone placed
                    pit_insert = pit_insert + 1 #moving to next pit each stone
                    if pit_insert > len(board)-1: #if we hit end of index, reset pit to insert to 0
                        pit_insert = 0
                        
                    if pit_insert == self.p1_mancala_index: #if inserting to p1 mancala, check that player is p1
                        if state.to_move != 1: #skip if not p1
                            pit_insert = pit_insert + 1
                                
                    if pit_insert == self.p2_mancala_index: #if inserting to p2 mancala, check that player is p2
                        if state.to_move != 2: #skip if not p2
                            pit_insert = 0

                    board[pit_insert] += 1 #drop stone into pit

                #if the final pit we inserted is not the mancala and was empty prior to insertion and was on the current players side
                if state.to_move == 1:
                    if pit_insert in range(0, self.pits_per_player) and board[pit_insert] == 1:
                        captured = 1 + board[len(board)-2 - pit_insert] #stones captured from your side and other side
                        board[pit_insert] = 0 #capture the stone just placed
                        board[len(board)-2 - pit_insert] = 0 #capture opponents stone from adjacent pit
                        board[self.p1_mancala_index] += captured

                if state.to_move == 2:
                    if pit_insert in range(self.pits_per_player+1, len(board)-1) and board[pit_insert] == 1:
                        captured = 1 + board[self.pits_per_player - 1 - (pit_insert - (self.pits_per_player + 1))] #stones captured from your side and other side
                        board[pit_insert] = 0 #capture the stone just placed
                        board[self.pits_per_player - 1 - (pit_insert - (self.pits_per_player + 1))] = 0  #capture opponents stone from adjacent pit
                        board[self.p2_mancala_index] += captured


                #if game ended from turn
                p1Side= 1

                p2Side = 1
         
                #check p1 side
                for i in range(0, self.pits_per_player):
                    if board[i] != 0: #non empty pit
                        p1Side = 0 #game not over
        
                #check p2 side
                for i in range(self.pits_per_player+1, len(board)-1):
                    if board[i] != 0:
                        p2Side = 0
        
                if p1Side or p2Side == 1: #game over
                    for i in range (0, self.pits_per_player): #add p1 pits to p1 mancala
                        board[self.p1_mancala_index] += state.board[i]
                        board[i] = 0
        
                    for i in range (self.pits_per_player+1, len(board)-1): #add p1 pits to p2 mancala
                        board[self.p2_mancala_index] += board[i]
                        board[i] = 0

        move = 1 if state.to_move == 2 else 2
        return GameState(to_move=move, 
                         utility= self.compute_utility2(board),
                         board= board, 
                         moves= self.next_actions(board, move))
      

    def utility(self, state, player):
        #estimated utility of move
        return state.utility if player == 1 else -state.utility 
        
    def compute_utility(self, board):
        #how we compute utility
        
        return board[self.p1_mancala_index] - board[self.p2_mancala_index] #how many more stones player1 has than player2

    def compute_utility2(self, board):
        #alternative utility that measures amount of stones captured unless it is a terminal state, then it gives a large reward
        # (VERY BAD UTILITY FUNCTION DONT USE THIS)
        p1 = 0
        p2 = 0
        for i in range (0, self.pits_per_player+1):
            p1 += board[i]
        for i in range(self.pits_per_player+1, len(board)):
            p2 += board[i]
        return p1 - p2

    def next_actions(self, board, player):
        """Locally defined next moves available"""
        valid = []
        
        if player == 1: #player 1
            for i in range(1, self.pits_per_player+1):
                if self.valid_move(board, player, i) == 1:
                    valid.append(i)

        else: #player 2
            for i in range(self.pits_per_player+2, len(board)):
                if self.valid_move(board, player, i) == 1:
                    valid.append(i+1 - (len(board) - self.pits_per_player))

        
        #returns a list of valid moves
        return valid    
    
    def actions(self, state):
        """Return a list of the allowable moves at this point."""
        valid = []
        
        if state.to_move == 1: #player 1
            for i in range(1, self.pits_per_player+1):
                if self.valid_move(state.board, state.to_move, i) == 1:
                    valid.append(i)

        else: #player 2
            for i in range(self.pits_per_player+2, len(state.board)):
                if self.valid_move(state.board, state.to_move, i) == 1:
                    valid.append(i+1 - (len(state.board) - self.pits_per_player))

        
        #returns a list of valid moves
        return valid

    def terminal_test(self, state):
        """Return True if this is a final state for the game."""

        return not self.actions(state)

    def to_move(self, state):
        """Return the player whose move it is in this state."""
        
        return state.to_move


def alpha_beta_cutoff_search(state, game, d=4, cutoff_test=None, eval_fn=None):
    """Search game to determine best action; use alpha-beta pruning.
    This version cuts off search and uses an evaluation function."""

    player = game.to_move(state)

    # Functions used by alpha_beta
    def max_value(state, alpha, beta, depth):
        if cutoff_test(state, depth):
            return eval_fn(state)
        v = -np.inf
        for a in game.actions(state):
            v = max(v, min_value(game.result(state, a), alpha, beta, depth + 1))
            if v >= beta:
                return v
            alpha = max(alpha, v)
        return v

    def min_value(state, alpha, beta, depth):
        if cutoff_test(state, depth):
            return eval_fn(state)
        v = np.inf
        for a in game.actions(state):
            v = min(v, max_value(game.result(state, a), alpha, beta, depth + 1))
            if v <= alpha:
                return v
            beta = min(beta, v)
        return v

    # Body of alpha_beta_cutoff_search starts here:
    # The default test cuts off at depth d or at a terminal state
    cutoff_test = (cutoff_test or (lambda state, depth: depth > d or game.terminal_test(state)))
    eval_fn = eval_fn or (lambda state: game.utility(state, player))
    best_score = -np.inf
    beta = np.inf
    best_action = None
    for a in game.actions(state):
        v = min_value(game.result(state, a), best_score, beta, 1)
        if v > best_score:
            best_score = v
            best_action = a
    return best_action

player = None
game = Mancala(6,4)
state = game.initial
while game.terminal_test(state) == False:
    moves = game.actions(state)
    game.display(state)
    while player not in moves: 
        print(player)
        print("Valid moves: ", moves)
        player = int(input("Select a move: "))
        if player not in moves:
            print("Invalid Move")
    state = game.result(state, player)
    game.display(state)
    if game.terminal_test(state) == True:
        break
    move = alpha_beta_cutoff_search(state, game)
    print("AI made move: ", move)
    state = game.result(state, move)
    if game.terminal_test(state) == True:
        break

print("--------------------------------------------------------------------FINAL--------------------------------------------------------------------")
game.display(state)
print("You: ", state.board[game.p1_mancala_index])
print("AI: ", state.board[game.p2_mancala_index])