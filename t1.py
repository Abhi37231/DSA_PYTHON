# class Node:
    
#     def createMember(self):
#         self.data = int(input("Enter Data: "))
#         self.next = None
        
# n1 = Node()
# n1.createMember()

# n2 = Node()
# n2.createMember()

# print(n1.data)

# print(n2.data)



# class Node:
    
#     def createMember(self,d):
#         self.data = d
#         self.next = None
        
# n1 = Node()
# n1.createMember(5)

# n2 = Node()
# n2.createMember(10)

# print(n1.data)

# print(n2.data)



# class Node:
    
#     def createMember(self,data,next = Node):
#         self.data = data
#         self.next = next
        
# n1 = Node()
# n1.createMember(5)

# n2 = Node()
# n2.createMember(10)

# print(n1.data)

# print(n2.data)




# class Node:
#     def __init__(self,data):
#         self.data = data
#         self.next = None
        
# n1 = Node(5)
# n2 = Node(10)

# print(n1.data)
# print(n2.data)



# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next= None
        
# n1 = Node(5)
# n2 = Node(10)

# print(n1.data)
# print(n2.data)




# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next= None
        
        
# n1 = Node(5)
# n2 = Node(10)
# n3 = Node(15)

# n1.next = n2
# n2.next = n3



# print(n1.data)
# print(n1.next.data)
# print(n1.next.next.data)





# class Student:
#     def __init__(self,r,n):
#         self.roll = r
#         self.name=n
#         self.next= None
        
        
# head = Student(5,'Abhinandan')
# head.next = Student(10,'Omkar')
# head.next.next = Student(15,'Niranjan')


# print(head.roll,head.name)
# print(head.next.roll,head.next.name)
# print(head.next.next.roll,head.next.next.name)




# class Node:
#     def __init__(self,data):
#         self.data = data
#         self.next = None
# head = Node(5)
# head.next = Node(10)
# head.next.next = Node(15)
# head.next.next.next = Node(20)
# head.next.next.next.next = Node(25)


# print(head.data)
# print(head.next.data)
# print(head.next.next.data)
# print(head.next.next.next.data)
# print(head.next.next.next.next.data)




class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
head = Node(5)
head.next = Node(10)
head.next.next = Node(15)
head.next.next.next = Node(20)
head.next.next.next.next = Node(25)


# while head != None:
#     print(head.data ,end=" -> ")
#     head = head.next
# print("None")

t = head
while t != None:
    print(t.data,end=" -> ")
    t = t.next
print("None")