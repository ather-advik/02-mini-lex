import unittest
from src.lexer import lex
class Lexer(unittest.TestCase):
 def test_tokens(self): self.assertEqual([x[:2] for x in lex('rate_2 = 3.5 + .25')],[('IDENT','rate_2'),('OP','='),('NUMBER','3.5'),('OP','+'),('NUMBER','.25')])
 def test_offsets(self): self.assertEqual(lex('x + 2')[-1],('NUMBER','2',4))
 def test_whitespace(self): self.assertEqual(len(lex('  1   + 2')),3)
 def test_bad_char(self):
  with self.assertRaisesRegex(SyntaxError,'offset 2'): lex('1 @ 2')
 def test_empty(self): self.assertEqual(lex(''),[])
if __name__=='__main__': unittest.main()
