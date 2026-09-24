import math 
import random
from copy import deepcopy

# template for future boards
class AbstractBoard: 
    def __init__(self): 
        pass 

    def get_current_player(self): 
        # return the current player 
        pass 

    def get_actions(self): 
        # return an array of TicTacToeBoard which are valid progressions 
        pass

    def get_game_state(self): 
        # return "game over" | current player 
        pass 

    def score(self): 
        # return score of the board for the AI 
        pass
    
    def play(self, move): 
        # return a new board object of after the move has been played 
        pass 


# core monte carlo tree search described here 
# https://www.youtube.com/watch?v=UXW2yZndl7U
class Node: 
    def __init__(self, board: AbstractBoard, parent, playAsFirst): 
        self.visits = 0 
        self.total = 0 
        self.children = [] 
        self.board = board
        self.parent = parent 
        self.playAsFirst = playAsFirst

    def ucb1(self, totalVisits): 
        # return a score that determines the nodes that get expanded next 
        # balances between exploration and exploitation 
        if self.visits == 0:
            return "Infinity"

        average = self.total / self.visits 
        c = 1.414
        inner = math.log(totalVisits / self.visits)
        outer = math.sqrt(inner) 
        score = average + c * outer 

        return score 

    def get_best_children(self): 
        bestScore = 0 
        bestChild = None 
        for child in self.children: 
            if child.visits == 0: 
                continue 
            else: 
                score = child.total / child.visits 
                if score > bestScore: 
                    bestScore = score 
                    bestChild = child 
        return bestChild


    def tree_traversal(self, totalVisits): 
        # expands the node that has the best ucb1 score
        isLeaf = len(self.children) == 0 

        if (not isLeaf): 
            bestScore = 0 
            bestChild = None 
            infinityChildren = [] 
            for child in self.children: 
                score = child.ucb1(totalVisits)

                if score == "Infinity": 
                    infinityChildren.append(child) 
                elif score > bestScore: 
                    bestScore = score 
                    bestChild = child 

            if len(infinityChildren) == 0: 
                bestChild.tree_traversal(totalVisits) 
            else: 
                randomIdx = random.randint(0, len(infinityChildren)-1)
                infinityChildren[randomIdx].tree_traversal(totalVisits) 
        else: 
            self.node_expansion() 


    def node_expansion(self): 
        if self.visits == 0: 
            self.rollout() 
        else: 
            actions = self.board.get_actions() 
            newNodes = [] 

            for action in actions: 
                newBoard = self.board.play(action)
                newNode = Node(newBoard, self, self.playAsFirst)
                newNodes.append(newNode) 
                self.children.append(newNode)

            if newNodes: 
                randomIdx = random.randint(0, len(newNodes)-1) 
                newNodes[randomIdx].rollout() 


    def rollout(self): 
        simulationBoard = deepcopy(self.board) 
        while True: 
            # if is terminal 
            if simulationBoard.get_game_state()[0]: 
                value =  simulationBoard.score(self.playAsFirst)
                self.backprop(value) 
                return value 
            actions = simulationBoard.get_actions()
            randomIdx = random.randint(0, len(actions)-1)
            action = actions[randomIdx]
            simulationBoard = simulationBoard.play(action) 


    def backprop(self, value):
        self.total += value 
        self.visits += 1 

        if self.parent: 
            self.parent.backprop(value)


