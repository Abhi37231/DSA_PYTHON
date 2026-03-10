class Node:
    def __init__(self,data):
        self.data = data
        self.next = None


class singliLinkList:
    def __init__(self):
        
        self.head = None
    
    def addAtFirst(self):
        data = int(input("Enter data: "))
        
        n = Node(data)
        
        n.next = self.head
        self.head = n
        
    
    def displayNode(self):
        t = self.head
        
        if(t == None):
            print("Empty LL")
            return
        
        while(t != None):
            print(t.data , end="->")
            t = t.next
            
        print("None")
        
        
s = singliLinkList()
s.addAtFirst()
s.addAtFirst()
s.addAtFirst()
s.addAtFirst()

s.displayNode()

        
    
    
    