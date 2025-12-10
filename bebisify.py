import os, sys, shutil

def bebisify(target_path, bebis_dir):

    # map bebis and extensions 
    bebis_map = {}

    for f in os.listdir(bebis_dir):
        full = os.path.join(bebis_dir, f)
        if os.path.isfile(full):
            ext = os.path.splitext(f)[1].lower()
            bebis_map[ext] = full

    # bebisify target
    for root, dirs, files in os.walk(target_path):

        # exclude bebis
        dirs[:] = [d for d in dirs if os.path.abspath(os.path.join(root, d)) != os.path.abspath(bebis_dir)]

        for file in files:

            file_path = os.path.join(root, file)
            _, ext = os.path.splitext(file)
            ext = ext.lower()

            if ext in bebis_map:
                
                target_bebis = bebis_map[ext]

                try:
                    os.remove(file_path)
                except Exception as e:
                    print(f"Can't remove: {file_path} -> {e}")
                    continue

                try:
                    shutil.copy2(target_bebis, file_path)
                    print(f"{file_path} replaced")
                except Exception as e:
                    print(f"Can't copy: {file_path} -> {e}")


if __name__ == "__main__":

    if len(sys.argv) < 2:
        print("Usage: python bebisify.py <target_path>")
        sys.exit(1)

    target = sys.argv[1]
    bebis = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bebis")

    q1 = input(f"Are you sure you want to bebisify \"{target}\"? 🤔 (y/n): ").strip().lower()
    if q1 != "y":
        print("Cancelled 🙏")
        sys.exit(0)

    q2 = input("Are you REALLY sure? 👀 All matching files will be modified 🚨 (y/n): ").strip().lower()
    if q2 != "y":
        print("Cancelled 🙏")
        sys.exit(0)

    bebisify(target, bebis)
    print("Bebisified 💫")