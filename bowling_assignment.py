"""
Bowling Game Implementation

This module provides a class `BowlingGame` to simulate and score a 10-pin bowling game,
following the official rules of strikes, spares, and bonus calculations.

Features:
- Records rolls
- Calculates score based on standard rules
- Handles strikes, spares, and 10th frame scoring logic
"""

class BowlingGame:
    def __init__(self):
        """Initialize a new bowling game."""
        self.rolls = []

    def roll(self, pins: int):
        """
        Records a roll in the game.

        Args:
            pins (int): Number of pins knocked down in this roll.
        """
        self.rolls.append(pins)

    def score(self) -> int:
        """
        Calculate the score for the current game.

        Returns:
            int: The total score of the game.
        """
        score = 0
        frame_index = 0

        for frame in range(10):
            if self._is_strike(frame_index):  # strike
                score += 10 + self._strike_bonus(frame_index)
                frame_index += 1
            elif self._is_spare(frame_index):  # spare
                score += 10 + self._spare_bonus(frame_index)
                frame_index += 2
            else:  # open frame
                score += self.rolls[frame_index] + self.rolls[frame_index + 1]
                frame_index += 2

        return score

    def _is_strike(self, frame_index: int) -> bool:
        """Return True if the roll is a strike."""
        return self.rolls[frame_index] == 10

    def _is_spare(self, frame_index: int) -> bool:
        """Return True if two rolls form a spare."""
        return self.rolls[frame_index] + self.rolls[frame_index + 1] == 10

    def _strike_bonus(self, frame_index: int) -> int:
        """Return the bonus points for a strike."""
        return self.rolls[frame_index + 1] + self.rolls[frame_index + 2]

    def _spare_bonus(self, frame_index: int) -> int:
        """Return the bonus points for a spare."""
        return self.rolls[frame_index + 2]
