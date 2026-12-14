"""Render Excalidraw JSON to PNG using Playwright + headless Chromium.

Usage:
    cd Skills/excalidraw-diagram-skill/references
    uv run python render_excalidraw.py <path-to-file.excalidraw> [--output path.png] [--scale 2] [--width 1920]

First-time setup:
    cd Skills/excalidraw-diagram-skill/references
    uv sync
    uv run playwright install chromium
"""

from __future__ import annotations

import argparse
import json
import sys
import tempfile
from pathlib import Path


def _profile_dir() -> Path:
    """Chromium 持久化 profile 目录（用于缓存 esm.sh 上的 excalidraw 模块图）。"""
    here = Path(__file__).resolve()
    for parent in here.parents:
        if (parent / "资料库" / "中间文件").is_dir():
            return parent / "资料库" / "中间文件" / "缓存" / "playwright-profile"
    return Path(tempfile.gettempdir()) / "excalidraw-chrome-profile"


def validate_excalidraw(data: dict) -> list[str]:
    """Validate Excalidraw JSON structure. Returns list of errors (empty = valid)."""
    errors: list[str] = []

    if data.get("type") != "excalidraw":
        errors.append(f"Expected type 'excalidraw', got '{data.get('type')}'")

    if "elements" not in data:
        errors.append("Missing 'elements' array")
    elif not isinstance(data["elements"], list):
        errors.append("'elements' must be an array")
    elif len(data["elements"]) == 0:
        errors.append("'elements' array is empty — nothing to render")

    return errors


def compute_bounding_box(elements: list[dict]) -> tuple[float, float, float, float]:
    """Compute bounding box (min_x, min_y, max_x, max_y) across all elements."""
    min_x = float("inf")
    min_y = float("inf")
    max_x = float("-inf")
    max_y = float("-inf")

    for el in elements:
        # Caller already filters deleted elements before passing to this function
        x = el.get("x", 0)
        y = el.get("y", 0)
        w = el.get("width", 0)
        h = el.get("height", 0)

        # For arrows/lines, points array defines the shape relative to x,y
        if el.get("type") in ("arrow", "line") and "points" in el:
            for px, py in el["points"]:
                min_x = min(min_x, x + px)
                min_y = min(min_y, y + py)
                max_x = max(max_x, x + px)
                max_y = max(max_y, y + py)
        else:
            min_x = min(min_x, x)
            min_y = min(min_y, y)
            max_x = max(max_x, x + abs(w))
            max_y = max(max_y, y + abs(h))

    if min_x == float("inf"):
        return (0, 0, 800, 600)

    return (min_x, min_y, max_x, max_y)


