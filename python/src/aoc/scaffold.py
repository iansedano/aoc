from importlib import resources
from pathlib import Path

from jinja2 import Environment, FileSystemLoader

AOC_DIR = Path(str(resources.files("aoc")))
TEMPLATE_DIR = AOC_DIR / "templates"

FILES_TO_GENERATE = {
    "__init__.py.j2": "y_{{ year }}/d_{{ day_padded }}/__init__.py",
    "solution.py.j2": "y_{{ year }}/d_{{ day_padded }}/solution.py",
    "examples.py.j2": "y_{{ year }}/d_{{ day_padded }}/examples.py",
}


def scaffold(day: int, year: int):
    env = Environment(loader=FileSystemLoader(TEMPLATE_DIR))

    context = {
        "day": str(day),
        "day_padded": f"{day:02d}",
        "year": str(year),
    }

    print(f"🎄 Scaffolding Day {context['day_padded']}, {year}...")

    for template_name, output_pattern in FILES_TO_GENERATE.items():
        output_rel_path = env.from_string(output_pattern).render(**context)
        output_path = AOC_DIR / output_rel_path

        if output_path.exists():
            print(f"  ⚠️  Skipped: {output_rel_path} (exists)")
            continue

        output_path.parent.mkdir(parents=True, exist_ok=True)

        try:
            content = env.get_template(template_name).render(**context)
            output_path.write_text(content, encoding="utf-8")
            print(f"  ✅ Created: {output_rel_path}")
        except Exception as e:
            print(f"  ❌ Error: {e}")
