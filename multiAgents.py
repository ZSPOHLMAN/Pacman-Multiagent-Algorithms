# multiAgents.py
# --------------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.
# 
# Attribution Information: The Pacman AI projects were developed at UC Berkeley.
# The core projects and autograders were primarily created by John DeNero
# (denero@cs.berkeley.edu) and Dan Klein (klein@cs.berkeley.edu).
# Student side autograding was added by Brad Miller, Nick Hay, and
# Pieter Abbeel (pabbeel@cs.berkeley.edu).

import time
from util import manhattanDistance
from game import Directions
import random, util

from game import Agent
from pacman import GameState

class ReflexAgent(Agent):
    """
    A reflex agent chooses an action at each choice point by examining
    its alternatives via a state evaluation function.

    The code below is provided as a guide.  You are welcome to change
    it in any way you see fit, so long as you don't touch our method
    headers.
    """


    def getAction(self, gameState: GameState):
        """
        You do not need to change this method, but you're welcome to.

        getAction chooses among the best options according to the evaluation function.

        Just like in the previous project, getAction takes a GameState and returns
        some Directions.X for some X in the set {NORTH, SOUTH, WEST, EAST, STOP}
        """
        # Collect legal moves and successor states
        legalMoves = gameState.getLegalActions()

        # Choose one of the best actions
        scores = [self.evaluationFunction(gameState, action) for action in legalMoves]
        bestScore = max(scores)
        bestIndices = [index for index in range(len(scores)) if scores[index] == bestScore]
        chosenIndex = random.choice(bestIndices) # Pick randomly among the best

        "Add more of your code here if you want to"

        return legalMoves[chosenIndex]

    def evaluationFunction(self, currentGameState: GameState, action):
        """
        Design a better evaluation function here.

        The evaluation function takes in the current and proposed successor
        GameStates (pacman.py) and returns a number, where higher numbers are better.

        The code below extracts some useful information from the state, like the
        remaining food (newFood) and Pacman position after moving (newPos).
        newScaredTimes holds the number of moves that each ghost will remain
        scared because of Pacman having eaten a power pellet.

        Print out these variables to see what you're getting, then combine them
        to create a masterful evaluation function.
        """
        # Useful information you can extract from a GameState (pacman.py)
        successorGameState = currentGameState.generatePacmanSuccessor(action)#from pacman.py, this is a move that pacman can make  
        newPos = successorGameState.getPacmanPosition()
        newFood = successorGameState.getFood()
        newGhostStates = successorGameState.getGhostStates()
        newScaredTimes = [ghostState.scaredTimer for ghostState in newGhostStates]

        "*** YOUR CODE HERE ***"
        score = successorGameState.getScore() #this is going to be the score returned based on the weighted values

        #good to be close to food
        #good to have less food
        #good to have a higher score in general (this is handled by taking in the previous score)
        #good to be further away from the ghost
        #the further away the ghost's timer is away from 0 the better
        #the stop action is very bad!!!!
        ####################################################
        #cliose to food
        numFoodLeft = successorGameState.getNumFood()
        count = 0
        coordinates = []
        #find where the food is
        for i,col in enumerate(newFood):
            for j,row in enumerate(col):
                if(count == numFoodLeft):
                    break
                if row:
                    coordinates.append((i,j))
                    count += 1
        

        distance = 20 

        pmanPos = successorGameState.getPacmanPosition()
        if coordinates:
            #idea 1 calculate the average distance away
            #idea 2 calculate the closest
            distance = min([(manhattanDistance(c,pmanPos)) for c in coordinates])
        
        #distance starts at 20, subtract the manhattan distance for final score boost

        score = score + (20 - distance)
        #################################################################
        #read ghost's timer
        for time in newScaredTimes:
            if time > 0:
                score += 10
        #################################################################
        #less food is good
        if numFoodLeft < currentGameState.getNumFood():
            score += 15
        #################################################################
        #dont stop
        if action == Directions.STOP:
            score = score - 100
        #################################################################
        #if my next move gets me withing 2 manhattan of a ghost, dont do that (2 because i can only see where the ghost is now)
        #not where it will move
        for ghost in newGhostStates:
            ghostPos = ghost.getPosition()
            distance  = manhattanDistance(pmanPos, ghostPos)
            if distance < 2:
                score = score - 200
        

        


        
            
        return score

def scoreEvaluationFunction(currentGameState: GameState):
    """
    This default evaluation function just returns the score of the state.
    The score is the same one displayed in the Pacman GUI.

    This evaluation function is meant for use with adversarial search agents
    (not reflex agents).
    """
    return currentGameState.getScore()

