import pytest
import yaml
from common.http_client import HttpClient

with open("config/env.yaml","r", encoding="utf-8") as f:
    env_config = yaml.safe_load(f)

print("env_config 类型：", type(env_config))
print("env_config 值：", env_config)

@pytest.fixture(scope="session")
def client():
    # 先判断是不是字典
    if not isinstance(env_config, dict):
        raise Exception("yaml 解析失败！env_config 不是字典，请检查 env.yaml 格式")
    return HttpClient(env_config["base_url"])

@pytest.fixture(scope="session")
def buyer_token(client):
    login_data = {"username": "buyer01", "password": "123456"}
    resp = client.post("/user/login", json_data=login_data)
    json_data = resp.json()
    return json_data["data"]["token"]

@pytest.fixture(scope="session")
def seller_token(client):
    login_data = {"username": "seller01", "password": "123456"}
    resp = client.post("/user/login", json_data=login_data)
    json_data = resp.json()
    return json_data["data"]["token"]