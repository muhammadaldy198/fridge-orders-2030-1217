import os, subprocess, tempfile
from main import LINE

def test_line():
    assert "\n" not in LINE
    assert 40 <= len(LINE) <= 200, len(LINE)
    assert LINE.startswith("By 2030")
    assert LINE.endswith("what there is to eat.")
    with tempfile.TemporaryDirectory() as d:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=d)
        subprocess.run(["python3", "main.py"], check=True, env=env,
                       cwd=os.path.dirname(os.path.abspath(__file__)))
        got = open(os.path.join(d, "entry.txt"), encoding="utf-8").read()
        assert got == LINE + "\n"

if __name__ == "__main__":
    test_line()
    print("chars", len(LINE))
    print("all checks pass")
