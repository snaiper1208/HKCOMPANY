# -*- coding: utf-8 -*-
"""
하나로AI 인스타그램 자동 업로드 - ego(lite) 설치 도우미 (매뉴얼 1~8단계 자동 진행)
=========================================================================
매뉴얼 「하나로AI 인스타그램 자동 업로드 매뉴얼」 순서를 그대로 따라가면서
  - 웹 화면이 필요한 단계(Meta 개발자 사이트, Supabase)는 ego(lite) 브라우저의
    에이전트 Space에 페이지를 열어 주고, 로그인 여부를 확인합니다.
    (ego lite는 크롬 로그인 상태를 그대로 쓰므로 이미 로그인돼 있으면 바로 진행)
  - 자동화가 가능한 단계는 직접 처리합니다.
      · 토큰 검증 + Instagram 사용자 ID 자동 확인 (API)
      · Supabase 'instagram' Public 버킷 자동 생성 + 업로드 테스트 (Storage API)
      · 패키지/PM2 설치, 환경변수(setx) 등록, ecosystem.config.js 값 채우기
      · whoami / limit 확인, 테스트 게시 후 ego lite로 게시물 화면 확인
      · PM2 워커 시작
  - 앱 가입·동의·토큰 생성 버튼·결제처럼 계정 책임이 따르는 동작은 사람이 직접 누릅니다.
    (비밀번호·인증번호는 이 프로그램이 입력하지 않습니다)

준비
  1) ego(lite) 설치 + 온보딩 완료 (https://lite.ego.app)  → 새 cmd에서 `ego-browser --version` 확인
  2) 이 파일을 C:\\hanaro_ig 에 hanaro_instagram.py, ecosystem.config.js, test_image.json 과 함께 둡니다.

실행 (C:\\hanaro_ig 에서)
  python hanaro_ego_setup.py              # 1~8단계 순서대로
  python hanaro_ego_setup.py --step 4     # 특정 단계만
  python hanaro_ego_setup.py --from 6     # 6단계부터 끝까지
  python hanaro_ego_setup.py --check-ego  # ego-browser 연결만 확인
"""
import argparse
import getpass
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

BASE = Path(__file__).resolve().parent
STATE_FILE = BASE / "hanaro_setup_state.json"      # 진행 상태(비밀값은 저장하지 않음)
SHOT_DIR = BASE / "ego_shots"
IS_WIN = os.name == "nt"
MARK = "__HANARO__"

ENV_KEYS = ["IG_ACCESS_TOKEN", "IG_USER_ID", "SUPABASE_URL", "SUPABASE_KEY", "SUPABASE_BUCKET"]

URLS = {
    "meta_apps": "https://developers.facebook.com/apps/",
    "supabase": "https://supabase.com/dashboard/projects",
    "python": "https://www.python.org/downloads/windows/",
    "node": "https://nodejs.org/",
}


# ============================================================
# 공통 출력 · 입력
# ============================================================
def title(n, text):
    print("\n" + "=" * 64)
    print(f" {n}단계. {text}")
    print("=" * 64)


def info(msg):  print(f"  · {msg}")
def ok(msg):    print(f"  ✅ {msg}")
def warn(msg):  print(f"  ⚠ {msg}")
def fail(msg):  print(f"  ❌ {msg}")


def ask_yes(q, default=True) -> bool:
    d = "Y/n" if default else "y/N"
    a = input(f"  ▶ {q} [{d}] ").strip().lower()
    return default if not a else a in ("y", "yes", "ㅛ", "예", "네")


def pause(msg="완료했으면 Enter를 누르세요"):
    input(f"  ▶ {msg} ... ")


def load_state() -> dict:
    if STATE_FILE.exists():
        return json.loads(STATE_FILE.read_text(encoding="utf-8"))
    return {}


def save_state(st: dict):
    STATE_FILE.write_text(json.dumps(st, ensure_ascii=False, indent=2), encoding="utf-8")


# ============================================================
# 환경변수 (현재 프로세스 → Windows 사용자 환경변수(레지스트리) 순으로 조회)
# ============================================================
def get_env(key: str) -> str:
    v = os.environ.get(key, "")
    if v or not IS_WIN:
        return v
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as k:
            return winreg.QueryValueEx(k, key)[0]
    except Exception:
        return ""


