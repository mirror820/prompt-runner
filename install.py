"""Install the bundled skill and enable its default in new Codex sessions."""
import argparse
import os
import tempfile
from pathlib import Path

source = Path(__file__).resolve().parent
home = Path(os.environ.get("CODEX_HOME") or "~/.codex").expanduser().resolve()
target = home / "skills" / "prompt-runner"
start = "<!-- prompt-runner:begin -->"
end = "<!-- prompt-runner:end -->"
rule = """## Prompt Runner
新对话处理自然语言任务时默认使用 $prompt-runner，首次处理适用任务时读取对应 SKILL.md。默认模式 1 自动执行，跳过首次菜单。闲聊、简单问答和明确的小任务直接回答。用户明确选择、停用或要求预览时优先遵循，切换模式只影响本对话。用户说“切换模式”时列出 1 自动执行、2 展示并执行、3 仅生成提示词，等待选择。保留原有授权边界和项目规则。"""
block = ("\n\n" + start + "\n" + rule + "\n" + end + "\n").encode()


def refuse_links(path):
    for item in (path, *path.parents):
        if item == home:
            break
        try:
            info = item.lstat()
        except FileNotFoundError:
            continue
        if item.is_symlink() or getattr(info, "st_file_attributes", 0) & 0x400:
            raise SystemExit(f"Linked path, inspect manually: {item}")


def read(path):
    refuse_links(path)
    return path.read_bytes() if path.exists() else None


def update(path, before, after):
    path.parent.mkdir(parents=True, exist_ok=True)
    if before is None:
        with path.open("xb") as out:
            out.write(after)
        return
    with tempfile.NamedTemporaryFile(dir=home, prefix="prompt-runner-", suffix=".bak",
                                     delete=False) as backup:
        backup.write(before)
    print("Backup:", backup.name)
    with tempfile.NamedTemporaryFile(dir=home, delete=False) as tmp:
        tmp.write(after)
    temp = Path(tmp.name)
    try:
        if read(path) != before:
            raise SystemExit("Instructions changed. Retry after reviewing them.")
        if os.name == "nt":
            import ctypes
            if not ctypes.windll.kernel32.ReplaceFileW(str(path), str(temp), None, 0, None, None):
                raise ctypes.WinError()
        else:
            temp.chmod(path.stat().st_mode & 0o777)
            os.replace(temp, path)
    finally:
        temp.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--disable", action="store_true", help="Remove only the managed default")
    args = parser.parse_args()
    override = home / "AGENTS.override.md"
    normal = home / "AGENTS.md"
    files = {p: read(p) for p in [override, normal]}
    active = override if (files[override] or b"").strip() else normal
    marked = [p for p, data in files.items() if start.encode() in (data or b"")]
    if len(marked) > 1 or (marked and not args.disable and active not in marked):
        raise SystemExit("Multiple or inactive defaults. Review both instruction files.")
    path = marked[0] if marked else active
    old = files[path] or b""
    text = old.decode("utf-8-sig")
    if "\0" in text:
        raise SystemExit("Expected UTF-8 instructions.")
    managed = block.replace(b"\n", b"\r\n") if b"\r\n" in old else block
    if block in old:
        managed = block
    if start in text or end in text:
        if old.count(managed) != 1 or text.count(start) != 1 or text.count(end) != 1:
            raise SystemExit("Managed block edited. Review it manually.")
    if args.disable:
        if managed in old:
            update(path, old, old.replace(managed, b"", 1))
            print("Removed managed default from", path)
        else:
            print("No managed default found.")
        return
    if "prompt-runner" in text.lower() and managed not in old:
        raise SystemExit("Existing custom prompt-runner rule. Review it first.")
    pending = {}
    for name in ["SKILL.md", "agents/openai.yaml", "LICENSE"]:
        data = (source / name).read_bytes()
        dest = target / name
        current = read(dest)
        if current is None:
            pending[dest] = data
        elif current.replace(b"\r\n", b"\n") != data.replace(b"\r\n", b"\n"):
            raise SystemExit(f"Existing file differs, preserved: {dest}")
    for dest, data in pending.items():
        update(dest, None, data)
    if managed not in old:
        update(path, files[path], old + managed)
    print("Default enabled for new Codex sessions:", path)


if __name__ == "__main__":
    main()
