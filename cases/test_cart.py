import allure
import pytest
from common.assert_utils import assert_response

@allure.feature("购物车模块")
@allure.story("买家添加商品到购物车")
def test_cart_add(client, buyer_token):
    client.set_token(buyer_token)
    cart_data = {"goods_id": 1001, "num": 2}
    resp = client.post("/cart/add", json_data=cart_data)
    data = assert_response(resp)
    assert "cart_id" in data["data"]

@allure.feature("购物车模块")
@allure.story("修改购物车商品数量")
def test_cart_update_num(client, buyer_token):
    client.set_token(buyer_token)
    update_data = {"cart_id": 1, "num": 5}
    resp = client.post("/cart/update", json_data=update_data)
    assert_response(resp)

@allure.feature("购物车模块")
@allure.story("删除购物车记录")
def test_cart_delete(client, buyer_token):
    client.set_token(buyer_token)
    del_data = {"cart_id": 1}
    resp = client.post("/cart/delete", json_data=del_data)
    assert_response(resp)