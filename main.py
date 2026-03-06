import os
import math
from flask import Flask, request, jsonify, send_file

app = Flask(__name__)

# --- Tic Tac Toe Game Logic ---

def check_winner(board, player):
    """Check if the given player has won the game."""
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
        [0, 4, 8], [2, 4, 6]             # Diagonals
    ]
    for condition in win_conditions:
        if all(board[i] == player for i in condition):
            return True
    return False

def is_board_full(board):
    """Check if the board is full."""
    return all(cell is not None for cell in board)

def get_empty_cells(board):
    """Get the indices of all empty cells."""
    return [i for i, cell in enumerate(board) if cell is None]

def minimax(board, depth, is_maximizing):
    """Minimax algorithm implementation."""
    if check_winner(board, 'O'):
        return 10 - depth
    if check_winner(board, 'X'):
        return depth - 10
    if is_board_full(board):
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i in get_empty_cells(board):
            board[i] = 'O'
            score = minimax(board, depth + 1, False)
            board[i] = None
            best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for i in get_empty_cells(board):
            board[i] = 'X'
            score = minimax(board, depth + 1, True)
            board[i] = None
            best_score = min(score, best_score)
        return best_score

def get_best_move(board):
    """Get the best move for the AI ('O')."""
    best_score = -math.inf
    move = -1
    for i in get_empty_cells(board):
        board[i] = 'O'
        score = minimax(board, 0, False)
        board[i] = None
        if score > best_score:
            best_score = score
            move = i
    return move

# --- Flask Routes ---

@app.route("/")
def index():
    return send_file('src/index.html')

@app.route("/move", methods=['POST'])
def move():
    data = request.json
    board = data['board']
    
    # Player's move
    player_move = data.get('move')
    if player_move is not None and board[player_move] is None:
        board[player_move] = 'X'

    if check_winner(board, 'X'):
        return jsonify({'board': board, 'winner': 'X'})

    if is_board_full(board):
        return jsonify({'board': board, 'winner': 'draw'})

    # AI's move
    ai_move = get_best_move(board)
    if ai_move != -1:
        board[ai_move] = 'O'

    if check_winner(board, 'O'):
        return jsonify({'board': board, 'winner': 'O'})

    if is_board_full(board):
        return jsonify({'board': board, 'winner': 'draw'})

    return jsonify({'board': board})


def main():
    app.run(port=int(os.environ.get('PORT', 80)))

if __name__ == "__main__":
    main()