class MultiAgentSearchAgent(Agent):
    """
    This class provides some common elements to all of your
    multi-agent searchers.  Any methods defined here will be available
    to the MinimaxPacmanAgent, AlphaBetaPacmanAgent & ExpectimaxPacmanAgent.

    You *do not* need to make any changes here, but you can if you want to
    add functionality to all your adversarial search agents.  Please do not
    remove anything, however.

    Note: this is an abstract class: one that should not be instantiated.  It's
    only partially specified, and designed to be extended.  Agent (game.py)
    is another abstract class.
    """

    def __init__(self, evalFn = 'scoreEvaluationFunction', depth = '2'):
        self.index = 0 # Pacman is always agent index 0
        self.evaluationFunction = util.lookup(evalFn, globals())
        self.depth = int(depth)

class MinimaxAgent(MultiAgentSearchAgent):
    """
    Your minimax agent (question 2)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the minimax action from the current gameState using self.depth
        and self.evaluationFunction.

        Here are some method calls that might be useful when implementing minimax.

        gameState.getLegalActions(agentIndex):
        Returns a list of legal actions for an agent
        agentIndex=0 means Pacman, ghosts are >= 1

        gameState.generateSuccessor(agentIndex, action):
        Returns the successor game state after an agent takes an action

        gameState.getNumAgents():
        Returns the total number of agents in the game

        gameState.isWin():
        Returns whether or not the game state is a winning state

        gameState.isLose():
        Returns whether or not the game state is a losing state
        """
        "*** YOUR CODE HERE ***"
        #########################################
        #functions for recursion
        def minimax(state, depth, agentIndex):
            #print(f"goal depth: {self.depth}, current depth: {depth}")

            if state.isWin() or state.isLose() or depth == self.depth:
                return self.evaluationFunction(state)

            if agentIndex == 0:
                return maxValue(state, depth, agentIndex)
            else:
                return minValue(state, depth, agentIndex)
        
        def maxValue(state, depth, agentIndex):
            actions = state.getLegalActions(agentIndex)
            v = -100000
            for action in actions:
                successor = state.generateSuccessor(agentIndex, action)
                newIndex = (agentIndex + 1) % state.getNumAgents()
                newDepth = depth
                if newIndex == 0:
                    newDepth = depth + 1

                v = max(v, minimax(successor, newDepth, newIndex))
            return v

        def minValue(state, depth, agentIndex):
            actions = state.getLegalActions(agentIndex)
            v = 100000
            for action in actions:
                successor = state.generateSuccessor(agentIndex, action)
                newIndex = (agentIndex + 1) % state.getNumAgents()
                newDepth = depth
                if newIndex == 0:
                    newDepth = depth + 1

                v = min(v, minimax(successor, newDepth, newIndex))
            return v
        

        bestMove = None
        bestValue = -100000 
        for action in gameState.getLegalActions(0):
            successor = gameState.generateSuccessor(0, action)
            value = minimax(successor, 0, 1)
            if value > bestValue:
                bestValue = value
                bestMove = action
        
        return bestMove


class AlphaBetaAgent(MultiAgentSearchAgent):
    """
    Your minimax agent with alpha-beta pruning (question 3)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the minimax action using self.depth and self.evaluationFunction
        """
        "*** YOUR CODE HERE ***"
        
        def alphabeta(state, depth, agentIndex, alpha, beta):
            # Terminal test
            if depth == self.depth or state.isWin() or state.isLose():
                return self.evaluationFunction(state)
            
            if agentIndex == 0:  # Pacman (max)
                return maxValue(state, depth, agentIndex, alpha, beta)
            else:  # Ghost (min)
                return minValue(state, depth, agentIndex, alpha, beta)
        
        def maxValue(state, depth, agentIndex, alpha, beta):
            v = float('-inf')
            actions = state.getLegalActions(agentIndex)
            
            for action in actions:
                successor = state.generateSuccessor(agentIndex, action)
                nextAgent = (agentIndex + 1) % state.getNumAgents()
                nextDepth = depth + 1 if nextAgent == 0 else depth
                
                v = max(v, alphabeta(successor, nextDepth, nextAgent, alpha, beta))
                
                if v > beta:
                    return v
                alpha = max(alpha, v)
            
            return v
        
        def minValue(state, depth, agentIndex, alpha, beta):
            v = float('inf')
            actions = state.getLegalActions(agentIndex)
            
            for action in actions:
                successor = state.generateSuccessor(agentIndex, action)
                nextAgent = (agentIndex + 1) % state.getNumAgents()
                nextDepth = depth + 1 if nextAgent == 0 else depth
                
                v = min(v, alphabeta(successor, nextDepth, nextAgent, alpha, beta))
                
                if v < alpha:
                    return v
                beta = min(beta, v)
            
            return v
        
        # Start the search
        alpha = float('-inf')
        beta = float('inf')
        bestAction = None
        bestValue = float('-inf')
        
        for action in gameState.getLegalActions(0):
            successor = gameState.generateSuccessor(0, action)
            value = alphabeta(successor, 0, 1, alpha, beta)
            
            if value > bestValue:
                bestValue = value
                bestAction = action
            
            alpha = max(alpha, bestValue)
        
        return bestAction

