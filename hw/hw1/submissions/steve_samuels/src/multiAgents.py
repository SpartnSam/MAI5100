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


from collections import deque

from util import manhattanDistance
from game import Directions
import random, util

from game import Agent
from pacman import GameState


def _mazeDistances(start, walls):
    """Compute wall-aware shortest path distances from start using BFS."""
    distances = {start: 0}
    frontier = deque([start])
    while frontier:
        x, y = frontier.popleft()
        for neighbor in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            nx, ny = neighbor
            if (0 <= nx < walls.width and 0 <= ny < walls.height
                    and not walls[nx][ny] and neighbor not in distances):
                distances[neighbor] = distances[(x, y)] + 1
                frontier.append(neighbor)
    return distances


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
        successorGameState = currentGameState.generatePacmanSuccessor(action)
        newPos = successorGameState.getPacmanPosition()
        newFood = successorGameState.getFood()
        newGhostStates = successorGameState.getGhostStates()
        newScaredTimes = [ghostState.scaredTimer for ghostState in newGhostStates]

        if successorGameState.isWin():
            return float('inf')
        if successorGameState.isLose():
            return float('-inf')

        score = successorGameState.getScore()
        # Wall-aware distances avoid preferring targets that are close through a wall.
        distances = _mazeDistances(newPos, successorGameState.getWalls())

        food = newFood.asList()
        if food:
            # Encourage progress toward the nearest remaining food.
            nearestFoodDistance = min(
                distances.get(position, manhattanDistance(newPos, position))
                for position in food
            )
            score += 10.0 / (nearestFoodDistance + 1)

        capsules = successorGameState.getCapsules()
        if capsules:
            # Keep capsules attractive, especially when an active ghost is nearby.
            nearestCapsuleDistance = min(
                distances.get(position, manhattanDistance(newPos, position))
                for position in capsules
            )
            score += 2.0 / (nearestCapsuleDistance + 1)

        activeGhostNearby = False
        # Avoid active ghosts, but pursue scared ones only while they remain vulnerable.
        for ghostState, scaredTime in zip(newGhostStates, newScaredTimes):
            ghostPosition = ghostState.getPosition()
            if ghostPosition is None:
                continue

            if scaredTime > 0:
                ghostDistance = manhattanDistance(newPos, ghostPosition)
                if scaredTime >= ghostDistance:
                    score += 20.0 / (ghostDistance + 1)
            else:
                gridPosition = (int(round(ghostPosition[0])),
                                int(round(ghostPosition[1])))
                ghostDistance = distances.get(
                    gridPosition, manhattanDistance(newPos, ghostPosition))
                if ghostDistance <= 5:
                    activeGhostNearby = True
                if ghostDistance <= 3:
                    score -= 150.0 / (ghostDistance * ghostDistance)

        if capsules and activeGhostNearby:
            # A nearby capsule can turn an immediate ghost threat into an opportunity.
            score += 20.0 / (nearestCapsuleDistance + 1)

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
        numAgents = gameState.getNumAgents()

        def minimax(state, agentIndex, depth):
            # Depth counts completed Pacman turns, including every ghost response.
            if state.isWin() or state.isLose() or depth >= self.depth:
                return self.evaluationFunction(state)

            legalActions = state.getLegalActions(agentIndex)
            if not legalActions:
                return self.evaluationFunction(state)

            nextAgent = agentIndex + 1
            nextDepth = depth
            if nextAgent == numAgents:
                # Only wrap after the last ghost so each ghost gets its own min layer.
                nextAgent = 0
                nextDepth += 1

            successorValues = [
                minimax(
                    state.generateSuccessor(agentIndex, action),
                    nextAgent,
                    nextDepth
                )
                for action in legalActions
            ]
            # Pacman maximizes; every ghost independently minimizes.
            if agentIndex == 0:
                return max(successorValues)
            return min(successorValues)

        legalActions = gameState.getLegalActions(0)
        if not legalActions:
            return None

        bestAction = legalActions[0]
        bestValue = float('-inf')
        for action in legalActions:
            successor = gameState.generateSuccessor(0, action)
            # The root move starts at ghost 1; with no ghosts, it completes a ply.
            nextAgent = 1 % numAgents
            completedDepth = 1 if numAgents == 1 else 0
            value = minimax(successor, nextAgent, completedDepth)
            if value > bestValue:
                bestValue = value
                bestAction = action
        return bestAction

