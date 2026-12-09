# Leo's diary

parametrize
```python 
@pytest.mark.parametrize(
     ("rolls", "total", "category"),
     [
        ([1, 1, 1, 3, 4], 3, "Ones"),
        ([2, 2, 6, 6, 6], 4, "Twos"),
        ([3, 3, 3, 4, 4], 9, "Threes"),
     ],
 )
 def test_upper_scoring_add_up_to_total(play, rolls, total, category):
```


5/12-2026
Dear diary today we wrote tests for different scoring posibilities toghether as a group. What we still need to write tests for is some rolling, holding, messages, when move is refused, the bounus, a whole game to the end screen (with sum/total).

We also did the before metrics measurments

9/12-26
Test list:
[✅] Dice stays on next roll if held
[✅] Test all scores in upper section
[✅] Test all scores in lower section
[✅] Test picking a category twice
[✅] Test rolling more than three times
[✅] Test holding after three rolls
[✅] Test holding before rolling
[✅] Test can not pick sum,bouns or total as a category
[✅] Test scoring more than 63 in upper section to get bonus
[✅] Test scoring exactly 63 in upper section points to get bonus
[✅] Test full game run