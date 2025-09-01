class BowlingGame:
    def __init__(self):
        self.rolls = []

    def roll(self, pins: int):
        self.rolls.append(pins)

    def score(self) -> int:
        score = 0
        frame_index = 0
        for frame in range(10):
            if self._is_strike(frame_index):
                score += 10 + self._strike_bonus(frame_index)
                frame_index += 1
            elif self._is_spare(frame_index):
                score += 10 + self._spare_bonus(frame_index)
                frame_index += 2
            else:
                score += self.rolls[frame_index] + self.rolls[frame_index + 1]
                frame_index += 2
        return score

    def _is_strike(self, frame_index: int) -> bool:
        return self.rolls[frame_index] == 10

    def _is_spare(self, frame_index: int) -> bool:
        return self.rolls[frame_index] + self.rolls[frame_index + 1] == 10

    def _strike_bonus(self, frame_index: int) -> int:
        return self.rolls[frame_index + 1] + self.rolls[frame_index + 2]

    def _spare_bonus(self, frame_index: int) -> int:
        return self.rolls[frame_index + 2]


def print_game_results(game_name, rolls, expected_score, actual_score):
    print(f"\n{game_name}:")
    print(f"Rolls: {rolls}")
    print(f"Expected score: {expected_score}")
    print(f"Actual score: {actual_score}")
    print(f"Correct implementation: {expected_score == actual_score}")


def example_game():
    game = BowlingGame()
    rolls = [10, 3, 6, 5, 5, 8, 1, 10, 10, 10, 9, 0, 7, 3, 10, 10, 8]
    for pins in rolls:
        game.roll(pins)
    actual_score = game.score()
    print_game_results("Example Game", rolls, 190, actual_score)


def perfect_game():
    game = BowlingGame()
    rolls = [10] * 12
    for pins in rolls:
        game.roll(pins)
    actual_score = game.score()
    print_game_results("Perfect Game", rolls, 300, actual_score)


def all_spares():
    game = BowlingGame()
    rolls = [5] * 21
    for pins in rolls:
        game.roll(pins)
    actual_score = game.score()
    print_game_results("All Spares Game", rolls, 150, actual_score)


def gutter_game():
    game = BowlingGame()
    rolls = [0] * 20
    for pins in rolls:
        game.roll(pins)
    actual_score = game.score()
    print_game_results("Gutter Game", rolls, 0, actual_score)


def regular_game():
    game = BowlingGame()
    rolls = [3, 4, 2, 5, 1, 6, 4, 2, 8, 1,
             7, 1, 5, 3, 2, 3, 4, 3, 2, 6]
    for pins in rolls:
        game.roll(pins)
    actual_score = game.score()
    print_game_results("Regular Game", rolls, 72, actual_score)


def main():
    print("BOWLING GAME EXAMPLES")
    print("=====================")
    example_game()
    perfect_game()
    all_spares()
    gutter_game()
    regular_game()


if __name__ == "__main__":
    main()
