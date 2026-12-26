from JackTokenizer import JackTokenizer
from JackAnalyer import writeToken
class CompilationEngine:
    def __init__(self,tokenizer:JackTokenizer,out):
        self.tokenizer = tokenizer
        self.out = out
        self.tokenizer.advance() ##so curtoken won't be null

    def process(self):
        writeToken(self.tokenizer, self.out)
        if self.tokenizer.hasMoreTokens():
            self.tokenizer.advance()

    def compileClass(self):
        self.out.write("<class>\n")
        self.process() ##class
        self.process() ##class name
        self.process() ##{
        while self.tokenizer.curtoken in ("field","static"):
            self.compileClassVarDec()
        while self.tokenizer.curtoken in ("constructor","function","method"):
            self.compileSubroutine()
        self.process() ##}
        self.out.write("</class>\n")