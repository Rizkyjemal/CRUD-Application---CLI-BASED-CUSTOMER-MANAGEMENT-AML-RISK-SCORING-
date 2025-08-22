## ========================================================================================================
## Nama Student     : RIZKY JEMAL SAFRYAN
## Program          : JC Data Science 32 - Purwadhika Jakarta
## Project          : Modul 1 - CRUD Application
## Title            : CLI-Based Customer Management and Risk Scoring System for AML Compliance
## Fitur Utama      : CRUD, Skor Risiko, Kategori Risiko.
## Tools            : Python CLI, List of Dictionary, Function, Looping, Conditional Statement, Regular Function, 

# ===========================================================================================================================
# OVERVIEW PROGRAM CLI-BASED CUSTOMER MANAGEMENT & AML RISK SCORING PURWADHIKA BANK
# ===========================================================================================================================
# Aplikasi ini adalah sistem manajemen nasabah berbasis CLI dan Anti-Money Laundering (AML).
# Fitur Utama:
# - CRUD data nasabah melalui menu READ, CREATE, UPDATE, DELETE
# - Otomatis hitung ulang risk score & kategori saat data pekerjaan, atau negara high-risk berubah
# Risk score dihitung dari faktor:
# - Pekerjaan high risk (+30), Usia <25 (+10), Negara high risk (+30), dan rentang gaji bulanan
# Kategori Risiko: 0–35 Rendah, 36–70 Menengah, 71–100 Tinggi
# ===========================================================================================================================

from tabulate import tabulate #library eksternal yang berfungsi membantu tampilan tabel yang rapi di console/terminal.

NasabahAML = [
    {"ID" : "MRS0001","nama" : "Muhammad Reyza Sadeva","usia": 24,"gender" : "L","negara" : "Turki","pekerjaan" : "Pengusaha","gaji_bulanan" : 300000000,"risk_score" : 75,"kategori_risiko" : "Tinggi"},
    {"ID" : "SIX0002","nama" : "Salman Ibadurrahman","usia": 25,"gender" : "L","negara" : "Portugal","pekerjaan" : "Content Creator","gaji_bulanan" : 20000000,"risk_score" : 45,"kategori_risiko" : "Menengah"},
    {"ID" : "ARA0003","nama" : "Attarik Ramadhan Abdullah","usia": 27,"gender" : "L","negara" : "Malaysia","pekerjaan" : "Pemain Sepak Bola","gaji_bulanan" : 250000000,"risk_score" : 65,"kategori_risiko" : "Menengah"},
    {"ID" : "MRX0004","nama" : "Muhammad Rizkie","usia": 21,"gender" : "L","negara" : "Indonesia","pekerjaan" : "Karyawan Swasta","gaji_bulanan" : 70000000,"risk_score" : 60,"kategori_risiko" : "Menengah"},
    {"ID" : "NAD0005", "nama": "Nadine Adyla Darmansyah", "usia": 26,"gender" : "P", "negara": "Nigeria", "pekerjaan": "Wiraswasta", "gaji_bulanan": 80000000, "risk_score":50, "kategori_risiko": "Menengah"},
    {"ID" : "HFH0006", "nama": "Harits Fauzan Harahap", "usia": 29,"gender" : "L", "negara": "Indonesia", "pekerjaan": "Pegawai Negeri", "gaji_bulanan": 12000000, "risk_score": 15, "kategori_risiko": "Rendah"},
    {"ID" : "LZX0007", "nama": "Lina Zhou", "usia": 34,"gender" : "P", "negara": "China", "pekerjaan": "Eksportir", "gaji_bulanan": 300000000, "risk_score": 95, "kategori_risiko": "Tinggi"},
    {"ID" : "AMX0008", "nama": "Aldebaran Mahatma", "usia": 31,"gender" : "L", "negara": "Panama", "pekerjaan": "Konsultan", "gaji_bulanan": 45000000, "risk_score": 90, "kategori_risiko": "Tinggi"},
    {"ID" : "SPB0009", "nama": "Shafa Putri Batubara", "usia": 23,"gender" : "P", "negara": "Singapura", "pekerjaan": "Data Analyst", "gaji_bulanan": 22000000, "risk_score": 25, "kategori_risiko": "Rendah"},
    {"ID" : "FMS0010", "nama": "Farrel Muhammad Sinatria", "usia": 30,"gender" : "L", "negara": "Afghanistan", "pekerjaan": "Freelancer", "gaji_bulanan": 150000000, "risk_score": 95, "kategori_risiko": "Tinggi"}
]

pekerjaan_high_risk = [
    "Politisi", "Pejabat Pemerintah", "Anggota Partai Politik", "Pengacara", "Advokat", "Notaris", "Konsultan Pajak",
    "Konsultan", "Importir", "Eksportir", "Content Creator",
]

negara_high_risk = [
    "Iran", "Afghanistan", "North Korea", "Myanmar", "Syria", "Panama", "Yemen", "Iraq", "Sudan", "Lebanon"
]

Genders = [["L","Laki-Laki"],
           ["P",'Perempuan']]

# == Fungsi untuk mengubah angka menjadi format Rupiah Indonesia == #
def format_rupiah(angka):                       
    angka_str = f"{int(angka):,}"               # Mengubah angka menjadi bilangan bulat (int) lalu memformatnya pakai tanda koma untuk pemisah ribuan
    angka_str = angka_str.replace(",", ".")     # Mengganti koma (,) menjadi titik (.) karena format Rupiah menggunakan titik untuk ribuan
    return "Rp." + angka_str + ",00"            # Menggabungkan 'Rp.' di depan, hasil angka, lalu menambahkan ',00' di belakang (supaya seperti format uang) 

