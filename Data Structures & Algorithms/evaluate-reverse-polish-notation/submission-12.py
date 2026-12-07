class Solution:
    def isNum(self, s):
        try:
            int(s)
            return True
        except ValueError:
            return False

    def evalRPN(self, tokens) -> int:
        stack = []
        for i in range(len(tokens)):
            if self.isNum(tokens[i]):
                stack.append(int(tokens[i]))
            else:

                n1, n2 = stack.pop(), stack.pop()

                if tokens[i] == '+':
                    stack.append(n1 + n2)
                elif tokens[i] == '-':
                    stack.append(n2 - n1)
                elif tokens[i] == '*':
                    stack.append(n1 * n2)
                elif tokens[i] == '/':
                    stack.append(int(float(n2) / n1))
        return stack.pop()
            


            



                 