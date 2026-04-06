import locale
locale.setlocale(locale.LC_ALL, '')

# 날짜 시간 데이터 포멧팅 함수
def format_datetime(value, fmt='%y년 %m월 %d날 %p %I:%M'):
    return value.strftime(fmt)