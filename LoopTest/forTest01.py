# a=[1,2,3,4,5] => 리스트, 일종의 배열과 같은 의미

# i=1, i=2, i=3 ...
for i in [1,2,3,4,5]:
    print("반복문")

#for 변수 in range(종료값) => 변수가 0 ~ -1 까지 반복 /
for i in range(5):
    print(f"{i}-1까지 반복")

#for 변수 in range(초기, 종료, 증감값)
# 1~5까지 반복하여 숫자 출력
for i in range(1,6,1):
    print(f"{i}")