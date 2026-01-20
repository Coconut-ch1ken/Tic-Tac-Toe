from flask import Flask, jsonify, request, send_from_directory
import os

app = Flask(__name__, static_folder='static')

from game_logic import TicTacToe

game = TicTacToe()

@app.route('/')
def index():
    return send_from_directory('static', 'index.html')

@app.route('/api/state', methods=['GET'])
def get_state():
    return jsonify({
        'board': game.board,
        'current_turn': game.current_turn,
        'winner': game.winner,
        'game_over': game.game_over,
        'winning_line': game.winning_line
    })

@app.route('/api/move', methods=['POST'])
def make_move():
    data = request.json
    index = data.get('index')
    if index is None or not (0 <= index < 9):
        return jsonify({'error': 'Invalid move'}), 400
    
    success = game.move(index)
    if not success:
        return jsonify({'error': 'Invalid move'}), 400
        
    return get_state()

@app.route('/api/reset', methods=['POST'])
def reset_game():
    game.reset()
    return get_state()

if __name__ == '__main__':
    app.run(debug=True, port=5000)