# == Fungsi untuk generate id baru saat create data nasabah == #
def generate_id(nama, data_nasabah):                     
    kata_nama = nama.upper().split()                     # Mengubah nama jadi huruf besar semua, lalu dipecah per kata (list)

    while len(kata_nama) < 3:                            # Kalau nama kurang dari 3 kata, tambahkan "X" agar selalu ada 3 kata
        kata_nama.append("X")

    inisial = kata_nama[0][0] + kata_nama[1][0] + kata_nama[2][0]  # Ambil huruf pertama dari 3 kata → jadi inisial (misalnya ANDI SAPUTRA → "ASX")

    existing = []                                        # List kosong untuk menampung nomor ID yang sudah ada
    for n in data_nasabah:                               # Loop semua data nasabah yang sudah ada
        try:
            existing.append(int(n["ID"][3:]))            # Ambil angka dari ID lama (buang 3 huruf inisial di depan, sisakan angkanya)
        except:                                          # Kalau ada error (misalnya ID tidak sesuai format), lewati saja
            pass

    next_num = 1                                         # Default nomor urut pertama = 1
    if existing:                                         # Kalau sudah ada ID-ID sebelumnya
        next_num = max(existing) + 1                     # Ambil nomor terbesar, lalu tambah 1 untuk jadi ID baru

    return inisial + str(next_num).zfill(4)              # Gabungkan inisial + nomor urut (nomor dipaksa jadi 4 digit, misalnya 0001, 0002)

# == Fungsi untuk menghitung risk score nasabah == #
def hitung_risk_score(pekerjaan, usia, negara, gaji):
    risk_score = 0

    if pekerjaan in pekerjaan_high_risk: 
        risk_score += 30
    if usia < 25: 
        risk_score += 10
    if negara in negara_high_risk: 
        risk_score += 30

    if gaji < 5000000: 
        risk_score += 5
    elif gaji < 25000000: 
        risk_score += 15
    elif gaji < 50000000: 
        risk_score += 30
    elif gaji < 100000000: 
        risk_score +=50
    elif gaji < 150000000: 
        risk_score +=60
    else: 
        risk_score += 65

    return max(0, min(risk_score, 100))     # Batasi nilai akhir agar tidak <0 dan tidak >100

# == Fungsi untuk menentukan kategori risiko nasabah == #
def risk_category(score):
    if score <= 35:
        return "Rendah"
    elif score <= 70:
        return "Menengah"
    return "Tinggi"

# == Fungsi untuk memperbarui risk score dan kategori risiko seluruh nasabah == #
def refresh_risk_scores(ada_perubahan=False):
    for nasabah in NasabahAML:
        old_risk = nasabah["risk_score"]

        risk_score = hitung_risk_score(
            pekerjaan=nasabah["pekerjaan"],
            usia=nasabah["usia"],
            negara=nasabah["negara"],
            gaji=nasabah["gaji_bulanan"],
        )
        kategori = risk_category(risk_score)

        nasabah["risk_score"] = risk_score
        nasabah["kategori_risiko"] = kategori

        if ada_perubahan and risk_score != old_risk:
            print(f"PERINGATAN!  {nasabah['nama']} - Risk Score berubah: {old_risk} → {risk_score}")
            
# == Fungsi untuk menampilkan seluruh data nasabah AML dalam bentuk tabel == #
def data_nasabah():
    print("=== DATA NASABAH AML ===")
    row = []  
    for i in NasabahAML:
        row_copy = i.copy() 
        row_copy["gaji_bulanan"] = format_rupiah(row_copy["gaji_bulanan"])
        row.append(row_copy.values())

    print(tabulate(row, headers=["ID", "Nama", "Usia", "Gender", "Negara", "Pekerjaan", "Gaji Bulanan", "Risk Score", "Kategori Risiko"],tablefmt="fancy_grid"))

# ====================================
# READ 
# ====================================
def menu_read():
    try:
        user_input = int(input('''
=== READ / MENAMPILKAN DATA NASABAH AML - PURWADHIKA BANK ===

1. READ Seluruh Data Nasabah AML
2. READ Data Nasabah Berdasarkan Kategori Tertentu
3. READ Daftar High Risk (Pekerjaan / Negara)
4. Kembali ke Main Menu

Silahkan Input Pilihan Menu Yang Ingin Dituju: '''))
        if user_input == 1:
            read_seluruh_nasabah()
        elif user_input == 2:
            read_by_category()
        elif user_input == 3:
            read_daftar_highrisk() 
        elif user_input == 4:
            main_menu()
        else:
            print("!!! Pilihan tidak valid, silakan masukkan pilihan 1 - 4 !!!")
            menu_read()
    except ValueError:
        print("!!! Pilihan tidak valid, silakan masukkan pilihan 1 - 4 !!!")
        menu_read()

# == Fungsi READ 1 Menampilkan seluruh data nasabah AML == #
def read_seluruh_nasabah():   
    if NasabahAML:  
        data_nasabah()
        
        while True:
            pilihan = input("Apakah ingin mengurutkan data nasabah? (Y/N): ").strip().upper()
            if pilihan == "Y":
                read_mengurutkan_nasabah()
                return main_menu()
            elif pilihan == "N":
                return main_menu()
            else:
                print("Input tidak valid! Masukkan Y atau N.")
    else:
        print("Data Nasabah Kosong! Mohon Input Data Terlebih Dahulu!")
        return main_menu()

