# workGame.py

def zerg():
    print('zerg() 종족')
    print('Drone, Zergling, Hydralisk, Brood Lord\n')


def maple(season,cnt):
    print('메이플 시즌은', season)
    print('메이플 총 참여인원수', cnt)
    print('카이저, 제논, 카데나, 아크, 일리움\n')


# 376~377페이지 참고하시면 좋아
def add(a,b): #계산만 빨리 처리할 용도 
    total = a+b
    return total

# 같은문서에서 정의=기술=구현후
# 같은문서에서 호출
total = add(11,22)
print('총금액 =', total)
print('총금액 =', add(11,22))


def myTestpass(x,y) :
    message = '합격여부메세지'
    total = x+y
    avg = total//2
    if avg >= 70 :
        message = "축합격"
    else:
        message = "재시험"
    return message

# myTestpass 함수 호출해서 결과출력
kor =45 
eng =85
data = myTestpass(kor,eng)
print("당신의 시험결과는 🎉🎉🎉🎉",data,"🎉🎉🎉🎉")

