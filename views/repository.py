import streamlit as st

def render_repository():
    st.markdown("""
        <style>
        /* Memaksa warna teks label radio button menjadi hitam gelap */
        div[data-testid="stRadio"] label p {
            color: #1E232A !important;
            font-weight: bold !important;
        }
        div[data-testid="stRadio"] {
            color: #1E232A !important;
        }
        
        /* Class khusus untuk setiap kategori (biar warna beda) */
        .card-modern {
            background-color: #FFF275 !important;
            border: 4px solid #1E232A !important;
            box-shadow: 8px 8px 0px #1E232A !important;
            padding: 25px;
            margin-bottom: 25px;
            border-radius: 4px;
        }
        .card-tradisional {
            background-color: #00C1A0 !important;
            border: 4px solid #1E232A !important;
            box-shadow: 8px 8px 0px #1E232A !important;
            padding: 25px;
            margin-bottom: 25px;
            border-radius: 4px;
        }
        .card-budaya {
            background-color: #87CEEB !important;
            border: 4px solid #1E232A !important;
            box-shadow: 8px 8px 0px #1E232A !important;
            padding: 25px;
            margin-bottom: 25px;
            border-radius: 4px;
        }
        
        /* Style badge kategori dan asal */
        .badge-kategori {
            background-color: #1E232A;
            color: white;
            border: 2px solid #1E232A;
            padding: 4px 10px;
            font-size: 11px;
            font-weight: bold;
            float: right;
            border-radius: 4px;
        }
        .badge-asal {
            background-color: #FFDE4D;
            color: #1E232A;
            border: 2px solid #1E232A;
            padding: 4px 10px;
            font-size: 11px;
            font-weight: bold;
            float: right;
            margin-right: 10px;
            border-radius: 4px;
        }
        </style>
    """, unsafe_allow_html=True)
    
    st.markdown("""
        <div style="text-align: center; margin-bottom: 30px;">
            <p style="font-size: 18px; font-weight: bold;"> Semua basis data materi kebudayaan dan olahraga yang tersimpan di dalam kecerdasan chatbot kami.</p>
        </div>
    """, unsafe_allow_html=True)
    
    search_query = st.text_input(" Cari materi repository...", placeholder="Ketik kata kunci (misal: Silat, Tari, Jawa, Sepak Bola...)")
    category = st.radio(" Pilih Kategori:", ["Semua", "Olahraga Modern", "Olahraga Tradisional", "Kebudayaan & Seni"], horizontal=True)
    

    data_repo = [
        # ==================== OLAHRAGA MODERN ====================
        {
            "Kategori": "Olahraga Modern",
            "Nama": "Sepak Bola",
            "Asal": "Inggris (Modern)",
            "Deskripsi": "Sepak bola adalah olahraga tim yang dimainkan oleh 11 pemain di setiap tim. Tujuan utamanya adalah memasukkan bola ke gawang lawan sebanyak-banyaknya. Permainan ini menggunakan bola bundar dan dimainkan di lapangan rumput berbentuk persegi panjang. Sepak bola menjadi olahraga paling populer di dunia dengan miliaran penggemar. Teknik dasar yang harus dikuasai antara lain passing (mengumpan), shooting (menembak), dribbling (menggiring), dan heading (menyundul).",
            "Aturan": "1. Durasi pertandingan 2x45 menit ditambah injury time.\n2. Hanya penjaga gawang (kiper) yang boleh menyentuh bola dengan tangan, itupun hanya di area kotak penalti.\n3. Pelanggaran seperti tackling keras dari belakang, handball sengaja, atau mendorong lawan akan dihukum tendangan bebas atau penalti.\n4. Kartu kuning diberikan sebagai peringatan, kartu merah untuk pengusiran (tim bermain dengan 10 orang).\n5. Offside terjadi jika pemain berada lebih dekat ke gawang lawan daripada bola dan pemain lawan saat dioper."
        },
        {
            "Kategori": "Olahraga Modern",
            "Nama": "Basket",
            "Asal": "Amerika Serikat",
            "Deskripsi": "Bola basket adalah olahraga tim yang dimainkan oleh 5 pemain per tim. Tujuannya adalah memasukkan bola ke keranjang ring lawan yang berada di ketinggian 3,05 meter. Permainan ini mengandalkan kecepatan, kelincahan, dan kerja sama tim. Teknik dasar meliputi dribbling (menggiring), passing (mengumpan), shooting (menembak), dan rebounding (merebut bola pantul).",
            "Aturan": "1. Pemain harus mendribel bola sambil bergerak, tidak boleh traveling (melangkah tanpa dribble).\n2. Poin: 3 poin jika tembakan dari luar garis tiga angka, 2 poin dari dalam garis, 1 poin dari free throw.\n3. Pelanggaran (foul) seperti mendorong atau memukul lawan akan dihukum free throw.\n4. Waktu serangan maksimal 24 detik (wajib menembak sebelum waktu habis).\n5. Pertandingan terdiri dari 4 kuarter, masing-masing 10-12 menit tergantung liga."
        },
        {
            "Kategori": "Olahraga Modern",
            "Nama": "Voli",
            "Asal": "Amerika Serikat",
            "Deskripsi": "Bola voli adalah olahraga yang dimainkan dua tim dengan masing-masing 6 pemain. Tujuannya adalah memukul bola melewati net agar jatuh di area lawan. Permainan ini mengandalkan kelincahan, loncatan, dan koordinasi tim. Teknik dasar meliputi servis, passing bawah, passing atas, smash, dan block.",
            "Aturan": "1. Setiap tim maksimal menyentuh bola 3 kali sebelum dikembalikan ke area lawan.\n2. Pemain tidak boleh menyentuh net saat bola sedang dimainkan.\n3. Servis harus dilakukan dari belakang garis lapangan.\n4. Rotasi pemain wajib dilakukan setiap kali tim berhasil memenangkan poin saat giliran servis.\n5. Sistem rally point: setiap bola mati menghasilkan poin untuk salah satu tim.\n6. Pertandingan dimenangkan oleh tim yang pertama mencapai 25 poin (dengan selisih minimal 2 poin)."
        },
        {
            "Kategori": "Olahraga Modern",
            "Nama": "F1 (Formula 1)",
            "Asal": "Internasional",
            "Deskripsi": "Formula 1 adalah ajang balap mobil kursi tunggal paling bergengsi di dunia. Mobil F1 mampu melaju dengan kecepatan lebih dari 350 km/jam. Balapan ini menguji kecepatan, strategi tim, dan ketahanan fisik pembalap. Sirkuit balapan tersebar di berbagai negara dengan karakter tikungan dan lintasan yang berbeda-beda.",
            "Aturan": "1. Balapan berlangsung sejauh 305 km atau maksimal 2 jam (mana yang lebih dulu).\n2. Pembalap harus melakukan pit stop minimal sekali untuk mengganti ban.\n3. Aturan bendera: kuning (hati-hati), merah (balapan berhenti), kotak-kotak (balapan selesai).\n4. Dilarang melebihi batas lintasan (track limits) berulang kali.\n5. Poin diberikan kepada 10 pembalap tercepat (25 poin untuk juara 1)."
        },
        {
            "Kategori": "Olahraga Modern",
            "Nama": "MotoGP",
            "Asal": "Internasional",
            "Deskripsi": "MotoGP adalah kejuaraan dunia balap motor prototipe tertinggi. Motor MotoGP memiliki mesin 1000cc dan mampu melaju hingga 360 km/jam. Balapan ini menguji kelincahan pembalap dalam bermanuver di tikungan tajam serta strategi balapan. Pembalap terkenal seperti Valentino Rossi dan Marc Marquez adalah legenda di ajang ini.",
            "Aturan": "1. Pembalap start dari posisi grid sesuai hasil kualifikasi (pole position di depan).\n2. Dilarang keluar dari jalur balap (track limits) lebih dari 3 kali.\n3. Balapan biasanya berlangsung 20-28 lap tergantung panjang sirkuit.\n4. Poin diberikan kepada 15 pembalap tercepat (25 poin untuk juara 1).\n5. Pembalap yang menyebabkan kecelakaan bisa mendapat penalti (long lap penalty atau ride through)."
        },
        
        # ==================== OLAHRAGA TRADISIONAL ====================
        {
            "Kategori": "Olahraga Tradisional",
            "Nama": "Pencak Silat",
            "Asal": "Sumatera & Jawa",
            "Deskripsi": "Pencak silat adalah seni bela diri asli Indonesia yang memadukan gerakan fisik, teknik pertahanan diri, dan unsur artistik. UNESCO telah mengakui pencak silat sebagai warisan budaya dunia tak benda. Silat tidak hanya mengajarkan teknik bertarung tetapi juga nilai-nilai spiritual, etika, dan estetika. Gerakan dalam silat terlihat indah dan mengalir seperti tarian, namun tetap mematikan jika digunakan untuk pertahanan diri.",
            "Aturan": "1. Pertandingan dibagi menjadi beberapa ronde (biasanya 3 ronde, masing-masing 2 menit).\n2. Dilarang menyerang area vital lawan seperti selangkangan, mata, tenggorokan, dan belakang kepala.\n3. Poin didapat jika berhasil mengenai sasaran dengan teknik bersih (tepat sasaran tanpa pelanggaran).\n4. Peserta harus mengenakan pelindung badan (body protector) dan sarung tangan.\n5. Pemenang ditentukan berdasarkan poin terbanyak atau jika lawan tidak bisa melanjutkan pertandingan."
        },
        {
            "Kategori": "Olahraga Tradisional",
            "Nama": "Egrang",
            "Asal": "Jawa Barat",
            "Deskripsi": "Egrang adalah permainan tradisional yang menggunakan dua bilah bambu panjang sebagai tumpuan kaki untuk berjalan di atasnya. Tinggi bambu bisa mencapai 1-2 meter. Permainan ini melatih keseimbangan, keberanian, dan kesabaran. Egrang sering dimainkan saat perayaan HUT Kemerdekaan RI atau acara desa. Di beberapa daerah, egrang juga dipertandingkan secara resmi.",
            "Aturan": "1. Pemain harus berdiri di atas bambu dengan kedua kaki.\n2. Pemain berjalan atau berlari menggunakan bambu menuju garis finish.\n3. Jika kaki menyentuh tanah sebelum finish, pemain harus memulai ulang dari awal.\n4. Pemenang adalah yang pertama mencapai garis finish dengan selamat tanpa jatuh.\n5. Dalam lomba estafet, tim harus bergantian menggunakan egrang secara bergantian."
        },
        {
            "Kategori": "Olahraga Tradisional",
            "Nama": "Tarik Tambang",
            "Asal": "Seluruh Indonesia",
            "Deskripsi": "Tarik tambang adalah olahraga tradisional beregu yang menguji kekuatan fisik dan kerja sama tim. Dua tim saling menarik tali dari ujung yang berlawanan. Permainan ini melambangkan persatuan dan kekompakan. Tarik tambang pernah menjadi cabang olahraga resmi di Olimpiade pada tahun 1900-1920. Di Indonesia, tarik tambang selalu hadir dalam lomba 17 Agustusan.",
            "Aturan": "1. Setiap tim biasanya berisi 8 orang (bisa lebih tergantung aturan).\n2. Tali dibagi tengah oleh garis batas di tanah.\n3. Tim dinyatakan menang jika berhasil menarik lawan melewati garis batas tengah.\n4. Dilarang melilitkan tali ke tubuh atau tangan (bisa menyebabkan cedera).\n5. Wasit akan menghentikan pertandingan jika ada tim yang terjatuh atau cedera."
        },
        {
            "Kategori": "Olahraga Tradisional",
            "Nama": "Panjat Pinang",
            "Asal": "Seluruh Indonesia",
            "Deskripsi": "Panjat pinang adalah perlombaan memanjat pohon pinang yang telah dilumuri pelumas (oli atau tanah liat) untuk mencapai hadiah yang digantung di puncak. Permainan ini sangat populer saat perayaan HUT Kemerdekaan RI. Panjat pinang melambangkan kerja sama tim, karena biasanya peserta akan saling memijak bahu teman untuk mencapai puncak. Hadiah yang diperebutkan bermacam-macam, mulai dari uang, pakaian, hingga alat elektronik.",
            "Aturan": "1. Peserta bisa bermain secara individu atau berkelompok (biasanya 5-10 orang).\n2. Dilarang menggunakan alat bantu tajam seperti pisau atau paku.\n3. Peserta harus memanjat dengan tangan kosong tanpa alas kaki.\n4. Tim yang berhasil mencapai puncak dan mengambil hadiah dinyatakan sebagai pemenang.\n5. Waktu terbatas (biasanya 15-30 menit)."
        },
        {
            "Kategori": "Olahraga Tradisional",
            "Nama": "Karapan Sapi",
            "Asal": "Madura, Jawa Timur",
            "Deskripsi": "Karapan sapi adalah tradisi pacuan sapi khas Madura. Sepasang sapi diikat ke kereta kayu kecil yang disebut 'kaleles' dan dipacu oleh seorang joki. Acara ini biasanya digelar usai panen tembakau sebagai ungkapan syukur dan hiburan rakyat. Karapan sapi sudah menjadi ikon budaya Madura yang terkenal hingga mancanegara. Suasana karapan sapi sangat meriah dengan iringan gamelan dan teriakan penonton.",
            "Aturan": "1. Sapi berlari di lintasan tanah sepanjang 100-200 meter.\n2. Joki berdiri di atas kereta sambil memegang ekor sapi untuk kendali.\n3. Dilarang menyakiti sapi secara berlebihan (seperti mencambuk terlalu keras).\n4. Pemenang ditentukan oleh waktu tempuh tercepat.\n5. Sapi yang keluar jalur akan didiskualifikasi."
        },
        {
            "Kategori": "Olahraga Tradisional",
            "Nama": "Lompat Batu (Hombo Batu)",
            "Asal": "Nias, Sumatera Utara",
            "Deskripsi": "Lompat batu atau Hombo Batu adalah tradisi dari Pulau Nias di mana seorang pemuda harus melompati tumpukan batu setinggi sekitar 2 meter sebagai ujian kedewasaan. Tradisi ini melambangkan keberanian, kekuatan fisik, dan kesiapan seorang pria untuk menjadi dewasa dan berkeluarga. Dulu, lompat batu juga menjadi syarat bagi pemuda Nias untuk menjadi prajurit. Sekarang, lompat batu menjadi atraksi wisata budaya yang spektakuler.",
            "Aturan": "1. Batu disusun vertikal setinggi 2 meter dengan lebar sekitar 1 meter.\n2. Pelompat harus berlari dari jarak tertentu untuk mendapat ancang-ancang.\n3. Dinyatakan berhasil jika melewati batu tanpa menyentuh puncaknya sama sekali.\n4. Dinyatakan gagal jika terjatuh di atas batu atau menyentuh batu dengan bagian tubuh mana pun.\n5. Setelah berhasil melompat, biasanya dilanjutkan dengan tarian perang."
        },
        {
            "Kategori": "Olahraga Tradisional",
            "Nama": "Gasing",
            "Asal": "Melayu & Nusantara",
            "Deskripsi": "Gasing adalah permainan tradisional mengadu putaran gasing yang terbuat dari kayu atau bambu. Pemain memutar gasing dengan tali lalu melepaskannya ke permukaan tanah. Gasing yang berputar paling lama atau yang berhasil menjatuhkan gasing lawan dinyatakan menang. Gasing memiliki berbagai bentuk dan ukuran, ada yang kecil seukuran kepalan tangan hingga raksasa puluhan kilogram.",
            "Aturan": "1. Setiap pemain memutar gasing secara bersamaan setelah aba-aba.\n2. Gasing yang berputar paling lama dinyatakan sebagai pemenang.\n3. Dalam mode bertarung, gasing yang berhasil menjatuhkan gasing lawan keluar arena menang.\n4. Dilarang menyentuh gasing yang sedang berputar dengan tangan.\n5. Arena biasanya berupa papan kayu atau tanah lapang."
        },
        {
            "Kategori": "Olahraga Tradisional",
            "Nama": "Sepak Takraw",
            "Asal": "Sulawesi & Sumatra",
            "Deskripsi": "Sepak takraw adalah permainan bola rotan yang dimainkan dengan kaki, kepala, dada, dan bahu. Tangan dilarang menyentuh bola. Permainan ini mirip dengan bola voli, tetapi menggunakan kaki untuk memukul bola. Sepak takraw sangat populer di Asia Tenggara, terutama Thailand, Malaysia, dan Indonesia. Teknik yang paling spektakuler adalah 'sepak sila' (mengangkat bola dengan kaki) dan 'smash' dengan kaki di atas kepala.",
            "Aturan": "1. Setiap tim terdiri dari 3 pemain.\n2. Bola rotan harus melewati net setinggi 1,52 meter untuk pria.\n3. Maksimal 3 kali sentuhan per tim sebelum bola dikembalikan.\n4. Pemain tidak boleh menyentuh bola dengan tangan sama sekali.\n5. Sistem rally point: setiap bola mati menghasilkan poin.\n6. Pertandingan dimenangkan oleh tim yang pertama mencapai 21 poin (selisih 2 poin)."
        },
        {
            "Kategori": "Olahraga Tradisional",
            "Nama": "Bentengan",
            "Asal": "Seluruh Indonesia",
            "Deskripsi": "Bentengan adalah permainan tradisional beregu yang mengandalkan strategi dan kecepatan lari. Setiap tim memiliki satu benteng (biasanya tiang atau tembok) yang harus dijaga sekaligus diincar oleh tim lawan. Pemain yang berhasil menyentuh benteng lawan tanpa tersentuh lawan dapat membebaskan teman yang tertawan. Permainan ini sangat populer pada tahun 90-an dan melatih kelincahan, kecepatan, serta kerja sama tim.",
            "Aturan": "1. Setiap tim memiliki 4-8 pemain dan satu benteng.\n2. Pemain yang tertangkap lawan akan ditawan di area benteng lawan.\n3. Pemain yang menyentuh benteng lawan tanpa tersentuh dapat membebaskan satu tawanan.\n4. Tim dinyatakan menang jika semua anggota tim berhasil menyentuh benteng lawan.\n5. Dilarang keluar dari area permainan yang sudah disepakati."
        },
        {
            "Kategori": "Olahraga Tradisional",
            "Nama": "Hadang (Gobak Sodor)",
            "Asal": "Jawa Tengah",
            "Deskripsi": "Hadang atau Gobak Sodor adalah permainan tradisional yang menggunakan garis-garis lapangan sebagai pembatas. Satu tim bertugas menjadi penjaga garis, sementara tim lain berusaha melewati garis tersebut tanpa tersentuh. Permainan ini menguji kelincahan, kecepatan refleks, dan strategi. Gobak sodor sangat populer di kalangan anak-anak desa karena tidak memerlukan alat khusus, cukup dengan kapur tulis untuk membuat garis di tanah.",
            "Aturan": "1. Lapangan dibuat dengan garis-garis horizontal dan vertikal.\n2. Tim penjaga berbaris di garis horizontal, setiap orang menjaga satu ruas.\n3. Tim penyerang harus melewati semua garis hingga garis terakhir.\n4. Jika seorang penyerang tersentuh penjaga, dia berganti peran menjadi penjaga.\n5. Tim penyerang dinyatakan menang jika minimal satu orang mencapai garis akhir tanpa tersentuh."
        },
        {
            "Kategori": "Olahraga Tradisional",
            "Nama": "Kasti",
            "Asal": "Seluruh Indonesia",
            "Deskripsi": "Kasti adalah permainan bola kecil yang menggunakan pemukul kayu dan teknik berlari antar pos. Permainan ini mirip dengan baseball tetapi dengan aturan yang lebih sederhana. Satu tim bertugas memukul bola dan lari antar pos, sementara tim lain berusaha menangkap bola dan menyentuh pelari. Kasti bisa dimainkan oleh anak-anak hingga dewasa dan biasanya satu tim terdiri dari 12 pemain.",
            "Aturan": "1. Tim pemukul mendapat giliran memukul bola yang dilempar oleh tim penjaga.\n2. Setelah memukul, pemukul harus lari ke pos-pos yang sudah ditentukan.\n3. Jika bola ditangkap langsung sebelum menyentuh tanah, pemukul dinyatakan mati.\n4. Pemukul mendapat poin jika berhasil kembali ke ruang bebas setelah memutari pos.\n5. Tim dengan poin terbanyak dinyatakan sebagai pemenang."
        },
        
        # ==================== KEBUDAYAAN & SENI ====================
        {
            "Kategori": "Kebudayaan & Seni",
            "Nama": "Reog Ponorogo",
            "Asal": "Ponorogo, Jawa Timur",
            "Deskripsi": "Reog Ponorogo adalah seni pertunjukan tari topeng raksasa berkepala singa yang dihiasi bulu merak (dadak merak). Topeng ini memiliki berat hingga 50 kg dan digigit oleh penari (pembarong) menggunakan gigi asli. Pertunjukan Reog juga menampilkan warok (pendekar berambut panjang) dan penari kuda lumping. Reog melambangkan keberanian, kekuatan spiritual, dan keagungan. Pertunjukan ini diiringi musik terompet, kendang, dan gong yang enerjik.",
            "Aturan": "1. Penari topeng singa (pembarong) harus menyangga topeng hingga 50 kg hanya dengan gigi.\n2. Dilarang menjatuhkan topeng saat menari.\n3. Pertunjukan biasanya berlangsung 30-60 menit.\n4. Warok harus menjaga kesucian diri sebelum tampil (tidak makan daging, tidak berhubungan intim).\n5. Reog biasanya ditampilkan di acara pernikahan, khitanan, atau hari besar nasional."
        },
        {
            "Kategori": "Kebudayaan & Seni",
            "Nama": "Wayang Kulit",
            "Asal": "Jawa & Yogyakarta",
            "Deskripsi": "Wayang kulit adalah seni pertunjukan bayangan boneka kulit kerbau yang dipimpin oleh seorang dalang. Dalang duduk di belakang layar putih yang disinari lampu blencong (lampu minyak), sehingga bayangan boneka terlihat oleh penonton. Wayang biasanya menceritakan epos Mahabharata dan Ramayana, tetapi juga bisa cerita lokal. Pertunjukan wayang bisa berlangsung semalam suntuk (sekitar 9 jam) dengan iringan gamelan. UNESCO telah mengakui wayang sebagai Masterpiece of Oral and Intangible Heritage.",
            "Aturan": "1. Dalang memainkan semua boneka, mengisi suara karakter, dan memimpin gamelan.\n2. Layar putih (kelir) dipasang dengan lampu blencong sebagai sumber bayangan.\n3. Pertunjukan biasanya digelar untuk upacara ruwatan (pembersihan nasib buruk) atau selamatan.\n4. Durasi pertunjukan bisa 3-9 jam tergantung acara.\n5. Penonton duduk di kedua sisi layar (ada yang lihat boneka, ada yang lihat bayangan)."
        },
        {
            "Kategori": "Kebudayaan & Seni",
            "Nama": "Batik",
            "Asal": "Pekalongan, Solo, Yogyakarta",
            "Deskripsi": "Batik adalah teknik pewarnaan kain dengan motif tradisional menggunakan lilin malam sebagai perintang warna. Proses pembuatan batik sangat panjang dan membutuhkan ketelitian tinggi. Batik tulis dibuat dengan canting (alat seperti pulsa yang berisi lilin panas) untuk melukis motif di kain. Batik cap menggunakan cap tembaga untuk mencetak motif. UNESCO telah menetapkan batik sebagai Warisan Kemanusiaan untuk Budaya Lisan dan Nonbendawi. Setiap motif batik memiliki filosofi mendalam, seperti motif parang (kekuasaan), kawung (kesucian), dan mega mendung (kesabaran).",
            "Aturan": "1. Proses batik: nglowong (melukis motif dengan lilin), ngiseni (mengisi detail motif), mbironi (menutup area dengan lilin), pewarnaan, dan pelorodan (penghilangan lilin).\n2. Setiap pewarnaan harus diikuti dengan pengeringan sempurna.\n3. Batik tulis lebih mahal daripada batik cap karena prosesnya lebih lama.\n4. Dilarang menggunakan zat pewarna kimia berbahaya untuk batik tradisional.\n5. Motif batik tertentu (seperti parang rusak) dulu hanya boleh dipakai oleh keraton."
        },
        {
            "Kategori": "Kebudayaan & Seni",
            "Nama": "Angklung",
            "Asal": "Jawa Barat",
            "Deskripsi": "Angklung adalah alat musik tradisional Sunda yang terbuat dari bambu dan dimainkan dengan cara digetarkan. Setiap angklung hanya menghasilkan satu nada, sehingga permainan angklung membutuhkan banyak pemain yang bekerja sama. Angklung melambangkan gotong royong dan kebersamaan. UNESCO telah mengakui angklung sebagai Warisan Budaya Dunia. Angklung terkenal dari Saung Angklung Udjo di Bandung yang masih melestarikan kesenian ini hingga sekarang.",
            "Aturan": "1. Setiap pemain memegang satu atau dua angklung dengan nada berbeda.\n2. Angklung digetarkan dengan cara digoyang-goyangkan (tangan kiri memegang, tangan kanan menggetarkan).\n3. Pemain harus membaca notasi dan menggetarkan angklung sesuai nada yang dibutuhkan.\n4. Permainan angklung bisa dimainkan sendiri (solo) dengan angklung melodis atau bersama-sama.\n5. Angklung biasanya dimainkan untuk mengiringi lagu daerah Sunda seperti 'Manuk Dadali'."
        },
        {
            "Kategori": "Kebudayaan & Seni",
            "Nama": "Tari Kecak",
            "Asal": "Bali",
            "Deskripsi": "Tari Kecak adalah tarian massal dari Bali yang dibawakan oleh puluhan pria telanjang dada dengan suara khas 'cak-cak-cak' tanpa iringan musik. Tarian ini diciptakan oleh seniman Bali bernama Wayan Limbak pada tahun 1930-an, terinspirasi dari ritual Sang Hyang (tarian trance). Tari Kecak menceritakan kisah Ramayana, khususnya adegan Dewi Shinta yang diculik Rahwana dan dibantu oleh Hanoman. Penonton akan disuguhi formasi lingkaran penari yang mengelilingi api.",
            "Aturan": "1. Penari duduk berbaris membentuk lingkaran, biasanya 3-4 baris konsentris.\n2. Semua penari mengeluarkan suara 'cak' secara serempak dengan ritme yang cepat.\n3. Tidak ada alat musik, hanya suara penari dan kadang suara gemerincing gelang kaki.\n4. Tari Kecak biasanya dipentaskan di panggung terbuka saat matahari terbenam.\n5. Durasi pertunjukan sekitar 1 jam."
        },
        {
            "Kategori": "Kebudayaan & Seni",
            "Nama": "Tari Piring",
            "Asal": "Minangkabau, Sumatera Barat",
            "Deskripsi": "Tari Piring adalah tarian tradisional Minangkabau yang menampilkan gerakan lincah sambil membawa piring di kedua tangan. Penari membawa piring yang berisi lilin atau kue, dan di akhir tarian piring-piring tersebut dilempar ke lantai dan diinjak-injak. Tari Piring melambangkan rasa syukur kepada dewa-dewa atas hasil panen yang melimpah. Gerakan dalam Tari Piring sangat dinamis, cepat, dan penuh energi, menggambarkan keceriaan petani saat panen.",
            "Aturan": "1. Penari membawa dua piring di masing-masing tangan.\n2. Piring bisa berisi lilin menyala atau potongan kue.\n3. Penari tidak boleh menjatuhkan piring sebelum waktunya.\n4. Di akhir tarian, piring dilempar ke lantai dengan gerakan khas.\n5. Penari kemudian menginjak pecahan piring dengan kaki telanjang (perlu keberanian)."
        },
        {
            "Kategori": "Kebudayaan & Seni",
            "Nama": "Tari Saman",
            "Asal": "Gayo, Aceh",
            "Deskripsi": "Tari Saman adalah tarian tradisional Aceh yang terkenal karena kecepatan dan kekompakan gerak tangan penarinya. Tarian ini dibawakan oleh 8-12 penari pria yang duduk berbaris berlutut sambil menyanyikan syair-syair berisi pesan agama dan kebersamaan. Tari Saman tidak menggunakan alat musik, hanya suara penari yang berpadu dengan tepuk tangan, tepuk dada, dan tepuk paha. UNESCO telah mengakui Tari Saman sebagai Warisan Budaya Dunia tak benda. Tari Saman sering ditampilkan untuk menyambut tamu kehormatan atau perayaan hari besar.",
            "Aturan": "1. Penari duduk berbaris berlutut, posisi badan tegap.\n2. Setiap penari harus hafal gerakan dan nyanyian tanpa komando.\n3. Kecepatan gerakan meningkat dari awal hingga akhir.\n4. Tidak ada alat musik, hanya suara mulut, tepuk tangan, tepuk dada, dan tepuk paha.\n5. Durasi tari Saman bisa 15-30 menit tergantung kebutuhan."
        },
        {
            "Kategori": "Kebudayaan & Seni",
            "Nama": "Gamelan",
            "Asal": "Jawa, Sunda, dan Bali",
            "Deskripsi": "Gamelan adalah ensembel musik tradisional yang menggunakan instrumen dari perunggu seperti gong, saron, bonang, kenong, dan kendang (drum). Gamelan memiliki dua sistem nada (laras), yaitu slendro (5 nada) dan pelog (7 nada). Gamelan mengiringi berbagai pertunjukan seni seperti wayang kulit, tari tradisional, dan upacara adat. Masyarakat Jawa percaya bahwa gamelan memiliki kekuatan magis dan spiritual. Setiap instrumen dalam gamelan harus dimainkan bersama-sama secara harmonis.",
            "Aturan": "1. Setiap pemain gamelan (niyaga) memegang satu atau dua instrumen.\n2. Pemain harus mengikuti komando dari pengendang (pemain kendang).\n3. Gamelan tidak boleh dimainkan sembarangan, ada etika dan ritual tertentu.\n4. Instrumen gamelan dianggap sakral dan disimpan di tempat khusus.\n5. Gamelan biasanya dimainkan untuk mengiringi pertunjukan yang berlangsung semalam suntuk."
        },
        {
            "Kategori": "Kebudayaan & Seni",
            "Nama": "Keris",
            "Asal": "Jawa & Nusantara",
            "Deskripsi": "Keris adalah senjata tradisional berbentuk belati bergelombang (berpamor) yang diyakini memiliki kekuatan spiritual. Keris dibuat oleh seorang empu (pandai besi) dengan proses ritual panjang, termasuk puasa dan tirakat. Setiap keris memiliki pamor (motif pada bilah) yang berbeda, seperti pamor beras wutah atau pamor udan mas. UNESCO telah mengakui keris sebagai Warisan Budaya Dunia. Keris bukan hanya senjata tetapi juga pusaka, simbol status sosial, dan benda ritual yang digunakan dalam upacara adat.",
            "Aturan": "1. Keris dibuat dengan bahan besi dan baja yang dicampur dengan nikel untuk menciptakan pamor.\n2. Proses pembuatan bisa memakan waktu berbulan-bulan hingga tahunan.\n3. Empu harus menjalani ritual khusus sebelum membuat keris (puasa, meditasi).\n4. Keris disimpan di tempat yang dihormati, tidak boleh diletakkan sembarangan.\n5. Pemilik keris biasanya melakukan ritual tertentu pada malam Jumat Kliwon untuk merawat keris."
        },
        {
            "Kategori": "Kebudayaan & Seni",
            "Nama": "Ondel-Ondel",
            "Asal": "Betawi, Jakarta",
            "Deskripsi": "Ondel-ondel adalah boneka raksasa setinggi sekitar 2,5 meter khas Betawi (Jakarta). Boneka ini dimainkan oleh satu orang yang masuk ke dalamnya. Ondel-ondel biasanya berpasangan: laki-laki (muka merah) dan perempuan (muka putih). Dulu, ondel-ondel digunakan sebagai tolak bala (menangkal roh jahat) di kampung-kampung Betawi. Sekarang, ondel-ondel menjadi maskot hiburan dan penyambutan tamu, sering diarak keliling kampung atau dipentaskan dalam perayaan budaya dengan iringan musik tanjidor (orkes Betawi).",
            "Aturan": "1. Boneka diangkat oleh satu orang dari dalam, dengan ikat pinggang di pinggang pemain.\n2. Pemain harus kuat karena boneka berat (sekitar 10-15 kg).\n3. Ondel-ondel berpasangan (laki-laki muka merah, perempuan muka putih).\n4. Diiringi musik tanjidor yang terdiri dari trompet, drum, dan gong.\n5. Penari ondel-ondel menari dengan gerakan gemulai mengikuti irama."
        }
    ]
    
    st.markdown("---")
    
    # Tampilkan card dengan warna sesuai kategori
    for item in data_repo:
        matches_category = (category == "Semua" or item["Kategori"] == category)
        matches_search = (
            search_query == "" or 
            search_query.lower() in item["Nama"].lower() or 
            search_query.lower() in item["Deskripsi"].lower() or
            search_query.lower() in item.get("Asal", "").lower()
        )
        
        if matches_category and matches_search:
            # Tentukan class card berdasarkan kategori
            if item["Kategori"] == "Olahraga Modern":
                card_class = "card-modern"
            elif item["Kategori"] == "Olahraga Tradisional":
                card_class = "card-tradisional"
            else:
                card_class = "card-budaya"
            
            st.markdown(f"""
                <div class="{card_class}">
                    <span class="badge-kategori">{item['Kategori']}</span>
                    <span class="badge-asal"> {item.get('Asal', 'Nusantara')}</span>
                    <h3 style="margin: 0 0 15px 0; font-size: 24px;"> {item['Nama']}</h3>
                    <p style="margin: 10px 0; line-height: 1.5; text-align: justify;">
                        <strong> Deskripsi:</strong> {item['Deskripsi']}
                    </p>
                    <p style="margin: 10px 0; line-height: 1.5; text-align: justify;">
                        <strong>Aturan / Cara Main:</strong><br>{item['Aturan']}
                    </p>
                </div>
            """, unsafe_allow_html=True)
    
    # Tambahan info jumlah data
    st.markdown("---")
    st.caption(f" Total {len(data_repo)} materi budaya dan olahraga Nusantara yang tersedia.")