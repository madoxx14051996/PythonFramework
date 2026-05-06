import json
import os
import sys

import pytest

from pageObjects.shop import ShopPage

sys.path.append( os.path.dirname( os.path.dirname(os.path.abspath( __file__))))
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from pageObjects.login import LoginData
from pageObjects.shop import ShopPage

test_data_path = os.path.join(os.path.dirname(__file__), "Data", "test_e2eTestFramework.json")

with open(test_data_path) as f:
    test_data = json.load(f)
    test_list = test_data['data']

@pytest.mark.smoke
@pytest.mark.parametrize("test_list_item", test_list)
def test_e2e(browser_instance,test_list_item):
    driver = browser_instance
    driver.implicitly_wait(5)
    log = LoginData(driver)
    print(log.getTitle())

    shop_page = log.login(test_list_item["userEmail"], test_list_item["userPassword"])
    shop_page.add_product_to_cart(test_list_item["productName"])
    print(shop_page.getTitle())
    checkout_confirmation = shop_page.goToCart()
    checkout_confirmation.checkout()
    checkout_confirmation.enter_delivery_address("ind")
    checkout_confirmation.validate_order()
    print(checkout_confirmation.getTitle())