class AlphaBetaAgent(MultiAgentSearchAgent):
    """
    Your minimax agent with alpha-beta pruning (question 3)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the minimax action using self.depth and self.evaluationFunction
        """
        numAgents = gameState.getNumAgents()

        def alphaBeta(state, agentIndex, depth, alpha, beta):
            # Depth counts completed Pacman turns, including every ghost response.
            if state.isWin() or state.isLose() or depth >= self.depth:
                return self.evaluationFunction(state)

            legalActions = state.getLegalActions(agentIndex)
            if not legalActions:
                return self.evaluationFunction(state)

            nextAgent = agentIndex + 1
            nextDepth = depth
            if nextAgent == numAgents:
                # Keep each ghost as its own minimizing layer before advancing depth.
                nextAgent = 0
                nextDepth += 1

            if agentIndex == 0:
                value = float('-inf')
                for action in legalActions:
                    successor = state.generateSuccessor(agentIndex, action)
                    value = max(
                        value,
                        alphaBeta(successor, nextAgent, nextDepth, alpha, beta)
                    )
                    alpha = max(alpha, value)
                    # Strict comparison preserves states tied with the current bound.
                    if value > beta:
                        break
                return value

            value = float('inf')
            for action in legalActions:
                successor = state.generateSuccessor(agentIndex, action)
                value = min(
                    value,
                    alphaBeta(successor, nextAgent, nextDepth, alpha, beta)
                )
                beta = min(beta, value)
                # Strict comparison preserves states tied with the current bound.
                if value < alpha:
                    break
            return value

        legalActions = gameState.getLegalActions(0)
        if not legalActions:
            return None

        bestAction = legalActions[0]
        bestValue = float('-inf')
        alpha = float('-inf')
        beta = float('inf')
        for action in legalActions:
            successor = gameState.generateSuccessor(0, action)
            # The root move starts at ghost 1; with no ghosts, it completes a ply.
            nextAgent = 1 % numAgents
            completedDepth = 1 if numAgents == 1 else 0
            value = alphaBeta(
                successor, nextAgent, completedDepth, alpha, beta
            )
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
        numAgents = gameState.getNumAgents()

        def expectimax(state, agentIndex, depth):
            # Depth counts completed Pacman turns, including every ghost response.
            if state.isWin() or state.isLose() or depth >= self.depth:
                return self.evaluationFunction(state)

            legalActions = state.getLegalActions(agentIndex)
            if not legalActions:
                return self.evaluationFunction(state)

            nextAgent = agentIndex + 1
            nextDepth = depth
            if nextAgent == numAgents:
                # Advance depth only after every ghost has taken its turn.
                nextAgent = 0
                nextDepth += 1

            successorValues = [
                expectimax(
                    state.generateSuccessor(agentIndex, action),
                    nextAgent,
                    nextDepth
                )
                for action in legalActions
            ]

            if agentIndex == 0:
                return max(successorValues)

            # Each ghost action is equally likely under the given model.
            return sum(successorValues) / len(successorValues)

        legalActions = gameState.getLegalActions(0)
        if not legalActions:
            return None

        bestAction = legalActions[0]
        bestValue = float('-inf')
        for action in legalActions:
            successor = gameState.generateSuccessor(0, action)
            # The root move starts at ghost 1; with no ghosts, it completes a ply.
            nextAgent = 1 % numAgents
            completedDepth = 1 if numAgents == 1 else 0
            value = expectimax(successor, nextAgent, completedDepth)
            if value > bestValue:
                bestValue = value
                bestAction = action
        return bestAction

def betterEvaluationFunction(currentGameState: GameState):
    """
    Score states by game progress, nearby food, and ghost/capsule risk.
    """
    if currentGameState.isWin():
        return float('inf')
    if currentGameState.isLose():
        return float('-inf')

    pacmanPosition = currentGameState.getPacmanPosition()
    walls = currentGameState.getWalls()
    distances = _mazeDistances(pacmanPosition, walls)
    foodPositions = currentGameState.getFood().asList()
    capsules = currentGameState.getCapsules()
    ghostStates = currentGameState.getGhostStates()

    # The game score rewards collected food; penalizing leftovers favors clearing it.
    score = currentGameState.getScore() - 4.0 * len(foodPositions)

    if foodPositions:
        nearestFoodDistance = min(
            distances.get(position, manhattanDistance(pacmanPosition, position))
            for position in foodPositions
        )
        score += 12.0 / (nearestFoodDistance + 1)

    nearestActiveGhostDistance = float('inf')
    for ghostState in ghostStates:
        ghostPosition = ghostState.getPosition()
        if ghostPosition is None:
            continue

        gridPosition = (int(round(ghostPosition[0])),
                        int(round(ghostPosition[1])))
        ghostDistance = distances.get(
            gridPosition, manhattanDistance(pacmanPosition, ghostPosition)
        )

        if ghostState.scaredTimer > 0:
            # Only encourage pursuit when Pacman can reach the ghost in time.
            if ghostState.scaredTimer >= ghostDistance:
                score += 40.0 / (ghostDistance + 1)
        else:
            nearestActiveGhostDistance = min(
                nearestActiveGhostDistance, ghostDistance
            )
            # Sharp penalties discourage moves that leave Pacman in immediate danger.
            if ghostDistance <= 1:
                score -= 150.0
            elif ghostDistance == 2:
                score -= 50.0
            elif ghostDistance <= 4:
                score -= 12.0 / ghostDistance

    if capsules:
        nearestCapsuleDistance = min(
            distances.get(position, manhattanDistance(pacmanPosition, position))
            for position in capsules
        )
        # Capsules are most useful when an active ghost is close enough to threaten.
        capsuleWeight = 20.0 if nearestActiveGhostDistance <= 6 else 5.0
        score += capsuleWeight / (nearestCapsuleDistance + 1)

    return score

# Abbreviation
better = betterEvaluationFunction
