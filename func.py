# 함수(funciton)
# 함수란 어떤 기능을 하는 것으로 크게 이미 있는 함수와 직접 만든 합수가 있다

# def funciton_name(parameter):
#       codes...
#       return value[varable]

# 위 형식으로 함숭를 직접 만들 수 있으며 만든 함수 실행의 경 아래와 같음
#funcation_name(argument)

# patameter     : 함수 내부에서 사용하는 변수
# return        : 함수를 종료하며, 특정 값을 함수를 실행한 곳으로 돌려줄 수 있음
# argument      : 함수를 실행할 때 넘겨주는 값
# parameter, return, argument는 필수가 아님
# 함수를 정의할 때 parameter의 개수와 함수를 실행할때의 argument의 개수는 같아야 함


# def a():            # parameter, return이 없는 경우
#     print('hello')

# def b(name):
#     print(name,"hi")

# def c(a):
#     return a+10

# a()
# b("jeong")
# var = c(5)          # 보통 return이 있는 함수일 경우 변수랑 같이 사용
# print(var)
# b(var)


# ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++ #


# 함수를 선언 (정의), return을 사용한 경우
# def bmi_return(weight, height):
#     bmi = weight / height / height

#    return(bmi)

# return 없이 함수를 선언
# def bmi_no_return(weight, height):
#     bmi = weight / height / height

#     print(bmi)

# 함수를 호출(실행)
# print(bmi_no_return(67, 1.78))



# ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++ #


# return의 경우 보통 함수끼리 서로 값을 공유할 때 사용

# def check_score(score):         # 점수들중 50점 이상의 점수를 구분하여 리스트로 리턴
#     over = []
#     for i in score:
#         if(i >=50):
#             over.append(i)      # return을 i 안에 넣으면 반복하자마자 종료됨

#     return over

# def average(score):                # 평균을 구함
#     print(sum(score) / len(score))


# score = [51, 99, 78, 34, 75, 22, 12]
# over_50 = check_score(score)  # check_score 함수를 통해서 50점 이상인 점수를 over_50 변수에 저장
# print(over_50)
# average(over_50)              # 50점 이상의 점수의 평균을 구함


# ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++ #


# def welcome(name):      # 함수 만들기 
#     print('Hello',name)
#     return 'Bye'            # 리턴 만들기

# print(welcome('isaac'))         # welcome의 리턴 결과 보기



# ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++ #


# def say(name):
#     print(name, "님이 입장하셨습니다")

# say('park')
# say('kim')
# say('choi')
# say('yang')
# say('lee')
# say('gang')
# say('jo')


# ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++ #


# def star(i):
#     print('*'* i)

# for i in range(1, 10, 1):
#     star(i)


# ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++ #


