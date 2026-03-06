import os
import math
from flask import Flask, request, jsonify, send_file

app = Flask(__name__)

# --- Tic Tac Toe Game Logic ---

WIN_CONDITIONS = [
    [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
    [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
    [0, 4, 8], [2, 4, 6]             # Diagonals
]

def check_winner(board, player):
    """Check if the given player has won, and return the winning line."""
    for condition in WIN_CONDITIONS:
        if all(board[i] == player for i in condition):
            return condition
    return None

def is_board_full(board):
    return all(cell is not None for cell in board)

def get_empty_cells(board):
    return [i for i, cell in enumerate(board) if cell is None]

def minimax(board, depth, is_maximizing):
    winning_line = check_winner(board, 'O')
    if winning_line:
        return 10 - depth
    winning_line = check_winner(board, 'X')
    if winning_line:
        return depth - 10
    if is_board_full(board):
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i in get_empty_cells(board):
            temp_board = board.copy()
            temp_board[i] = 'O'
            score = minimax(temp_board, depth + 1, False)
            best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for i in get_empty_cells(board):
            temp_board = board.copy()
            temp_board[i] = 'X'
            score = minimax(temp_board, depth + 1, True)
            best_score = min(score, best_score)
        return best_score

def get_best_move(board):
    best_score = -math.inf
    move = -1
    for i in get_empty_cells(board):
        temp_board = board.copy()
        temp_board[i] = 'O'
        score = minimax(temp_board, 0, False)
        if score > best_score:
            best_score = score
            move = i
    return move

# --- Flask Routes ---

@app.route("/")
def index():
    return send_file('src/index.html')

@app.route("/play", methods=['POST'])
def play():
    data = request.json
    board = data['board']
    player_move = data.get('move')

    if player_move is None or board[player_move] is not None:
        return jsonify({"error": "Invalid move"}), 400

    board[player_move] = 'X'

    winning_line = check_winner(board, 'X')
    if winning_line:
        return jsonify({'board': board, 'winner': 'X', 'winning_line': winning_line})
    if is_board_full(board):
        return jsonify({'board': board, 'winner': 'draw'})

    ai_move = get_best_move(board)
    if ai_move != -1:
        board[ai_move] = 'O'
    
    winning_line = check_winner(board, 'O')
    if winning_line:
        return jsonify({'board': board, 'winner': 'O', 'winning_line': winning_line})
    if is_board_full(board):
        return jsonify({'board': board, 'winner': 'draw'})

    return jsonify({'board': board, 'winner': None})

def main():
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)

if __name__ == "__main__":
    main()
