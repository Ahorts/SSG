class HTMLNode:
    def __init__(
        self,
        tag: str | None = None,
        value: str | None = None,
        children: "HTMLNode | None" = None,
        props: dict[str, str] | None = None,
    ) -> None:
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError

    def props_to_html(self) -> str:
        if self.props is None:
            return ""
        props_str = ""
        for key, value in self.props.items():
            props_str += f'{key}="{value}" '
        return props_str.strip()

    def __repr__(self) -> str:
        return f"""
            HTMLNode
            tag: {self.tag}
            value: {self.value}
            children: {self.children}
            props: {self.props}
        """
