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
        assert screen.scores["Total"] == total`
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
