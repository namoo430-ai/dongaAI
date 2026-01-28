# 01try.py
num = 0
try:
    num = int(input('숫자를 기술>>>'))
   
except Exception as ex:
    print('에러:', ex)
    
else:
    print('결제금액=', num*5 ) 

finally:
   print('열려라 참께~~~~')  