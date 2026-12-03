class graph():
    def __init__(self,max):
        self.max=max
        self.list=[]
        for i in range(max):
            self.list.append([])
        print(self.list)

    def createEdge(self,c1,c2):
        self.list[c1].append(c2)
        self.list[c2].append(c1)
        print(self.list)

G=graph(5)
G.createEdge(1,2)
G.createEdge(1,4)
G.createEdge(0,3)
G.createEdge(1,3)