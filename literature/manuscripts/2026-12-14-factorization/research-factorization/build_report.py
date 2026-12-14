"""Assemble a self-contained LaTeX report from the reviewed proof fragments."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
OUT = ROOT.parent / "output"
OUT.mkdir(exist_ok=True)

def expand(path: Path) -> str:
    text = path.read_text()
    return re.sub(r"\\input\{([^{}]+)\}",
                  lambda m: expand(ROOT / m.group(1)), text)

text = expand(ROOT / "report_main.tex")
text = text.replace(r"\usepackage{bookmark,xurl}",
                    r"\usepackage{bookmark,xurl}" + "\n" +
                    r"\providecommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}")
text = re.sub(r"(?m)^https://[^\n]+$",
              lambda m: r"\url{" + m.group(0).replace(r"\textasciitilde ", "~") + "}", text)
text = re.sub(r"\\href\{random-factor-transfer\.html\#analytic-provenance\}\{([^{}]+)\}",
              lambda m: r"\hyperref[sec:provenance]{" + m.group(1) + "}", text)
text = text.replace("Hexagon 2611.00135v2 (2026)", "Hexagon 2611.00135v3 (2026)")
text = text.replace("https://hexagonmath.org/2611.00135v2", "https://hexagonmath.org/2611.00135v3")
text = text.replace("p{.24\\textwidth}p{.39\\textwidth}p{.29\\textwidth}",
                    ">{\\raggedright\\arraybackslash}p{.24\\textwidth}"
                    ">{\\raggedright\\arraybackslash}p{.39\\textwidth}"
                    ">{\\raggedright\\arraybackslash}p{.29\\textwidth}")
target = OUT / "Whole_family_factorization_2026-12-14.tex"
target.write_text(text)
print(f"Assembled {len(text):,} characters in {target.name}")
