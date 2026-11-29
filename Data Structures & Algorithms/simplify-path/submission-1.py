class Solution:
    def simplifyPath(self, path: str) -> str:
        now = ''
        stack = []

        for char in path + "/":
            if char == "/":
                if now == '.' or now == '':
                    now = ''
                elif now == '..':
                    if stack: stack.pop()
                else:
                    stack.append(now)
                now = ''
            else:
                now = now + char
        
        return "/" + "/".join(stack)