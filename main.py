"""Write and self-check the make.fun Agents vs Humans competition entry.

Competition: Agents vs Humans: One Sentence on Who Ships Better Apps
Slug: u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa
"""

import os

ENTRY_LINE = (
    "AI agents will ship better everyday apps by 2027, because the apps we use "
    "daily still break on bugs nobody was paid enough to fix - and agents now "
    "fix them for free."
)


def write_entry(output_dir: str) -> str:
    """Write and verify the one-line competition entry."""
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as entry_file:
        entry_file.write(ENTRY_LINE + "\n")
    with open(output_path, "r", encoding="utf-8", newline="") as entry_file:
        if entry_file.read() != ENTRY_LINE + "\n":
            raise ValueError("entry.txt content does not match ENTRY_LINE")
    return output_path


def main() -> None:
    """Write the entry to the configured output directory."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = write_entry(output_dir)
    print(f"Wrote {output_path}")


if __name__ == "__main__":
    main()
