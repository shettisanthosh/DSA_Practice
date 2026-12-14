class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        def countInverted(input_grid):
            local=[row[:] for row in input_grid]
            rows=len(local)
            cols=len(local[0])
            res=0
            for i in range(1,rows):
                for j in range(1,cols-1):
                    if local[i][j] and local[i-1][j]:
                        local[i][j]=min(local[i-1][j-1],local[i-1][j+1])+1
                        res+=local[i][j]-1
            return res
        result=countInverted(grid)
        grid.reverse()
        result+=countInverted(grid)
        return result