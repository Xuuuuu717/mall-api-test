import allure
import pytest
from common.assert_utils import assert_response

@allure.feature("订单模块")
@allure.story("正常创建订单")
def test_create_order(client, buyer_token):
    client.set_token(buyer_token)
    order_data = {"goods_id": 1001, "num": 1}
    resp = client.post("/order/create", json_data=order_data)
    data = assert_response(resp)
    assert "order_id" in data["data"]

@allure.feature("订单模块")
@allure.story("库存不足无法下单")
def test_order_stock_not_enough(client, buyer_token):
    client.set_token(buyer_token)
    order_data = {"goods_id": 9999, "num": 999}
    resp = client.post("/order/create", json_data=order_data)
    json_data = resp.json()
    assert json_data["code"] == 400
    assert "库存不足" in json_data["msg"]

@allure.feature("订单模块")
@allure.story("越权：买家修改别人订单")
def test_order_illegal_edit(client, buyer_token):
    client.set_token(buyer_token)
    resp = client.post("/order/edit", json_data={"order_id": 8888, "status": 2})
    json_data = resp.json()
    assert json_data["code"] == 403

@allure.feature("订单模块")
@allure.story("幂等测试：重复提交同一订单，不会重复生成")
def test_order_idempotent(client, buyer_token):
    client.set_token(buyer_token)
    req_data = {"goods_id": 1001, "num": 1, "biz_no": "ORD202612200001"}
    resp1 = client.post("/order/create", json_data=req_data)
    data1 = assert_response(resp1)
    order_id = data1["data"]["order_id"]

    resp2 = client.post("/order/create", json_data=req_data)
    data2 = assert_response(resp2)
    assert data2["data"]["order_id"] == order_id