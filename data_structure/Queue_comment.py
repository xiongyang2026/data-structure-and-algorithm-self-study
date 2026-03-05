#Defines a class named Queue
class Queue:
    def __init__(self):
        #initializes an empty list to store queue elements
        self.items=[]
    def enqueue(self,item):
        #adds an item to the end of  queue
        self.items.append(item)
    def dequeue(self):
        #remove and return the first element if the queue
        return self.items.pop(0)
    def size(self):
        #return the number of elements in the queue
        return len(self.items)
    
def hot_potato(names,num):
    #creates an instance of Queue
    q=Queue()
    #add each player from names list to the queue
    for name in names:
        q.enqueue(name)
    #contines the game as 1ong as there is more than 1 player in he queue
    while q.size()>1:
        for _ in range(num):
            #each iterationsmoves the front of player to the end of queue
            q.enqueue(q.dequeue())
        #after num psses,the playe at the front is removed
        q.dequeue()
    #return the last remaining player in the queue as the winner  
    return q.dequeue()

#test
print(hot_potato(["A","B","C","D","E"],3))