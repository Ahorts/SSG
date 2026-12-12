from populate import generate_pages_recursive, populate

populate()
generate_pages_recursive("content", "template.html", "public")