def set_env(key: str, value: str):
    os.environ[key] = value                       # 이번 실행에 즉시 반영
    if IS_WIN:
        r = subprocess.run(["setx", key, value], capture_output=True, text=True)
        if r.returncode == 0:
            ok(f"{key} 저장 완료 (setx)")
        else:
            fail(f"{key} setx 실패: {r.stderr or r.stdout}")
    else:
        warn(f"Windows가 아니라서 setx를 건너뜁니다. 직접 export {key}=... 하세요.")


def mask(v: str) -> str:
    return (v[:6] + "…" + v[-4:]) if len(v) > 12 else "****"


# ============================================================
# ego(lite) 연결 - ego-browser nodejs 에 JavaScript를 표준입력으로 전달
# ============================================================
class Ego:
    """
    ego-browser 사용 가이드 버전에 따라 API가 다릅니다.
      v2 (2.2.x) : taskSpace() / task.page('p1') / page.goto() / page.snapshot()
      legacy     : useOrCreateTaskSpace() / openOrReuseTab() / snapshotText() / cliLog()
    `ego-browser skill` 출력에서 자동으로 판별합니다.
    """

    def __init__(self):
        self.exe = shutil.which("ego-browser")
        self.mode = None
        self.available = bool(self.exe)

    def detect(self) -> bool:
        if not self.exe:
            fail("ego-browser 명령을 찾지 못했습니다.")
            info("ego(lite) 설치·온보딩 후 '새' 명령 프롬프트에서 다시 실행하세요.")
            return False
        try:
            r = subprocess.run([self.exe, "skill"], capture_output=True, text=True,
                               encoding="utf-8", errors="replace", timeout=60)
            guide = r.stdout + r.stderr
        except Exception as e:
            fail(f"ego-browser skill 실행 실패: {e}")
            return False
        (BASE / "ego_skill_guide.txt").write_text(guide, encoding="utf-8")
        if "taskSpace(" in guide:
            self.mode = "v2"
        elif "useOrCreateTaskSpace" in guide:
            self.mode = "legacy"
        else:
            self.mode = "v2"
            warn("가이드에서 API 종류를 판별하지 못해 v2로 시도합니다. (ego_skill_guide.txt 참고)")
        ok(f"ego-browser 연결 확인: {self.exe} (API: {self.mode})")
        return True

    def _run(self, js: str, timeout=180) -> dict:
        try:
            r = subprocess.run([self.exe, "nodejs"], input=js, capture_output=True, text=True,
                               encoding="utf-8", errors="replace", timeout=timeout)
        except subprocess.TimeoutExpired:
            return {"error": "ego-browser 응답 시간 초과"}
        out = r.stdout + "\n" + r.stderr
        for line in out.splitlines()[::-1]:
            if MARK in line:
                try:
                    return json.loads(line.split(MARK, 1)[1])
                except json.JSONDecodeError:
                    break
        return {"error": out.strip()[-1500:] or f"종료 코드 {r.returncode}"}

    def open(self, url: str, task_name: str, space_id=None, shot_name=None) -> dict:
        """에이전트 Space에 페이지를 열고 제목·URL·스냅샷 일부를 돌려줌 (Space는 열어 둠)"""
        shot = str((SHOT_DIR / f"{shot_name}.png").resolve()).replace("\\", "/") if shot_name else ""
        if shot:
            SHOT_DIR.mkdir(exist_ok=True)
        target = json.dumps(space_id if space_id else task_name, ensure_ascii=False)
        url_js = json.dumps(url)
        shot_js = json.dumps(shot)

        if self.mode == "legacy":
            js = f"""
try {{
  const task = await useOrCreateTaskSpace({json.dumps(task_name, ensure_ascii=False)});
  await openOrReuseTab({url_js}, {{ wait: true, timeout: 30 }});
  const snap = String(await snapshotText());
  if ({shot_js}) {{ try {{ await captureScreenshot({shot_js}); }} catch (e) {{}} }}
  const pi = await pageInfo();
  cliLog('{MARK}' + JSON.stringify({{ space: task && (task.name || null), title: pi && pi.title,
         url: pi && pi.url, snap: snap.slice(0, 6000) }}));
}} catch (e) {{ cliLog('{MARK}' + JSON.stringify({{ error: String(e) }})); }}
"""
        else:
            js = f"""
try {{
  const task = await taskSpace({target});
  const page = task.page('p1');
  await page.goto({url_js});
  try {{ await page.waitForLoadState && await page.waitForLoadState(); }} catch (e) {{}}
  const snap = String(await page.snapshot());
  if ({shot_js}) {{ try {{ await page.screenshot({{ path: {shot_js} }}); }} catch (e) {{}} }}
  console.log('{MARK}' + JSON.stringify({{ space: task.id ?? task.spaceId ?? null,
              title: await page.title(), url: await page.url(), snap: snap.slice(0, 6000) }}));
}} catch (e) {{ console.log('{MARK}' + JSON.stringify({{ error: String(e) }})); }}
"""
        return self._run(js)


