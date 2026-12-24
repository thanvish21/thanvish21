import re
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

for target in sorted(set(re.findall(r'\]\(([^)]+)\)', Path("README.md").read_text()))):
    if target.startswith("https://"):
        subprocess.run(["curl", "-fsSL", "--retry", "2", "--max-time", "20",
                        "-o", "/dev/null", target], check=True)
    else:
        ET.parse(target)
