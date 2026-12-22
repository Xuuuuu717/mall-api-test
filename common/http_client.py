import requests
import logging
# 导入日志模块

logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s')
# 设置日志输出，同时规定日志格式：时间、日志等级、日志内容
logger = logging.getLogger(__name__)
# 获取一个日志对象，方便区分日志来自哪个模块

class HttpClient:
    def __init__(self, base_url):
        self.base_url = base_url
        self.session = requests.Session()
        # 会话对象，自动维持cookie，多次请求复用连接
        self.headers = {}
    def set_token(self, token: str):
        self.headers["Authorization"] = f"Bearer {token}"
    def get(self, path: str, params: dict = None):
        url = self.base_url + path
        logger.info(f"GET请求：url={url}, params={params}, headers={self.headers}")
        try:
            resp = self.session.get(url, headers=self.headers, params=params, timeout=5)
            logger.info(f"响应状态码：{resp.status_code}，响应内容：{resp.text}")
            return resp
        except requests.exceptions.RequestException as e:
            logger.error(f"GET请求异常：{e}")
            return None
    def post(self, path: str, json_data: dict = None):
        url = self.base_url + path
        logger.info(f"POST请求：url={url}, json={json_data}, headers={self.headers}")
        try:
            resp = self.session.post(url,headers=self.headers, json=json_data, timeout=5)
            logger.info(f"响应状态码：{resp.status_code}，响应内容：{resp.text}")
            return resp
        except requests.exceptions.RequestException as e:
            logger.error(f"POST请求异常：{e}")
            return None