def render(
    excalidraw_path: Path,
    output_path: Path | None = None,
    scale: int = 2,
    max_width: int = 1920,
) -> Path:
    """Render an .excalidraw file to PNG. Returns the output PNG path."""
    # Import playwright here so validation errors show before import errors
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("ERROR: playwright not installed.", file=sys.stderr)
        print("Run: cd .claude/skills/Excalidraw图表/references && uv sync && uv run playwright install chromium", file=sys.stderr)
        sys.exit(1)

    # Read and validate
    raw = excalidraw_path.read_text(encoding="utf-8")
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as e:
        print(f"ERROR: Invalid JSON in {excalidraw_path}: {e}", file=sys.stderr)
        sys.exit(1)

    errors = validate_excalidraw(data)
    if errors:
        print(f"ERROR: Invalid Excalidraw file:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        sys.exit(1)

    # Compute viewport size from element bounding box
    elements = [e for e in data["elements"] if not e.get("isDeleted")]
    min_x, min_y, max_x, max_y = compute_bounding_box(elements)
    padding = 80
    diagram_w = max_x - min_x + padding * 2
    diagram_h = max_y - min_y + padding * 2

    # Cap viewport width, let height be natural
    vp_width = min(int(diagram_w), max_width)
    vp_height = max(int(diagram_h), 600)

    # Output path
    if output_path is None:
        output_path = excalidraw_path.with_suffix(".png")

    # Template path (same directory as this script)
    template_path = Path(__file__).parent / "render_template.html"
    if not template_path.exists():
        print(f"ERROR: Template not found at {template_path}", file=sys.stderr)
        sys.exit(1)

    template_url = template_path.as_uri()

    def _fallback_chrome():
        """headless_shell 缺失时，回退到完整版 Chromium 的 chrome.exe。"""
        import glob
        import os
        base = os.path.expandvars(r"%LOCALAPPDATA%\ms-playwright")
        cands = sorted(glob.glob(os.path.join(base, "chromium-*", "chrome-win64", "chrome.exe")))
        return cands[-1] if cands else None

    with sync_playwright() as p:
        launch_kwargs = dict(
            user_data_dir=str(_profile_dir()),
            headless=True,
            args=["--no-proxy-server"],
            viewport={"width": vp_width, "height": vp_height},
            device_scale_factor=scale,
        )
        try:
            # ① --no-proxy-server：绕过 Windows 系统代理直连 esm.sh。
            #    本机系统代理（127.0.0.1:7897）对 esm.sh 直接失败（curl 经代理返回 000），
            #    直连反而 200；Chromium 默认继承系统代理 → 模块永远加载不下来。
            # ② 持久化 profile：@excalidraw 模块图有几十个子请求，每次冷启动都要重下，
            #    单页耗时常逼近 120s 上限；复用 profile 后命中 HTTP 缓存，逐页渲染快一个量级。
            ctx = p.chromium.launch_persistent_context(**launch_kwargs)
        except Exception as e:
            msg = str(e)
            # 同一 profile 目录不能被两个进程同时占用（ProcessSingleton 锁），
            # 这是并发渲染的常见冲突，与"浏览器没装"无关，别误报。
            if "ProcessSingleton" in msg or "SingletonLock" in msg:
                print("ERROR: Chromium profile 正被另一个进程占用——"
                      f"{_profile_dir()}\n       等其它渲染结束后重跑本脚本。", file=sys.stderr)
                sys.exit(1)
            if "Executable doesn't exist" in msg:
                # 新版 Playwright 默认用 chromium_headless_shell；该包缺失时
                # 回退到完整版 Chromium 直接启动（等价 headless）。
                chrome = _fallback_chrome()
                if chrome:
                    print(f"[提示] headless shell 缺失，回退完整 Chromium：{chrome}",
                          file=sys.stderr)
                    ctx = p.chromium.launch_persistent_context(
                        executable_path=chrome, **launch_kwargs)
                else:
                    print("ERROR: Chromium not installed for Playwright.", file=sys.stderr)
                    print("Run: cd .claude/skills/Excalidraw图表/references && "
                          "uv run python -m playwright install chromium", file=sys.stderr)
                    sys.exit(1)
            elif "browserType.launch" in msg:
                print("ERROR: Chromium not installed for Playwright.", file=sys.stderr)
                print("Run: cd .claude/skills/Excalidraw图表/references && "
                      "uv run python -m playwright install chromium", file=sys.stderr)
                sys.exit(1)
            else:
                raise

        page = ctx.new_page()

        try:
            # Load the template.
            # 模板要从境外 CDN（esm.sh）动态 import 数 MB 的 @excalidraw/excalidraw，
            # 本机出网链路偶发抖动（代理/TUN 瞬时不稳）会让这一句等到 120s 超时 →
            # 重试即可自愈，不必改代码。详见知识库 FAQ：26-Playwright页面等待字体测量超时。
            ready = False
            for attempt in range(1, 4):
                try:
                    page.goto(template_url)
                    page.wait_for_function("window.__moduleReady === true", timeout=120000)
                    ready = True
                    break
                except Exception as e:
                    print(f"[警告] 第 {attempt}/3 次加载模板模块超时：{type(e).__name__}: {e}",
                          file=sys.stderr)
                    # 先关掉卡住的旧页再开新页，避免累积 ~300MB/次。
                    # 崩溃过的页调 close() 本身会抛异常，不能让它盖掉原始超时错误。
                    try:
                        page.close()
                    except Exception:
                        pass
                    page = ctx.new_page()
            if not ready:
                print("ERROR: 连续 3 次都没能加载 excalidraw 模块——"
                      "检查能否访问 https://esm.sh （代理/网络）后重跑本脚本。", file=sys.stderr)
                sys.exit(1)

            # If module failed to load, report that error
            module_error = page.evaluate("window.__moduleError")
            if module_error:
                print(f"ERROR: Excalidraw module failed to load: {module_error}", file=sys.stderr)
                sys.exit(1)

            # Inject the diagram data and render
            # (page.evaluate awaits async functions, so __renderComplete is guaranteed true on return)
            json_str = json.dumps(data)
            result = page.evaluate(f"window.renderDiagram({json_str})")

            if not result or not result.get("success"):
                error_msg = result.get("error", "Unknown render error") if result else "renderDiagram returned null"
                print(f"ERROR: Render failed: {error_msg}", file=sys.stderr)
                sys.exit(1)

            # Screenshot the SVG element
            svg_el = page.query_selector("#root svg")
            if svg_el is None:
                print("ERROR: No SVG element found after render.", file=sys.stderr)
                sys.exit(1)

            svg_el.screenshot(path=str(output_path))
        finally:
            ctx.close()

    return output_path


def main() -> None:
    parser = argparse.ArgumentParser(description="Render Excalidraw JSON to PNG")
    parser.add_argument("input", type=Path, help="Path to .excalidraw JSON file")
    parser.add_argument("--output", "-o", type=Path, default=None, help="Output PNG path (default: same name with .png)")
    parser.add_argument("--scale", "-s", type=int, default=2, help="Device scale factor (default: 2)")
    parser.add_argument("--width", "-w", type=int, default=1920, help="Max viewport width (default: 1920)")
    args = parser.parse_args()

    if not args.input.exists():
        print(f"ERROR: File not found: {args.input}", file=sys.stderr)
        sys.exit(1)

    png_path = render(args.input, args.output, args.scale, args.width)
    print(str(png_path))


if __name__ == "__main__":
    main()
