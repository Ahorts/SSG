import unittest

from htmlnode import HTMLNode


class TestHTMLNode(unittest.TestCase):
    def test_uneq(self):
        node = HTMLNode("p", "lorem ipsum")
        node2 = HTMLNode()
        self.assertNotEqual(node, node2)

    def test_props_to_html(self):
        dict = {
            "href": "https://www.google.com",
            "target": "_blank",
        }
        node = HTMLNode("a", "link to google", props=dict)
        self.assertEqual(
            node.props_to_html(), 'href="https://www.google.com" target="_blank"'
        )

    def test_values(self):
        node = HTMLNode(
            "div",
            "I wish I could read",
        )
        self.assertEqual(
            node.tag,
            "div",
        )
        self.assertEqual(
            node.value,
            "I wish I could read",
        )
        self.assertEqual(
            node.children,
            None,
        )
        self.assertEqual(
            node.props,
            None,
        )

    def test_repr(self):
        node = HTMLNode(
            "p",
            "What a strange world",
            None,
            {"class": "primary"},
        )
        self.assertEqual(
            repr(node),
            "HTMLNode\n"
            "tag: p\n"
            "value: What a strange world\n"
            "children: None\n"
            "props: {'class': 'primary'}",
        )


if __name__ == "__main__":
    unittest.main()
