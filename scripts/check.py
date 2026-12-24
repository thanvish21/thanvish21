import re
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

readme = Path("README.md").read_text()
targets = re.findall(r'\]\(([^)]+)\)', readme)
targets.extend(re.findall(r'(?:src|href)="([^"]+)"', readme))
for target in sorted(set(targets)):
    if target.startswith("https://"):
        subprocess.run(["curl", "-fsSL", "--retry", "2", "--max-time", "20",
                        "-o", "/dev/null", target], check=True)
    else:
        ET.parse(target)
