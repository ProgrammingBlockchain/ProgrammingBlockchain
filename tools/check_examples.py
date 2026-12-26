"""Compile and run the book's C# lessons directly from their Markdown."""
import re
import subprocess
import tempfile
from pathlib import Path

from book import contents, read

CSHARP = re.compile(r"^```(?:cs|csharp)[ \t]*\n(.*?)^```[ \t]*$", re.M | re.S)
HISTORICAL = {"key_generation/stealth_address.md"}


def run_examples(folder):
    def dotnet(*args):
        return subprocess.run(["dotnet", *args], cwd=folder, check=True,
                              stdout=subprocess.PIPE, text=True).stdout

    # Use the same SDK target and NuGet version readers see in Project setup.
    setup = read("introduction/project_setup.md")
    version = re.search(r"dotnet package add NBitcoin --version ([\d.]+)", setup)[1]
    dotnet("new", "console", "-n", "BitcoinLab", "-o", ".", "-f", "net10.0", "--no-restore")
    dotnet("package", "add", "NBitcoin", "--version", version)
    count = 0
    assertions = 0
    for _, page in contents():
        blocks = CSHARP.findall(read(page))
        if not blocks or page in HISTORICAL:
            continue
        print(f"Running {page}", flush=True)
        source = "\n".join(blocks)
        (folder / "Program.cs").write_text(source, encoding="utf-8")
        output = dotnet("run", "--no-restore", "-p:TreatWarningsAsErrors=true").splitlines()

        # Compare deterministic results, ignoring random keys and transaction dumps.
        value = r"(?:True|False|[0-9]+)"
        expected = re.findall(r"Console\.WriteLine\(.*\); // (" + value + r")$", source, re.M)
        results = [line for line in output if re.fullmatch(value, line)]
        if results != expected:
            raise ValueError(f"{page}: expected {expected}, got {results}")
        if page == "introduction/project_setup.md" and not output[0].startswith("bcrt1q"):
            raise ValueError("Expected a native SegWit regtest address")
        count += 1
        assertions += len(expected)
    print(f"Passed {count} lessons and {assertions} output checks with NBitcoin {version}.")


if __name__ == "__main__":
    try:
        with tempfile.TemporaryDirectory() as folder:
            run_examples(Path(folder))
    except subprocess.CalledProcessError as error:
        print(error.stdout)
        raise SystemExit(error.returncode)
