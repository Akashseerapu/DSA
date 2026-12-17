class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        row = len(image)
        col = len(image[0])
        oldcolor = image[sr][sc]
        if oldcolor == color:
            return image
        def fill(image, i , j):
            if i < 0 or i >= row or j < 0 or j >= col:
                return image
            if image[i][j] != oldcolor:
                return image
            image[i][j] = color
            fill(image, i-1,j)
            fill(image, i+1,j)
            fill(image, i,j+1)
            fill(image, i,j-1)
        fill(image,sr,sc)
        return image 
