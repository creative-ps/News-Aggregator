import operator


OPERATORS = {'+', '-', '/', '*'}
PRECEDENCE = {'/': 2, '*': 2, '+': 1, '-': 1}
x = '50 + 30 / 2 + 4 - 15'.split()

l = len(x)
print(x[0])
def infix_to_postfix(tokens):
    operatorStack = []
    output = []
    for token in tokens:
        if token.isdigit():
            output.append(token)
        else:
            if token in operatorStack:
                if PRECEDENCE[operatorStack[-1]] >= PRECEDENCE[token]:
                    tkn = operatorStack.pop()
                    output.append(tkn)   
            operatorStack.append(token)

    while operatorStack:
            tokn = operatorStack.pop()
            output.append(tokn)
    return  output
            

evalvar = infix_to_postfix(x)

y = '( ( 8 + ( 6 * ( 4 - ( 2 + 1 ) ) ) ) / ( 3 + ( 9 - ( 5 * 1 ) ) ) ) * ( 7 - ( 2 * ( 3 + ( 1 + 1 ) ) ) ) + 10 / ( 4 - ( 1 + 1 ) )'.split()

def infix_to_postfix_brckt(tokens):
    operatorStack = []
    output = []
    for token in tokens:
        if token.isdigit():
            output.append(token)
        elif token == '(':
            operatorStack.append(token)
        elif token == ')':
            while True:
                if operatorStack[-1] == '(':
                    operatorStack.pop() # removed '('
                    return False
                itm1 = operatorStack.pop()
                output.append(itm1)
        else:
            if operatorStack and operatorStack[-1] != '(':
                if PRECEDENCE[operatorStack[-1]] >= PRECEDENCE[token]:
                    tkn = operatorStack.pop()
                    output.append(tkn) 
            else:      
                operatorStack.pop() # removed '('
                operatorStack.append(token)


    while operatorStack:
            tokn = operatorStack.pop()
            output.append(tokn)
    return  output


def evaluate_expression(dta):
     stk = []
     for itm in dta:
        if itm.isdigit():
            stk.append(itm)
        else:
            b1 = stk.pop()
            a1 = stk.pop()
            b = int(b1)
            a = int(a1)
            match itm:
                case '/':
                    stk.append(a/b)
                case '*':
                    stk.append(a*b)
                case '+':
                    stk.append(a+b)
                case '-':
                    stk.append(a-b)
     return stk

print(evaluate_expression(evalvar))

print(infix_to_postfix_brckt(y),"Y")
        
    