def looks_logged_out(res: dict) -> bool:
    url = (res.get("url") or "").lower()
    snap = (res.get("snap") or "")
    if any(k in url for k in ("login", "sign-in", "signin", "/sign_in", "auth")):
        return True
    keys = ["Log in", "Log In", "Sign in", "Sign In", "로그인", "계속하려면 로그인"]
    head = snap[:2500]
    return sum(head.count(k) for k in keys) >= 2


def open_web_step(ego: Ego, st: dict, key: str, url: str, task_name: str, shot: str):
    """웹 단계 공통: ego lite에 열고 → 로그인 확인 → 사람이 조작"""
    if not ego.available or not ego.mode:
        warn("ego(lite)를 쓸 수 없어 일반 브라우저 주소를 안내합니다.")
        info(f"직접 여세요: {url}")
        return
    res = ego.open(url, task_name, st.get(f"space_{key}"), shot)
    if res.get("error"):
        fail(f"ego lite 페이지 열기 실패: {res['error'][:400]}")
        info(f"직접 여세요: {url}")
        return
    if res.get("space") is not None:
        st[f"space_{key}"] = res["space"]
        save_state(st)
    ok(f"ego lite 에이전트 Space에 열었습니다: {res.get('title')} ({res.get('url')})")
    if shot and (SHOT_DIR / f"{shot}.png").exists():
        info(f"화면 캡처: {SHOT_DIR / (shot + '.png')}")
    info("ego lite 창에서 해당 Space(작업 공간)로 전환하면 페이지가 보입니다.")
    if looks_logged_out(res):
        warn("로그인 화면으로 보입니다. Space에서 직접 로그인하세요. (비밀번호는 직접 입력)")
        pause("로그인을 마쳤으면 Enter")
        res = ego.open(url, task_name, st.get(f"space_{key}"), shot)
        if looks_logged_out(res):
            warn("아직 로그인 전으로 보입니다. 화면을 확인한 뒤 계속 진행하세요.")
        else:
            ok("로그인 상태 확인")


# ============================================================
# 외부 API 확인 (requests는 5단계에서 설치되므로 지연 import)
# ============================================================
def _requests():
    try:
        import requests
        return requests
    except ImportError:
        info("requests 설치 중...")
        subprocess.run([sys.executable, "-m", "pip", "install", "requests"], check=False)
        import requests
        return requests


def ig_whoami(token: str) -> dict:
    rq = _requests()
    ver = get_env("IG_API_VERSION") or "v26.0"
    r = rq.get(f"https://graph.instagram.com/{ver}/me",
               params={"fields": "user_id,username,account_type", "access_token": token}, timeout=30)
    d = r.json()
    if not r.ok or "error" in d:
        raise RuntimeError(d.get("error", {}).get("message", r.text))
    return d


def sb_headers(key: str) -> dict:
    return {"Authorization": f"Bearer {key}", "apikey": key}


def sb_ensure_bucket(url: str, key: str, bucket: str):
    rq = _requests()
    base = url.rstrip("/") + "/storage/v1"
    r = rq.get(f"{base}/bucket/{bucket}", headers=sb_headers(key), timeout=30)
    if r.ok:
        d = r.json()
        if d.get("public"):
            ok(f"버킷 '{bucket}' 이미 있음 (Public)")
            return
        r2 = rq.put(f"{base}/bucket/{bucket}", headers=sb_headers(key),
                    json={"id": bucket, "name": bucket, "public": True}, timeout=30)
        if r2.ok:
            ok(f"버킷 '{bucket}'을 Public으로 변경")
        else:
            raise RuntimeError(f"Public 변경 실패 [{r2.status_code}] {r2.text}")
        return
    r = rq.post(f"{base}/bucket", headers=sb_headers(key),
                json={"id": bucket, "name": bucket, "public": True}, timeout=30)
    if not r.ok:
        raise RuntimeError(f"버킷 생성 실패 [{r.status_code}] {r.text}")
    ok(f"버킷 '{bucket}' 생성 완료 (Public)")


