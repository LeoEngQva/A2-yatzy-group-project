# Felix's diary

## 04/12-2026
- Got exactly 63 in the upper section and i did not get the bonus points.

## 05/12-2026
``` python
@pytest.mark.parametrize(
    
    upper_cases = [
    ([1, 1, 1, 3, 4], "3", "Ones"),
    ([2, 2, 6, 6, 6], "4", "Twos"),
    ([3, 3, 3, 4, 4], "9", "Threes"),
    ([3, 4, 3, 4, 4], "12", "Fours"),
    ([3, 3, 5, 4, 5], "10", "Fives"),
    ([3, 6, 3, 6, 6], "18", "Sixes"),
    ],
 )
def test_upper_scoring_add_up_to_total(play, upper_cases):
    for rolls, total, category in upper_cases:
        screen = play(rolls, roll() + choose(category))
        
        assert screen.scores[category] == total
        assert screen.scores["Total"] == total
 ```
 Tried writing tests through a loop, to try for the full loop.

 ## 11/12-2026
 We tried to rewrite the code in the tests that creates the inputs for us.

 ``` python 
     inputs = []
    for category in ROWS_VALID:
        inputs.extend(roll() + choose(category))
```
And move this into the helper to be able to call it in all the tests that try the full game. 
We tried to do this with a *pytest.fixture* but couldnt get it to work properly and tests failed. 
This was an attempt to make the tests easier to read as we wouldnt have to do the loop to create thelist of inputs.

We also created a couple new lists in helper, for rolls that we could use to test the different ending scores.


## 17/12-2026
Moved the last bits of code, everything should be split the way we want it now. So were ready to go on and refactor on our own. 
Whilst splitting the code there were quite a bit of discussion on how we were supposed to split the code, as the playbook states that no logic should be left in app, it should purely be the textual. We almost got it all might be some tiny bits left that we will have to make smaller changes to but nothing major.


## 22/12-2026 
I did my refactoring, might be some things that could still be done but i feel like it would not change how the code reads enough to justify the changes. How the return statements are done is one of the things that i feel like could be done with a variable but at the same time its barley any duplicate code. Writing the tests after doing the refactoring felt kinda bad, as I felt that the characterisation tests still tested most functionallity in my code. In hindsight I would probably write the tests before or during the actual refactoring.

The biggest changes was probably splitting the decide_bonus function, which still might change name as it is not descriptive of what it does anymore. But splitting it into calculate upper and calculate total felt like a good way to do it, since they have different meanings. 

Doing the translation from row to category could probably been done in app, but since i had it in my part we decided that game should handle it. I like the implementation that i did with a lookup table that just enumerates the dictionary from scoring with nones at the sums. This in lead to the code becoming easier to read as i did not have to have the statements 

```python
 if row < 6
 ```  
 ``` python
 if row = 6 or row = 7 or row = 17 
 ```
 which in turn made the score method easier to read. 