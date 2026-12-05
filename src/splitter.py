import re

from textnode import TextNode, TextType


def split_nodes_delimiter(
    old_nodes: list[TextNode], delimiter: str, text_type: TextType
) -> list[TextNode]:
    new_nodes: list[TextNode] = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        if node.text.count(delimiter) % 2 != 0:
            raise Exception("delimiter count not matched")

        split = node.text.split(delimiter)
        for i in range(len(split)):
            if split[i] == "":
                continue
            if i % 2 == 0:
                new_nodes.append(TextNode(split[i], TextType.TEXT))
            else:
                new_nodes.append(TextNode(split[i], text_type))

    return new_nodes

def extract_markdown_images(text) -> list[tuple[str, str]]:
    matches = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return matches

def extract_markdown_links(text) -> list[tuple[str, str]]:
    matches = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return matches

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes: list[TextNode] = []
    for node in old_nodes:
        text = node.text
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        matches = extract_markdown_images(text)
        
        if len(matches) == 0:
            new_nodes.append(node)
            continue
        
        for (image_alt, image_link) in matches: 
            sections = text.split(f"![{image_alt}]({image_link})", 1)
            text = sections[-1]
            # Account lines with images beginning
            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
                new_nodes.append(TextNode(image_alt, TextType.IMAGE, image_link))
            else:
                new_nodes.append(TextNode(sections[0], TextType.IMAGE, image_link))
        # Appending left over text in node
        if text != "":
            new_nodes.append(TextNode(text, TextType.TEXT))

    return new_nodes


def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes: list[TextNode] = []
    for node in old_nodes:
        text = node.text
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        matches = extract_markdown_links(text)
        
        if len(matches) == 0:
            new_nodes.append(node)
            continue
        
        for (link_text, link) in matches: 
            sections = text.split(f"[{link_text}]({link})", 1)
            text = sections[-1]

            if sections[0].strip() != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
                new_nodes.append(TextNode(link_text, TextType.LINK, link))
            else:
                new_nodes.append(TextNode(sections[0], TextType.LINK, link))

        if text != "":
            new_nodes.append(TextNode(text, TextType.TEXT))
    return new_nodes

def text_to_textnodes(text: str) -> list[TextNode]:
    # There's probably a better way to do this, oh well...
    raw_list = [TextNode(text, TextType.TEXT)]
    bold = split_nodes_delimiter(raw_list, "**", TextType.BOLD)
    italic = split_nodes_delimiter(bold, "_", TextType.ITALIC)
    code = split_nodes_delimiter(italic, "`", TextType.CODE)
    images = split_nodes_image(code)
    links = split_nodes_link(images)
    
    return links

def markdown_to_blocks(markdown: str) -> list[str]:
    block = markdown.split("\n\n")
    filtered = []
    for item in block:
        if item == "":
            continue
        item = item.strip()
        filtered.append(item)
    return filtered


