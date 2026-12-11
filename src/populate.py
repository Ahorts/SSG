import os
import shutil


# We could've used shutil.copytree here, but that's no fun :( We like the pain
def populate(source_dir: str = "static", destination_dir: str = "public") -> None:
    items = os.listdir()
    if destination_dir not in items:
        os.mkdir(destination_dir)
        print("Creating destination dir", destination_dir)
    else:
        shutil.rmtree(destination_dir)
    populate_recursive(source_dir, destination_dir)


def populate_recursive(source: str, destination: str) -> None:
    if os.path.isfile(source):
        shutil.copy(source, destination)
        print(f"Copying {source} to {destination}")
        return

    dir_items = os.listdir(source)
    os.makedirs(destination, exist_ok=True)

    for entry in dir_items:
        src_path = os.path.join(source, entry)
        dest_path = os.path.join(destination, entry)
        print(f"Traversing directory {dest_path}")
        populate_recursive(src_path, dest_path)
            

