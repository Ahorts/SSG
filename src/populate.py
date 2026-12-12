import os
import shutil

from markdown_to_HTMLNode import markdown_to_html_node


# We could've used shutil.copytree here, but that's no fun :( We like the pain
def populate(source_dir: str = "static", destination_dir: str = "docs") -> None:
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


def generate_page(from_path: str, template_path: str, dest_path, basepath):
    try:
        with open(from_path, "r") as f:
            markdown_content = f.read()
        with open(template_path, "r") as f:
            template_content = f.read()

        title = extract_title(markdown_content)
        html = markdown_to_html_node(markdown_content).to_html()
        template_content = template_content.replace("{{ Title }}", title).replace(
            "{{ Content }}", html
        ).replace('href="/', f'href="{basepath}').replace('src="/', f'src="{basepath}')

        parent = os.path.dirname(dest_path)
        if parent:
            os.makedirs(parent, exist_ok=True)

        file_base, _ = os.path.splitext(dest_path)
        dest_path = file_base + ".html"

        with open(dest_path, "w") as f:
            f.write(template_content)
        print(f"Generating page from {from_path} to {dest_path} using {template_path}")


    except Exception as e:
        print("Something went wrong. Error:", e)

def generate_pages_recursive(dir_path_content: str, template_path: str, dest_dir_path: str, basepath: str):
    if os.path.isfile(dir_path_content):
        generate_page(dir_path_content, template_path, dest_dir_path, basepath)
        return

    dir_items = os.listdir(dir_path_content)
    os.makedirs(dest_dir_path, exist_ok=True)

    for entry in dir_items:
        new_src_path = os.path.join(dir_path_content, entry)
        new_dest_path = os.path.join(dest_dir_path, entry)
        print(f"Traversing directory {new_dest_path}")
        generate_pages_recursive(new_src_path, template_path, new_dest_path, basepath)


