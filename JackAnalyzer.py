import os
import sys
from JackTokenizer import JackTokenizer

def getJackFiles(path):
    if os.path.isdir(path):
        files = []
        for name in os.listdir(path):
            if name.endswith(".jack"):
                files.append(os.path.join(path, name))
        return files
    return [path]

def writeToken(tokenizer: JackTokenizer,out):
    tokenType = tokenizer.tokenType()

def main():
    path = sys.argv[1]
    for jackFile in getJackFiles(path):
        tokenizer = JackTokenizer(jackFile)
        out = open(jackFile.replace(".jack","T.xml"),"w")
        out.write("<tokens>\n")
        while tokenizer.hasMoreTokens():
            tokenizer.advance()
            writeToken(tokenizer,out)
        out.write("</tokens>\n")
        out.close()

if __name__ == "__main__":
    main()