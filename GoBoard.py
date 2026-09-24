from engine import * 

class GoBoard(AbstractBoard): 
    def __init__(self, size: 5 | 7 | 9 | 13, board_array = None, current_player="Black"):
        if board_array != None: 
            self.board_array = board_array 
        else: 
            self.board_array = [["" for i in range(size)] for i in range(size)] 

        self.current_player = current_player 

class GoHistory: 
    def __init__(self): 
        self.history = [] 

    def remember(self, board: GoBoard): 
        self.history.append(board)
    