# == Fungsi READ 2 Mengurutkan data nasabah berdasarkan kategori tertentu (SPECIAL FEATURE!!!)
def read_mengurutkan_nasabah():
    while True:
        print('''
=== PILIH KATEGORI UNTUK MENGURUTKAN DATA ===
1. Nama Nasabah
2. Usia
3. Gaji Bulanan
4. Risk Score
5. Kembali ke Menu Sebelumnya
''')
        try:
            pilihan_kolom = int(input("Silahkan Input Pilihan Kategori Yang Ingin Diurutkan: (1-5): ").strip())
        except ValueError:
            print("Input tidak valid. Masukkan angka 1 sampai 5.")
            continue
        
        if pilihan_kolom == 1:
            key_sort = "nama"
        elif pilihan_kolom == 2:
            key_sort = "usia"
        elif pilihan_kolom == 3:
            key_sort = "gaji_bulanan"
        elif pilihan_kolom == 4:
            key_sort = "risk_score"
        elif pilihan_kolom == 5:
            return
        else:
            print("Pilihan tidak tersedia. Silakan pilih antara 1 - 5.")
            continue

        while True:
            print('''
=== PILIH URUTAN ===
1. Ascending (A - Z)
2. Descending (Z - A)
    ''')
            try:
                urutan = int(input("Silahkan Input Pilihan Menu Yang Ingin Dituju (1-2): ").strip())
            except ValueError:
                print("Input tidak valid. Masukkan angka pilihan 1 atau 2.")
                continue

            if urutan == 1:
                reverse_order = False
            elif urutan == 2:
                reverse_order = True
            else:
                print("Pilihan tidak tersedia. Masukkan pilihan 1 atau 2.")
                continue

            #  Variable Sorting (Menggunakan lambda function)
            hasil_sort = sorted(NasabahAML, key=lambda x: x[key_sort], reverse=reverse_order)

            print("\nData Nasabah Setelah Diurutkan:")
            nasabah_sort = []
            for i in hasil_sort:
                row = i.copy()
                row["gaji_bulanan"] = format_rupiah(row["gaji_bulanan"])
                nasabah_sort.append(row.values())
            print(tabulate(nasabah_sort,headers=["ID", "Nama", "Usia", "Gender", "Negara", "Pekerjaan", "Gaji Bulanan", "Risk Score", "Kategori Risiko"],tablefmt="fancy_grid"))
            return

# == Fungsi Pilihan Menampilkan data nasabah berdasarkan kategori tertentu == #
def read_by_category():
    while True:
        try:
            user_input = int(input('''
=== READ BERDASARKAN KATEGORI TERTENTU ===

1. Berdasarkan Nama
2. Berdasarkan Kategori Risiko
3. Berdasarkan Jenis Kelamin (L/P)
4. Kembali ke Menu Read

Silahkan Input Pilihan Menu Yang Ingin Dituju: ''').strip())

            if user_input == 1:
                read_nasabah_tertentu()
            elif user_input == 2:
                read_kategori_risiko()
            elif user_input == 3:
                read_jeniskelamin_nasabah()
            elif user_input == 4:
                return menu_read()
            else:
                print("Pilihan tidak tersedia. Masukkan angka 1 - 4.")
        except ValueError:
            print("Input tidak valid. Masukkan angka pilihan 1 - 4.")

# == Fungsi READ 3 Mencari dan Menampilkan data nasabah berdasarkan nama nasabah == #
def read_nasabah_tertentu():
    if not NasabahAML:
        print("Data Nasabah Kosong! Mohon Input Data Terlebih Dahulu!")
        return menu_read()

    while True:
        keyword = input("Masukkan nama nasabah yang ingin dicari: ").strip()

        if keyword == "":
            print("Nama tidak boleh kosong!")
            continue

        keyword_lower = keyword.lower()

        if not keyword_lower.replace(" ", "").isalpha():
            print("Nama hanya boleh berisi huruf!")
            continue

        kata_input = keyword_lower.split()

        hasil_cari = []

        for nasabah in NasabahAML:
            nama_parts = nasabah["nama"].lower().split()  

            validasi_nama = True
            for kata in kata_input:
                if kata not in nama_parts:
                    validasi_nama = False
                    break  

            if validasi_nama:
                row = nasabah.copy()
                row["gaji_bulanan"] = format_rupiah(row["gaji_bulanan"])
                hasil_cari.append(row.values())

        if len(hasil_cari) > 0:
            print("\nData Nasabah Ditemukan:")
            print(tabulate(
                hasil_cari,
                headers=["ID", "Nama", "Usia", "Gender", "Negara", "Pekerjaan", "Gaji Bulanan", "Risk Score", "Kategori Risiko"],
                tablefmt="fancy_grid"
            ))
            return  
        else:
            print("Data tidak ditemukan untuk nama tersebut.")
            return menu_read()
        
# == Fungsi READ 4 Menampilkan nasabah berdasarkan kategori risiko == #
def read_kategori_risiko():
    print("\n=== READ DATA BERDASARKAN KATEGORI RISIKO ===")
    print("1. Rendah\n2. Menengah\n3. Tinggi\n4. Kembali ke Menu Read")

    while True:
        try:
            user_input = int(input("Masukkan pilihan kategori risiko (1/2/3): ").strip())
        except ValueError:
            print("Input Tidak Valid. Masukkan pilihan 1 - 4.")
            continue

        if user_input == 1:
            kategori_dicari = "Rendah"
            break
        elif user_input == 2:
            kategori_dicari = "Menengah"
            break
        elif user_input == 3:
            kategori_dicari = "Tinggi"
            break
        elif user_input == 4:
            return menu_read()
        else:
            print("Pilihan Tidak Tersedia. Masukkan piihan 1 - 4: ")

    hasil = []
    for nasabah in NasabahAML:
        if nasabah["kategori_risiko"] == kategori_dicari:
            nasabah_duplikat = nasabah.copy()
            nasabah_duplikat["gaji_bulanan"] = format_rupiah(nasabah_duplikat["gaji_bulanan"])
            hasil.append(nasabah_duplikat.values())

    if hasil:
        print(f"\nData nasabah dengan kategori risiko: {kategori_dicari}")
        print(tabulate(hasil,headers=["ID", "Nama", "Usia", "Gender", "Negara", "Pekerjaan", "Gaji Bulanan", "Risk Score", "Kategori Risiko"],tablefmt="fancy_grid"))
    else:
        print(f"Tidak ditemukan nasabah dengan kategori risiko '{kategori_dicari}'.")

