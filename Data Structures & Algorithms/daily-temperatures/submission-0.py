class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # Initialize the result array with 0s
        res = [0] * len(temperatures)
        stack = []  # Will store pairs of [temperature, index]

        for i, t in enumerate(temperatures):
            # While the stack is not empty and the current temp is warmer than the top of the stack
            while stack and t > stack[-1][0]:
                stackT, stackInd = stack.pop()
                res[stackInd] = i - stackInd
            
            # Add the current day to the stack to wait for a warmer day
            stack.append([t, i])
            
        return res