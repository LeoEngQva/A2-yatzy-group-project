# Assignment 2: *Group 5*

<!--
The group's report: 1–2 pages, in your own words. Keep the headings, and replace each comment with your text.
Write as you go: notes from each phase are much easier to turn into a report than memory. PLAYBOOK.md says what
each phase asks you to note down.
-->

| Member | Part |
|---|---|
| *Leo Engkvist Qvarnström* | *TBD scoring, game or app* |
| *Isak Larsson* | *TBD scoring, game or app* |
| *Felix Lilja* | *TBD scoring, game or app* |

## What we found

### When playing
* We got exactly 63 points in upper section and got no bounus points

* Picking same category looks like it works as intended where the category is locked and tells you to pick another

* Game decides that lowest pair is taking priorty in "one pair" category

* On game over screen cannot quit, new game works

* Can pick "two pair" with 4 of same dice

* Can pick full house with five dice of same faces

### When reading
* Variable names, in all functions

* Function names, most of them

* Class names?

* If-statements, could be match-case/switch-case

* Line 279 missing "=" to get bounus points when getting exactly 63 points

* Line 227 - 229 can get full house with 5 of same faces

* Line 82 - 96, user interface setup

* Line 107 - 117, user interface setup

* Line 119 - 134, user interface

* Line 136 - 144, State of game

* 149 - 164, the dice

* 166 - 175, the dice

* 177 - 236, scoring

* 238 - 281, mix of state, dice, interface and rules

* 286 - 342, state, interface and scoring

* Its hard to test because each function does too much, we guess a test can get around it by mocking values


<!--
Phase 1. The code as you got it: the four layers (scoring, dice, state, user interface) and where in the code each
one is, the smells you found (by name, with the line), what makes the code hard to test, and
the bugs you found by playing and by reading.
-->

## How we worked
We started by playing to game seperatly to see what we could find on our own, then we played the game together and discussed what we had found. We then looked through the code together and discussed what we found inside the code that could and should be improved.

For the tests we decided to keep it simple and only focusing on our understanding of the game rules and write test. We wrote all characterisation tests together as a group and then we split the code into three seperate files ```app.py```, ```scoring.py``` and ```game.py``` and decided who takes responsibility and owns each part.

```scoring.py```: Will hold the rules of the game, it will not hold the state of the game all this does is when a category and a list of dice gets passed to it it will do the calculations and return the points those die give for each category.

```game.py```: This will hold the state of the game, it holds the dice and keeps track of rolls, holds, the scorecard, the different sums, and the bounus points. It will also hold the rules for what a player is allowed to do.

```app.py```: This is the user interface in Textual. It will show the game to the user and does no counting or deciding of its own, it will pass user input into ```game.py``` and get data from ```game.py``` to show to the user.

<!--
Phases 2–4, in short: the characterisation tests, how you split the code into three parts and what the boundaries
between them are (the names of the functions and the data they pass), and what each of you did with your part.
Refer to commits where it helps. Say which bugs you fixed, and how the test came first.
-->

## The numbers before and after

<!--
Phase 6. The measurements at the tags before and after (and extra, if you did phase 7), in a table: cyclomatic and
cognitive complexity (the average, and the worst function), maintainability index, lines of code, number of
functions, number of tests and coverage. Say how to repeat them: the tags and the command. Then say what the numbers
show, and what they do not.
-->

| Measure | `before` | `after` |
|---|---|---|
| | | |

## The new feature

<!-- Phase 5. What it does, why you chose it, and how TDD went: the first test, and what the tests drove. -->

## Extra improvement (optional)

<!--
Phase 7, if you did it. What you changed to improve the metrics further, the numbers at the tag extra, and whether
the code got better or only the numbers did. Delete this section if you did not do phase 7.
-->

## What we take with us

<!-- What you learned as a group: what worked, what you would do differently, and what surprised you. -->