# == Fungsi READ 5 Menampilkan data nasabah berdasarkan jenis kelamin == #
def read_jeniskelamin_nasabah():
    while True:
        print("\n=== Pilihan Jenis Kelamin ===")
        print(tabulate(Genders,["Gender", "Keterangan"], tablefmt="fancy_grid"))

        gender_input = input("Masukkan jenis kelamin yang ingin dicari (L/P): ").strip().upper()

        if gender_input != "L" and gender_input != "P":
            print("Input tidak valid. Silakan masukkan 'L' atau 'P'.")
            continue

        hasil = []
        for nasabah in NasabahAML:
            if nasabah["gender"].upper() == gender_input:
                nasabah_duplikat = nasabah.copy()
                nasabah_duplikat["gaji_bulanan"] = format_rupiah(nasabah_duplikat["gaji_bulanan"])
                hasil.append(nasabah_duplikat.values())
        if hasil:
            print("\nData nasabah berdasarkan gender yang ditemukan:")
            print(tabulate(hasil, ["ID", "Nama", "Usia", "Gender", "Negara", "Pekerjaan", "Gaji Bulanan", "Risk Score", "Kategori Risiko"], tablefmt="fancy_grid"))
        else:
            print("Tidak ditemukan nasabah dengan jenis kelamin tersebut.")
        
        break  

# == Fungsi Menampilkan piihan daftar high risk == #
def read_daftar_highrisk():
    while True:
        try:
            pilih = int(input('''
=== READ DAFTAR HIGH RISK ===

1. READ Pekerjaan High Risk
2. READ Negara High Risk
3. Kembali

Silahkan Input Pilihan Menu Yang Ingin Dituju (1-3): ''').strip())
        except ValueError:
            print("Input Tidak Valid. Masukkan Angka Pilihan 1-3: ")
            continue

        if pilih == 1:
            read_pekerjaan_highrisk()
            return main_menu()
        elif pilih == 2:
            read_negara_highrisk()
            return main_menu()
        elif pilih == 3:
            return menu_read()
        else:
            print("Pilihan Tidak Tersedia. Masukkan pilihan 1-3: ")

# == Fungsi READ 6 Menampilkan daftar pekerjaan high risk dari list pekerjaan high risk == #
def read_pekerjaan_highrisk():
    print("\n=== Daftar Pekerjaan Berisiko Tinggi ===")

    if len(pekerjaan_high_risk) > 0:
        table = []
        nomor = 1
        for pekerjaan in pekerjaan_high_risk:
            tabel_pekerjaan = [nomor, pekerjaan]
            table.append(tabel_pekerjaan)
            nomor += 1
        print(tabulate(table, headers=["No", "Pekerjaan"], tablefmt="fancy_grid"))
    else:
        print("Daftar pekerjaan berisiko tinggi kosong!")
    
# == Fungsi READ 7 Menampilkan daftar negara high risk dari list negara high risk == #
def read_negara_highrisk():
    print("\n=== Daftar Negara Berisiko Tinggi ===")

    if len(negara_high_risk) > 0:
        table = []
        nomor = 1
        for negara in negara_high_risk:
            tabel_negara = [nomor, negara]
            table.append(tabel_negara)
            nomor += 1
        print(tabulate(table, headers=["No", "Negara"], tablefmt="fancy_grid"))
    else:
        print("Daftar negara berisiko tinggi kosong!")

# ====================================
# CREATE 
# ====================================
def menu_create():
    try:
        user_input = int(input('''
=== CREATE / MENAMBAHKAN DATA NASABAH AML - PURWADHIKA BANK ===

1. CREATE Data Nasabah Baru
2. CREATE Data Negara High Risk
3. CREATE Data Pekerjaan High Risk
4. Kembali ke Main Menu

Silahkan Input Pilihan Menu Yang Ingin Dituju (1 - 4): '''))
        
        if user_input == 1:
            create_nasabah_baru()
        elif user_input == 2:
            create_negara_high_risk()
        elif user_input == 3:
            create_pekerjaan_high_risk()
        elif user_input == 4:
            main_menu()
        else:
            print("Pilihan Tidak Tersedia. Masukkan pilihan 1 - 4.")
            menu_create()
    except ValueError:
        print("Input tidak valid. Masukkan angka pilihan 1 - 4.")
        menu_create()

# == Fungsi CREATE 1 Menambahkan data nasabah baru == #
def create_nasabah_baru():
    print("\n=== TAMBAH DATA NASABAH BARU ===")

    # Input nama
    while True:
        nama = input("Masukkan nama lengkap: ").strip().title() 
        if nama and nama.replace(" ", "").isalpha():
            break
        print("Nama hanya boleh huruf dan tidak boleh kosong!")

    # Input usia
    while True:
        try:
            usia = int(input("Masukkan usia: ").strip())
            if usia > 0:
                break
            print("Usia harus lebih dari 0!")
        except ValueError:
            print("Usia harus berupa angka!")

    # Input gender
    while True:
        print("\n=== Pilihan Jenis Kelamin ===")
        print(tabulate(Genders, headers=["Kode", "Keterangan"], tablefmt="fancy_grid"))
        gender = input("Masukkan jenis kelamin (L/P): ").strip().upper()
        if gender == "L" or gender == "P":
            break
        else:
            print("Input tidak valid. Masukkan 'L' atau 'P'.")

    # Input negara
    while True:
        negara = input("Masukkan negara asal: ").strip().title()
        if negara and negara.replace(" ", "").isalpha():
            break
        print("Negara hanya boleh huruf dan tidak boleh kosong!")

    # Input pekerjaan
    while True:
        pekerjaan = input("Masukkan pekerjaan: ").strip().title()
        if pekerjaan and pekerjaan.replace(" ", "").isalpha():
            break
        print("Pekerjaan hanya boleh huruf dan tidak boleh kosong!")

    # Input gaji
    while True:
        try:
            gaji = int(input("Masukkan gaji bulanan: ").strip())
            if gaji >= 0:
                break
            print("Gaji tidak boleh negatif!")
        except ValueError:
            print("Gaji harus berupa angka!")

    # Generate ID Baru
    id_baru = generate_id(nama, NasabahAML)

    # Hitung risk score
    risk_score = hitung_risk_score(pekerjaan, usia, negara, gaji)

    # Kategori risiko
    kategori = risk_category(risk_score)

    # Data baru
    nasabah_baru = {
        "ID": id_baru,
        "nama": nama,
        "usia": usia,
        "gender": gender,
        "negara": negara,
        "pekerjaan": pekerjaan,
        "gaji_bulanan": gaji,
        "risk_score": risk_score,
        "kategori_risiko": kategori
    }

    # Tampilkan ringkasan
    tabel_nasabah_baru = nasabah_baru.copy()
    tabel_nasabah_baru["gaji_bulanan"] = format_rupiah(tabel_nasabah_baru["gaji_bulanan"])
    print("\n--- Ringkasan Data Nasabah Baru ---")
    print(tabulate([tabel_nasabah_baru.values()], headers=["ID", "Nama", "Usia", "Gender", "Negara", "Pekerjaan", "Gaji Bulanan", "Risk Score", "Kategori Risiko"], tablefmt="fancy_grid"))

    # Notifikasi risiko
    print("\nPERINGATAN FAKTOR RISIKO !!! :")
    if pekerjaan in pekerjaan_high_risk:
        print("- Pekerjaan termasuk berisiko tinggi")
    if negara in negara_high_risk:
        print("- Negara termasuk high risk")
    if gaji >= 50000000:
        print("- Gaji sangat besar, perlu pengawasan")
    elif gaji < 5000000:
        print("- Gaji sangat kecil, perlu perhatian")

    # Konfirmasi simpan
    while True:
        simpan = input("\nSimpan data ini? (Y/N): ").strip().upper()
        if simpan == "Y":
            NasabahAML.append(nasabah_baru)
            print("Data nasabah berhasil disimpan!")
            break
        elif simpan == "N":
            print("Data nasabah batal disimpan!")
            break
        else:
            print("Masukkan 'Y' untuk ya atau 'N' untuk tidak.")

    main_menu()

