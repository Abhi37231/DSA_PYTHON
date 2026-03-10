class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
    
class SinglyLinkList:
    def __init__(self):
        self.head = None
        
    def AddAtLast(self):
        if self.head==None:
            
            self.head = Node(int(input("Enter Data:")))
            
        else:
            t=self.head
            
            while t.next != None:
                t = t.next
            t.next = Node(int(input("Enter Data: ")))
            
    def displayNode(self):
        t = self.head
        if(t == None):
            print("LL is empty")
        else:
            while t != None:
                print(t.data,end=" -> ")
                t = t.next
            print("None")
            
            
sll = SinglyLinkList()
sll.AddAtLast()
sll.AddAtLast()
sll.AddAtLast()
sll.AddAtLast()
sll.displayNode()

                