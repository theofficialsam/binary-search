# Number Guessing Mind Reader 🧠

A simple Python program that can figure out the number you're thinking of by repeatedly narrowing down a range using a **binary search** algorithm.

## How It Works

The program asks you to provide:

* A minimum value
* A maximum value

It then guesses the middle number in the range.

For every guess, you tell the program whether your number is:

1. **Low**: Your number is lower than the guess.
2. **High**: Your number is higher than the guess.
3. **Correct**: The program guessed your number.

The program keeps narrowing the range until the correct number is found.

## Example

```text
Enter Minimum Value: 1
Enter Maximum Value: 100

Your number is: 50

1. Low
2. High
3. Correct
2

Your number is: 75

1. Low
2. High
3. Correct
1

Your number is: 62
```

Eventually, the program finds the number.

## Algorithm

The program uses **Binary Search**.

Instead of checking every number one by one, it eliminates approximately half of the remaining possibilities after every response.

For a range of `n` possible numbers, the number of guesses is approximately:

```text
O(log n)
```

## Requirements

* Python 3.x

No external libraries are required.

## Running the Program

Clone the repository and navigate into it:

```bash
git clone YOUR_REPOSITORY_URL
cd number-guessing-mind-reader
```

Run:

```bash
python main.py
```

## Project Purpose

This project was created to practice:

* Python functions
* Loops
* Conditional statements
* User input
* Error handling
* Binary search
* Basic algorithmic thinking

## License

This project is open source and available under the MIT License.
