#문제1  HTTP 상태코드 해석기
#구사항- 상태코드를 정수로 입력받아 의미를 출력하세요.
# - 200: OK - 요청 성공
# - 201: Created - 리소스 생성 성공
# - 400: Bad Request - 잘못된 요청
# - 401: Unauthorized - 인증 필요
# - 403: Forbidden - 접근 권한 없음
# - 404: Not Found - 리소스 없음
# - 500: Internal Server Error
# - 서버 내부 오류
# - 그 외: Unknown Status Code 출력
# - 추가: 2xx(성공), 4xx(클라이언트 오류), 5xx(서버 오류) 계열도 함께 안내

404 = int(input(404("not found 접근 권한 없음")))