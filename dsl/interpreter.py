from lark import Transformer


class RuleBuilder(Transformer):
    def parameter_rule(self, items):
        return {"type": "parameter", "param": str(items[0]), "expected": str(items[1])}

    def return_rule(self, items):
        return {"type": "return", "expected": str(items[0])}

    def argument_rule(self, items):
        return {"type": "argument", "index": int(items[0]), "expected": str(items[1])}

    def function_req(self, items):
        return items[0]

    def call_req(self, items):
        return items[0]

    def function_check(self, items):
        return {"kind": "function", "name": str(items[0]), "reqs": items[1:]}

    def call_check(self, items):
        return {"kind": "call", "name": str(items[0]), "reqs": items[1:]}

    def check_statement(self, items):
        return items[0]

    def start(self, items):
        return items


def execute_rules(dsl_tree):
    return RuleBuilder().transform(dsl_tree)


def compatible(expected, actual):
    if expected == "float":
        return actual in ("int", "float")
    return actual == expected


def describe(check, req):
    if req["type"] == "parameter":
        return f"{check['name']}: parameter {req['param']} bertipe {req['expected']}"
    if req["type"] == "return":
        return f"{check['name']}: return bertipe {req['expected']}"
    return f"{check['name']}: argumen ke-{req['index']} bertipe {req['expected']}"


def evaluate(check, req, info):
    if check["kind"] == "function":
        fn = info["functions"].get(check["name"])
        if fn is None:
            return "ERROR", "fungsi tidak ditemukan"
        if req["type"] == "parameter":
            if req["param"] not in fn["params"]:
                return "ERROR", "parameter tidak ditemukan"
            actual = fn["params"][req["param"]]
        else:
            actual = fn["return_type"]
        if actual is None:
            return "FAIL", "tidak ada anotasi tipe"
        ok = actual == req["expected"]
        return ("PASS" if ok else "FAIL"), f"ditemukan: {actual}"
    calls = info["calls"].get(check["name"])
    if not calls:
        return "ERROR", "pemanggilan tidak ditemukan"
    status, notes = "PASS", []
    for c in calls:
        i = req["index"] - 1
        if i >= len(c["args"]):
            return "ERROR", f"baris {c['line']}: argumen tidak ada"
        actual = c["args"][i]
        if actual == "unknown":
            notes.append(f"baris {c['line']}: tipe tidak dapat ditentukan")
            if status == "PASS":
                status = "UNKNOWN"
        elif not compatible(req["expected"], actual):
            status = "FAIL"
            notes.append(f"baris {c['line']}: ditemukan {actual}")
        else:
            notes.append(f"baris {c['line']}: {actual}")
    return status, "; ".join(notes)


def evaluate_all(rules, info):
    results = []
    for check in rules:
        for req in check["reqs"]:
            status, note = evaluate(check, req, info)
            results.append({"rule": describe(check, req), "status": status, "note": note})
    return results
