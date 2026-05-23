# Different patterns with outputs:

for i in range(1,6):
    for k in range(1,6-i):
        print(" ",end='')
    for j in range(1,i+1):
            print('*',end=' ')
    print()
print()
"""
(1)
    * 
   * * 
  * * * 
 * * * * 
* * * * * 
"""

for i in range(1,6):
    for k in range(1,6-i):
        print(" ",end='')
    for j in range(1,i+1):
            print(j,end=' ')
    print()
print()

'''
(2)
    1 
   1 2 
  1 2 3 
 1 2 3 4 
1 2 3 4 5 
'''

for i in range(1,6):
    for k in range(1,6-i):
        print(" ",end='')
    for j in range(1,i+1):
            print(i,end=' ')
    print()
print()
'''
(3)
    1 
   2 2 
  3 3 3
 4 4 4 4
5 5 5 5 5
'''

for i in range(1,6):
    for j in range(1,i+1):
        print(j,end=" ")
    print()
print()
'''
(4)
1
1 2
1 2 3
1 2 3 4
1 2 3 4 5
'''

for i in range(1,6):
    for j in range(i,6):
        print(j,end=" ")
    print()
print()

'''
(5)
1 2 3 4 5
2 3 4 5
3 4 5
4 5
5
'''

for i in range(1,6):
    for j in range(1,7-i):
        print(j,end=" ")
    print()

'''
(6)
1 2 3 4 5
1 2 3 4
1 2 3
1 2
1
'''