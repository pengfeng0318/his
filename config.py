# config.py
# ===================== 全局配置 =====================
# ====================== 【可配置项】直接在这里修改 ======================
CONFIG = {
    "base_url": "https://hospital-test.jzthis.com",    # 接口域名
    "login_code": "/api/system/admin-api/captcha/get",            # 获取验证码接口路径
    "login": "/api/system/admin-api/auth/login",
    "after-login": "/api/system/admin-api/auth/after-login",
    "username": "CESA01",                    # 正确用户名
    "password": "ZTEwYWRjMzk0OWJhNTlhYmJlNTZlMDU3ZjIwZjg4M2U",                   # 正确密码
    "success_code": '0'                    # 成功状态码
}
# =====================================================================
