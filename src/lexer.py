"""Lexer for a tiny arithmetic language."""
import re
TOKEN=re.compile(r"(?P<NUMBER>(?:\d+(?:\.\d*)?|\.\d+))|(?P<IDENT>[A-Za-z_][A-Za-z_0-9]*)|(?P<OP>[()=+*/^-])|(?P<WS>\s+)")
def lex(text):
    out=[]; pos=0
    while pos<len(text):
        m=TOKEN.match(text,pos)
        if not m: raise SyntaxError(f"unexpected character {text[pos]!r} at offset {pos}")
        kind=m.lastgroup; value=m.group(); pos=m.end()
        if kind!="WS": out.append((kind,value,pos-len(value)))
    return out


