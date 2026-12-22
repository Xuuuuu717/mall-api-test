import allure
import pytest
from common.assert_utils import assert_response

@allure.feature("用户模块")
@allure.story("买家正常登录")
def test_buyer_login(client):
    login_data = {"username": "buyer01", "password": "123456"}
    resp = client.post("/user/login", json_data=login_data)
    data = assert_response(resp)
    assert "token" in data["data"]

@allure.feature("用户模块")
@allure.story("密码错误登录失败")
def test_login_wrong_pwd(client):
    login_data = {"username": "buyer01", "password": "wrongpass"}
    resp = client.post("/user/login", json_data=login_data)
    json_data = resp.json()
    assert json_data["code"] == 400
    assert "密码错误" in json_data["msg"]

@allure.feature("用户模块")
@allure.story("商家账号登录")
def test_seller_login(client):
    login_data = {"username": "seller01", "password": "123456"}
    resp = client.post("/user/login", json_data=login_data)
    data = assert_response(resp)
    assert "token" in data["data"]