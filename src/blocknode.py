import re
from enum import Enum


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def block_to_block_type(text: str) -> BlockType:
    pattern = re.compile(r"^#{1,6}\s+")
    if pattern.match(text):
        return BlockType.HEADING
    
    if text.startswith("```\n") and text.endswith("```"):
        return BlockType.CODE

    if text.startswith(("> ", ">")):
        return BlockType.QUOTE

    if text.startswith("- "):
        return BlockType.UNORDERED_LIST

    num_pattern = re.compile(r"^\d\.\s+")
    if num_pattern.match(text):
        return BlockType.ORDERED_LIST

    return BlockType.PARAGRAPH
