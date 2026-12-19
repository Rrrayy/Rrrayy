from pathlib import Path  # Resolve profile assets.
import re  # Limit changes to marked sections.
page=Path("README.md")  # Profile entry point.
body=page.read_text(encoding="utf-8")  # Preserve Unicode.
extras=[]  # Keep optional panels collapsed.
for name,title in [("habits","编程时段"),("city","年度贡献城市")]:  # Check each output independently.
	path=Path(f"assets/{name}.svg")  # Local image.
	if path.exists() and path.stat().st_size:  # Skip missing images.
		extras.append(f'<details><summary>{title}</summary>\n\n![{title}]({path.as_posix()})\n\n</details>')  # Add a panel.
def replace_block(key,content):  # Match managed content only.
	return re.sub(f"<!-- {key}:start -->.*?<!-- {key}:end -->",f"<!-- {key}:start -->\n{content}\n<!-- {key}:end -->",body,flags=re.S)  # Keep markers.
body=replace_block("extras","\n\n".join(extras))  # Refresh analytics.
if Path("assets/demos/parser.gif").is_file():  # Show the recorded tour once available.
	body=replace_block("demo","![解析器目录与说明](assets/demos/parser.gif)")  # Link recording.
page.write_text(body,encoding="utf-8")  # Save profile.
