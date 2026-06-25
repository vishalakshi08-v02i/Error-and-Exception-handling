#Error handling
#syntax error
'''for i in range(10)
print(i)'''

#runtime error
'''a=int(input("a value"))
b=int(input("b value"))
print(a//b)'''

#logical error
'''a=10
if a<5:
    print("true")'''

#exception handling
'''while True:
    try:
        a=int(input("a value"))
        b=int(input("b value"))
        c=a//b
        print(c)
    except:
        print("exception is raised")
    else:
        print("no exceptions")
    finally:
        print("program ends.......")'''
