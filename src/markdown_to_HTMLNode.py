import re

from blocknode import BlockType, block_to_block_type
from htmlnode import HTMLNode
from leafnode import LeafNode
from parentnode import ParentNode
from splitter import markdown_to_blocks, text_to_textnodes
from textnode import text_node_to_html_node


def line_to_leafnode(line: str) -> list[HTMLNode]:
    text_nodes = text_to_textnodes(line)
    leaf_nodes = []
    for node in text_nodes:
        leaf_nodes.append(text_node_to_html_node(node))
    return leaf_nodes

def clean_block_tag(block: str, block_type: BlockType) -> str:
    match block_type:
        case BlockType.PARAGRAPH:
            return block.replace("\n", " ")
        
        case BlockType.HEADING:
            heading_pattern = re.compile(r"^#{1,6}\s+")
            return heading_pattern.sub("", block)
      
        case BlockType.ORDERED_LIST:
            num_pattern = re.compile(r"^\d+\.\s+", re.MULTILINE)
            return num_pattern.sub("", block)
        
        case BlockType.UNORDERED_LIST:
            return re.sub(r"^-\s+", "", block, flags=re.MULTILINE)
        
        case BlockType.CODE:
            return block.replace("```", "")

        case BlockType.QUOTE:
            return block.replace(">", "").lstrip()
        case _:
            raise ValueError("Incorrect value")


    

def block_type_to_parentnode(block, block_type):
    cleaned_block = clean_block_tag(block, block_type)
    match block_type:
        case BlockType.HEADING:
            children = line_to_leafnode(cleaned_block)
            if block.startswith("# "):
                return ParentNode("h1", children)
            if block.startswith("## "):
                return ParentNode("h2", children)
            if block.startswith("### "):
                return ParentNode("h3", children)
            if block.startswith("#### "):
                return ParentNode("h4", children)
            if block.startswith("##### "):
                return ParentNode("h5", children)
            if block.startswith("###### "):
                return ParentNode("h6", children)

        case BlockType.PARAGRAPH:
            children = line_to_leafnode(cleaned_block)
            return ParentNode("p", children)

        case BlockType.QUOTE:
            cleaned_block = cleaned_block.replace("\n", "")
            children = line_to_leafnode(cleaned_block)
            return ParentNode("blockquote", children)

        case BlockType.ORDERED_LIST:
            items = [
                ParentNode("li", line_to_leafnode(line))
                for line in cleaned_block.splitlines()
            ]
            return ParentNode("ol", items)

        case BlockType.UNORDERED_LIST:
            items = [
                ParentNode("li", line_to_leafnode(line))
                for line in cleaned_block.splitlines()
            ]
            return ParentNode("ul", items)

        case BlockType.CODE:
            cleaned_block = cleaned_block.replace("\n", "", count=1)
            children = LeafNode(tag=None, value=cleaned_block)
            code = ParentNode("code", [children])
            return ParentNode("pre", [code])

            

def markdown_to_html_node(markdown: str) -> HTMLNode:
    blocks = markdown_to_blocks(markdown)
    children = []
    for block in blocks:
        block_type = block_to_block_type(block)
        children.append(block_type_to_parentnode(block, block_type))

    return ParentNode("div", children)


