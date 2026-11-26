import unittest
from textnode import TextNode, TextType, text_node_to_html_node
from textfunctions import split_nodes_delimiter

class TestTextFunctions(unittest.TestCase):
    def test_plaintext(self):
        pass

    def test_bold(self):
        node = TextNode("This is text with a **bolded phrase** in the middle", TextType.TEXT)
        node_list = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertEqual(len(node_list), 3)
        self.assertEqual(node_list[0].text_type, TextType.TEXT)
        self.assertEqual(node_list[1].text_type, TextType.BOLD)
        self.assertEqual(node_list[2].text_type, TextType.TEXT)

    def test_italic(self):
        node = TextNode("This is text with an _italics phrase_ in the middle", TextType.TEXT)
        node_list = split_nodes_delimiter([node], "_", TextType.ITALIC)
        self.assertEqual(len(node_list), 3)
        self.assertEqual(node_list[0].text_type, TextType.TEXT)
        self.assertEqual(node_list[1].text_type, TextType.ITALIC)
        self.assertEqual(node_list[2].text_type, TextType.TEXT)

    def test_code(self):
        node = TextNode("This is text with a `code block` in the middle", TextType.TEXT)
        node_list = split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertEqual(len(node_list), 3)
        self.assertEqual(node_list[0].text_type, TextType.TEXT)
        self.assertEqual(node_list[1].text_type, TextType.CODE)
        self.assertEqual(node_list[2].text_type, TextType.TEXT)

    def test_edge_cases(self):
        node = TextNode("**This text** has bold phrases **at the edges**", TextType.TEXT)
        node_list = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertEqual(len(node_list), 3)
        self.assertEqual(node_list[0].text_type, TextType.BOLD)
        self.assertEqual(node_list[1].text_type, TextType.TEXT)
        self.assertEqual(node_list[2].text_type, TextType.BOLD)

    def test_mixed(self):
        plain_text = TextNode("This is text with a **bolded phrase** in the middle", TextType.TEXT)
        bold_text = TextNode("This text is bold and should be ignored", TextType.BOLD)
        plain_text2 = TextNode("This is text with an _italics phrase_ in the middle", TextType.TEXT)
        italics_text = TextNode("This text is in italics and should be ignored", TextType.ITALIC)
        plain_text3 = TextNode("This is text with a `code block` in the middle", TextType.TEXT)
        code_text = TextNode("This text is a code block and should be ignored", TextType.CODE)

        list = [plain_text, bold_text, plain_text2, italics_text, plain_text3, code_text]

        list = split_nodes_delimiter(list, "**", TextType.BOLD)
        self.assertEqual(len(list), 8)

        list = split_nodes_delimiter(list, "_", TextType.ITALIC)
        self.assertEqual(len(list), 10)

        list = split_nodes_delimiter(list, "`", TextType.CODE)
        self.assertEqual(len(list), 12)



if __name__ == "__main__":
    unittest.main()
