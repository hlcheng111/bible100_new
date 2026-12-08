from pathlib import Path
t = Path("languages/index_cn.html").read_text(encoding="utf-8")
print("open", t.count("<details"))
print("close", t.count("</details>"))
print("steps", 'data-zone="steps"' in t)
print("l1", t.count("sb-mat-l1"))
