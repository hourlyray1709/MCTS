from engine import *
from TicTacToeBoard import * 
import random 

games = 100 
wins = 0 

for i in range(games): 
    test_board = [
        ["", "", ""],
        ["", "", ""],
        ["", "", ""]
        ]

    board = TicTacToeBoard(test_board)
    state = board.get_game_state() 

    while (not state[0]): 
        actions = board.get_actions() 
        if actions: 
            randIdx = random.randint(0, len(actions)-1)
            board = board.play(actions[randIdx]) 
            state = board.get_game_state() 
           # board.print_game_state() 
            #board.print() 
            if state[0]: break 

        actions = board.get_actions() 
        if actions: 
            randIdx = random.randint(0, len(actions)-1)
            node = Node(board, None, False) 
        
            # do at most 100 roll outs 
            for i in range(1000): 
                node.tree_traversal(node.visits)

            bestChild = node.get_best_children() 

            if bestChild: 
                for i in range(len(board.board_array)): 
                    for j in range(len(board.board_array[i])): 
                        if board.board_array[i][j] != bestChild.board.board_array[i][j]: 
                            board = board.play((i,j))
            else: 
                print("played random move")
                board = board.play(actions[randIdx]) 
            state = board.get_game_state() 
           # board.print_game_state() 
           # board.print() 
            if state[0]: break 
    
    state = board.get_game_state() 
    if state[1] == 1: 
        wins += 1 

print(wins / games)
