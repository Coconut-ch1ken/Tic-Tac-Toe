import unittest
import json
from app import app, game

class TicTacToeTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True
        game.reset()

    def test_initial_state(self):
        response = self.app.get('/api/state')
        data = json.loads(response.data)
        self.assertEqual(data['current_turn'], 'X')
        self.assertEqual(data['board'], [""] * 9)

    def test_move(self):
        response = self.app.post('/api/move', json={'index': 0}, content_type='application/json')
        data = json.loads(response.data)
        self.assertEqual(data['board'][0], 'X')
        self.assertEqual(data['current_turn'], 'O')

    def test_invalid_move(self):
        self.app.post('/api/move', json={'index': 0}, content_type='application/json')
        response = self.app.post('/api/move', json={'index': 0}, content_type='application/json')
        self.assertEqual(response.status_code, 400)

    def test_win_condition(self):
        # X wins
        moves = [0, 3, 1, 4, 2] 
        # X: 0, O: 3, X: 1, O: 4, X: 2 -> X wins row 0
        for m in moves:
            self.app.post('/api/move', json={'index': m}, content_type='application/json')
        
        response = self.app.get('/api/state')
        data = json.loads(response.data)
        self.assertEqual(data['winner'], 'X')
        self.assertTrue(data['game_over'])

    def test_reset(self):
        self.app.post('/api/move', json={'index': 0}, content_type='application/json')
        response = self.app.post('/api/reset')
        data = json.loads(response.data)
        self.assertEqual(data['board'], [""] * 9)
        self.assertEqual(data['current_turn'], 'X')

if __name__ == '__main__':
    unittest.main()
