def main():
    while True:
      expression=input("expression")
      syntax_accuracy=check_syntax(expression)
      if syntax_accuracy=='correct syntax':
        value=tokenize(expression)
        print(value)
        answer=calculate(value)
        print(f'The value of the expression: {expression} is {answer}')
      else:
          print(syntax_accuracy)
    
def check_syntax(expression):
    open=0
    close=0
    for i in range(0,len(expression)):
        
        if expression[i] not in '0 1 2 3 4 5 6 7 8 9 * + - / () ^.':
            return 'invalid char'    
        elif expression[i]=='(':
            open+=1
        elif expression[i]==')':
            close+=1
        if close>open:
            return 'parenthises mismatch'
    if open != close:
        return 'unbalanced pranthesies'
    else:
        return 'correct syntax'
        
def calculate(value):
        value=compute_brackets(value)
        #print(value)
        value=compute_operators(value)
        #print(value)
        value=compute_division(value)
       # print(value)
        value=compute_multiplication(value)
        #print(value)
        value=compute_addition_and_subscration(value)
        #3=print(value)
        
        return value[0]
def tokenize(expression):
    value=[]
    start=0
    end=0
    for i in range(len(expression)):
        if expression[i] in "()*+-/^":
            end=i
            if expression[start:end] != '':
             value.append(expression[start:end])
            if expression[i]=='-'and expression[i-1] in'+('  and i!=0:
               value.append('0')
               value.append(expression[i])
            else:
                   value.append(expression[i])
            start=i+1

    if end!= len(expression)-1:
     value.append(expression[start:])
    if value[0] in '+-':
        value=['0']+value[:]
    if value[-1] in '+-':
        value=value[:]+['0']     
    return value
def compute_brackets(value):
    while '(' in value:
     open=0
     close=0
     for i in range(0,len(value)):
        if value[i]=='(':
            if open==0:
             first_bracket=i
            open +=1
        elif value[i]==')':
            close+=1
            if open==close:
                bracket=calculate(value[first_bracket+1:i])
                value=update_value(bracket,value,first_bracket,i)
                break
    return value
def update_value(changed_number,value,start_to_remove,end_to_remove):
    
    return value[:start_to_remove] + [changed_number] + value[end_to_remove + 1:]
def compute_operators(value):
    while '^' in value:
        for i in range(0,len(value)):
            if value[i]=='^':
                changed_number=float(value[i-1])**float(value[i+1])
                value=update_value(changed_number,value,i-1,i+1)
                break
    return value
def compute_division(value):
    while '/' in value:
        for i in range(0,len(value)):
            if value[i]=='/':
                changed_number=float(value[i-1])/float(value[i+1])
                value=update_value(changed_number,value,i-1,i+1)
                break
    return value
def compute_multiplication(value):
    while '*' in value:
        for i in range(0,len(value)):
            if value[i]=='*':
                changed_number=float(value[i-1])*float(value[i+1])
                value=update_value(changed_number,value,i-1,i+1)
                break
    return value
def compute_addition_and_subscration(value):
    while '+'in value or '-' in value:
        for i in range(0,len(value)):
            if value[i]=='+':
                changed_number=float(value[i-1])+float(value[i+1])
                value=update_value(changed_number,value,i-1,i+1)
                break
            elif value[i]=='-':
                 #print(i)
                 #print(value)
                 changed_number=float(value[i-1])-float(value[i+1])
                 value=update_value(changed_number,value,i-1,i+1)
                 break
    return value


        
if __name__=='__main__':
    main()