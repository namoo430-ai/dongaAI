# workplay.py
USER_ID = "blue"  # 전역변수: 어디서든 사용 가능
USER_PWD = 1234  # 전역변수: 숫자형 데이터


def gugudan(dan):
    # 매개변수(dan)를 받아서 해당 단의 구구단을 출력합니다.
    print("workplay.py문서 gugudan(dan)함수")
    for i in range(1, 10):
        print(f"{dan} * {i} = {dan*i}")


def lotto():
    # 외부 입력 없이 정해진 로또 번호 리스트를 출력합니다.
    print("workplay.py문서 lotto()함수")
    data = [23, 41, 9, 16, 7, 35]
    print(data)


# 에러 예방을 위해 get_google_new 함수도 함께 정의해두는 것이 좋습니다.
def get_google_new(message, limit=5):
    print(f"get_google_new 함수 실행: {message} (제한: {limit})")


