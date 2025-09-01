import unittest
from bowling_assignment import BowlingGame


class TestBowlingGame(unittest.TestCase):

    def play_game(self, rolls):
        game = BowlingGame()
        for pins in rolls:
            game.roll(pins)
        return game.score()

    def test_example_game(self):
        rolls = [
            10,       # strike
            3, 6,     # 9
            5, 5,     # spare
            8, 1,     # 9
            10,       # strike
            10,       # strike
            10,       # strike
            9, 0,     # 9
            7, 3,     # spare
            10, 10, 8 # last frame
        ]
        self.assertEqual(self.play_game(rolls), 190)

    def test_perfect_game(self):
        rolls = [10] * 12
        self.assertEqual(self.play_game(rolls), 300)

    def test_all_spares(self):
        rolls = [5, 5] * 10 + [5]  # 21 rolls
        self.assertEqual(self.play_game(rolls), 150)

    def test_gutter_game(self):
        rolls = [0] * 20
        self.assertEqual(self.play_game(rolls), 0)

    def test_regular_game(self):
        rolls = [3, 4, 2, 5, 1, 6, 4, 2, 8, 1,
                 7, 1, 5, 3, 2, 3, 4, 3, 2, 6]
        self.assertEqual(self.play_game(rolls), 72)


if __name__ == "__main__":
    unittest.main()
