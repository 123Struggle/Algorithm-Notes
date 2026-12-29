def numIslands(grid:list[list[str]]) -> int:
    m = len(grid)
    n = len(grid[0])

    #DFS:把当前岛屿的陆地全部变为0
    def dfs(i,j):
        #1.越界，或者遇见海水，直接返回
        if i < 0 or i >= m or j < 0 or j >= n:
            return
        if grid[i][j] == "0":
            return


        #2.标记当前位置已经访问
        grid[i][j] = '0'

        #3.向上下左右四个方向继续搜索
        dfs(i - 1, j)
        dfs(i + 1, j)
        dfs(i, j - 1)
        dfs(i, j + 1)

    #统计岛屿数量
    count = 0
    for i in range(m):
        for j in range(n):
            if grid[i][j] == "1":
                count += 1
                dfs(i, j)

    return count

if __name__ == '__main__':
    grid = [
        ["1", "0", "1", "0", "0"],
        ["1", "1", "1", "1", "1"],
        ["1", "1", "1", "1", "1"],
    ]
    print(numIslands(grid))