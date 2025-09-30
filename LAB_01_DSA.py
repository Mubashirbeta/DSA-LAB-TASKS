


class Node:
    def __init__(self,value  ,next= None):
        self.value = value 
        self.next = next
        
    
class SLLIST:
    def __init__(self):
        self.sentinal = Node(None)
        self.size=0
    def insert_first(self, value):
        new_node = Node(value  , self.sentinal.next)
        self.sentinal.next = new_node
        self.size+=1
    def insert_last(self,value):
        while self.sentinal.next is not None:
            self.sentinal = self.sentinal.next
        self.sentinal.next=Node(value)
        
        self.size+=1
     
    def get_first(self):
        if self.sentinal.next is None:
            return None
        return self.sentinal.next.value
    def __len__(self):
        return self.size
    
        
            

    
L=SLLIST()    
L.insert_first(63)
L.insert_last(34)   

print(L.get_first()) 
print(L.get_first()) 

print(len(L))