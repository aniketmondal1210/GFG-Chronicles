class MyMap:
    def insert(self, mp, x, y):
        # code here
        mp[x] = y
        
    def get(self, mp, x):
        # code here
        return mp.get(x, -1)
        
    def size(self, mp):
        # code here
        return len(mp)

    def remove(self, mp, x):
        # code here
        if x in mp:
            del mp[x]
