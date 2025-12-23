import os

class SistemMahasiswaIPTS:
    def __init__(self, data):
        self.database = data
        self.prodi = "S1 Pendidikan Vokasional Informatika"
        self.kampus = "Institut Pendidikan Tapanuli Selatan"

    def cari_data(self, keyword):
        """Pencarian fleksibel di semua kolom (NIM, Nama, atau Alamat)"""
        hasil = []
        key = keyword.strip().upper()
        for mhs in self.database:
            if (key in mhs['nim'].upper() or 
                key in mhs['nama'].upper() or 
                key in mhs['alamat'].upper()):
                hasil.append(mhs)
        return hasil

    def tampilkan_terurut(self, kriteria):
        """Mengurutkan data secara keseluruhan berdasarkan kriteria tertentu"""
        return sorted(self.database, key=lambda x: x[kriteria].upper())

def main():
    # DATA LENGKAP MAHASISWA (1-89) BERDASARKAN FILE PDF
    data_lengkap = [
        {"nim": "24150001", "nama": "ABDUL GANI HARAHAP", "alamat": "Huta Lombang"},
        {"nim": "24150002", "nama": "ADELIYA RIDO", "alamat": "Pintupadang Julu"},
        {"nim": "24150003", "nama": "ADI RAMA LASE", "alamat": "Sihoring Koring Lk. Vii"},
        {"nim": "24150004", "nama": "AFRIANI", "alamat": "Pargarutan Dolok"},
        {"nim": "24150005", "nama": "AGNES ANGELA SITUMEANG", "alamat": "Nauli"},
        {"nim": "24150006", "nama": "AGUSTINA RITONGA", "alamat": "Kuala Simpang"},
        {"nim": "24150007", "nama": "AHMAD ZALALUDDIN FADIL HASIBUAN", "alamat": "Sayur Matinggi"},
        {"nim": "24150008", "nama": "ALI YANUS HALAWA", "alamat": "Rianiate"},
        {"nim": "24150009", "nama": "ALYA RAYHANI SIREGAR", "alamat": "Siunggam Tonga"},
        {"nim": "24150010", "nama": "AQIL MUFLIH DAHLAN HUTASUHUT", "alamat": "Jl. Mesjid Dusun. Lingkungan Ii"},
        {"nim": "24150011", "nama": "ARNELLA YOLANDA SARI DONGORAN", "alamat": "Saba Batang Miha"},
        {"nim": "24150012", "nama": "ASWAD NASUTION", "alamat": "Manuncang"},
        {"nim": "24150013", "nama": "DAHLIANA HASIBUAN", "alamat": "Aek Pining"},
        {"nim": "24150014", "nama": "DEWI LESTARI", "alamat": "Muara Tais I"},
        {"nim": "24150015", "nama": "DIKI SOPIAN", "alamat": "Bonda Kase"},
        {"nim": "24150016", "nama": "DORLAN PARDOMUAN HARAHAP", "alamat": "Lembah Lubuk Manik"},
        {"nim": "24150017", "nama": "EGI SAIDAH", "alamat": "Muara Soma"},
        {"nim": "24150018", "nama": "EGY FADIL LUBIS", "alamat": "Jl. Raja Inal Siregar"},
        {"nim": "24150019", "nama": "ELSA ROSLAINI HARAHAP", "alamat": "Paran Padang"},
        {"nim": "24150020", "nama": "FANI LESTARI HARAHAP", "alamat": "Pargarutan Jae"},
        {"nim": "24150021", "nama": "HELDA ZASKIA MATONDANG", "alamat": "Huta Holbung"},
        {"nim": "24150022", "nama": "HERDIAN SALEH RAMBE", "alamat": "Gumbot"},
        {"nim": "24150023", "nama": "INDAH LESTARI", "alamat": "JI.I.Bonjol Gg.Halim Lk. Vii"},
        {"nim": "24150024", "nama": "INDUN RAMBE", "alamat": "Pijor Koling"},
        {"nim": "24150025", "nama": "IRMA KHAIRUYANNI", "alamat": "Huta Holbung"},
        {"nim": "24150026", "nama": "JELITA / RAHMA HARAHAP", "alamat": "Janji Mauli"},
        {"nim": "24150027", "nama": "KELVIN ARNANDO RANGKUTI", "alamat": "Sayur Matinggi"},
        {"nim": "24150028", "nama": "LINDA", "alamat": "Lubuk Bondar"},
        {"nim": "24150029", "nama": "LINDUNG TANJUNG", "alamat": "Padang Lancat"},
        {"nim": "24150030", "nama": "MARTINA DERA MARBUN", "alamat": "Bronjong I"},
        {"nim": "24150031", "nama": "MUHAMMAD RAFLI", "alamat": "Malintang Julu"},
        {"nim": "24150032", "nama": "NELSON LAOLI", "alamat": "Sihuik-Huik"},
        {"nim": "24150033", "nama": "NUR KHOIRIAH SIMAMORA", "alamat": "Padang Bujur"},
        {"nim": "24150034", "nama": "NUR MALA NASUTION", "alamat": "Sigagan"},
        {"nim": "24150035", "nama": "RISKA FEBRIANI TANJUNG", "alamat": "Aek Haruaya"},
        {"nim": "24150036", "nama": "RIZKY AMELIA HSB", "alamat": "Hulim"},
        {"nim": "24150037", "nama": "SITI FADILAH SIREGAR", "alamat": "Parjalihotan Baru"},
        {"nim": "24150038", "nama": "TAUFIK", "alamat": "Sayur Matinggi"},
        {"nim": "24150039", "nama": "WAHIDA FITRI HARAHAP", "alamat": "Simarpinggan"},
        {"nim": "24150040", "nama": "WIDYA PUTRI ANDINI SIREGAR", "alamat": "Gunung Tua Jae"},
        {"nim": "24150041", "nama": "WILLY SAFITRI SIREGAR", "alamat": "Wek Iii Batang Toru"},
        {"nim": "24150042", "nama": "WIRANTO DOLOK SARIBU", "alamat": "Ujung Batu IV"},
        {"nim": "24150043", "nama": "YOHANA TRIFENA SIMANJUNTAK", "alamat": "Sisoma"},
        {"nim": "24150044", "nama": "ABDULLAH RIDHO NAINGGOLAN", "alamat": "JI. Tanobato Gg. Rezeki"},
        {"nim": "24150045", "nama": "ADI KURNIAWAN PANE", "alamat": "Manunggang Jae"},
        {"nim": "24150046", "nama": "AISAH SIREGAR", "alamat": "Pargarutan Julu"},
        {"nim": "24150047", "nama": "ALAMSYAH ALPAZ", "alamat": "JI. Dr. Payungan Dit"},
        {"nim": "24150048", "nama": "AMELIA SYAHWANI LUMBAN TOBING", "alamat": "Napa"},
        {"nim": "24150049", "nama": "ARYANSYAH HASAN JAMBAK", "alamat": "Kampung Padang"},
        {"nim": "24150050", "nama": "DEA ANGGIA RAMBE", "alamat": "Siborna Bunut"},
        {"nim": "24150051", "nama": "DESWITA MAHARANI SAPUTRI", "alamat": "Aek Pining"},
        {"nim": "24150052", "nama": "DIAH ADMAWIYAH HARAHAP", "alamat": "Paran Dolok Mardomu"},
        {"nim": "24150053", "nama": "EKA YUNITA", "alamat": "Pasar Lama Sipaho"},
        {"nim": "24150054", "nama": "EVA MARISKA", "alamat": "Aek Haminjon"},
        {"nim": "24150055", "nama": "FAJAR AKBAR", "alamat": "JI. P. Ali Basa Gg. Kamboja"},
        {"nim": "24150056", "nama": "FARIS AUDAH KAMAL", "alamat": "Padangsidimpuan"},
        {"nim": "24150057", "nama": "FITRA AYU SIREGAR", "alamat": "Tinjoman Lama"},
        {"nim": "24150058", "nama": "FITRAH SIREGAR", "alamat": "Sabungan Jae"},
        {"nim": "24150059", "nama": "KHAIDIR SALEH NASUTION", "alamat": "Jl. Imam Bonjol Gg. Teladan Lk. I"},
        {"nim": "24150060", "nama": "LAILA HASIBUAN", "alamat": "Pasar Simundol"},
        {"nim": "24150061", "nama": "MAHIRUL FAZRY", "alamat": "Bintuju"},
        {"nim": "24150062", "nama": "MAWADDAH HSB", "alamat": "Desa Hulim"},
        {"nim": "24150063", "nama": "MUHAMMAD FADLY", "alamat": "Lingkungan Iv Pargarutan Baru"},
        {"nim": "24150064", "nama": "MUHAMMAD HATTA RAMADHAN SIREGAR", "alamat": "JI.Kenanga Gg Afiat"},
        {"nim": "24150065", "nama": "NAFISA MEVIANA HARAHAP", "alamat": "Panobasan Lombang"},
        {"nim": "24150066", "nama": "NITA PAUJIAH HARAHAP", "alamat": "Batang Tura Sirumambe"},
        {"nim": "24150067", "nama": "NUR SAKINAH LUBIS", "alamat": "Jl. Raya Angkola Julu"},
        {"nim": "24150068", "nama": "NURCAHAYA GULTOM", "alamat": "Jl. Kol. Bangun Siregar Ling. Iv"},
        {"nim": "24150069", "nama": "PINKAN FEBIOLA", "alamat": "Malombu"},
        {"nim": "24150070", "nama": "PUTRI RAHMA DHANI HARAHAP", "alamat": "Panompuan Jae"},
        {"nim": "24150071", "nama": "RAHMAT WAHID", "alamat": "Jl. Kenanga Gg. Abadi"},
        {"nim": "24150072", "nama": "RIRIN SAFITRI NASUTION", "alamat": "Huta Tonga"},
        {"nim": "24150073", "nama": "ROUDHOTHUL ZANNAH", "alamat": "Goti"},
        {"nim": "24150074", "nama": "SAWITRI SIREGAR", "alamat": "Simangambat Julu"},
        {"nim": "24150075", "nama": "SITI ROIMA", "alamat": "Jl. Jend. Sudirman Gg. Swadaya"},
        {"nim": "24150076", "nama": "SOPIA ULFA HARAHAP", "alamat": "Tahalak Ujung Gading"},
        {"nim": "24150077", "nama": "SUCI AMINAH SIREGAR", "alamat": "Paran Dolok Mardomu"},
        {"nim": "24150078", "nama": "TOGA RIANDI NAPITUPULU", "alamat": "Lumban Pinasa"},
        {"nim": "24150079", "nama": "WIBI PRATIWI", "alamat": "Aek Pining"},
        {"nim": "24150080", "nama": "WILDAN HABIBI HARAHAP", "alamat": "Pasar Sibuhuan"},
        {"nim": "24150081", "nama": "YOEL SYAHPUTRA", "alamat": "Lumban Pinasa"},
        {"nim": "24150082", "nama": "YULIA RAHMADANI SIREGAR", "alamat": "Pargarutan Julu"},
        {"nim": "24150083", "nama": "RISKI BAYU ANDRIAN", "alamat": "Muara Sigama"},
        {"nim": "24150084", "nama": "YUSUF HALOMOAN HARAHAP", "alamat": "Rondaman Dolok"},
        {"nim": "24150085", "nama": "FARIDA SARI LUBIS", "alamat": "Huta Baru"},
        {"nim": "24150086", "nama": "IVAN PRATAMA LUBIS", "alamat": "Jl. Jenderal Sudirman No 28 Wek I"},
        {"nim": "24150087", "nama": "JONI FIRMANSYAH SIREGAR", "alamat": "Hajoran"},
        {"nim": "24150088", "nama": "RIZKY S. PERDANA PUTRA SIREGAR", "alamat": "Jl. Bersama VIA LK. II Losung Batu"},
        {"nim": "24152001", "nama": "YULIO OMAR MANTOYA SARAGIH", "alamat": "Sibolga"}
    ]

    app = SistemMahasiswaIPTS(data_lengkap)

    while True:
        print(f"\n{'='*80}")
        print(f"{app.kampus:^80}")
        print(f"{app.prodi:^80}")
        print(f"{'='*80}")
        print(" [1] Pencarian Fleksibel (NIM/Nama/Alamat)")
        print(" [2] Tampilkan Keseluruhan (Urut NIM/NPM)")
        print(" [3] Tampilkan Keseluruhan (Urut Nama)")
        print(" [4] Tampilkan Keseluruhan (Urut Alamat)")
        print(" [5] Keluar")
        
        pilihan = input("\nPilih Menu (1-5): ")

        if pilihan == '1':
            key = input("\nMasukkan keyword pencarian: ")
            hasil = app.cari_data(key)
            print(f"\n{' HASIL PENCARIAN ':-^80}")
            if hasil:
                for m in hasil:
                    print(f" NIM: {m['nim']} | Nama: {m['nama']:<32} | Alamat: {m['alamat']}")
                print(f"{'-'*80}")
                print(f"Total Ditemukan: {len(hasil)} Mahasiswa")
            else:
                print(" Data tidak ditemukan.")
            input("\nTekan Enter untuk kembali ke menu...")

        elif pilihan in ['2', '3', '4']:
            kriteria = {'2': 'nim', '3': 'nama', '4': 'alamat'}[pilihan]
            label = kriteria.upper()
            
            data_terurut = app.tampilkan_terurut(kriteria)
            
            print(f"\n{' DAFTAR MAHASISWA TERURUT BERDASARKAN ' + label :^80}")
            print("-" * 80)
            for i, m in enumerate(data_terurut, 1):
                print(f" {i:2}. {m['nim']} | {m['nama']:<32} | {m['alamat']}")
            print("-" * 80)
            print(f"Total Database: {len(data_terurut)} Mahasiswa")
            input("\nTekan Enter untuk kembali ke menu...")

        elif pilihan == '5':
            print("\nTerima kasih. Program Sistem Informasi IPTS ditutup.")
            break
        else:
            print("\nPilihan tidak tersedia.")

if __name__ == "__main__":
    main()