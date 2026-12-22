import allure
import pytest
from common.assert_utils import assert_response

@allure.feature("商品模块")
@allure.story("商家新增商品")
def test_goods_add(client, seller_token):
    client.set_token(seller_token)
    goods_info = {"name": "测试水杯", "price": 29.9, "stock": 100}
    resp = client.post("/goods/add", json_data=goods_info)
    data = assert_response(resp)
    assert "goods_id" in data["data"]

@allure.feature("商品模块")
@allure.story("买家不能新增商品（越权）")
def test_goods_add_forbidden(client, buyer_token):
    client.set_token(buyer_token)
    goods_info = {"name": "测试商品", "price": 9.9, "stock": 10}
    resp = client.post("/goods/add", json_data=goods_info)
    json_data = resp.json()
    assert json_data["code"] == 403

@allure.feature("商品模块")
@allure.story("查询商品列表")
def test_goods_list(client, buyer_token):
    client.set_token(buyer_token)
    resp = client.get("/goods/list", params={"page": 1, "size": 10})
    data = assert_response(resp)
    assert isinstance(data["data"], list)