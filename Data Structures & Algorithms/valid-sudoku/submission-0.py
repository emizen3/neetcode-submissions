class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            rowset = set()
            for j in range(9):
                for num in board[i][j]:
                    if num in rowset:
                        return False
                    if num != ".":
                        rowset.add(num)
        
        for i in range(9):
            colset = set()
            for j in range(9):
                for num in board[j][i]:
                    if num in colset:
                        return False
                    if num != ".":
                        colset.add(num)
        
        for i in range(0, 9, 3):
            for j in range(0, 9, 3):
                squareset = set()
                for r in range(i, i + 3):
                    for c in range(j, j + 3):
                        num = board[r][c]
                        if num != ".":
                            if num in squareset:
                                return False
                            squareset.add(num)

        
        return True