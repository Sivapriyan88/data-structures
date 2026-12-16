class Solution:
    def calPoints(self, operations: list[str]) -> int:
        rst=[]
        for i in operations:
            if i=='C':
                if(len(rst)>=1):
                    rst.pop()
            elif i=='D':
                rst.append(2*(rst[-1]))
            elif i=='+':
                rst.append(rst[-1]+rst[-2])
            else:
                rst.append(int(i))
        return sum(rst)