from populate import populate, generate_page

populate()
generate_page("content/index.md", "template.html", "public/index.html")