# == Fungsi CREATE 2 Menambahkan data negara high risk == #
def create_negara_high_risk():
    print("\n=== TAMBAH DATA NEGARA HIGH RISK ===")
    
    # Input negara baru
    while True:
        negara_baru = input("Masukkan nama negara yang ingin ditambahkan: ").strip().title()
        if negara_baru and negara_baru.replace(" ", "").isalpha():
            break
        print("Negara tidak boleh kosong dan harus berupa huruf.")

    # Cek duplikasi
    if negara_baru in negara_high_risk:
        print("Negara sudah ada dalam daftar risiko tinggi.")
        return menu_create()

    # Konfirmasi 
    while True:
        konfirmasi = input(f"Apakah Anda yakin ingin menambahkan '{negara_baru}' ke daftar negara risiko tinggi? (Y/N): ").strip().upper()
        if konfirmasi == "Y":
            negara_high_risk.append(negara_baru)
            print(f"'{negara_baru}' berhasil ditambahkan ke daftar risiko tinggi!")
            refresh_risk_scores(ada_perubahan=True)
            break
        elif konfirmasi == "N":
            print("Penambahan Negara dibatalkan!")
            break
        else:
            print("Masukkan 'Y' untuk ya atau 'N' untuk tidak.")

    return menu_create()

# == Fungsi CREATE 3 Menambahkan data pekerjaan high risk == #
def create_pekerjaan_high_risk():
    print("\n=== TAMBAH DATA PEKERJAAN HIGH RISK ===")
    
    # Input pekerjaan baru
    while True:
        pekerjaan_baru = input("Masukkan nama pekerjaan yang ingin ditambahkan: ").strip().title()
        if pekerjaan_baru and pekerjaan_baru.replace(" ", "").isalpha():
            break
        print("Pekerjaan tidak boleh kosong dan harus berupa huruf.")

    # Cek duplikasi
    if pekerjaan_baru in pekerjaan_high_risk:
        print("Pekerjaan sudah ada dalam daftar risiko tinggi.")
        return menu_create()

    # Konfirmasi sebelum simpan
    while True:
        konfirmasi = input(f"Apakah Anda yakin ingin menambahkan '{pekerjaan_baru}' ke daftar pekerjaan risiko tinggi? (Y/N): ").strip().upper()
        if konfirmasi == "Y":
            pekerjaan_high_risk.append(pekerjaan_baru)
            print(f"'{pekerjaan_baru}' berhasil ditambahkan ke daftar pekerjaan risiko tinggi!")
            refresh_risk_scores(ada_perubahan=True)
            break
        elif konfirmasi == "N":
            print("Penambahan pekerjaan dibatalkan!")
            break
        else:
            print("Masukkan 'Y' untuk ya atau 'N' untuk tidak.")

    return menu_create()

# ====================================
# UPDATE 
# ====================================
def menu_update():
    try:
        user_input = int(input('''
=== UPDATE / MENGUBAH DATA NASABAH AML - PURWADHIKA BANK ===\n
1. UPDATE Data Nasabah 
2. UPDATE Data Pekerjaan High Risk
3. UPDATE Data Negara High Risk
4. Kembali ke Main Menu\n
Silahkan Input Pilihan Menu Yang Ingin Dituju: '''))
        if (user_input == 1):
            update_data_nasabah()
        elif user_input == 2:
            update_pekerjaan_high_risk()
        elif user_input == 3:
            update_negara_high_risk()
        elif user_input == 4:
            main_menu()
        else:
            print("Pilihan Tidak Tersedia, Masukkan pilihan 1 - 4! ")
            menu_update()
    except ValueError:
        print("Input tidak valid, Mohon masukkan angka pilihan 1 - 4 ")
        menu_update() 

