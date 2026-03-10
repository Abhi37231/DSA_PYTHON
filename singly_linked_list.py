class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
      


class singliLinkList:
    
    def __init__(self):
        
        self.head = None
        self.size = 0
    
    def addAtFirst(self):
        self.size = self.size + 1
        data = int(input("Enter data: "))
        
        n = Node(data)
        
        n.next = self.head
        self.head = n
        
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
            print("Empty LL")
            return
        
        while(t != None):
            print(t.data , end="->")
            t = t.next
            
        print("None")
        
    def removeFirstNode(self):
        self.size = self.size - 1
        if self.head == None:
            print("No Node Available")
            
        else:
            t = self.head
            self.head = self.head.next
            t = None
        
    def removeLastNode(self):
        self.size = self.size - 1
        if (self.head == None):
            print("No Node Available")
            
        elif self.head.next == None:
            self.removeFirstNode()
        
        else:
            t = self.head
            while t.next.next != None:
                t = t.next
            t.next = None
    def countNode(self):
        if self.head == None:
            print("No node Available")
        else:
            t = self.head
            count = 0
            
            while t != None:
                
                count = count + 1
                t= t.next
            print("Total size: ",count)
            return count
            
    def sumOfData(self):
        if self.head == None:
            print("No data Available")
        else:
            t = self.head
            sum = 0
            
            while t != None:
                
                sum = sum + t.data
                t= t.next            
            print(sum)
            
    def minimumValue(self):
       
        
        if self.head == None:
            print("No data Available")
        else:
            t =self.head
            min = t.data
            
            while t!= None:
                if t.data < min:
                    min = t.data
                t = t.next
            print("Minimum Value: ",min)
            
    def maximumValue(self):
        
        if self.head == None:
            print("No data Available")
        else:
            t =self.head
            max = t.data
            
            while t!= None:
                if t.data > max:
                    max = t.data
                t = t.next
            print("Maximum Value: ",max)
    
    
    def evenData(self):
        
        if self.head == None:
            print("No data Available")
        t = self.head

        while t!= None:

            if(t.data % 2 == 0):
                print( t.data,end=" ")
            t = t.next
        print()            
    def oddData(self):
        
        if self.head == None:
            print("No data Available")
        t = self.head

        while t!= None:

            if(t.data % 2 != 0):
                print( t.data,end=" ")
            
            t = t.next
        print()
    
    def sumOfEvenData(self):
        if self.head == None:
            print("Sum is zero")
        else:
            t = self.head
            sum = 0
        
            while t != None:
                if t.data % 2 == 0:
                    sum = sum + t.data
                t = t.next
        print("Sum of Even Data:", sum)
        
    def sumOfOddData(self):
        if self.head == None:
            print("Sum is zero")
        else:
            t = self.head
            sum = 0
        
            while t != None:
                if t.data % 2 != 0:
                    sum = sum + t.data
                t = t.next
        print("Sum of Odd Data:", sum)
        
        
    def deleteNthNode(self):
        position = int(input("Enter position"))
        totalNode = self.countNode()
        
        if position > 0 and position <=totalNode:
            if position == 1:
                self.removeFirstNode()
            elif position == totalNode:
                self.removeLastNode()
            else:
                t = self.head
                i = 1
                
                while i <= position-2:
                    t=t.next
                    i = i+1
                    
                    
                t1 = t.next.next
                t.next.next = None
                t.next = t1
            print("Node deleted")
        else:
            print("Invalid Position")   
    
    def printReverseNode(self):
        if self.head==None:
            print("No node available")
        else:
            t=self.head
            i=1
            end = self.countNode()
            while end > 0:
                while i < end:
                    t = t.next
                    i += 1
                print(t.data,end=" ")
                end = end-1
                i = 1
                t = self.head
                
    def sumOfEvenMinusSumOfOdd(self):
        
       
        if self.head==None:
            print("No Node Available")
            return
        t = self.head
        result = 0
        while t != None:
            if t.data % 2 == 0:
                result += t.data
            else:
                result -= t.data
            t = t.next
           
        print("sum of even data minus sum of odd data is: ",result)
        return result
        
    
   
            
            
    
            
        
s = singliLinkList()

while True:
    print("\nMenu:-")
    print("1.Add Node At First")
    print("2.Add Node At Last")
    print("3.Display Node")
    print("4.Remove First Node")
    print("5.Remove Last Node")
    print("6.Count Node")
    print("7.Sum Of Data")
    print("8.Minimum Value")
    print("9.Maximum Value")
    print("10.Even Data")
    print("11.Odd Data")
    print("12.Sum of Even Data")
    print("13.Sum of Odd Data")
    print("14.Delete Node at Nth position")
    print("15.Print Node In Reverse")
    print("16.Sum of even Data minus Sum of odd Data")
    print("17.Exit")

    choice = int(input("Enter Your Choice: "))
    match choice:
        case 1:
            s.addAtFirst()
        case 2:
            s.AddAtLast()
        case 3:
            s.displayNode()
        case 4:
            s.removeFirstNode()
        case 5:
            s.removeLastNode()
        case 6:
            s.countNode()
        case 7:
            s.sumOfData()
        case 8:
            s.minimumValue()
        case 9:
            s.maximumValue()
        case 10:
            s.evenData()
        case 11:
            s.oddData()
        case 12:
            s.sumOfEvenData()
        case 13:
            s.sumOfOddData()
        case 14:
            s.deleteNthNode()
        case 15:
            s.printReverseNode()
        case 16:
            s.sumOfEvenMinusSumOfOdd()
        case 17:
            exit(0)
        
            

    
    
    
    
    
    

# s.addAtFirst()
# s.addAtFirst()
# s.addAtFirst()

# # s.displayNode()

# # s.removeNode()
# s.displayNode()

# # s.removeLastNode()
# s.displayNode()

# print("size=",s.size)
# s.countNode()


# s.sumOfData()
# s.minimumValue()
# s.maximumValue()

# s.evenData()
# s.oddData()
# s.sumOfEvenData()


        
    
    
    