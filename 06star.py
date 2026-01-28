# 0star.py

# 해결1] for반복문에 for 중첩
# 해결2] while 반복 한번 
# 해결3] while반복문에  while중첩
"""
★         1행  1열
★★       2행   2열
★★★      3행  3열
★★★★    4행  4열
★★★★★  5행  5열
"""

for i in range(1, 6):
    print("⭐" * i)

i=0
while i<=5 :
    print("⭐" * i)
    i=i+1

print()
print()

for k in range(1,6) :
    for j in range(0,k,1):
        print("⭐",end=" ")
    print()
print()

for k in range(5) :
    for j in range(5):
        print("⭐",end=" ")
    print()
        


    