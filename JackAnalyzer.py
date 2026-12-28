import os
import sys
from JackTokenizer import JackTokenizer
from CompilationEngine import CompilationEngine

def getJackFiles(path):
    if os.path.isdir(path):
        files = []
        for name in os.listdir(path):
            if name.endswith(".jack"):
                files.append(os.path.join(path, name))
        return files
    return [path]

def main():
    path = sys.argv[1]
    for jackFile in getJackFiles(path):
        tokenizer = JackTokenizer(jackFile)
        out = open(jackFile.replace(".jack",".xml"),"w")
        engine = CompilationEngine(tokenizer,out)
        engine.compileClass()
        out.close()

if __name__ == "__main__":
    main()