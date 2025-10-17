# Number guesser project

## About the game

1. The game generates a random number between a given range (e.g., 1 to 100).
2. The user should guess the number.
3. For each incorrect guess, the user receives a hint. The hint should indicate whether the actual number is higher or lower than the guessed number. Also the user's score is decreased.
5. The game ends when the user guesses the correct number or decides to quit. Also the user's score is being showed.

## About solutions

### Solution 1:
- **Pros**:
    - Straightforward and simple structure.
    - Easy to understand for beginners.
- **Cons**:
    - Lacks modularity, making it harder to maintain and expand.
    - All code is lumped together, which can be confusing as theproject grows.

### Solution 2:
- **Pros**:
    - Organized with all source code inside the `src` directory.
    - Modular design, separating different functionalities into distinct modules.
- **Cons**:
    - Might be slightly more complex for absolute beginners.
    - Requires understanding of `PYTHONPATH` and Python packaging for optimal execution.
    - **Might be Overkill**: For very small projects or prototypes where rapid development is more crucial than organization, this approach can be excessive. For instance, if you're creating a quick script to automate a mundane task or a one-off data analysis, the overhead of setting up a modular structure might not be justified.
- **Using**:
    - Before using this solution, run this command:
    ```bash
    export PYTHONPATH=$PYTHONPATH:$(pwd)
    ```

