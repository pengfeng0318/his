import requests
from config import CONFIG


# ==============================
# 【封装登录方法】失败自动抛异常
# ==============================
def login():
    """
    封装登录方法
    返回：登录成功的 token
    失败：主动抛出异常
    """
    base_url = CONFIG["base_url"]
    headers = {
        "Accept": "*/*",
        "Accept-Encoding": "gzip, deflate, br",
        "User-Agent": "PostmanRuntime-ApipostRuntime/1.1.0",
        "Connection": "keep-alive",
        "Content-Type": "application/json"
    }
    # ========== 1. 获取验证码 token ==========
    code_url = base_url + CONFIG["login_code"]
    print(code_url)
    resp_code = requests.request("POST", url=code_url,json={}, headers=headers).json()
    print(resp_code)
    # 安全获取验证码token
    get_data = resp_code.get("data")
    if not get_data:
        raise Exception(f"获取验证码失败，data为空：{get_data}")
    code_token = get_data.get("token")
    if not code_token:
        raise Exception(f"获取验证码失败，未返回 token，返回内容：{resp_code}")

    # ========== 2. 登录请求 ==========
    login_url = base_url + CONFIG["login"]
    data = {
        "username": CONFIG["username"],
        "password": CONFIG["password"],
         "captcha": {
                "token": code_token,
                "captchaVerification": "1111"}
    }

    resp_login = requests.request("POST", url=login_url, json=data, headers=headers).json()
    print(resp_login)

    # ========== 3. 判断登录结果 ==========
    if resp_login.get("code") != CONFIG["success_code"]:
        msg = resp_login.get("msg", "登录失败")
        raise Exception(f"登录失败：{msg}")

    # ========== 4. 获取登录token ==========
    login_data = resp_login.get("data", {})  # 整个 data 对象
    if not login_data:
        raise Exception("登录成功，但 data 为空")

    hospital_list = login_data.get("hospitalList", [])  # 取出医院数组
    if not hospital_list:
        raise Exception("登录成功，但 hospitalList 为空")

    first_hospital = hospital_list[0]  # 取第一个医院
    aes_user_id = first_hospital.get("aesUserId")
    if not aes_user_id:
        raise Exception("登录成功，但未获取到 aesUserId")

    print("✅ aesUserId =", aes_user_id)
    return aes_user_id  # 最终返回你要的 aesUserId






# ================== 测试调用 ==================
if __name__ == '__main__':
    try:
        token = login()
        print("登录成功！token =", token)
    except Exception as e:
        print("错误：", e)