class ExpectimaxAgent(MultiAgentSearchAgent):
    """
      Your expectimax agent (question 4)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the expectimax action using self.depth and self.evaluationFunction

        All ghosts should be modeled as choosing uniformly at random from their
        legal moves.
        """
        "*** YOUR CODE HERE ***"
        def expectimax(state, depth, agentIndex):
            if depth == self.depth or state.isWin() or state.isLose():
                return self.evaluationFunction(state)

            if(agentIndex == 0):#pacman chooses best move
                return maxValue(state, depth, agentIndex)
            else:#ghost make a random move
                return randomMove(state, depth, agentIndex)


        def maxValue(state, depth, agentIndex):
            actions = state.getLegalActions(agentIndex)
            v = -100000
            for action in actions:
                successor = state.generateSuccessor(agentIndex, action)
                newIndex = (agentIndex + 1) % state.getNumAgents()
                newDepth = depth

                if newIndex == 0:
                    newDepth = depth + 1

                v = max(v, expectimax(successor, newDepth, newIndex))
            return v

        def randomMove(state, depth, agentIndex):
            actions = state.getLegalActions(agentIndex)
            v = 0
            for action in actions:
                successor = state.generateSuccessor(agentIndex, action) 
                newIndex = (agentIndex + 1) % state.getNumAgents()
                newDepth = depth

                if newIndex == 0:
                    newDepth = depth + 1

                v = v + expectimax(successor, newDepth, newIndex)

            v = v/len(actions)

            return v


        #tree root

        bestAction = None
        bestValue = -100000

        for action in gameState.getLegalActions(0):
            successor = gameState.generateSuccessor(0,action)
            value = expectimax(successor, 0, 1)
            if value > bestValue:
                bestValue = value
                bestAction = action

        return bestAction
    




def betterEvaluationFunction(currentGameState: GameState):
    """
    Your extreme ghost-hunting, pellet-nabbing, food-gobbling, unstoppable
    evaluation function (question 5).

    DESCRIPTION: Combines multiple factors to evaluate state quality:
    - Current game score (base value)
    - Distance to closest food (closer is better)
    - Number of remaining food pellets (fewer is better)
    - Distance to ghosts (further is better, unless ghosts are scared)
    - Power pellet remaining time and proximity
    - Penalty for being too close to non-scared ghosts
    """
    
    # Get current state information
    pos = currentGameState.getPacmanPosition()
    food = currentGameState.getFood()
    ghostStates = currentGameState.getGhostStates()
    scaredTimes = [ghost.scaredTimer for ghost in ghostStates]
    capsules = currentGameState.getCapsules()
    
    # Start with the base game score
    score = currentGameState.getScore()
    # Count remaining food pellets (fewer is better)
    foodCount = currentGameState.getNumFood()
    score -= foodCount * 10  # Penalty for each remaining food
    
    # Distance to closest food (closer is better)
    foodList = food.asList()
    if foodList:
        # Find minimum distance to any food
        minFoodDist = min([manhattanDistance(pos, foodPos) for foodPos in foodList])
        score += 20 / (minFoodDist + 1)  # Higher score for closer food

        #average distance to food should provide a bonus
        #this gets pacman stuck in the middle if there is a equal amount on both sides and the ghost is too far away
        i = 0
        for fPos in foodList:
            #give an extra 5 points for every food within 15 dist.
            if(manhattanDistance(pos,fPos) < 15):
                score +=2
            
    else:
        score += 500  # Bonus if no food left (winning state)
    
    # GHOST METRICS
    for i, ghost in enumerate(ghostStates):
        ghostPos = ghost.getPosition()
        distToGhost = manhattanDistance(pos, ghostPos)
        
        if scaredTimes[i] > 0:
            if distToGhost > 0:
                score += 200 / (distToGhost + 1)  # Closer to scared ghost = better
            score += scaredTimes[i] * 5  # Bonus for longer scared time
        else:
            # Ghost is bad
            if distToGhost < 2:
                score -= 200  # Heavy penalty for being too close
            score -= 50 / (distToGhost + 1)  # Penalty inversely proportional to distance
    
    # Distance to closest capsule
    if capsules:
        minCapsuleDist = min([manhattanDistance(pos, cap) for cap in capsules])
        score += 60 / (minCapsuleDist + 1)  # Bonus for being near capsules
    
    return score
# Abbreviation
better = betterEvaluationFunction
