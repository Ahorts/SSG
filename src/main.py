import sys

from populate import generate_pages_recursive, populate

populate()

base_path = sys.argv[1] if sys.argv[1] != "" else "/"
generate_pages_recursive("content", "template.html", "docs", base_path)
