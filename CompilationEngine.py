from JackTokenizer import JackTokenizer

def writeToken(tokenizer: JackTokenizer,out):
    match tokenizer.tokenType():
        case "KEYWORD":
            tag = "keyword"
            value = tokenizer.keyWord()
        case "SYMBOL":
            tag = "symbol"
            value = tokenizer.symbol()
        case "IDENTIFIER":
            tag = "identifier"
            value = tokenizer.identifier()
        case "INT_CONST":
            tag = "integerConstant"
            value = str(tokenizer.intVal())
        case "STRING_CONST":
            tag = "stringConstant"
            value = tokenizer.stringVal()
    value = value.replace("&", "&amp;")
    value = value.replace("<", "&lt;")
    value = value.replace(">", "&gt;")
    out.write(f"<{tag}> {value} </{tag}>\n")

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
        self.out.write("<parameterList>\n")
        while self.tokenizer.curtoken != ")":
            self.process()
        self.out.write("</parameterList>\n")

    def compileSubroutineBody(self):
        self.out.write("<subroutineBody>\n")
        self.process() #{
        while self.tokenizer.curtoken == "var":
            self.compileVarDec()
        self.compileStatements()
        self.process() #}
        self.out.write("</subroutineBody>\n")

    def compileVarDec(self):
        self.out.write("<varDec>\n")
        self.process() #var
        self.process() #type
        self.process() #varName
        while self.tokenizer.curtoken == ",":
            self.process() #,
            self.process() #varName
        self.process() #;
        self.out.write("</varDec>\n")

    def compileStatements(self):
        self.out.write("<statements>\n")
        while self.tokenizer.curtoken in ("let","if","while","do","return"):
            match self.tokenizer.curtoken:
                case "let": self.compileLet()
                case "if": self.compileIf()
                case "while": self.compileWhile()
                case "do": self.compileDo()
                case "return": self.compileReturn()
        self.out.write("</statements>\n")

    def compileLet(self):
        self.out.write("<letStatement>\n")
        self.process() #let
        self.process() #varName
        if self.tokenizer.curtoken == "[":
            self.process() #[
            self.compileExpression() #index
            self.process() #]
        self.process() #=
        self.compileExpression() #value
        self.process() #;
        self.out.write("</letStatement>\n")

    def compileIf(self):
        self.out.write("<ifStatement>\n")
        self.process() #if
        self.process() #(
        self.compileExpression()
        self.process() #)
        self.process() #{
        self.compileStatements()
        self.process() #}
        if self.tokenizer.curtoken == "else":
            self.process() #else
            self.process() #{
            self.compileStatements()
            self.process() #}
        self.out.write("</ifStatement>\n")

    def compileWhile(self):
        self.out.write("<whileStatement>\n")
        self.process() #while
        self.process() #(
        self.compileExpression()
        self.process() #)
        self.process() #{
        self.compileStatements()
        self.process() #}
        self.out.write("</whileStatement>\n")

    def compileDo(self):
        self.out.write("<doStatement>\n")
        self.process() #do
        self.process() #funcName
        self.compileSubroutineCall()
        self.process() #;
        self.out.write("</doStatement>\n")

    def compileSubroutineCall(self):
        if self.tokenizer.curtoken == ".":
            self.process() #.
            self.process() #subroutineName
        self.process() #(
        self.compileExpressionList()
        self.process() #)

    def compileReturn(self):
        self.out.write("<returnStatement>\n")
        self.process() #return
        if self.tokenizer.curtoken != ";":
            self.compileExpression()
        self.process() #;
        self.out.write("</returnStatement>\n")

    def compileExpression(self):
        self.out.write("<expression>\n")
        self.compileTerm()
        while self.tokenizer.curtoken in ("+","-","*","/","&","|","<",">","="):
            self.process() #operation
            self.compileTerm()
        self.out.write("</expression>\n")

    def compileTerm(self):
        self.out.write("<term>\n")
        if self.tokenizer.curtoken == "(": #(expression)
            self.process() #(
            self.compileExpression()
            self.process() #)
        elif self.tokenizer.curtoken in ("-","~"): #unaryOp term
            self.process() #-/~
            self.compileTerm()
        else:
            self.process()
            if self.tokenizer.curtoken == "[": #[expression]
                self.process() #[
                self.compileExpression()
                self.process()#]
            elif self.tokenizer.curtoken in ("(","."): #subroutineCall
                self.compileSubroutineCall()
        self.out.write("</term>\n")

    def compileExpressionList(self):
        self.out.write("<expressionList>\n")
        if self.tokenizer.curtoken != ")":
            self.compileExpression()
            while self.tokenizer.curtoken == ",":
                self.process()
                self.compileExpression()
        self.out.write("</expressionList>\n")
