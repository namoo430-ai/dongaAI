# 01try.py
num = 0
try:
    num = int(input('숫자를 기술>>>'))
   
except:
    print('에러가 발생했습니다.정화한 테이터를 다시 입력하세요')
else:
    print('결제금액=', num*5 ) 

finally:
   print('열려라 참께~~~~')  