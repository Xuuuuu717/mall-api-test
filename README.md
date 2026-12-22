# mall-api-test
商城接口自动化测试项目
技术栈：Python + pytest + Allure + FastAPI（Mock Server）

## 功能覆盖
- 用户模块：登录
- 商品模块：查询、越权
- 购物车模块：增删
- 订单模块
- 支付模块：正常支付、重复支付、过期订单
- 数据隔离：每条用例前重置支付状态，避免用例污染

## 本地运行
1. 安装依赖
```bash
pip install -r requirements.txt