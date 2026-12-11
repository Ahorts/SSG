import os
import shutil

from markdown_to_HTMLNode import markdown_to_html_node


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


def extract_title(markdown: str) -> str:
    line = markdown.partition("\n")[0]
    if line.startswith("# "):
        line = line.replace("# ", "").strip()
        return line
    return ""


def generate_page(from_path: str, template_path: str, dest_path):
    try:
        print(f"Generating page from {from_path} to {dest_path} using {template_path}")
        with open(from_path, "r") as f:
            markdown_content = f.read()
        with open(template_path, "r") as f:
            template_content = f.read()

        title = extract_title(markdown_content)
        html = markdown_to_html_node(markdown_content).to_html()
        template_content = template_content.replace("{{ Title }}", title).replace(
            "{{ Content }}", html
        )

        parent = os.path.dirname(dest_path)
        if parent:
            os.makedirs(parent, exist_ok=True)

        with open(dest_path, "w") as f:
            f.write(template_content)

    except Exception as e:
        print("Something went wrong. Error:", e)
