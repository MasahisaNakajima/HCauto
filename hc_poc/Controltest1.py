from selenium import webdriver
from selenium.webdriver.ie.service import Service
from selenium.webdriver.ie.options import Options
from selenium.webdriver.common.by import By
import os
import time
# ===== 追加0521 =====
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# ===== プロキシ回避 =====
os.environ["HTTP_PROXY"] = "{proxy_addr:port}"
os.environ["HTTPS_PROXY"] = "{proxy_addr:port}"
os.environ["NO_PROXY"] = "localhost,127.0.0.1,::1"

# ===== IEオプション =====
options = Options()
options.ignore_protected_mode_settings = True
options.ignore_zoom_level = True
options.native_events = False

# ===== IEDriver =====
service = Service(
    r"C:\Users\nakajima.masahisa\OneDrive - 株式会社ヤマシタ\デスクトップ\nakajima\HCシステム自動化\hc_poc\IEDriverServer.exe"
)

driver = webdriver.Ie(service=service, options=options)

# ===== ログイン画面 =====
driver.get("http://10.200.7.103/TENSEI/WMAIN.jsp")
time.sleep(2)

# ===== ログイン =====
driver.execute_script("""
document.getElementById('USR_ID').value = '803683';
document.getElementById('USR_PWD').value = 'yco803683';
""")
time.sleep(1)
driver.execute_script("document.getElementById('LoginButton').click();")

# ===== ログイン後 =====
time.sleep(5)

# =====================================================
# ✅ MenuFrameM に入る
# =====================================================

driver.switch_to.default_content()
driver.switch_to.frame("MenuFrameM")


# =====================================================
# ✅ ① 親メニュー：受注・顧客管理
# =====================================================

driver.execute_script("""
var el = document.getElementById('1');
if (el) {
    el.click();
}
""")

# IEの描画を待つ（重要）
time.sleep(4)

# =====================================================
# ✅ ② 子メニュー：利用者情報登録（JSで直接クリック）
# =====================================================
import time

# ★① クリック前のウィンドウ一覧を保存
before_handles = driver.window_handles

# ★② あなたのクリック処理（←ここにそのまま入れる）
driver.execute_script("""
var list = document.getElementById('1List');
if (list) {
    list.style.display = 'block';
    var links = list.getElementsByTagName('A');
    for (var i = 0; i < links.length; i++) {
        if (links[i].innerText &&
            links[i].innerText.indexOf('利用者情報登録') !== -1) {
            links[i].click();
            break;
        }
    }
}
""")

# ★③ 少し待つ（IEモードは必須）
time.sleep(3)

# ★④ 新しく増えたウィンドウを探す
after_handles = driver.window_handles

new_window = None
for h in after_handles:
    if h not in before_handles:
        new_window = h
        break

# ★⑤ 見つかったら切替
if new_window:
    driver.switch_to.window(new_window)

    # ★⑥ ここに処理を書く
    # 例:
    # driver.find_element(...).click()

    # ★⑦ 閉じて戻る
    driver.close()
    driver.switch_to.window(before_handles[0])

else:
    print("新しいウィンドウが検出できません（IE別プロセスの可能性あり）")

time.sleep(3)

# =====================================================
# ✅ 新ウィンドウへ切替
# =====================================================
driver.switch_to.window(driver.window_handles[-1])