def sb_test_upload(url: str, key: str, bucket: str) -> str:
    rq = _requests()
    name = f"_setup_test/{int(time.time())}.txt"
    base = url.rstrip("/") + "/storage/v1"
    r = rq.post(f"{base}/object/{bucket}/{name}",
                headers={**sb_headers(key), "Content-Type": "text/plain", "x-upsert": "true"},
                data=b"hanaro setup test", timeout=30)
    if not r.ok:
        raise RuntimeError(f"업로드 실패 [{r.status_code}] {r.text}")
    pub = f"{url.rstrip('/')}/storage/v1/object/public/{bucket}/{name}"
    g = rq.get(pub, timeout=30)
    if g.status_code != 200:
        raise RuntimeError(f"공개 URL 접근 실패 [{g.status_code}] → 버킷이 Public인지 확인")
    rq.delete(f"{base}/object/{bucket}", headers=sb_headers(key), json={"prefixes": [name]}, timeout=30)
    return pub


def run_cmd(args, env=None, show=True, timeout=600) -> subprocess.CompletedProcess:
    if show:
        print("    $ " + " ".join(args))
    return subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace",
                          env=env, timeout=timeout, shell=IS_WIN and args[0] in ("npm", "pm2"))


def child_env() -> dict:
    env = os.environ.copy()
    for k in ENV_KEYS:
        v = get_env(k)
        if v:
            env[k] = v
    env.setdefault("SUPABASE_BUCKET", "instagram")
    env["PYTHONIOENCODING"] = "utf-8"
    return env


# ============================================================
# 1~8단계
# ============================================================
def step1(ego, st):
    title(1, "인스타그램 계정을 비즈니스 계정으로 전환 (휴대폰)")
    info("휴대폰 인스타그램 앱: 프로필 → ≡ 메뉴 → 설정 및 활동 → 계정 유형 및 도구")
    info("→ 프로페셔널 계정으로 전환 → 카테고리 선택 → [비즈니스]")
    info("※ 휴대폰 앱 작업이라 ego lite로 대신할 수 없습니다. 전환 여부는 3단계에서 API로 자동 확인합니다.")
    if ask_yes("전환을 마쳤나요?"):
        st["step1"] = "done"; save_state(st)


def step2(ego, st):
    title(2, "Meta 개발자 앱 만들기 (ego lite)")
    open_web_step(ego, st, "meta", URLS["meta_apps"], "Meta developer app setup", "step2_meta_apps")
    print()
    info("ego lite의 Space 화면에서 직접 진행하세요:")
    info("  [앱 만들기] → 앱 이름(예: HanaroAI)·이메일 → 사용 사례: Instagram API(메시지 및 콘텐츠 관리)")
    info("  → 비즈니스 포트폴리오 연결은 건너뛰어도 됨 → [앱 만들기]")
    info("※ 약관 동의·앱 생성 버튼은 계정 책임이 따르므로 직접 누르세요.")
    pause("앱 생성을 마쳤으면 Enter")
    st["step2"] = "done"; save_state(st)


