from pathlib import Path
class FileWriter:

    @staticmethod
    def write(content: str, output_path: str):

        output = Path(output_path)

        output.parent.mkdir(parents=True, exist_ok=True)

        output.write_text(content, encoding="utf-8")