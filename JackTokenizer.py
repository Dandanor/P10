class JackTokenizer:
    def __init__(self,file_path):
        file = open(file_path,"r")
        self.text = file.read()
        file.close()
        self.curtoken = None
        self.curindex = 0

    def hasMoreTokens(self):
        if(self.curindex<len(self.text)):
            return True
        return False

    def