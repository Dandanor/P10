from JackTokenizer import JackTokenizer
from JackAnalyzer import writeToken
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

    def compileClassVarDec(self):
        self.out.write("<classVarDec>\n")
        self.process() #field/static
        self.process() #type
        self.process() #first variable name
        while self.tokenizer.curtoken == ',':
            self.process() #,
            self.process() #varname
        self.process() #;
        self.out.write("</classVarDec>\n")

    def compileSubroutine(self):
        self.out.write("<subroutineDec>\n")
        self.process() #method/function/constructor
        self.process() #type
        self.process() #funcname
        self.process() #(
        self.compileParameterList() #between ()
        self.process() #)
        self.compileSubroutineBody() #function body
        self.out.write("</subroutineDec>\n")

    def compileParameterList(self):
        