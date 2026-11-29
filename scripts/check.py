#!/usr/bin/env python3
"""Repository checks using only the Python standard library.

Use Python 3.9+. Exit codes: 0 = performed and passed, 1 = failed,
2 = a requested check was unavailable (or invalid CLI arguments).
Doctor is diagnostic unless --strict requests an environment readiness check.
PASS never certifies a mathematical proof, novelty, or complete classification.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
import gzip
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from urllib.parse import unquote, urlsplit

from paper_references import STEMS, BIB_KEYS


ROOT = Path(__file__).resolve().parent.parent
MAIN = ROOT / "papers/nc-quadric-surface.tex"
TEX_PACKAGES = (
    "ltjsarticle.cls", "luatexja.sty", "amsmath.sty", "amssymb.sty", "amsthm.sty",
    "mathtools.sty", "geometry.sty", "booktabs.sty", "enumitem.sty", "needspace.sty", "hyperref.sty", "fix-cm.sty",
    "mathrsfs.sty", "tabularx.sty", "array.sty",
)
DISCLAIMER = "PASS covers only the stated checks; it does not certify proofs, novelty or complete H2 classification."


def selected_python() -> Path:
    # Preserve an existing repository environment, including a broken one:
    # reporting it as unavailable is safer than silently testing another Python.
    if (ROOT / ".venv").is_dir():
        return ROOT / ".venv/bin/python"
    return Path(os.environ.get("QUADRIC_PYTHON") or sys.executable)


def capture(command: list[str], *, timeout: int | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(command, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                          text=True, errors="replace", timeout=timeout, check=False)


def summary(name: str, failures: list[str], skipped: list[str]) -> int:
    for problem in failures:
        print(f"FAIL [{name}]: {problem}")
    for problem in skipped:
        print(f"SKIP [{name}]: {problem}")
    if failures:
        return 1
    if skipped:
        return 2
    print(f"PASS [{name}]")
    return 0


def python_dependencies(executable: Path | None = None) -> tuple[bool, str]:
    executable = executable if executable is not None else selected_python()
    if not executable.is_file():
        return False, f"Python executable missing: {executable}"
    pins = {}
    for line in (ROOT / "requirements.txt").read_text(encoding="utf-8").splitlines():
        line = line.split("#", 1)[0].strip()
        if not line:
            continue
        match = re.fullmatch(r"([A-Za-z0-9_.-]+)==([A-Za-z0-9.+-]+)", line)
        if not match:
            return False, f"unsupported requirement (expected an exact pin): {line}"
        pins[match.group(1)] = match.group(2)
    if not pins:
        return False, "requirements.txt contains no exact dependency pins"
    probe = (
        "import sys, importlib, importlib.metadata as metadata\n"
        "if sys.version_info < (3,9): raise RuntimeError('Python 3.9+ required')\n"
        "if sys.flags.optimize: raise RuntimeError('PYTHONOPTIMIZE must be unset: exact checks rely on assertions')\n"
        f"pins={pins!r}\n"
        "actual={name:metadata.version(name) for name in pins}\n"
        "if actual!=pins: raise RuntimeError('pinned requirements mismatch: '+repr(actual)+'; expected '+repr(pins))\n"
        "[importlib.import_module(name.replace('-', '_')) for name in pins]\n"
        "print('Python '+sys.version.split()[0]+'; '+', '.join(name+' '+version for name,version in actual.items()))"
    )
    try:
        result = capture([str(executable), "-c", probe], timeout=30)
    except (OSError, subprocess.TimeoutExpired) as exc:
        return False, f"Python dependency probe unavailable: {exc}"
    if result.returncode:
        detail = result.stdout.strip().splitlines()
        return False, detail[-1] if detail else "Python/SymPy dependency probe failed"
    return True, f"{executable}: {result.stdout.strip()}"


def missing_tex() -> list[str]:
    missing = [tool for tool in ("latexmk", "lualatex", "bibtex", "kpsewhich")
               if shutil.which(tool) is None]
    if "kpsewhich" not in missing:
        for package in TEX_PACKAGES:
            result = capture(["kpsewhich", package], timeout=30)
            if result.returncode or not result.stdout.strip():
                missing.append(package)
    return missing


def doctor(*, strict: bool = False) -> int:
    print(f"Repository: {ROOT}")
    print(f"Checker runtime: {sys.executable} ({sys.version.split()[0]})")
    ok, detail = python_dependencies()
    print(f"{'AVAILABLE' if ok else 'MISSING'} [math dependencies]: {detail}")
    missing = missing_tex()
    print("MISSING [build dependencies]: " + ", ".join(missing) if missing
          else "AVAILABLE [build dependencies]: commands and required TeX package files")
    missing_pdf = []
    for tool in ("pdfinfo", "pdftoppm"):
        print(f"{'AVAILABLE' if shutil.which(tool) else 'MISSING'} [PDF inspection]: {tool}")
        if shutil.which(tool) is None:
            missing_pdf.append(tool)
    if ok:
        optional = capture([str(selected_python()), "-c",
            "import importlib.metadata as m; "
            "installed={d.metadata['Name'].lower():d.version for d in m.distributions()}; "
            "print(', '.join(name+' '+installed.get(name, '(not installed)') for name in ('numpy','numba')))"],
            timeout=30)
        print("OPTIONAL [large tangent checks, not part of the registered suite]: "
              + optional.stdout.strip())
    if shutil.which("git"):
        head = capture(["git", "rev-parse", "HEAD"])
        branch = capture(["git", "branch", "--show-current"])
        if head.returncode == 0:
            print("Git HEAD: " + head.stdout.strip())
            print("Git branch: " + (branch.stdout.strip() or "(detached HEAD)"))
        else:
            print("UNCONFIRMED: Git commit/branch metadata is unavailable.")
    else:
        print("MISSING: git; repository tracking checks cannot run.")
    print("UNCONFIRMED: remote write authentication, remote main and research-hub access; no network probe was made.")
    print("UNCONFIRMED: mathematical proofs, formal verification, rendered PDF appearance and VS Code UI.")
    print("DIAGNOSTIC ONLY: dependencies are not validation results. Continue available proof/source work.")
    if strict:
        skipped = ([] if ok else [detail])
        if missing:
            skipped.append("build dependencies: " + ", ".join(missing))
        if missing_pdf:
            skipped.append("PDF inspection commands: " + ", ".join(missing_pdf))
        return summary("environment readiness", [], skipped)
    return 0


def tex_without_comments(text: str) -> str:
    return re.sub(r"(?<!\\)%[^\n]*", "", text)


def prose_without_code_or_math(text: str) -> str:
    lines = []
    fence = None
    for line in text.splitlines(keepends=True):
        match = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if fence:
            if match and match.group(1)[0] == fence[0] and len(match.group(1)) >= fence[1]:
                fence = None
            continue
        if match:
            fence = (match.group(1)[0], len(match.group(1)))
            continue
        lines.append(line)
    text = "".join(lines)
    text = re.sub(r"`+[^`\n]*`+", "", text)
    text = re.sub(r"\$\$.*?\$\$", "", text, flags=re.S)
    text = re.sub(r"\\\[.*?\\\]", "", text, flags=re.S)
    text = re.sub(r"\\\(.*?\\\)", "", text, flags=re.S)
    return re.sub(r"(?<!\\)\$(?:\\.|[^$])*?(?<!\\)\$", "", text)


def sources() -> int:
    failures: list[str] = []
    skipped: list[str] = []
    required = (
        "README.md", "AGENTS.md", "00_research_plan.md", "PUBLICATION_ROADMAP.md",
        "CLOUD_CODEX.md", "notes/research_notes.md",
        "notes/literature.md", "papers/nc-quadric-surface.tex",
        "papers/nc-quadric-surface-moduli.tex", "papers/nc-quadric-surface-avatar.tex",
        "papers/nc-quadric-surface-good-moduli.tex", "papers/nc-quadric-surface-spectral.tex",
        "papers/references.bib", "scripts/paper_references.py",
        "papers/quiver-avatar/as_helix_classification.tex", "papers/quiver-avatar/as10_mutation_classification.tex",
        "papers/quiver-avatar/cubic_obstruction_all_loci.tex",
        "papers/quiver-avatar/point_spectral_isogeny.tex",
        "papers/quiver-avatar/symmetric_morita_descent.tex",
        "papers/quiver-avatar/relative_serre_completion.tex",
        "papers/spectral/spectral_atkin_lehner.tex",
        "papers/spectral/spectral_relative_correspondence.tex",
        "papers/spectral/torsion_free_spectral_recognition.tex",
        "papers/spectral/spectral_boundary_models.tex",
        "computations/verify_symmetric_morita.py",
        "computations/verify_square_h2_open.py",
        "computations/verify_square_h2_semiinvariants.py",
        "computations/verify_cubic_adjugate_invariants.py",
        "computations/verify_cubic_inversion_global_maps.py",
        "computations/verify_spectral_atkin_lehner.py",
        "computations/verify_spectral_boundary_models.py",
        "computations/verify_as_avatar_euler.py",
        "computations/verify_avatar_cubic_obstruction.py",
        "computations/verify_avatar_boundary_pbw.py",
        "computations/verify_avatar_degenerate_rank.py",
        "computations/audit_avatar_rank_independent.py",
        "computations/verify_quadric.py", "computations/verify_pencil_tangent.py",
        "computations/verify_reducible_quadruples.py", "computations/verify_noncubic_antiserre_pivots.py",
        "requirements.txt", ".latexmkrc",
        ".vscode/settings.json", ".vscode/extensions.json", "scripts/bootstrap.sh", "scripts/check.py",
    )
    for name in required:
        if not (ROOT / name).is_file():
            failures.append(f"required file missing: {name}")

    labels: dict[str, list[str]] = defaultdict(list)
    references: list[tuple[str, str]] = []
    citations: list[tuple[str, str]] = []
    visited: set[Path] = set()

    def read_tex(path: Path) -> None:
        path = path.resolve()
        if path in visited or not path.is_file():
            return
        visited.add(path)
        display = str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else str(path)
        original = path.read_text(encoding="utf-8")
        for target in re.findall(r"^\s*%\s*!TeX\s+root\s*=\s*(.+)$", original, flags=re.M | re.I):
            root_target = (path.parent / target.strip()).resolve()
            if not root_target.is_file():
                failures.append(f"{display}: missing TeX root {target.strip()}")
            elif root_target != MAIN.resolve():
                failures.append(f"{display}: TeX root does not point to the selected manuscript: {target.strip()}")
        text = tex_without_comments(original)
        # Guard against pasting Markdown and Unicode maths into the reconstruction, moduli and spectral papers.
        # The latter can trigger "Missing $ inserted" at an unescaped underscore.
        if MAIN.stem in {STEMS[p] for p in ("C", "D", "E")}:
            for lineno, line in enumerate(text.splitlines(), 1):
                if re.search(r"\*\*[^*\n]+\*\*", line):
                    failures.append(f"{display}:{lineno}: Markdown bold in LaTeX; use \\textbf{{...}}")
                if re.search(r"[∈≠≤≥→←↔]|Σ₂|Pic⁰|χ\s*=", line):
                    failures.append(f"{display}:{lineno}: Unicode maths; use TeX math mode")
        for label in re.findall(r"\\label\{([^}]+)\}", text):
            labels[label].append(display)
        for refs in re.findall(r"\\(?:ref|eqref|pageref|autoref|cref|Cref)\{([^}]+)\}", text):
            references.extend((ref.strip(), display) for ref in refs.split(","))
        for keys in re.findall(r"\\[A-Za-z]*cite[A-Za-z]*\*?\s*(?:\[[^\]]*\]\s*)*\{([^}]+)\}", text):
            citations.extend((key.strip(), display) for key in keys.split(",") if key.strip() != "*")
        for targets in re.findall(r"\\bibliography\{([^}]+)\}", text):
            for target in targets.split(","):
                bib_input = MAIN.parent / target.strip()
                if not bib_input.suffix:
                    bib_input = bib_input.with_suffix(".bib")
                if not bib_input.is_file():
                    failures.append(f"{display}: missing bibliography input {target.strip()}")
        for target in re.findall(r"\\(?:input|include)\{([^}]+)\}", text):
            if "\\" in target or "#" in target:
                skipped.append(f"{display}: dynamic TeX input not resolved: {target}")
                continue
            # latexmk changes directory to papers/, including for nested inputs.
            included = MAIN.parent / target
            if not included.suffix:
                included = included.with_suffix(".tex")
            if not included.is_file():
                failures.append(f"{display}: missing input {target}")
            else:
                read_tex(included)

    read_tex(MAIN)
    for label, locations in labels.items():
        if len(locations) > 1:
            failures.append(f"duplicate label {label}: {', '.join(locations)}")
    for label, location in references:
        if label not in labels:
            failures.append(f"{location}: undefined label {label}")
    bibliography = ROOT / "papers/references.bib"
    if bibliography.is_file():
        keys = set(re.findall(r"@\w+\s*\{\s*([^,\s]+)\s*,", bibliography.read_text(encoding="utf-8")))
        for key, location in citations:
            if key not in keys:
                failures.append(f"{location}: undefined citation {key}")
    for name in (".vscode/settings.json", ".vscode/extensions.json"):
        path = ROOT / name
        if path.is_file():
            try:
                value = json.loads(path.read_text(encoding="utf-8"))
                if not isinstance(value, dict):
                    failures.append(f"{name}: expected a JSON object")
            except (ValueError, OSError) as exc:
                failures.append(f"{name}: invalid JSON ({exc})")

    markdown_files = sorted(ROOT.glob("*.md")) + sorted((ROOT / "notes").rglob("*.md"))
    for path in markdown_files:
        text = prose_without_code_or_math(path.read_text(encoding="utf-8"))
        for match in re.finditer(r"!?\[[^\]\n]*\]\(\s*(?:<([^>]+)>|([^\s)]+))(?:\s+[^)]*)?\)", text):
            target = match.group(1) or match.group(2)
            parts = urlsplit(target)
            if parts.scheme or parts.netloc or not parts.path:
                continue
            destination = path.parent / unquote(parts.path)
            if not destination.exists():
                failures.append(f"{path.relative_to(ROOT)}: missing local link target {target}")

    if shutil.which("git") is None:
        skipped.append("git unavailable: tracked PDFs/workflows and diff whitespace not checked")
    else:
        tracked = capture(["git", "ls-files", "-z"])
        if tracked.returncode:
            skipped.append("Git tracking metadata unavailable: tracked PDFs/workflows not checked")
        else:
            for name in tracked.stdout.split("\0"):
                if name.lower().endswith(".pdf") or name.startswith(".github/workflows/"):
                    failures.append(f"forbidden tracked generated file/workflow: {name}")
            whitespace = capture(["git", "diff", "--check"])
            if whitespace.returncode:
                failures.append("git diff --check: " + whitespace.stdout.strip())
            staged = capture(["git", "diff", "--cached", "--check"])
            if staged.returncode:
                failures.append("git diff --cached --check: " + staged.stdout.strip())
    print(f"Source scope: {len(visited)} manuscript files, {len(labels)} labels, {len(citations)} citation uses; "
          f"{len(markdown_files)} Markdown files. Web URLs and VS Code UI were not tested.")
    return summary("sources", failures, skipped)


def registered_math_checks() -> tuple[str, ...]:
    return ("verify_quadric.py", "verify_pencil_tangent.py", "verify_reducible_quadruples.py", "verify_five_window_terminal.py", "verify_stack_symmetries.py", "verify_noncubic_antiserre_pivots.py",
               "verify_noncubic_polarization_coordinates.py",
               "verify_quiver_avatar_charts.py", "verify_quadric_first_order_roots.py",
               "verify_noncubic_gale_root.py", "verify_noncubic_central_hull.py",
               "verify_lagrangian_recognition.py", "verify_clifford_pbw.py",
               "verify_ou_fourfold.py", "verify_ou_spectral_halving.py",
               "verify_ou_hodge_ruling.py", "verify_ou_quintuple_inertia.py",
               "verify_ou_special_reflection.py", "verify_ou_cm_automorphisms.py",
               "verify_cubic_geometric_adjugate.py",
               "verify_avatar_pointed_dictionary.py",
               "verify_noncubic_pointed_end.py",
               "verify_symmetric_morita.py",
               "verify_square_h2_open.py",
               "verify_relative_as_avatar_boundaries.py",
               "verify_square_h2_semiinvariants.py",
               "verify_global_h2_pencil_invariants.py",
               "verify_global_h2_ruling_discriminant.py",
               "verify_q12_mass_shear.py",
               "verify_q12_diagonal_euler.py",
               "verify_q12_bimodule_diagonal.py",
               "verify_cubic_adjugate_invariants.py",
               "verify_cubic_inversion_global_maps.py",
               "verify_spectral_atkin_lehner.py",
               "verify_spectral_boundary_models.py",
               "verify_noncubic_root_descent.py",
               "verify_avatar_morita_weights.py",
               "verify_half_period_fourfold.py",
               "verify_half_period_monodromy.py",
               "verify_ou_half_common_incidence.py",
               "verify_rootpair_resolvent_spectral.py",
               "verify_as_avatar_euler.py", "verify_avatar_cubic_obstruction.py", "verify_nodal_exceptional_parity.py",
               "verify_avatar_boundary_pbw.py", "verify_avatar_degenerate_rank.py", "audit_avatar_rank_independent.py", "verify_noncubic_boundary.py")


def math_checks(only: list[str] | None = None) -> int:
    scripts = tuple(dict.fromkeys(only)) if only else registered_math_checks()
    ok, detail = python_dependencies()
    if not ok:
        return summary("math", [], [detail])
    failures = []
    scope = "selected subset" if only else "registered default suite"
    print(f"Running {len(scripts)} exact finite checks ({scope}) with {detail}", flush=True)
    for name in scripts:
        script = ROOT / "computations" / name
        if not script.is_file():
            failures.append(f"computations/{name} is missing")
            continue
        result = subprocess.run([str(selected_python()), str(script)], cwd=ROOT, check=False)
        if result.returncode:
            failures.append(f"{name} exited {result.returncode}")
    return summary("math", failures, [])


def classify_build_log(text: str) -> tuple[list[str], list[str]]:
    """Keep one exact, observed kernel/nameref compatibility notice visible.

    Other warnings, bad boxes, missing glyphs and unresolved references still fail.
    This does not infer the mathematical or visual quality of a document.
    """
    lines = text.splitlines()
    known = set()
    notices = []
    for index in range(len(lines) - 3):
        block = [" ".join(line.split()) for line in lines[index:index+4]]
        if (block[0] == r"Package nameref Warning: The definition of \label has changed!"
                and block[1] == "(nameref) Check your packages!"
                and block[2] == "(nameref) Replacing it with the kernel definition on input line"
                and re.fullmatch(r"[0-9]+\.", block[3])):
            known.add(index)
            notices.append(block[0] + " (confirmed kernel replacement in the following log lines)")
    failures = [line.strip() for index, line in enumerate(lines)
                if index not in known and re.search(
                    r"Warning|Undefined control sequence|Missing character:|"
                    r"(?:Over|Under)full \\[hv]box|undefined (?:references|citations)", line)]
    return failures, notices


def build() -> int:
    missing = missing_tex()
    if missing:
        return summary("build", [], ["missing dependencies: " + ", ".join(missing)])
    result = capture(["latexmk", "-norc", "-r", str(ROOT / ".latexmkrc"), str(MAIN)])
    if result.returncode:
        print("\n".join(result.stdout.splitlines()[-35:]))
        return summary("build", [f"latexmk exited {result.returncode}"], [])
    failures = []
    pdf = ROOT / "build" / f"{MAIN.stem}.pdf"
    sync = ROOT / "build" / f"{MAIN.stem}.synctex.gz"
    log = ROOT / "build" / f"{MAIN.stem}.log"
    if not pdf.is_file() or pdf.stat().st_size == 0:
        failures.append("expected PDF missing or empty")
    else:
        with pdf.open("rb") as handle:
            if handle.read(5) != b"%PDF-":
                failures.append("PDF header is invalid")
    if not sync.is_file():
        failures.append("expected SyncTeX file missing")
    else:
        try:
            with gzip.open(sync, "rb") as handle:
                if not handle.readline().startswith(b"SyncTeX Version:"):
                    failures.append("SyncTeX header is invalid")
        except (OSError, EOFError) as exc:
            failures.append(f"SyncTeX gzip unreadable: {exc}")
    if not log.is_file():
        failures.append("final LaTeX log missing")
    else:
        problems, notices = classify_build_log(log.read_text(encoding="utf-8", errors="replace"))
        for notice in notices:
            print("WARN [build]: " + notice)
        failures.extend("final log: " + problem for problem in problems)
    print("latexmk completed; up-to-date outputs may have been reused. "
          "PDF/SyncTeX presence and final log checked; rendered pages and VS Code UI were not inspected.")
    return summary("build", failures, [])



def cross_paper_labels() -> int:
    """Audit named A/B/C/D/E cross-paper citations without needing .aux files."""
    failures: list[str] = []
    roots = {BIB_KEYS[p]: ROOT / "papers" / (stem + ".tex")
             for p, stem in STEMS.items()}
    sources_by_key: dict[str, dict[Path, str]] = {}
    labels_by_key: dict[str, set[str]] = {}

    for key, main in roots.items():
        sources: dict[Path, str] = {}

        def visit(path: Path) -> None:
            path = path.resolve()
            if path in sources:
                return
            if not path.is_file():
                failures.append(f"{key}: missing input {path}")
                return
            text = tex_without_comments(path.read_text(encoding="utf-8"))
            sources[path] = text
            for target in re.findall(r"\\(?:input|include)\{([^}]+)\}", text):
                if "\\" in target or "#" in target:
                    failures.append(f"{key}: dynamic input cannot be audited: {target}")
                    continue
                child = main.parent / target
                if not child.suffix:
                    child = child.with_suffix(".tex")
                visit(child)

        visit(main)
        sources_by_key[key] = sources
        labels_by_key[key] = {
            label
            for text in sources.values()
            for label in re.findall(r"\\label\{([^}]+)\}", text)
        }

    # Every proof fragment has a single manuscript owner; helper macros may be shared.
    owners: dict[Path, list[str]] = defaultdict(list)
    label_owners: dict[str, list[str]] = defaultdict(list)
    for key, sources in sources_by_key.items():
        for path in sources:
            if path.parent != ROOT / "papers/shared":
                owners[path].append(key)
        for label in labels_by_key[key]:
            label_owners[label].append(key)
    for path, keys in owners.items():
        if len(keys) > 1:
            failures.append(f"{path.relative_to(ROOT)}: included by multiple manuscripts: {keys}")
    for path in (ROOT / "papers").rglob("*.tex"):
        if path.parent == ROOT / "papers/shared":
            continue
        if path.resolve() not in owners:
            failures.append(f"{path.relative_to(ROOT)}: orphan manuscript fragment")
    for label, keys in label_owners.items():
        if len(keys) > 1:
            failures.append(f"label {label} has multiple manuscript owners: {keys}")

    keys_by_paper = BIB_KEYS
    paper_ref = re.compile(r"\\PaperRef\s*\{([^{}]*)\}\s*\{([^{}]*)\}")
    cite_with_locator = re.compile(r"\\cite\s*\[([^\]]*)\]\s*\{([^{}]*)\}")
    count = 0
    unique = set()
    for origin, sources in sources_by_key.items():
        for path, text in sources.items():
            display = path.relative_to(ROOT)
            for paper, label in paper_ref.findall(text):
                key = keys_by_paper.get(paper)
                if key is None:
                    failures.append(f"{display}: unknown target paper {paper} for {label}")
                elif key == origin:
                    failures.append(f"{display}: self-citation for {label}")
                elif label not in labels_by_key[key]:
                    failures.append(f"{display}: cited label {label} absent in {paper}")
                unique.add((paper, label))
                count += 1
            for locator, cited_keys in cite_with_locator.findall(text):
                keys = {k.strip() for k in cited_keys.split(",")}
                for paper, label in paper_ref.findall(locator):
                    if keys_by_paper.get(paper) not in keys:
                        failures.append(f"{display}: reference to {paper}/{label} cites {cited_keys}")
                if keys.intersection(roots):
                    for label in re.findall(r"\\texttt\{([^}]+)\}", locator):
                        failures.append(f"{display}: use a numbered PaperRef for {label}")

    print("Cross-paper scope: " +
          ", ".join(f"{paper}={len(sources_by_key[key])} TeX files"
                    for paper, key in BIB_KEYS.items()) +
          f"; {count} explicit named cross-paper references to {len(unique)} distinct targets.")
    return summary("cross-paper labels", failures, [])


def papers() -> int:
    """Check the five manuscript source graphs separately, without compiling them."""
    global MAIN
    original = MAIN
    results: list[int] = []
    try:
        for manuscript in (stem + ".tex" for stem in STEMS.values()):
            MAIN = ROOT / "papers" / manuscript
            print(f"\nSOURCE AUDIT: {MAIN.relative_to(ROOT)}", flush=True)
            results.append(sources())
    finally:
        MAIN = original
    results.append(cross_paper_labels())
    return 1 if 1 in results else 2 if 2 in results else 0


def main() -> int:
    global MAIN
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("doctor", "sources", "papers", "math", "build", "all"))
    parser.add_argument("--manuscript", default="papers/nc-quadric-surface.tex",
                        help="main TeX file directly under papers/ (default: primary manuscript)")
    parser.add_argument("--strict", action="store_true",
                        help="doctor only: exit 2 if pinned Python, TeX or PDF tools are unavailable")
    parser.add_argument("--only", action="append", metavar="SCRIPT",
                        help="math/all: select a registered script (with or without .py); repeat for a subset")
    args = parser.parse_args()
    if args.strict and args.command != "doctor":
        parser.error("--strict is only supported by doctor")
    if args.only and args.command not in ("math", "all"):
        parser.error("--only is only supported by math or all")
    if args.only:
        args.only = [name if name.endswith(".py") else name + ".py" for name in args.only]
        unknown = sorted(set(args.only) - set(registered_math_checks()))
        if unknown:
            parser.error("unknown registered math check: " + ", ".join(unknown))
    selected = (ROOT / args.manuscript).resolve()
    if selected.parent != (ROOT / "papers").resolve() or selected.suffix != ".tex" or not selected.is_file():
        parser.error("--manuscript must name an existing main .tex file directly under papers/")
    MAIN = selected
    commands = {"doctor": lambda: doctor(strict=args.strict), "sources": sources,
                "papers": papers, "math": lambda: math_checks(args.only), "build": build}
    results = []
    names = ("sources", "math", "build") if args.command == "all" else (args.command,)
    for name in names:
        try:
            code = commands[name]()
        except (OSError, ValueError, subprocess.SubprocessError) as exc:
            code = summary(name, [f"check could not complete: {exc}"], [])
        results.append(code)
    if args.command != "doctor":
        print(DISCLAIMER)
    return 1 if 1 in results else 2 if 2 in results else 0


if __name__ == "__main__":
    raise SystemExit(main())
