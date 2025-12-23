#project smart transaction parser 
# data transaksi mentah dalam bentuk string yang berantakan, bersihkan, hitung total, dan siapkan ke dalma format yang siap dikirim ke tabel SQL
# mengubah ke bentuk key-value dilakukan untuk menjaga keterbacaan data sekalipun datanya berubah selama labelnya sesuai dengan valuenya maka hasilnya akan sesuai
# dengan proses parsing pada string itu hasilnya jadi lebih tertata dan mudah dipahami


raw_transactions = [
    "ID:101 | Item:Laptop | Price:15000000 | Status:Success | Date:2023-10-01",
    "ID:102 | Item:Mouse | Price:250000 | Status:Pending | Date:2023/10/02",
    "ID:103 | Item:Keyboard | Price:750000 | Status:Success | Date:2023-10-03",
    "ID:104 | Item:Monitor | Price:2000000 | Status:Failed | Date:2023/10/04",
    "ID:105 | Item:Headset | Price:500000 | Status:Success | Date:2023-10-05"
]


def clean_data(data_list):
    cleaned = [] # untuk simpan nilai hasil akhir yang telah dipisahkan
    total_revenue = 0

    for row in data_list:
        # STEP 1 : potong string berdasarkan pemisah " | "
        potongan_awal = row.split(" | ")

        # STEP 2 : potong based on ":"
        item_data = {} # 5 elemen awal diubah menjadi dictionary (berpasangan)
        for item in potongan_awal:
            key_value = item.split(":")

            #key_value[0] adalah nama (ID, Item, Price)
            #key_value[1] adalah nama (ID-10x, Monitor, 15000000)
            key = key_value[0]
            value = key_value[1]

            # STEP 3 ubah status ke uppercase
            if key == 'Status':
                value = value.upper()

            # STEP 4 ubah price value ke int agar bisa dijumlahkan
            if key == 'Price':
                value = int(value)

            # STEP 5 replace "/" menjadi "-"
            if key == 'Date':
                value = value.replace("/", "-")
            
            #masukkan ke dalam dictionary item_data
            item_data[key] = value #untuk tiap key untuk elemen 1 maka value nya dari 1 itu juga. ex: "ID : 101", "Item : Monitor"
       
        #STEP 6 hanya status yang SUCCESS saja yang diinput
        #simpan dictionary yang sudah dibuat ke dalam list cleaned (list utama)
        #hanya input data yang pricenya lebih dari 500000
        if item_data['Status'] == "SUCCESS":
            cleaned.append(item_data)
            total_revenue += item_data['Price']
    
    return cleaned, total_revenue


def generate_queries(cleaned_data):
    #list untuk menampung string-string SQL
    queries = []
    # jadi untuk setiap data yang ada pada cleaned akan kita buat query otomatis untuk input ke dalam db nya

    for data in cleaned_data:
        query = f"INSERT INTO transactions (id, item, price, status, date) VALUES ({data['ID']}, '{data['Item']}', {data['Price']}, '{data['Status']}', '{data['Date']}');"
        queries.append(query)
    return queries

#panggil fungsinya
hasil_bersih, total = clean_data(raw_transactions)
daftar_sql = generate_queries(hasil_bersih) # ini variabel yang akan menyimpan queries yang digunakan

#tampilkan hasilnya
for data in hasil_bersih:
    print(data)
print(f"Total Pendapatan: {total}")

#tampilkan queries yang akan diinput ke database
for sql in daftar_sql:
    print(sql)