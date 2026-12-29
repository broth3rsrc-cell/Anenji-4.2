import allure

@allure.feature("BMS")
def test_delta_mv():
    cells = [3.340, 3.342, 3.339]
    delta_mv = round((max(cells) - min(cells)) * 1000, 1)
    assert delta_mv <= 25