def step3(ego, st):
    title(3, "권한 확인 · 액세스 토큰 발급 → 자동 검증")
    if st.get("space_meta") is not None or st.get("step2") == "done":
        open_web_step(ego, st, "meta", URLS["meta_apps"], "Meta developer app setup", "step3_meta_token")
    info("앱 대시보드 → Instagram → 'Instagram 로그인을 통한 API 설정'에서")
    info("  1) 권한 5개 확인: instagram_business_basic / _content_publish / _manage_comments")
    info("                    / _manage_messages / _manage_insights")
    info("  2) [계정 추가] → 인스타 로그인·허용 → [토큰 생성] → 토큰 복사")
    while True:
        token = getpass.getpass("  ▶ 복사한 토큰을 붙여넣고 Enter (화면에 보이지 않음): ").strip()
        if not token:
            if get_env("IG_ACCESS_TOKEN") and ask_yes("기존에 저장된 토큰을 사용할까요?"):
                token = get_env("IG_ACCESS_TOKEN")
            else:
                continue
        try:
            me = ig_whoami(token)
            break
        except Exception as e:
            fail(f"토큰 확인 실패: {e}")
            if not ask_yes("다시 입력할까요?"):
                return
    ok(f"계정 확인: @{me.get('username')} / 유형 {me.get('account_type')} / user_id {me.get('user_id')}")
    if me.get("account_type") not in ("BUSINESS", "MEDIA_CREATOR"):
        warn("비즈니스/크리에이터 계정이 아닌 것으로 보입니다. 1단계를 다시 확인하세요.")
    set_env("IG_ACCESS_TOKEN", token)
    set_env("IG_USER_ID", str(me.get("user_id") or me.get("id")))
    st["step3"] = "done"; st["ig_username"] = me.get("username"); save_state(st)


def step4(ego, st):
    title(4, "Supabase 공개 버킷 (ego lite로 키 확인 → 버킷은 자동 생성)")
    if not ask_yes("PC에 있는 이미지·영상을 올릴 예정인가요? (https 주소만 쓰면 n)"):
        info("4단계를 건너뜁니다."); st["step4"] = "skipped"; save_state(st); return
    open_web_step(ego, st, "supabase", URLS["supabase"], "Supabase storage key setup", "step4_supabase")
    info("Space 화면에서 프로젝트 선택(없으면 직접 생성) → Project Settings → API(또는 API Keys)")
    info("  Project URL 과 service_role(secret) 키를 복사하세요.")
    url = input("  ▶ Project URL (https://xxxx.supabase.co): ").strip() or get_env("SUPABASE_URL")
    key = getpass.getpass("  ▶ service_role 키 (화면에 보이지 않음): ").strip() or get_env("SUPABASE_KEY")
    bucket = input("  ▶ 버킷 이름 [instagram]: ").strip() or "instagram"
    if not re.match(r"^https://[\w\-]+\.supabase\.co/?$", url):
        warn("URL 형식이 일반적이지 않습니다. 그대로 진행합니다.")
    try:
        sb_ensure_bucket(url, key, bucket)
        pub = sb_test_upload(url, key, bucket)
        ok(f"업로드·공개 URL 테스트 통과 ({pub.split('/object/')[0]}/...)")
    except Exception as e:
        fail(str(e)); return
    set_env("SUPABASE_URL", url.rstrip("/"))
    set_env("SUPABASE_KEY", key)
    set_env("SUPABASE_BUCKET", bucket)
    st["step4"] = "done"; save_state(st)


def step5(ego, st):
    title(5, "PC 설치 (패키지 · 폴더 · Node.js/PM2)")
    info(f"Python: {sys.version.split()[0]} ({sys.executable})")
    if sys.version_info < (3, 10):
        warn("Python 3.10 이상을 권장합니다.")
    r = run_cmd([sys.executable, "-m", "pip", "install", "requests", "pillow"])
    ok("requests, pillow 설치 완료") if r.returncode == 0 else fail(r.stderr[-500:])
    (BASE / "out").mkdir(exist_ok=True)
    ok(f"작업 폴더: {BASE}  (out 폴더 준비)")
    missing = [f for f in ("hanaro_instagram.py", "ecosystem.config.js", "test_image.json")
               if not (BASE / f).exists()]
    if missing:
        warn(f"같은 폴더에 없는 파일: {', '.join(missing)}")
    if shutil.which("node"):
        ok("Node.js " + run_cmd(["node", "-v"], show=False).stdout.strip())
        if shutil.which("pm2"):
            ok("PM2 설치됨")
        elif ask_yes("PM2를 설치할까요? (8단계 상시 실행용)"):
            r = run_cmd(["npm", "install", "-g", "pm2"])
            ok("PM2 설치 완료 (새 cmd 창부터 인식)") if r.returncode == 0 else fail(r.stderr[-500:])
    else:
        warn("Node.js가 없습니다. 8단계(상시 실행)를 쓰려면 설치하세요.")
        if ego.available and ego.mode and ask_yes("ego lite로 Node.js 다운로드 페이지를 열까요?"):
            open_web_step(ego, st, "node", URLS["node"], "Node.js LTS download", "step5_node")
    st["step5"] = "done"; save_state(st)


