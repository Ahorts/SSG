from htmlnode import HTMLNode


class ParentNode(HTMLNode):
    def __init__(
        self,
        tag: str, 
        children: list[HTMLNode],
        props: dict[str, str] | None = None,
    ) -> None:
        super().__init__(tag, value=None, children=children, props=props)

    def to_html(self) -> str:
        if self.tag is None:
            raise ValueError("A parent node must have a tag")
        if self.children is None:
            raise ValueError("Children nodes are required")
        results = ""
        for child in self.children:
            results+= child.to_html()
            
        return f"<{self.tag}{self.props_to_html()}>{results}</{self.tag}>"
        

    def __repr__(self) -> str:
        return (
            f"ParentNode\n"
            f"tag: {self.tag}\n"
            f"children: {self.children}\n"
            f"props: {self.props}"
        )