# == Fungsi UPDATE 1 Mengubah data nasabah berdasarkan ID dan kolom tertentu == #
def update_data_nasabah():
    print("\n=== UPDATE DATA NASABAH ===")

    if not NasabahAML:
        print("Data tidak tersedia! Mohon input data nasabah terlebih dahulu!")
        return menu_update()
    data_nasabah()

    id_update = input("Masukkan ID Nasabah yang ingin diubah: ").strip().upper()
    nasabah = None
    for item in NasabahAML:
        if item["ID"] == id_update:
            nasabah = item
            break

    if nasabah is None:
        print("Tidak ditemukan nasabah dengan ID tersebut!")
        return menu_update()

    nasabah_sebelum = nasabah.copy()
    nasabah_sebelum["gaji_bulanan"] = format_rupiah(nasabah_sebelum["gaji_bulanan"])
    print("\n--- Data Nasabah (Sebelum Update) ---")
    print(tabulate([nasabah_sebelum.values()],
        headers=["ID", "Nama", "Usia", "Gender", "Negara", "Pekerjaan", "Gaji Bulanan", "Risk Score", "Kategori Risiko"],
        tablefmt="fancy_grid"
    ))

    print('''
Pilih kolom yang ingin diubah:
1. Nama
2. Usia
3. Gender
4. Negara
5. Pekerjaan
6. Gaji Bulanan
7. Kembali ke Menu
''')
    try:
        kolom_input = int(input("Silahkan Input Pilihan Menu Yang Ingin Dituju: ").strip())
    except ValueError:
        print("Input Tidak Valid. Masukkan pilihan angka 1 - 7.")
        return update_data_nasabah()

    if kolom_input == 1:
        kolom = "nama"
    elif kolom_input == 2:
        kolom = "usia"
    elif kolom_input == 3:
        kolom = "gender"
    elif kolom_input == 4:
        kolom = "negara"
    elif kolom_input == 5:
        kolom = "pekerjaan"
    elif kolom_input == 6:
        kolom = "gaji_bulanan"
    elif kolom_input == 7:
        return menu_update()
    else:
        print("Input tidak valid. Masukkan angka pilihan 1 - 7.")
        return update_data_nasabah()

    if kolom == "nama":
        while True:
            nama_baru = input("Masukkan nama baru: ").strip().title()
            if nama_baru and nama_baru.replace(" ", "").isalpha():
                if nasabah["nama"].strip().title() == nama_baru:
                    print("UPDATE: Nama tidak berubah. Tidak ada yang perlu di-update.")
                    return menu_update()
                break
            print("Nama harus berupa huruf dan tidak boleh kosong!")

    elif kolom == "usia":
        while True:
            try:
                usia_baru = int(input("Masukkan usia baru: ").strip())
                if usia_baru > 0:
                    if nasabah["usia"] == usia_baru:
                        print("UPDATE: Usia tidak berubah. Tidak ada yang perlu di-update.")
                        return menu_update()
                    break
                print("Usia harus lebih dari 0!")
            except ValueError:
                print("Usia harus berupa angka!")

    elif kolom == "gender":
        while True:
            print(tabulate(Genders, headers=["Kode", "Keterangan"], tablefmt="fancy_grid"))
            gender_baru = input("Masukkan jenis kelamin baru (L/P): ").strip().upper()
            if gender_baru == "L" or gender_baru == "P":
                if nasabah["gender"].strip().upper() == gender_baru:
                    print(f"UPDATE: Gender sudah '{gender_baru}'. Tidak ada yang perlu di-update.")
                    return menu_update()
                break
            else:
                print("Input tidak valid. Masukkan L atau P.")

    elif kolom == "negara":
        while True:
            negara_baru = input("Masukkan negara baru: ").strip().title()
            if negara_baru and negara_baru.replace(" ", "").isalpha():
                if nasabah["negara"].strip().title() == negara_baru:
                    print("UPDATE: Negara tidak berubah. Tidak ada yang perlu di-update.")
                    return menu_update()
                break
            print("Negara harus berupa huruf dan tidak boleh kosong!")

    elif kolom == "pekerjaan":
        while True:
            pekerjaan_baru = input("Masukkan pekerjaan baru: ").strip().title()
            if pekerjaan_baru and pekerjaan_baru.replace(" ", "").isalpha():
                if nasabah["pekerjaan"].strip().title() == pekerjaan_baru:
                    print("UPDATE: Pekerjaan tidak berubah. Tidak ada yang perlu di-update.")
                    return menu_update()
                break
            print("Pekerjaan harus berupa huruf dan tidak boleh kosong!")

    elif kolom == "gaji_bulanan":
        while True:
            try:
                gaji_baru = int(input("Masukkan gaji bulanan baru: ").strip())
                if gaji_baru >= 0:
                    if nasabah["gaji_bulanan"] == gaji_baru:
                        print("UPDATE: Gaji bulanan tidak berubah. Tidak ada yang perlu di-update.")
                        return menu_update()
                    break
                print("Gaji tidak boleh negatif!")
            except ValueError:
                print("Gaji harus berupa angka!")

    print("\n--- KONFIRMASI UPDATE ---")
    if kolom == "nama":
        print(f"Ubah Nama: {nasabah['nama']} → {nama_baru}")
    elif kolom == "usia":
        print(f"Ubah Usia: {nasabah['usia']} → {usia_baru}")
    elif kolom == "gender":
        print(f"Ubah Gender: {nasabah['gender']} → {gender_baru}")
    elif kolom == "negara":
        print(f"Ubah Negara: {nasabah['negara']} → {negara_baru}")
    elif kolom == "pekerjaan":
        print(f"Ubah Pekerjaan: {nasabah['pekerjaan']} → {pekerjaan_baru}")
    elif kolom == "gaji_bulanan":
        print(f"Ubah Gaji: {format_rupiah(nasabah['gaji_bulanan'])} → {format_rupiah(gaji_baru)}")

    while True:
        jawab = input("Apakah Anda yakin ingin memperbarui data ini? (Y/N): ").strip().upper()
        if jawab == "Y":
            break
        elif jawab == "N":
            print("Update dibatalkan.")
            return menu_update()
        else:
            print("Masukkan 'Y' untuk ya atau 'N' untuk tidak.")

    if kolom == "nama":
        nasabah["nama"] = nama_baru
    elif kolom == "usia":
        nasabah["usia"] = usia_baru
    elif kolom == "gender":
        nasabah["gender"] = gender_baru
    elif kolom == "negara":
        nasabah["negara"] = negara_baru
    elif kolom == "pekerjaan":
        nasabah["pekerjaan"] = pekerjaan_baru
    elif kolom == "gaji_bulanan":
        nasabah["gaji_bulanan"] = gaji_baru

    old_score    = nasabah["risk_score"]
    old_kategori = nasabah["kategori_risiko"]

    risk_score   = hitung_risk_score(nasabah["pekerjaan"], nasabah["usia"], nasabah["negara"], nasabah["gaji_bulanan"])
    kategori     = risk_category(risk_score)

    nasabah["risk_score"]      = risk_score
    nasabah["kategori_risiko"] = kategori

    nasabah_update = nasabah.copy()
    nasabah_update["gaji_bulanan"] = format_rupiah(nasabah_update["gaji_bulanan"])
    print("\n--- Data Nasabah (Sesudah Update) ---")
    print(tabulate([nasabah_update.values()],headers=["ID", "Nama", "Usia", "Gender", "Negara", "Pekerjaan", "Gaji Bulanan", "Risk Score", "Kategori Risiko"],tablefmt="fancy_grid"))

    print("\nPERINGATAN FAKTOR RISIKO:")
    if nasabah["pekerjaan"] in pekerjaan_high_risk:
        print("- Pekerjaan termasuk berisiko tinggi")
    if nasabah["negara"] in negara_high_risk:
        print("- Negara termasuk high risk")
    if nasabah["gaji_bulanan"] >= 50000000:
        print("- Gaji sangat besar, perlu pengawasan")
    elif nasabah["gaji_bulanan"] < 5000000:
        print("- Gaji sangat kecil, perlu perhatian")

    if risk_score != old_score or kategori != old_kategori:
        print("\n--- PERUBAHAN RISK SCORE TERDETEKSI ---")
        if risk_score != old_score:
            print(f"Risk Score: {old_score} → {risk_score}")
        if kategori != old_kategori:
            print(f"Kategori Risiko: {old_kategori} → {kategori}")
    else:
        print("\nRisk Score & Kategori tidak berubah.")

    return menu_update()