def step6(ego, st):
    title(6, "환경변수 확인 · ecosystem.config.js 값 채우기")
    env = {k: get_env(k) for k in ENV_KEYS}
    for k, v in env.items():
        secret = k in ("IG_ACCESS_TOKEN", "SUPABASE_KEY")
        shown = (mask(v) if secret else v) if v else "(없음)"
        (ok if v else warn)(f"{k} = {shown}")
    for k in ("IG_ACCESS_TOKEN", "IG_USER_ID"):
        if not env[k]:
            v = getpass.getpass(f"  ▶ {k} 입력: ").strip() if k == "IG_ACCESS_TOKEN" else input(f"  ▶ {k} 입력: ").strip()
            if v:
                set_env(k, v); env[k] = v
    eco = BASE / "ecosystem.config.js"
    if eco.exists():
        text = eco.read_text(encoding="utf-8")
        repl = {
            "IG_ACCESS_TOKEN": env["IG_ACCESS_TOKEN"], "IG_USER_ID": env["IG_USER_ID"],
            "SUPABASE_URL": env["SUPABASE_URL"], "SUPABASE_KEY": env["SUPABASE_KEY"],
            "SUPABASE_BUCKET": env["SUPABASE_BUCKET"] or "instagram",
        }
        for k, v in repl.items():
            if v:
                text = re.sub(rf'({k}:\s*")[^"]*(")', lambda m: m.group(1) + v.replace("\\", "\\\\") + m.group(2), text)
        base_js = str(BASE).replace("\\", "\\\\")
        text = re.sub(r'(cwd:\s*")[^"]*(")', lambda m: m.group(1) + base_js + m.group(2), text)
        text = re.sub(r'(HANARO_DB:\s*")[^"]*(")',
                      lambda m: m.group(1) + base_js + "\\\\hanaro_instagram.db" + m.group(2), text)
        text = re.sub(r'(interpreter:\s*")[^"]*(")',
                      lambda m: m.group(1) + sys.executable.replace("\\", "\\\\") + m.group(2), text)
        eco.write_text(text, encoding="utf-8")
        ok("ecosystem.config.js 에 토큰·경로·Python 경로를 채웠습니다. (이 파일은 외부 공유 금지)")
    else:
        warn("ecosystem.config.js 가 없어 건너뜁니다.")
    st["step6"] = "done"; save_state(st)


def step7(ego, st):
    title(7, "연결 확인 · 테스트 게시 (결과는 ego lite로 확인)")
    main_py = BASE / "hanaro_instagram.py"
    if not main_py.exists():
        fail("hanaro_instagram.py 가 같은 폴더에 없습니다."); return
    env = child_env()
    for cmd in ("whoami", "limit"):
        r = run_cmd([sys.executable, str(main_py), cmd], env=env)
        print("\n".join("      " + l for l in (r.stdout or r.stderr).strip().splitlines()[:15]))
        if r.returncode != 0:
            fail(f"{cmd} 실패 → 3·6단계를 확인하세요."); return
    ok("API 연결 정상")

    if not ask_yes("테스트 게시(이미지 1장)를 실제로 올릴까요?", default=False):
        st["step7"] = "checked"; save_state(st); return
    test_json = BASE / "test_image.json"
    content = json.loads(test_json.read_text(encoding="utf-8"))
    img = BASE / content["images"][0]
    if not img.exists():
        p = input(f"  ▶ {content['images'][0]} 가 없습니다. 올릴 사진 경로를 입력하세요: ").strip().strip('"')
        if not p or not Path(p).exists():
            fail("사진이 없어 테스트 게시를 건너뜁니다."); return
        content["images"] = [p.replace("\\", "/")]
        test_json = BASE / "_setup_test_image.json"
        test_json.write_text(json.dumps(content, ensure_ascii=False, indent=2), encoding="utf-8")
    r = run_cmd([sys.executable, str(main_py), "post", str(test_json)], env=env)
    out = r.stdout + r.stderr
    print("\n".join("      " + l for l in out.strip().splitlines()[-15:]))
    m = re.search(r"https://www\.instagram\.com/[^\s\"]+", out)
    if r.returncode != 0 or not m:
        fail("테스트 게시 실패 → 매뉴얼 부록 B(오류 표)를 확인하세요."); return
    ok(f"게시 완료: {m.group(0)}")
    if ego.available and ego.mode:
        res = ego.open(m.group(0), "Check Instagram test post", st.get("space_ig"), "step7_post")
        if not res.get("error"):
            st["space_ig"] = res.get("space", st.get("space_ig"))
            ok(f"ego lite에서 게시물 열기 완료: {res.get('title')}")
            if (SHOT_DIR / "step7_post.png").exists():
                info(f"화면 캡처: {SHOT_DIR / 'step7_post.png'}")
    st["step7"] = "done"; save_state(st)


