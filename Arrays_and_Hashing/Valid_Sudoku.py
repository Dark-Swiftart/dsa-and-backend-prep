class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row=defaultdict(set)
        col=defaultdict(set)
        sq=defaultdict(set)

        for i in range(9):
            for j in range(9):
                val=board[i][j]
                if(val=="."):
                    continue
                if(val in row[i] or val in col[j] or val in sq[(i//3,j//3)]):
                    return False
                row[i].add(board[i][j])
                col[j].add(board[i][j])
                sq[(i//3,j//3)].add(board[i][j])
        return True
    '''#Brute force
    def isuniq(self, lst: List[str]) -> bool:
        d={}
        for i in lst:
            if i=='.':
                continue
            d[i]=d.get(i, 0)+1
        for j in d.values():
            if j>1:
                return False
        return True
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            if(self.isuniq(board[i])==False):
                return False
        for i in range(9):
            col=[]
            for j in range(9):
                col.append(board[j][i])
            if(self.isuniq(col)==False):
                return False
        for i in range(0,9,3):
            for j in range(0,9,3):
                sq=[]
                for a in range(3):
                    for b in range(3):
                        sq.append(board[i+a][j+b])
                if(self.isuniq(sq)==False):
                    return False
        return True'''
