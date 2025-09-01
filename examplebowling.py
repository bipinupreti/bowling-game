from bowling_assignment import BowlingGame


def print_game_results(game_name, rolls, expected_score, actual_score):
    """Print the results of a game, showing expected vs actual score."""
    print(f"\n{game_name}:")
    print(f"Rolls: {rolls}")
    print(f"Expected score: {expected_score}")
    print(f"Actual score: {actual_score}")
    print(f"Correct implementation: {expected_score == actual_score}")


def example_game():
    """
    Play a sample game with strikes, spares and open frames.
    Total expected score: 190
    """
    game = BowlingGame()
    rolls = []

    # Frame 1: Strike
    game.roll(10)
    rolls.append(10)

    # Frame 2: 3, 6
    game.roll(3)
    game.roll(6)
    rolls.extend([3, 6])

    # Frame 3: Spare
    game.roll(5)
    game.roll(5)
    rolls.extend([5, 5])

    # Frame 4: 8, 1
    game.roll(8)
    game.roll(1)
    rolls.extend([8, 1])

    # Frame 5: Strike
    game.roll(10)
    rolls.append(10)

    # Frame 6: Strike
    game.roll(10)
    rolls.append(10)

    # Frame 7: Strike
    game.roll(10)
    rolls.append(10)

    # Frame 8: 9, 0
    game.roll(9)
    game.roll(0)
    rolls.extend([9, 0])

    # Frame 9: Spare
    game.roll(7)
    game.roll(3)
    rolls.extend([7, 3])

    # Frame 10: Strike + Strike + 8
    game.roll(10)
    game.roll(10)
    game.roll(8)
    rolls.extend([10, 10, 8])

    actual_score = game.score()
    expected_score = 190
    print_game_results("Example Game", rolls, expected_score, actual_score)
    return actual_score


def perfect_game():
    """Play a perfect game (all strikes). Total expected score: 300"""
    game = BowlingGame()
    rolls = []

    # Roll 12 strikes
    for _ in range(12):
        game.roll(10)
        rolls.append(10)

    actual_score = game.score()
    expected_score = 300
    print_game_results("Perfect Game", rolls, expected_score, actual_score)
    return actual_score


def all_spares():
    """Play a game with all spares (5 + 5 each frame) and a final 5. Expected score: 150"""
    game = BowlingGame()
    rolls = []

    # Roll 21 balls
    for _ in range(21):
        game.roll(5)
        rolls.append(5)

    actual_score = game.score()
    expected_score = 150
    print_game_results("All Spares Game", rolls, expected_score, actual_score)
    return actual_score


def gutter_game():
    """Play a game with all gutter balls (0 pins). Expected score: 0"""
    game = BowlingGame()
    rolls = []

    for _ in range(20):
        game.roll(0)
        rolls.append(0)

    actual_score = game.score()
    expected_score = 0
    print_game_results("Gutter Game", rolls, expected_score, actual_score)
    return actual_score


def regular_game():
    """Play a regular game with no strikes or spares. Expected score: 72"""
    game = BowlingGame()
    rolls = [3, 4, 2, 5, 1, 6, 4, 2, 8, 1, 7, 1, 5, 3, 2, 3, 4, 3, 2, 6]

    for pins in rolls:
        game.roll(pins)

    actual_score = game.score()
    expected_score = 72
    print_game_results("Regular Game", rolls, expected_score, actual_score)
    return actual_score


def main():
    """Run all example games and print a summary."""
    print("BOWLING GAME EXAMPLES")
    print("=====================")
    print("These examples demonstrate how bowling scoring should work.")
    print("The 'Correct implementation' indicator shows if our current")
    print("implementation calculates the score correctly.\n")
    print("Students should ensure their fixed implementation correctly")
    print("calculates all of these scenarios.")

    example_game()
    perfect_game()
    all_spares()
    gutter_game()
    regular_game()


if __name__ == "__main__":
    main()