# == Fungsi UPDATE 2 Mengubah daftar list pekerjaan high risk == #
def update_pekerjaan_high_risk():
    print("\n=== UPDATE DATA PEKERJAAN HIGH RISK ===")
    read_pekerjaan_highrisk()

    if not pekerjaan_high_risk:
        print("Tidak ada data pekerjaan untuk diubah!")
        return menu_update()

    while True:
        try:
            nomor = int(input("Masukkan nomor pekerjaan yang ingin diupdate (1 - {}): ".format(len(pekerjaan_high_risk))))
            if 1 <= nomor <= len(pekerjaan_high_risk):
                break
            else:
                print("Nomor di luar jangkauan. Silakan masukkan nomor yang sesuai.")
                return menu_update()
        except ValueError:
            print("Input tidak valid. Masukkan angka yang sesuai.")

    pekerjaan_lama = pekerjaan_high_risk[nomor - 1]
    print(f"Pekerjaan lama: {pekerjaan_lama}")

    while True:
        pekerjaan_baru = input("Masukkan pekerjaan baru: ").strip().title()
        if pekerjaan_baru != "" and pekerjaan_baru.replace(" ", "").isalpha():
            break
        print("Pekerjaan tidak boleh kosong dan hanya boleh berisi huruf.")

    while True:
        konfirmasi = input(f"\nApakah Anda yakin ingin mengganti '{pekerjaan_lama}' menjadi '{pekerjaan_baru}'? (Y/N): ").strip().upper()
        if konfirmasi == "Y":
            pekerjaan_high_risk[nomor - 1] = pekerjaan_baru
            print("\nData pekerjaan high risk berhasil diperbarui!")
            break
        elif konfirmasi == "N":
            print("\nPerubahan dibatalkan!")
            break
        else:
            print("Input tidak valid. Masukkan 'Y' untuk ya atau 'N' untuk tidak.")

    refresh_risk_scores(ada_perubahan=True)

    return menu_update()

# == Fungsi UPDATE 3 Mengubah daftar list negara high risk == #
def update_negara_high_risk():
    print("\n=== UPDATE DATA NEGARA HIGH RISK ===")
    read_negara_highrisk()

    if not negara_high_risk:
        print("Tidak ada data negara untuk diubah!")
        return menu_update()

    while True:
        try:
            nomor = int(input("Masukkan nomor negara yang ingin diupdate (1 - {}): ".format(len(negara_high_risk))))
            if 1 <= nomor <= len(negara_high_risk):
                break
            else:
                print("Nomor di luar jangkauan. Silakan masukkan nomor yang sesuai.")
                return menu_update()
        except ValueError:
            print("Input tidak valid. Masukkan angka yang sesuai.")

    negara_lama = negara_high_risk[nomor - 1]
    print(f"Negara lama: {negara_lama}")

    while True:
        negara_baru = input("Masukkan negara baru: ").strip().title()
        if negara_baru != "" and negara_baru.replace(" ", "").isalpha():
            break
        print("Negara tidak boleh kosong dan hanya boleh berisi huruf.")

    while True:
        konfirmasi = input(f"\nApakah Anda yakin ingin mengganti '{negara_lama}' menjadi '{negara_baru}'? (Y/N): ").strip().upper()
        if konfirmasi == "Y":
            negara_high_risk[nomor - 1] = negara_baru
            print("\nData negara high risk berhasil diperbarui!")
            break
        elif konfirmasi == "N":
            print("\nPerubahan dibatalkan!")
            break
        else:
            print("Input tidak valid. Masukkan 'Y' untuk ya atau 'N' untuk tidak.")

    refresh_risk_scores(ada_perubahan=True)

    return menu_update()

# ====================================
# DELETE 
# ====================================
def menu_delete():
    try:
        pilihan = int(input('''
=== DELETE / MENGHAPUS DATA NASABAH AML - PURWADHIKA BANK ===\n
1. DELETE Data Nasabah Berdasarkan ID
2. DELETE Data Pekerjaan High Risk
3. DELETE Data Negara High Risk
4. Kembali ke Main Menu\n
Silahkan Input Pilihan Menu Yang Ingin Dituju: '''))

        if pilihan == 1:
            delete_data_nasabah()
        elif pilihan == 2:
            delete_pekerjaan_high_risk()
        elif pilihan == 3:
            delete_negara_high_risk()
        elif pilihan == 4:
            return main_menu()
        else:
            print("Pilihan tidak valid. Masukkan angka 1 - 4.")
            menu_delete()
    except ValueError:
        print("Input harus berupa angka.")
        menu_delete()

