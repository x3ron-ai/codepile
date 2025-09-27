import argparse
import os
import sys

def collect_files(folder, extensions=None, exclude_dirs=None):
    files = []
    for root, dirs, filenames in os.walk(folder):
        if exclude_dirs:
            dirs[:] = [d for d in dirs if d not in exclude_dirs]

        for name in filenames:
            if not extensions or any(name.endswith(ext) for ext in extensions):
                files.append(os.path.join(root, name))
    return files

def dump_to_txt(files, output=None):
    if output:
        out = open(output, "w", encoding="utf-8")
    else:
        out = sys.stdout

    with out:
        for f in files:
            out.write(f"\n===== FILE: {f} =====\n\n")
            try:
                with open(f, "r", encoding="utf-8") as codefile:
                    out.write(codefile.read())
            except Exception as e:
                out.write(f"\n[Can't read {f}: {e}]\n")

def main():
    parser = argparse.ArgumentParser(description="Collect all code into a single .txt file")
    parser.add_argument("folder", help="Folder containing the code")
    parser.add_argument("-o", "--output", help="Output .txt file (if not specified, output to console)")
    parser.add_argument("-e", "--ext", nargs="*", help="Which extensions to include (e.g., .py .js .go)")
    parser.add_argument("--exclude", nargs="*", help="Which folders to ignore (e.g., node_modules .git __pycache__)")

    args = parser.parse_args()

    files = collect_files(args.folder, args.ext, args.exclude)
    dump_to_txt(files, args.output)

    if args.output:
        print(f"Collected {len(files)} files. Result: {args.output}")
if __name__ == "__main__":
    main()

