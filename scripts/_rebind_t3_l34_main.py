# -*- coding: utf-8 -*-
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent


def rebind(n: int) -> None:
    p = SCRIPTS / f"build_t3_l{n}_study_pack.py"
    t = p.read_text(encoding="utf-8")
    marker = "# REBIND_RUNTIME_MAIN"
    if marker in t:
        print(f"L{n} already rebound")
        return
    rt = f"_fill_t3_l{n}_runtime"
    t += (
        f"\n\n{marker}\n"
        f"def main() -> None:  # noqa: F811\n"
        f"    from {rt} import main as _runtime_main\n"
        f"    _runtime_main()\n"
    )
    p.write_text(t, encoding="utf-8")
    print(f"rebound main for L{n}")


if __name__ == "__main__":
    rebind(3)
    rebind(4)