# == Fungsi DELETE 1 Menghapus data nasabah AML berdasarkan ID
def delete_data_nasabah():
    print("\n=== HAPUS DATA NASABAH BERDASARKAN ID ===")

    if not NasabahAML:
        print('Data tidak tersedia! Mohon input data nasabah terlebih dahulu.')
        return menu_delete()
    data_nasabah()

    id_hapus = input("Masukkan ID Nasabah yang ingin dihapus: ").strip().upper()

    cari_id = -1
    for i, nasabah in enumerate(NasabahAML):
        if nasabah["ID"].strip().upper() == id_hapus:
            cari_id = i
            break

    if cari_id == -1:
        print("ID nasabah tidak ditemukan!")
        return menu_delete()

    hapus_nasabah = NasabahAML[cari_id].copy()
    hapus_nasabah["gaji_bulanan"] = format_rupiah(hapus_nasabah["gaji_bulanan"])
    print("\n--- Data yang akan dihapus ---")
    print(tabulate(
        [hapus_nasabah.values()],
        headers=["ID", "Nama", "Usia", "Gender", "Negara", "Pekerjaan", "Gaji Bulanan", "Risk Score", "Kategori Risiko"],
        tablefmt="fancy_grid"
    ))

    while True:
        konfirmasi = input(f"Apakah Anda yakin ingin menghapus nasabah di atas (ID {id_hapus})? (Y/N): ").strip().upper()
        if konfirmasi == "Y":
            NasabahAML.pop(cari_id)
            print("\nData nasabah berhasil dihapus!")
            break
        elif konfirmasi == "N":
            print("\nData Nasabah Batal Dihapus!")
            break
        else:
            print("Input tidak valid. Masukkan 'Y' untuk ya atau 'N' untuk tidak.")

    return menu_delete()

# == Fungsi DELETE 2 Menghapus data list pekerjaan high risk == #
def delete_pekerjaan_high_risk():
    print("\n=== HAPUS DATA PEKERJAAN HIGH RISK ===")
    read_pekerjaan_highrisk()  # tampilkan tabel sekali saja

    if not pekerjaan_high_risk:
        print("Tidak ada pekerjaan high risk untuk dihapus!")
        return menu_delete()

    try:
        nomor = int(input(f"Masukkan nomor pekerjaan yang ingin dihapus (1-{len(pekerjaan_high_risk)}): ").strip())
        if nomor < 1 or nomor > len(pekerjaan_high_risk):
            print("\nPilihan Tidak Tersedia.")
            return menu_delete()
    except ValueError:
        print("\nInput harus berupa angka.")
        return menu_delete()

    pekerjaan_dihapus = pekerjaan_high_risk[nomor - 1]

    while True:
        konfirmasi = input(f"Apakah anda yakin ingin menghapus '{pekerjaan_dihapus}' dari daftar? (Y/N): ").strip().upper()
        if konfirmasi == "Y":
            pekerjaan_high_risk.pop(nomor - 1)
            print("\nPekerjaan berhasil dihapus dari daftar!")
            refresh_risk_scores(ada_perubahan=True)
            break
        elif konfirmasi == "N":
            print("\nPenghapusan dibatalkan!")
            break
        else:
            print("\nInput tidak valid. Masukkan 'Y' untuk ya atau 'N' untuk tidak.")

    return menu_delete()

# == Fungsi DELETE 3 Menghapus data list negara high risk == #
def delete_negara_high_risk():
    print("\n=== HAPUS DATA NEGARA HIGH RISK ===")
    read_negara_highrisk()  # tampilkan tabel sekali saja

    if not negara_high_risk:
        print("Tidak ada negara high risk untuk dihapus!")
        return menu_delete()

    try:
        nomor = int(input(f"Masukkan nomor negara yang ingin dihapus (1-{len(negara_high_risk)}): ").strip())
        if nomor < 1 or nomor > len(negara_high_risk):
            print("\nPilihan Tidak Tersedia.")
            return menu_delete()
    except ValueError:
        print("\nInput harus berupa angka.")
        return menu_delete()

    negara_dihapus = negara_high_risk[nomor - 1]
    
    while True:
        konfirmasi = input(f"Apakah anda yakin ingin menghapus '{negara_dihapus}' dari daftar? (Y/N): ").strip().upper()
        if konfirmasi == "Y":
            negara_high_risk.pop(nomor - 1)
            print("\nNegara berhasil dihapus dari daftar!")
            refresh_risk_scores(ada_perubahan=True)
            break
        elif konfirmasi == "N":
            print("\nDELETE dibatalkan!")
            break
        else:
            print("\nInput tidak valid. Masukkan 'Y' untuk ya atau 'N' untuk tidak.")
    
    return menu_delete()

# === FUNGSI MAIN MENU === # 
def main_menu():
    try:
        user_input = int(input('''
=== SELAMAT DATANG DI SISTEM CLI CUSTOMER MANAGEMENT & AML PURWADHIKA BANK ===\n
1. READ / Menampilkan Data Nasabah 
2. CREATE / Menambahkan Data Nasabah
3. UPDATE / Mengubah Data Nasabah 
4. DELETE / Menghapus Data Nasabah
5. Exit program\n           
Silahkan Input Pilihan Menu Yang Ingin Dituju: '''))
        
        if user_input == 1: 
            menu_read()
        elif user_input == 2: 
            menu_create()
        elif user_input == 3: 
            menu_update()
        elif user_input == 4: 
            menu_delete()
        elif user_input == 5:
            print("Exiting Program, Thank You!")
            exit()
        else: 
            print("Pilihan tidak valid, Silakan masukkan pilihan 1 - 5")
            main_menu()

    except ValueError:
        print("Pilihan tidak valid, Silakan masukkan pilihan 1 - 5")
        main_menu()

##~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~##
## START THE PROGRAM FROM THE MAIN MENU FUNCTION
main_menu()
