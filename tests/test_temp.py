import allure
from utils.logger import get_logger

logger = get_logger(__name__)

@allure.title("Verify simple addition")
def test_addition():
    logger.info("Starting test addition")

    with allure.step("Perform addition"):
        x= 10
        y= 20
        result = x + y
        logger.info(f"Calculated result : {result}")
        allure.attach(str(result),"Addition result",allure.attachment_type.TEXT)

    with allure.step("Validate result"):
        assert result == 30
        logger.info("Assertion passed : result == 30")
    logger.info("Test completed successfully")


def test_print_env(config):
    print(config)
    assert True

def test_tem(test_data):
    for item in test_data["temperature_inputs"]:
        room = item["room"]
        print(room)
        expected_min = item["expected_range"]["min"]
        expected_max = item["expected_range"]["max"]
        print(expected_max,expected_min,sep="::")
        assert True


