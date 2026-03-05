class Queue:
    def __init__(self):
        self.items=[]
    def enqueue(self,item):
        self.items.append(item)
    def dequeue(self):
        return self.items.pop(0)
    def size(self):
        return len(self.items)
    
def hot_potato(names,num):
    q=Queue()
    for name in names:
        q.enqueue(name)
    while q.size()>1:
        for _ in range(num):
            q.enqueue(q.dequeue())
        q.dequeue()
    return q.dequeue()

#test
print(hot_potato(["A","B","C","D","E"],3))