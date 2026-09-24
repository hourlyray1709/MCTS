from engine import * 

class TicTacToeBoard(AbstractBoard): 
    def __init__(self, board_array = None): 
        if board_array: 
            self.board_array = board_array 
        else: 
            self.board_array = [
                ["", "", ""], 
                ["", "", ""], 
                ["", "", ""]
                ]

    def get_current_player(self): 
        # return the current player - 0 for first player (X), 1 for second player (O)
        count = 0 
        for y in self.board_array: 
            for x in y: 
                if x != "": 
                    count += 1 

        return count % 2 


    def get_actions(self): 
        # return an array of (y,x) which are valid moves 
        valid = [] 
        for y in range(len(self.board_array)): 
            for x in range(len(self.board_array[y])): 
                if self.board_array[y][x] == "":
                    valid.append((y,x))
        return valid 

    def get_game_state(self): 
        # return (boolean: game is over, int: winner | currentPlayer) 
        # if draw, winner is -1
        
        # scan vertical 
        for i in range(len(self.board_array[0])): 
            column_string = "".join([self.board_array[j][i] for j in range(len(self.board_array))])

            if column_string == "XXX": 
                return (1, 0)
            elif column_string == "OOO": 
                return (1, 1)

        # scan horizontal 
        for i in range(len(self.board_array)): 
            row_string = "".join(self.board_array[i])

            if row_string == "XXX": 
                return (1, 0)
            elif row_string == "OOO": 
                return (1, 1)

        # scan diagonal 
        diag_1 = "".join([self.board_array[i][i] for i in range(len(self.board_array))])
        diag_2 = "".join([self.board_array[i][len(self.board_array[i]) - 1 - i] for i in range(len(self.board_array)-1, -1, -1)])

        if diag_1 == "XXX": 
            return (1, 0)
        elif diag_1 == "OOO": 
            return (1, 1)

        if diag_2 == "XXX": 
            return (1, 0)
        elif diag_2 == "OOO": 
            return (1, 1)

        actions = self.get_actions()

        if len(actions) == 0: 
            return (1, -1)
        else: 
            return (0, self.get_current_player()) 

    def print_game_state(self): 
        state = self.get_game_state()
        gameEnded = state[0]
        winner = state[1] 

        if gameEnded: 
            if winner == 0: 
                print("Player 1 has won") 
            elif winner == 1: 
                print("Player 2 has won") 
            else: 
                print("Draw") 
        else: 
            print(f"The game has not finished. It is player {winner+1}'s turn")

    def print(self): 
        for i in self.board_array: 
            print(i)
        print("-----------------")
    
    def score(self, playAsFirst=True): 
        # return score of the board for the AI 
        state = self.get_game_state() 
        if state[0]: 
            if playAsFirst: 
                scoreDict = {
                    0 : 1,         # first player is 0, so if 0 wins, we get a score of 1 
                    1 : 0, 
                    -1 : 0.5       # -1 = draw 
                    }
                return scoreDict[state[1]]
            else: 
                scoreDict = {
                    0 : 0,         # first player is 0, so if 0 wins, we get a score of 0 
                    1 : 1, 
                    -1 : 0.5       # -1 = draw 
                    }
                return scoreDict[state[1]]
            
    
    def play(self, move): 
        # return a new board object of after the move has been played 
        valid_moves = self.get_actions()
        if move in valid_moves: 
            newBoardArray = deepcopy(self.board_array) 
            playAsFirst = self.get_current_player() == 0
            if playAsFirst: 
                newBoardArray[move[0]][move[1]] = "X"
            else: 
                newBoardArray[move[0]][move[1]] = "O"
            newBoard = TicTacToeBoard(newBoardArray)
            return newBoard 
        return None 
