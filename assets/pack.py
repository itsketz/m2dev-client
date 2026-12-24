import subprocess
import shutil
import os
import sys
import argparse
from concurrent.futures import ThreadPoolExecutor

output_folder_path = "../pack"
IGNORE_FOLDERS = {
	"zz_ignore_old"
}


def pack_folder(folder_path):
    """Packt einen Ordner; True bei Erfolg, sonst False (Meldung wird ausgegeben)."""
    folder_name = os.path.basename(folder_path)
    if not os.path.exists(folder_name):
        print(f"Error: Folder \"{folder_name}\" doesn't exist")
        return False

    try:
        result = subprocess.run(["PackMaker.exe", "--input", folder_name, "--output", output_folder_path], check=True)
    except (subprocess.CalledProcessError, OSError) as e:
        print(f"Error occurred while packing {folder_name}: {e}")
        return False
    return True

def pack_all_folders():
    all_folders = [f for f in os.listdir() if os.path.isdir(f) and f not in IGNORE_FOLDERS]

    with ThreadPoolExecutor() as executor:
        results = list(executor.map(pack_folder, all_folders))

    failed = [name for name, ok in zip(all_folders, results) if not ok]
    if failed:
        print(f"Error: {len(failed)} of {len(all_folders)} folders failed: {', '.join(sorted(failed))}")
    return not failed

def main():
    parser = argparse.ArgumentParser(description="Pack folders for the game.")
    parser.add_argument("folder_name", nargs="?", help="The name of the folder to pack")
    parser.add_argument("--all", action="store_true", help="Pack all folders")

    args = parser.parse_args()

    if not os.path.exists(output_folder_path):
        os.makedirs(output_folder_path)

    if args.all:
        ok = pack_all_folders()
    elif args.folder_name:
        folder_path = os.path.abspath(args.folder_name)
        ok = pack_folder(folder_path)
    else:
        print("Please provide a folder name or use the --all option to pack all folders.")
        ok = False

    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
