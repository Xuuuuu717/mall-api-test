def assert_response(resp, expect_code:int = 200, expect_biz_code:int = 200):
    assert resp is not None, "请求返回为空"
    assert resp.status_code == expect_code, f"HTTP状态码错误，实际：{resp.status_code}"
    json_data = resp.json()
    assert json_data.get("code") == expect_biz_code, f"业务码错误，返回：{json_data}"
    return json_data