"""A small JSON Schema 2020-12 evaluator for the keywords the three Sense schemas use. Standard library only.

It lets the unit tests run the schemas in contract/ against fixtures without a third-party package. It is a test
helper, not a general validator: a keyword it does not implement raises UnsupportedKeyword, so a schema that starts
using another keyword fails the tests instead of being checked only in part.
"""
import re

ANNOTATIONS = {"$schema", "$id", "$defs", "$comment", "title", "description"}
TYPES = {
    "object": lambda v: isinstance(v, dict),
    "array": lambda v: isinstance(v, list),
    "string": lambda v: isinstance(v, str),
    "boolean": lambda v: isinstance(v, bool),
    "null": lambda v: v is None,
    "number": lambda v: isinstance(v, (int, float)) and not isinstance(v, bool),
    "integer": lambda v: (isinstance(v, int) and not isinstance(v, bool)) or (isinstance(v, float) and v.is_integer()),
}


class UnsupportedKeyword(Exception):
    """The schema uses a keyword this helper does not evaluate."""


def json_equal(a, b):
    """Equality as JSON Schema defines it: 1 equals 1.0, but true never equals 1."""
    if isinstance(a, bool) or isinstance(b, bool):
        return type(a) is type(b) and a == b
    if TYPES["number"](a) and TYPES["number"](b):
        return a == b
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(json_equal(a[k], b[k]) for k in a)
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(json_equal(x, y) for x, y in zip(a, b))
    return type(a) is type(b) and a == b


class Evaluator:
    """is_valid(name, instance) for schemas keyed by file name; "$ref" is "#/$defs/x" or another file name."""

    def __init__(self, schemas):
        self.schemas = schemas

    def is_valid(self, name, instance):
        return self._ok(self.schemas[name], instance, self.schemas[name])

    def _ref(self, ref, root):
        doc, _, frag = ref.partition("#")
        node = self.schemas[doc] if doc else root
        new_root = node
        for part in [p for p in frag.split("/") if p]:
            node = node[part]
        return node, new_root

    def _count(self, schema, items, root):
        return sum(1 for x in items if self._ok(schema, x, root))

    def _ok(self, s, v, root):  # noqa: C901 (one branch per keyword keeps the mapping to the spec visible)
        if s is True or s is False:
            return s
        for key, arg in s.items():
            if key in ANNOTATIONS or key in ("then", "else", "minContains", "maxContains"):
                continue
            if key == "$ref":
                target, new_root = self._ref(arg, root)
                ok = self._ok(target, v, new_root)
            elif key == "type":
                ok = any(TYPES[t](v) for t in ([arg] if isinstance(arg, str) else arg))
            elif key == "enum":
                ok = any(json_equal(v, e) for e in arg)
            elif key == "const":
                ok = json_equal(v, arg)
            elif key in ("minimum", "maximum"):
                ok = not TYPES["number"](v) or (v >= arg if key == "minimum" else v <= arg)
            elif key == "pattern":
                ok = not isinstance(v, str) or re.search(arg, v) is not None
            elif key == "required":
                ok = not isinstance(v, dict) or all(k in v for k in arg)
            elif key == "properties":
                ok = not isinstance(v, dict) or all(self._ok(sub, v[k], root) for k, sub in arg.items() if k in v)
            elif key == "additionalProperties":
                known = s.get("properties", {})
                ok = not isinstance(v, dict) or all(self._ok(arg, x, root) for k, x in v.items() if k not in known)
            elif key == "maxProperties":
                ok = not isinstance(v, dict) or len(v) <= arg
            elif key == "prefixItems":
                ok = not isinstance(v, list) or all(self._ok(sub, x, root) for sub, x in zip(arg, v))
            elif key == "items":
                start = len(s.get("prefixItems", []))
                ok = not isinstance(v, list) or all(self._ok(arg, x, root) for x in v[start:])
            elif key == "uniqueItems":
                ok = not (arg and isinstance(v, list)) or not any(
                    json_equal(v[i], v[j]) for i in range(len(v)) for j in range(i + 1, len(v)))
            elif key == "contains":
                n = self._count(arg, v, root) if isinstance(v, list) else None
                ok = n is None or (s.get("minContains", 1) <= n <= s.get("maxContains", n))
            elif key in ("allOf", "anyOf", "oneOf"):
                n = self._count_schemas(arg, v, root)
                ok = {"allOf": n == len(arg), "anyOf": n >= 1, "oneOf": n == 1}[key]
            elif key == "not":
                ok = not self._ok(arg, v, root)
            elif key == "if":
                branch = s.get("then", True) if self._ok(arg, v, root) else s.get("else", True)
                ok = self._ok(branch, v, root)
            else:
                raise UnsupportedKeyword(key)
            if not ok:
                return False
        return True

    def _count_schemas(self, schemas, v, root):
        return sum(1 for sub in schemas if self._ok(sub, v, root))
