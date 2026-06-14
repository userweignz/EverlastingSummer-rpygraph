
import re
from pathlib import Path
from collections import defaultdict

class RenPyGraphBuilder:
    def __init__(self):
        self.graph = defaultdict(set)
        self.labels = set()

    def parse_file(self, filepath):
        current_label = None

        with open(filepath, "r", encoding="utf-8") as f:
            lines = f.readlines()

        for line in lines:
            stripped = line.strip()

            # label start:
            m = re.match(r"label\s+([a-zA-Z0-9_]+)\s*:", stripped)
            if m:
                current_label = m.group(1)
                self.labels.add(current_label)
                continue

            if current_label is None:
                continue

            # jump destination
            m = re.match(r"jump\s+([a-zA-Z0-9_]+)", stripped)
            if m:
                self.graph[current_label].add(m.group(1))
                continue

            # call destination
            m = re.match(r"call\s+([a-zA-Z0-9_]+)", stripped)
            if m:
                self.graph[current_label].add(m.group(1))
                continue

    def parse_directory(self, root):
        for file in Path(root).rglob("*.rpy"):
            try:
                self.parse_file(file)
            except Exception as e:
                print(f"Ошибка в {file}: {e}")

    def export_dot(self, filename="dialog_graph.dot"):
        with open(filename, "w", encoding="utf-8") as f:
            f.write("digraph RenPy {\n")
            f.write("    rankdir=LR;\n")

            for label in self.labels:
                f.write(f'    "{label}";\n')

            for source, targets in self.graph.items():
                for target in targets:
                    f.write(f'    "{source}" -> "{target}";\n')

            f.write("}\n")

        print(f"Сохранено: {filename}")


if __name__ == "__main__":
    game_folder = "scrs"

    builder = RenPyGraphBuilder()
    builder.parse_directory(game_folder)
    builder.export_dot()

