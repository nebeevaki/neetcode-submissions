class Solution:
    def simplifyPath(self, path: str) -> str:
        now = ''
        stack = []

        for char in path + "/":
            if char == "/":
                if now == '..':
                    if stack: stack.pop()
                elif now != '.' and now != '':
                    stack.append(now)
                now = ''
            else:
                now += char
        
        return "/" + "/".join(stack)