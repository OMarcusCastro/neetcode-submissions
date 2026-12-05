class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        q = deque()
        q.append(('0','0','0','0'))
        

        def getNumberTuple(number_str):
            return tuple(number_str)

        def getNeighbors(number_tuple,position):
            digit1 = str((int(number_tuple[position])+1)%10)
            digit2 = str ((int(number_tuple[position])-1)%10)
            num1 = list(number_tuple)
            num1[position]=digit1
            num2 = list(number_tuple)
            num2[position]=digit2
            return (tuple (num1),tuple (num2))

        visits = set()
        
        level =0

        visits = {tuple(d) for d in deadends}

        start = ('0', '0', '0', '0')
        if start in visits:
            return -1
        while q:
            
            for i in range(len(q)):
                curr = q.popleft()
                visits.add(curr)
                

                if curr==getNumberTuple(target):
                    return level
                for j in range(4):
                    nei1,nei2 = getNeighbors(curr,j)
                    if not nei1 in visits:
                        q.append(nei1)
                        visits.add(nei1)
                    if not nei2 in visits:
                        q.append(nei2)
                        visits.add(nei2)
            level+=1
        return -1
                

