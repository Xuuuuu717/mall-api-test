from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
paid_order_ids = set()

@app.delete("/api/pay/clear")
def clear_paid_orders():
    paid_order_ids.clear()
    return {"code":200,"msg":"已清空已支付订单集合"}

class LoginBody(BaseModel):
    username: str
    password: str

@app.post("/api/user/login")
def login(body: LoginBody):
    if body.username == "buyer01" and body.password == "123456":
        return {"code": 200, "data": {"token": "token_buyer_001"}, "msg": "success"}
    if body.username == "seller01" and body.password == "123456":
        return {"code": 200, "data": {"token": "token_seller_001"}, "msg": "success"}
    return {"code": 400, "data": None, "msg": "密码错误"}

@app.get("/api/goods/list")
def goods_list():
    return {"code": 200, "data": [{"id": 1, "name": "测试商品"}], "msg": "success"}

@app.post("/api/goods/add")
def goods_add(body: dict):
    if body.get("price") == 9.9:
        return {"code": 403, "data": None, "msg": "无权限新增该商品"}
    # 正常新增返回 goods_id
    return {"code": 200, "data": {"goods_id": 10001}, "msg": "新增成功"}

@app.post("/api/cart/add")
def cart_add():
    return {"code": 200, "data": {"cart_id": 10}, "msg": "添加购物车成功"}

@app.post("/api/cart/update")
def cart_update():
    return {"code": 200, "data": {}, "msg": "更新成功"}

@app.post("/api/cart/delete")
def cart_delete():
    return {"code": 200, "data": {}, "msg": "删除成功"}

@app.post("/api/order/create")
def order_create(body: dict):
    if body.get("goods_id") == 9999:
        return {"code": 400, "data": None, "msg": "库存不足"}
    return {"code": 200, "data": {"order_id": 2026}, "msg": "下单成功"}

@app.post("/api/order/edit")
def order_edit(body: dict):
    if body.get("order_id") == 8888:
        return {"code": 403, "data": None, "msg": "非法订单，禁止编辑"}
    return {"code": 200, "data": {}, "msg": "修改订单成功"}

class PayCreateBody(BaseModel):
    order_id: int

@app.post("/api/pay/create")
def pay_create(body: PayCreateBody):
    oid = body.order_id
    if oid == 99999:
        return {"code": 400, "data": None, "msg": "订单已过期"}
    if oid in paid_order_ids:
        return {"code": 400, "data": None, "msg": "该订单已支付"}
    paid_order_ids.add(oid)
    # 支付成功用例需要 status: paid
    return {"code": 200, "data": {"pay_no": "P20261221001", "status": "paid"}, "msg": "创建支付单成功"}

@app.post("/api/pay")
def pay():
    return {"code": 200, "data": {"pay_result": "ok", "status": "success"}, "msg": "支付成功"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("mock_server:app", host="127.0.0.1", port=8080)