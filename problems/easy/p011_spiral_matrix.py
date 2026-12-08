"""
Task 11: Spiral Matrix

Given a matrix, return all elements of the matrix in spiral order (0-indexed).

Example:
    spiral_matrix(matrix=[[1,2,3],[4,5,6],[7,8,9]]) -> [1,2,3,6,9,8,7,4,5]

Args:
    matrix (list[list[int]]): 2D matrix (0-indexed)

Returns:
    list[int]: Elements in spiral order
"""

def spiral_matrix(matrix: list[list[int]]) -> list[int]:
    """
    Spiral Matrix.

    Args:
        matrix (list[list[int]]): 2D matrix (0-indexed)

    Returns:
        list[int]: Elements in spiral order
    """
    # TODO: implement
    
def spiral_matrix(matrix: list[list[int]]) -> list[int]:

    if not matrix or not matrix[0]:
        return []

    result=[]
    top=0
    bottom=len(matrix)-1
    left=0
    right=len(matrix[0])-1

    while top<=bottom and left<=right:

        for i in range(left, right+1):
            result.append(matrix[top][i])
        top+=1

        for i in range(top, bottom+1):
            result.append(matrix[i][right])
        right-=1

        if top<=bottom:
            for i in range(right, left-1,-1):
                result.append(matrix[bottom][i])
            bottom-=1

        if left<=right:
            for i in range(bottom, top-1,-1):
                result.append(matrix[i][left])
            left+=1

    return result
