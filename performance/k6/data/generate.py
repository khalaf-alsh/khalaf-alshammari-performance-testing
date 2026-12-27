"""Write disposable sample identities locally. No production accounts required."""
import json
from pathlib import Path
rows = [dict(username=f"student{i:02}", password=f"demo-only-{i:02}") for i in range(50)]
Path(__file__).with_name("users.json").write_text(json.dumps(rows, indent=2))
