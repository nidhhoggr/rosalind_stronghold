from collections import Counter
from pathlib import Path
from utils import utils_file
import string

util = utils_file.Utils()

file_path = Path(__file__).resolve()

def calculate_rabbits(n, k):
    """
    Calculates the total number of rabbit pairs after n months,
    starting with 1 pair, where each reproduction-age pair
    produces a litter of k pairs.

    Args:
        n (int): The number of months (n <= 40).
        k (int): The number of rabbit pairs produced per litter (k <= 5).

    Returns:
        int: The total number of rabbit pairs present after n months.
    """
    # Base cases:
    # F1 = 1 pair initially (month 1)
    # F2 = 1 reproductive pair + k newborns = 1 (since first pair isn't reproductive yet in standard problem interpretation)
    # Based on standard interpretation of Fibonacci rabbits:
    if n == 1 or n == 2:
        return 1

    # Initialize the first two terms in the sequence
    fn_2 = 1  # Represents F(n-2)
    fn_1 = 1  # Represents F(n-1)

    # Iterate from the 3rd month up to the n-th month
    for month in range(3, n + 1):
        # Calculate the current month's total rabbits (Fn):
        # Fn = Fn-1 (rabbits from last month) + k * Fn-2 (newborns from two months ago)
        current_fn = fn_1 + (k * fn_2)

        # Update variables for the next iteration
        # The previous F(n-1) becomes the new F(n-2)
        # The current F(n) becomes the new F(n-1)
        fn_2 = fn_1
        fn_1 = current_fn

    # The final fn_1 holds the value for F(n)
    return fn_1

args = util.txt_file_to_str(f"{file_path.parent}/data/rosalind_fib.txt")
split_args = args.split(" ")
rabbits = calculate_rabbits(int(split_args[0]), int(split_args[1]))
print(rabbits)
util.write_answer(str(rabbits), f"{file_path.parent}/data/answer")
