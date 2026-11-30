class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        for char in s:
            if char == ']':
                line = self.get_line_from_stack(stack)
                stack.extend(line)
            else:
                stack.append(char)
        return "".join(stack)

    
    def get_line_from_stack(self, stack: list) -> str:
        line = []
        while stack[-1] != '[':
            line.append(stack.pop())
        stack.pop()
        
        n = []
        while stack and stack[-1].isdigit():
            n.append(stack.pop())
        n = int("".join(n[::-1]))

        return n * "".join(line[::-1])