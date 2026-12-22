import allure
import pytest
from common.assert_utils import assert_response

@allure.feature("支付模块")
@allure.story("正常支付订单")
def test_pay_success(client, buyer_token):
    client.set_token(buyer_token)
    pay_data = {"order_id": 10001}
    resp = client.post("/pay/create", json_data=pay_data)
    data = assert_response(resp)
    assert data["data"]["status"] == "paid"

@allure.feature("支付模块")
@allure.story("重复支付同一个订单")
def test_pay_repeat(client, buyer_token):
    client.set_token(buyer_token)
    pay_data = {"order_id": 10002}
    # 第一次支付
    resp1 = client.post("/pay/create", json_data=pay_data)
    assert_response(resp1)
    # 第二次重复支付
    resp2 = client.post("/pay/create", json_data=pay_data)
    json_data = resp2.json()
    assert json_data["code"] == 400
    assert "该订单已支付" in json_data["msg"]

@allure.feature("支付模块")
@allure.story("支付过期订单")
def test_pay_expired_order(client, buyer_token):
    client.set_token(buyer_token)
    pay_data = {"order_id": 99999}
    resp = client.post("/pay/create", json_data=pay_data)
    json_data = resp.json()
    assert json_data["code"] == 400
    assert "订单已过期" in json_data["msg"]