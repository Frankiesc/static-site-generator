from textnode import TextNode, TextType, text_node_to_html_node
from htmlnode import HTMLNode, LeafNode, ParentNode

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_list = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_list.append(old_node)
            continue
            str.spl
        # Split a normal textNode's text by the delimeter. Must split into odd number of segments
        split_node_list = old_node.text.split(delimiter)
        if len(split_node_list) % 2 == 0:
            raise SyntaxError("The text doesn't contain a matching closing delimeter.")
        new_nodes = []
        for i in range(len(split_node_list)):
            if not split_node_list[i]:
                continue
            if i % 2 == 0:
                new_nodes.append(TextNode(split_node_list[i], TextType.TEXT))
            else:
                new_nodes.append(TextNode(split_node_list[i], text_type))

        new_list.extend(new_nodes)
    return new_list
