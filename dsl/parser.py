from lark import Lark

_parser = Lark.open("dsl/grammar.lark", parser="lalr")


def read_rules(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def parse_dsl(dsl_code):
    return _parser.parse(dsl_code)