def step8(ego, st):
    title(8, "PM2로 24시간 자동 운영 시작")
    if not shutil.which("pm2"):
        fail("pm2 명령이 없습니다. 5단계에서 설치 후 '새' cmd 창에서 --step 8 로 다시 실행하세요."); return
    eco = BASE / "ecosystem.config.js"
    if "여기에_" in eco.read_text(encoding="utf-8"):
        fail("ecosystem.config.js 에 아직 '여기에_…' 값이 남아 있습니다. 6단계를 먼저 진행하세요."); return
    if not (BASE / "rules.json").exists():
        warn("rules.json 이 없어 자동 답글은 동작하지 않습니다. (예약 게시·인사이트는 동작)")
    listed = run_cmd(["pm2", "jlist"], show=False).stdout
    if '"name":"ig-worker"' in listed.replace(" ", ""):
        r = run_cmd(["pm2", "restart", "ig-worker", "--update-env"])
    else:
        r = run_cmd(["pm2", "start", str(eco)])
    if r.returncode != 0:
        fail(r.stderr[-600:] or r.stdout[-600:]); return
    time.sleep(5)
    run_cmd(["pm2", "save"])
    lg = run_cmd(["pm2", "logs", "ig-worker", "--lines", "15", "--nostream"], show=False)
    print("\n".join("      " + l for l in (lg.stdout + lg.stderr).strip().splitlines()[-15:]))
    ok("워커 실행 완료. 상태: pm2 list / 로그: pm2 logs ig-worker")
    st["step8"] = "done"; save_state(st)


STEPS = {1: step1, 2: step2, 3: step3, 4: step4, 5: step5, 6: step6, 7: step7, 8: step8}


def summary(st):
    print("\n" + "-" * 64)
    names = {1: "계정 전환", 2: "Meta 앱", 3: "토큰", 4: "Supabase", 5: "PC 설치",
             6: "환경변수", 7: "테스트", 8: "상시 실행"}
    for n, nm in names.items():
        print(f"  {n}. {nm:<8} : {st.get(f'step{n}', '-')}")
    if IS_WIN:
        print("  ※ setx로 저장한 값은 '새로 연' cmd 창부터 적용됩니다.")


def main():
    ap = argparse.ArgumentParser(description="하나로AI 인스타그램 설치 도우미 (ego lite)")
    ap.add_argument("--step", type=int, choices=range(1, 9))
    ap.add_argument("--from", dest="start", type=int, choices=range(1, 9), default=1)
    ap.add_argument("--check-ego", action="store_true")
    a = ap.parse_args()

    if IS_WIN:
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:
            pass
    st = load_state()
    ego = Ego()
    print("하나로AI 인스타그램 자동 업로드 - 설치 도우미 (ego lite)")
    ego_ok = ego.detect()
    if a.check_ego:
        if ego_ok:
            res = ego.open("https://example.com", "Check ego browser connection", None, "check_ego")
            (fail if res.get("error") else ok)(res.get("error") or f"페이지 열기 성공: {res.get('title')}")
        return
    if not ego_ok and not ask_yes("ego lite 없이 계속할까요? (웹 단계는 주소만 안내)", default=False):
        return

    steps = [a.step] if a.step else list(range(a.start, 9))
    try:
        for n in steps:
            STEPS[n](ego, st)
    except KeyboardInterrupt:
        print("\n  중단했습니다. 다음에 --from 단계번호 로 이어서 실행하세요.")
    summary(st)


if __name__ == "__main__":
    main()
