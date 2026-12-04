def text(node, source):
    return source[node.start_byte:node.end_byte].decode()


def literal_kind(node):
    if node.type == "integer":
        return "int"
    if node.type == "float":
        return "float"
    if node.type == "string":
        return "str"
    return "unknown"


def extract_info(tree, source):
    info = {"functions": {}, "calls": {}}
    walk(tree.root_node, source, info)
    return info


def walk(node, source, info):
    if node.type == "function_definition":
        read_function(node, source, info)
    elif node.type == "call":
        read_call(node, source, info)
    for child in node.children:
        walk(child, source, info)


def read_function(node, source, info):
    name = text(node.child_by_field_name("name"), source)
    params = {}
    for p in node.child_by_field_name("parameters").named_children:
        if p.type in ("typed_parameter", "typed_default_parameter"):
            pname_node = p.child_by_field_name("name") or p.named_children[0]
            ptype = p.child_by_field_name("type")
            params[text(pname_node, source)] = text(ptype, source)
        elif p.type == "identifier":
            params[text(p, source)] = None
    ret = node.child_by_field_name("return_type")
    info["functions"][name] = {
        "line": node.start_point[0] + 1,
        "params": params,
        "return_type": text(ret, source) if ret else None,
    }


def read_call(node, source, info):
    fn = node.child_by_field_name("function")
    if fn.type == "attribute":
        fn = fn.child_by_field_name("attribute")
    name = text(fn, source)
    args = [literal_kind(a) for a in node.child_by_field_name("arguments").named_children]
    info["calls"].setdefault(name, []).append(
        {"line": node.start_point[0] + 1, "args": args}
    )
