class JackTokenizer:
    def __init__(self,file_path):
        file = open(file_path,"r")
        self.text = file.read()
        file.close()
        self.curtoken = None
        self.curindex = 0

    def hasMoreTokens(self):
        self.skipToNextToken()
        return self.curindex < len(self.text)

    def advance(self):
        self.skipToNextToken()
        starti = self.curindex
        c = self.text[starti]
        if c in "{}()[].,;+-*/&|<>=~": #symbol
            self.curindex+=1
        elif c =='"': #stringConstant
            self.curindex+=1
            while(self.text[self.curindex]!='"'):
                self.curindex+=1
            self.curindex+=1
        else: #keyword or integerConstant or identifier
            while self.curindex < len(self.text) and (self.text[self.curindex].isalnum() or self.text[self.curindex] == "_"):
                self.curindex+=1
        self.curtoken = self.text[starti:self.curindex]

    def skipToNextToken(self): ##helper
        while self.curindex < len(self.text):
            if self.text[self.curindex].isspace():
                self.curindex +=1
            elif self.text.startswith("//", self.curindex):
                while self.curindex < len(self.text) and self.text[self.curindex] != "\n":
                    self.curindex +=1
            elif self.text.startswith("/*",self.curindex):
                self.curindex = self.text.find("*/",self.curindex) + 2
            else:
                break

    def tokenType(self):
        token = self.curtoken
        match token:
            case 'class'|'constructor'|'function'|'method'|'field'|'static'|'var'|'int'|'char'|'boolean'|'void'|'true'|'false'|'null'|'this'|'let'|'do'|'if'|'else'|'while'|'return':
                return "KEYWORD"
            case '{' | '}' | '(' | ')' | '[' | ']' | '.' | ',' | ';' | '+' | '-' | '*' |'/' | '&' | '|' | '<' | '>' | '=' | '~':
                return "SYMBOL"
            case _ if token.startswith('"'):
                return "STRING_CONST"
            case _ if token.isdigit():
                return "INT_CONST"
            case _:
                return "IDENTIFIER"

    def keyWord(self):
        return self.curtoken

    def symbol(self):
        return self.curtoken

    def identifier(self):
        return self.curtoken

    def intVal(self):
        return int(self.curtoken)

    def stringVal(self):
        return self.curtoken[1:len(self.curtoken)-1]