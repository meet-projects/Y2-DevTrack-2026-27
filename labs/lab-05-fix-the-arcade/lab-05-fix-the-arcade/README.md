# Fix the Arcade

## Objective

MEET's Arcade just opened, but it is only half built. Two games are on the shelf and neither one works properly yet. You and a partner have to fix it, together, using GitHub.

<img src="https://64.media.tumblr.com/e1332cfd16af9755bca7cef14bf9dc8c/f11b60f153cc4817-ca/s2048x3072/5530e9d3b40630c7c8e7b3c8493c91f2b8589bf8.gifv" width="720" height="405">


## Instructions

### Set up

1. Work in pairs. Decide who is **Developer A** and who is **Developer B**:
   - Developer A: ____________
   - Developer B: ____________

**Developer A:**

2. Fork this repository: click **Fork** at the top right of this page, then **Create fork**.
3. Clone **your fork** (copy its URL from the green **Code** button on your fork's page), and go into its folder:

   ```
   git clone <your-fork-url>
   cd Y2-DevTrack-2026-27/labs/lab-05-fix-the-arcade
   ```

4. Add Developer B as a collaborator: on your fork, go to **Settings** > **Collaborators** > **Add people**, and enter their GitHub username.

**Developer B:**

5. Accept the invitation. Check your email or your GitHub notifications.
6. Clone **Developer A's fork** (not the original repository), and go into its folder:

   ```
   git clone <developer-a-fork-url>
   cd Y2-DevTrack-2026-27/labs/lab-05-fix-the-arcade
   ```

   The URL is `https://github.com/<developer-a-username>/` followed by the repository name.

**Both of you:**

7. Install Flet:

   ```
   pip install -r requirements.txt
   ```

8. Run the arcade (always from inside the `lab-05-fix-the-arcade` folder):

   ```
   flet run main.py
   ```


## Part 1: Fix your game

- You both work at the same time, each on your own branch.
- Create your branch:
  - Developer A: `git switch -c tictactoe-fix`
  - Developer B: `git switch -c wordle-fix`
- Run `git status`. The first line should show your branch name.

---

### Developer A: Tic-Tac-Toe

- Work in `games/tictactoe.py`.
- Two players on the same device: X goes first, then O.
- There is no computer opponent.

#### Step 1: Click a cell

- Open Tic-Tac-Toe and click on a cell. Nothing happens. Find out why!
- In `games/tictactoe.py`, find the function that runs when a cell is clicked.
- Add this as its first line, click a cell again and watch your terminal:

```python
print("clicked", e.control.data)
```

- Does it print anything?

<details>
<summary>Hint</summary>

If the function never runs, the cell was never told to run it. Look at how `make_cell` builds each cell, then at how the "Back to Arcade" button does it. What does the button have that the cell doesn't?
</details>

**Check:** X and O take turns, the turn text changes, and clicking a taken cell does nothing.

**Commit.** Remove your `print` first, then:

```
git add games/tictactoe.py
git commit -m "Fix cell clicks so X and O appear"
```

#### Step 2: Think before you code

- The game doesn't know when someone wins. Grab a piece of paper.
- The cells are numbered 0 to 8:

```
 0 | 1 | 2
-----------
 3 | 4 | 5
-----------
 6 | 7 | 8
```

- Write down every way to win. How many are there?
- Each one is a group of three cell numbers.

#### Step 3: Build the winner system

- Find `check_winner`. It returns `"X"` or `"O"` if that player has three in a row, and `None` if nobody has won yet.
- Use it in `on_cell_click`, right after a mark is placed.
- When there is a winner, call `end_game` to show who won.

<details>
<summary>Hint: how to structure it</summary>

Store your winning combinations in a list of three-number groups. Loop through the list and check each group against `self.board`.
</details>

**Check:** X wins across the top row, then O wins on a diagonal. The screen says who won, and clicking another cell does nothing.

**Commit:** `Add win detection for rows, columns and diagonals`

#### Step 4: Build the draw

- Make the game announce a draw when the board is full and nobody won.
- What happens if X wins with the **9th** move? Test it.

**Commit:** `Add draw detection`

#### Step 5: Sign the arcade and push

- Open `home.py` and find the `CREDITS` line near the top.
- Add your name to it:

```python
CREDITS = "Fixed by: Samar"
```

- Commit, then push your branch:

```
git add home.py
git commit -m "Add Developer A name to credits"
git push -u origin tictactoe-fix
```

**Don't merge anything yet.** Wait for Part 2.

---

### Developer B: Wordle

- Work in `games/wordle.py`, plus two spots in `home.py`.
- The computer picks a secret five-letter word. You have six tries.
- After each guess, every letter turns:
  - **green**: right letter, right spot
  - **yellow**: right letter, wrong spot
  - **gray**: not in the word

#### Step 1: Open the game

- Click the **Wordle** button on the home page. Nothing opens, and your terminal prints a line.
- Open `home.py`.
- Look at how the Tic-Tac-Toe button opens its game, and do the same for Wordle.

<details>
<summary>Hint</summary>

You need two changes. Check out how tictactoe was called.
</details>

**Check:** click Wordle. You see a grid with six rows and five columns, and **Back to Arcade** brings you home.

**Commit:** `Connect Wordle button to the game`

#### Step 2: Build the word list

- Right now the answer is always `APPLE`. Fix that.
- Fill the `WORDS` list with at least 15 words. Exactly five letters each, in capitals.
- Change `pick_word` so the computer picks a random word from your list.
- To check it, temporarily peek at the answer. Add this line at the end of `WordleGame.__init__`, open the game a few times, then **delete it**:

```python
print("answer:", self.answer)
```

**Commit:** `Add word list and pick a random answer`

#### Step 3: Color the letters

This is the main challenge.

- Find `check_guess`. It gets the guess and the answer, and returns a list of five colors, one per letter.
- Before you code, do it by hand. The answer is `APPLE`:

| Guess | Expected result |
|---|---|
| `APPLE` | green, green, green, green, green |
| `CRANE` | gray, gray, yellow, gray, green |
| `PAPER` | yellow, yellow, green, yellow, gray |
| `LLAMA` | yellow, gray, yellow, gray, gray |

- Build it in stages, and test after each one:
  1. Make just the greens work.
  2. Add the yellows.
  3. Try `PAPER` and `LLAMA`.
- Your first version will probably get `LLAMA` wrong. That's expected! The answer has only **one** `L` and one `A`. How can you keep track of which letters were already "used"?

<details>
<summary>Hint for repeated letters</summary>

Make a list of the answer's letters that haven't been matched yet. When a guess letter gets a color (green or yellow), remove that letter from the list. Do all the greens first, then the yellows.
</details>

- Test without opening the app. Run this from the `lab-05-fix-the-arcade` folder:

```
python -c "from games.wordle import check_guess; print(check_guess('CRANE', 'APPLE'))"
```

**Check:** all four guesses from the table match.

**Commit:** `Add letter coloring to Wordle`

#### Step 4: Win and lose

- In `on_submit`, find the `TODO (Step 4)` comment.
- Use the `end_game` function that is already there for two cases:
  - The player guesses the word.
  - The player uses all six tries without guessing it. Show them the answer.
- What happens if they guess the word on their **sixth** try?

**Check:** use your peek line to win once and lose once. After the game ends, the input is disabled. Delete the peek line when you're done.

**Commit:** `Add win and lose to Wordle`

#### Step 5: Sign the arcade and push

- Open `home.py` and find the `CREDITS` line near the top.
- Add your name to it:

```python
CREDITS = "Fixed by: Yossi"
```

- Commit, then push your branch:

```
git add home.py
git commit -m "Add Developer B name to credits"
git push -u origin wordle-fix
```

**Don't merge anything yet.** Wait for Part 2.


## Part 2: Merge and customize

Both games are fixed, each on its own branch. Time to bring them together into `main`.

### Merge the first branch

Whoever finished first goes first.

1. Push your branch. Open the repo on GitHub and click **Compare & pull request**.
2. Check that the base branch is `main`. Add a short title and description.
3. Ask your partner to read your changes, then click **Merge pull request**.
4. Both of you update your computers:

   ```
   git switch main
   git pull
   ```

### Merge the second branch (this is where it gets interesting)

- The second developer's branch is now behind `main`. Bring `main` into your branch:

```
git switch <your-branch-name>
git merge main
```

- Git will probably tell you:

```
CONFLICT (content): Merge conflict in home.py
Automatic merge failed; fix conflicts and then commit the result.
```

- You both changed the same line, and Git doesn't know which version to keep. You two decide.
- Open `home.py` and find the `CREDITS` line. Git marked both versions:

```
<<<<<<< HEAD
CREDITS = "Fixed by: Yossi"
=======
CREDITS = "Fixed by: Samar"
>>>>>>> main
```

- The top part is your version. The bottom part is what's on `main`.
- Write the final line as a single line (hint: you both worked on this arcade).
- Delete the three lines Git added: `<<<<<<<`, `=======`, `>>>>>>>`.
- Finish the merge:

```
git add home.py
git commit -m "Merge main into wordle-fix"
```

- **Run the app before you push.** Both buttons open their games, both games work, and the credits have both names.
- Push your branch, open a pull request and merge it like the first one.
- Both of you run `git switch main` and `git pull`.

**Check:** on `main`, the arcade works from start to finish. Run `git log --oneline` together. Does it tell the story of what you did?

### Part 3: Make the arcade yours

- Customize it however you like.
- Keep working on `main`, or create a branch for each new feature and merge it with a pull request. It's your call.
- Pull before you start, commit small, and push when you're done.

Some ideas to get you going:

**Customize the home page**
- Change the title text, font, size, and color
- Restyle the buttons: color, size, shape, position
- Replace `assets/arcade.png` with your own background image
- Give your arcade a name and a theme (neon, retro, pastel, space...)

**Design your partner's game**

Swap! Restyle the game your partner built, without changing how it works.
- Tic-Tac-Toe: different colors for X and O, a bigger board, rounded cells, a new background, a nicer winner message
- Wordle: new colors for green, yellow, and gray, different fonts and sizes, a prettier grid

**Add features**
- A **Play again** button for each game
- Tic-Tac-Toe: a scoreboard that counts wins for X, wins for O, and draws
- Tic-Tac-Toe: let the computer play O by picking a random empty cell
- Wordle: only accept guesses that are in your word list
- Wordle: show which letters you've already used
- Wordle: add a hint button, or a "give up" button that reveals the answer

---

### Bonus

- Create a new file in `games/` for a game of your own, like Rock Paper Scissors, Guess the Number, Hangman, or Memory Match.

**Working as three?** The third person can build this third game on their own branch while the other two fix the first two.

---
