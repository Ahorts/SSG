from htmlnode import HTMLNode


class LeafNode(HTMLNode):
    def __init__(
        self,
        tag: str | None, 
        value: str,
        props: dict[str, str | None] | None = None,
    ) -> None:
        super().__init__(tag, value, children=None, props=props)

    def to_html(self) -> str:
        if self.value is None:
            raise ValueError("A leaf node must have a value")
        if self.tag is None:
            return self.value
        if self.props is not None:
            return f'<{self.tag} {self.props_to_html()}>{self.value}</{self.tag}>'
        return f'<{self.tag}>{self.value}</{self.tag}>'


    def __repr__(self) -> str:
        return (
            f"LeafNode\n"
            f"tag: {self.tag}\n"
            f"value: {self.value}\n"
            f"props: {self.props}"
        )

