import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.profiling.profiler import Profiler
from src.export.markdown import MarkdownExporter
from src.io.file_write import FileWriter

if len(sys.argv) != 2:
    print("Usage:")
    print("python scripts/profile.py <csv_path>")
    sys.exit(1)

csv_path = sys.argv[1]

print("Loading dataset...")

report = Profiler.profile_csv(csv_path)

markdown = MarkdownExporter.render(report)

output = f"docs/profiling/{Path(csv_path).stem}.md"

FileWriter.write(markdown, output)

print(f"✅ Profiling report saved to: {output}")