import streamlit as st
import mysql.connector
from mysql.connector import Error
import uuid
import re 

# DATA
DATA_NUSA = {
    # OLAHRAGA MODERN
    "sepak bola": {
        "definisi": "Sepak bola adalah olahraga tim yang dimainkan oleh 11 pemain di setiap tim. Tujuan utamanya adalah memasukkan bola ke gawang lawan sebanyak-banyaknya. Permainan ini menggunakan bola bundar dan dimainkan di lapangan rumput berbentuk persegi panjang. Sepak bola menjadi olahraga paling populer di dunia dengan miliaran penggemar. Teknik dasar yang harus dikuasai antara lain passing (mengumpan), shooting (menembak), dribbling (menggiring), dan heading (menyundul).",
        "aturan": "1. Durasi pertandingan 2x45 menit ditambah injury time.\n2. Hanya penjaga gawang (kiper) yang boleh menyentuh bola dengan tangan, itupun hanya di area kotak penalti.\n3. Pelanggaran seperti tackling keras dari belakang, handball sengaja, atau mendorong lawan akan dihukum tendangan bebas atau penalti.\n4. Kartu kuning diberikan sebagai peringatan, kartu merah untuk pengusiran (tim bermain dengan 10 orang).\n5. Offside terjadi jika pemain berada lebih dekat ke gawang lawan daripada bola dan pemain lawan saat dioper."
    },
    "basket": {
        "definisi": "Bola basket adalah olahraga tim yang dimainkan oleh 5 pemain per tim. Tujuannya adalah memasukkan bola ke keranjang ring lawan yang berada di ketinggian 3,05 meter. Permainan ini mengandalkan kecepatan, kelincahan, dan kerja sama tim. Teknik dasar meliputi dribbling (menggiring), passing (mengumpan), shooting (menembak), dan rebounding (merebut bola pantul).",
        "aturan": "1. Pemain harus mendribel bola sambil bergerak, tidak boleh traveling (melangkah tanpa dribble).\n2. Poin: 3 poin jika tembakan dari luar garis tiga angka, 2 poin dari dalam garis, 1 poin dari free throw.\n3. Pelanggaran (foul) seperti mendorong atau memukul lawan akan dihukum free throw.\n4. Waktu serangan maksimal 24 detik (wajib menembak sebelum waktu habis).\n5. Pertandingan terdiri dari 4 kuarter, masing-masing 10-12 menit tergantung liga."
    },
    "voli": {
        "definisi": "Bola voli adalah olahraga yang dimainkan dua tim dengan masing-masing 6 pemain. Tujuannya adalah memukul bola melewati net agar jatuh di area lawan. Permainan ini mengandalkan kelincahan, loncatan, dan koordinasi tim. Teknik dasar meliputi servis, passing bawah, passing atas, smash, dan block.",
        "aturan": "1. Setiap tim maksimal menyentuh bola 3 kali sebelum dikembalikan ke area lawan.\n2. Pemain tidak boleh menyentuh net saat bola sedang dimainkan.\n3. Servis harus dilakukan dari belakang garis lapangan.\n4. Rotasi pemain wajib dilakukan setiap kali tim berhasil memenangkan poin saat giliran servis.\n5. Sistem rally point: setiap bola mati menghasilkan poin untuk salah satu tim.\n6. Pertandingan dimenangkan oleh tim yang pertama mencapai 25 poin (dengan selisih minimal 2 poin)."
    },
    "f1": {
        "definisi": "Formula 1 adalah ajang balap mobil kursi tunggal paling bergengsi di dunia. Mobil F1 mampu melaju dengan kecepatan lebih dari 350 km/jam. Balapan ini menguji kecepatan, strategi tim, dan ketahanan fisik pembalap. Sirkuit balapan tersebar di berbagai negara dengan karakter tikungan dan lintasan yang berbeda-beda.",
        "aturan": "1. Balapan berlangsung sejauh 305 km atau maksimal 2 jam (mana yang lebih dulu).\n2. Pembalap harus melakukan pit stop minimal sekali untuk mengganti ban.\n3. Aturan bendera: kuning (hati-hati), merah (balapan berhenti), kotak-kotak (balapan selesai).\n4. Dilarang melebihi batas lintasan (track limits) berulang kali.\n5. Poin diberikan kepada 10 pembalap tercepat (25 poin untuk juara 1)."
    },
    "motogp": {
        "definisi": "MotoGP adalah kejuaraan dunia balap motor prototipe tertinggi. Motor MotoGP memiliki mesin 1000cc dan mampu melaju hingga 360 km/jam. Balapan ini menguji kelincahan pembalap dalam bermanuver di tikungan tajam serta strategi balapan. Pembalap terkenal seperti Valentino Rossi dan Marc Marquez adalah legenda di ajang ini.",
        "aturan": "1. Pembalap start dari posisi grid sesuai hasil kualifikasi (pole position di depan).\n2. Dilarang keluar dari jalur balap (track limits) lebih dari 3 kali.\n3. Balapan biasanya berlangsung 20-28 lap tergantung panjang sirkuit.\n4. Poin diberikan kepada 15 pembalap tercepat (25 poin untuk juara 1).\n5. Pembalap yang menyebabkan kecelakaan bisa mendapat penalti (long lap penalty atau ride through)."
    },
    
    # OLAHRAGA TRADISIONAL
    "pencak silat": {
        "definisi": "Pencak silat adalah seni bela diri asli Indonesia yang memadukan gerakan fisik, teknik pertahanan diri, dan unsur artistik. UNESCO telah mengakui pencak silat sebagai warisan budaya dunia tak benda. Silat tidak hanya mengajarkan teknik bertarung tetapi juga nilai-nilai spiritual, etika, dan estetika. Gerakan dalam silat terlihat indah dan mengalir seperti tarian, namun tetap mematikan jika digunakan untuk pertahanan diri.",
        "aturan": "1. Pertandingan dibagi menjadi beberapa ronde (biasanya 3 ronde, masing-masing 2 menit).\n2. Dilarang menyerang area vital lawan seperti selangkangan, mata, tenggorokan, dan belakang kepala.\n3. Poin didapat jika berhasil mengenai sasaran dengan teknik bersih (tepat sasaran tanpa pelanggaran).\n4. Peserta harus mengenakan pelindung badan (body protector) dan sarung tangan.\n5. Pemenang ditentukan berdasarkan poin terbanyak atau jika lawan tidak bisa melanjutkan pertandingan."
    },
    "egrang": {
        "definisi": "Egrang adalah permainan tradisional yang menggunakan dua bilah bambu panjang sebagai tumpuan kaki untuk berjalan di atasnya. Tinggi bambu bisa mencapai 1-2 meter. Permainan ini melatih keseimbangan, keberanian, dan kesabaran. Egrang sering dimainkan saat perayaan HUT Kemerdekaan RI atau acara desa. Di beberapa daerah, egrang juga dipertandingkan secara resmi.",
        "aturan": "1. Pemain harus berdiri di atas bambu dengan kedua kaki.\n2. Pemain berjalan atau berlari menggunakan bambu menuju garis finish.\n3. Jika kaki menyentuh tanah sebelum finish, pemain harus memulai ulang dari awal.\n4. Pemenang adalah yang pertama mencapai garis finish dengan selamat tanpa jatuh.\n5. Dalam lomba estafet, tim harus bergantian menggunakan egrang secara bergantian."
    },
    "tarik tambang": {
        "definisi": "Tarik tambang adalah olahraga tradisional beregu yang menguji kekuatan fisik dan kerja sama tim. Dua tim saling menarik tali dari ujung yang berlawanan. Permainan ini melambangkan persatuan dan kekompakan. Tarik tambang pernah menjadi cabang olahraga resmi di Olimpiade pada tahun 1900-1920. Di Indonesia, tarik tambang selalu hadir dalam lomba 17 Agustusan.",
        "aturan": "1. Setiap tim biasanya berisi 8 orang (bisa lebih tergantung aturan).\n2. Tali dibagi tengah oleh garis batas di tanah.\n3. Tim dinyatakan menang jika berhasil menarik lawan melewati garis batas tengah.\n4. Dilarang melilitkan tali ke tubuh atau tangan (bisa menyebabkan cedera).\n5. Wasit akan menghentikan pertandingan jika ada tim yang terjatuh atau cedera."
    },
    "panjat pinang": {
        "definisi": "Panjat pinang adalah perlombaan memanjat pohon pinang yang telah dilumuri pelumas (oli atau tanah liat) untuk mencapai hadiah yang digantung di puncak. Permainan ini sangat populer saat perayaan HUT Kemerdekaan RI. Panjat pinang melambangkan kerja sama tim, karena biasanya peserta akan saling memijak bahu teman untuk mencapai puncak.",
        "aturan": "1. Peserta bisa bermain secara individu atau berkelompok (biasanya 5-10 orang).\n2. Dilarang menggunakan alat bantu tajam seperti pisau atau paku.\n3. Peserta harus memanjat dengan tangan kosong tanpa alas kaki.\n4. Tim yang berhasil mencapai puncak dan mengambil hadiah dinyatakan sebagai pemenang.\n5. Waktu terbatas (biasanya 15-30 menit)."
    },
    "karapan sapi": {
        "definisi": "Karapan sapi adalah tradisi pacuan sapi khas Madura. Sepasang sapi diikat ke kereta kayu kecil yang disebut 'kaleles' dan dipacu oleh seorang joki. Acara ini biasanya digelar usai panen tembakau sebagai ungkapan syukur dan hiburan rakyat. Karapan sapi sudah menjadi ikon budaya Madura yang terkenal hingga mancanegara.",
        "aturan": "1. Sapi berlari di lintasan tanah sepanjang 100-200 meter.\n2. Joki berdiri di atas kereta sambil memegang ekor sapi untuk kendali.\n3. Dilarang menyakiti sapi secara berlebihan (seperti mencambuk terlalu keras).\n4. Pemenang ditentukan oleh waktu tempuh tercepat.\n5. Sapi yang keluar jalur akan didiskualifikasi."
    },
    "lompat batu": {
        "definisi": "Lompat batu atau Hombo Batu adalah tradisi dari Pulau Nias di mana seorang pemuda harus melompati tumpukan batu setinggi sekitar 2 meter sebagai ujian kedewasaan. Tradisi ini melambangkan keberanian, kekuatan fisik, dan kesiapan seorang pria untuk menjadi dewasa dan berkeluarga. Sekarang, lompat batu menjadi atraksi wisata budaya yang spektakuler.",
        "aturan": "1. Batu disusun vertikal setinggi 2 meter dengan lebar sekitar 1 meter.\n2. Pelompat harus berlari dari jarak tertentu untuk mendapat ancang-ancang.\n3. Dinyatakan berhasil jika melewati batu tanpa menyentuh puncaknya sama sekali.\n4. Dinyatakan gagal jika terjatuh di atas batu atau menyentuh batu dengan bagian tubuh mana pun.\n5. Setelah berhasil melompat, biasanya dilanjutkan dengan tarian perang."
    },
    "gasing": {
        "definisi": "Gasing adalah permainan tradisional mengadu putaran gasing yang terbuat dari kayu atau bambu. Pemain memutar gasing dengan tali lalu melepaskannya ke permukaan tanah. Gasing yang berputar paling lama atau yang berhasil menjatuhkan gasing lawan dinyatakan menang. Gasing memiliki berbagai bentuk dan ukuran, ada yang kecil seukuran kepalan tangan hingga raksasa puluhan kilogram.",
        "aturan": "1. Setiap pemain memutar gasing secara bersamaan setelah aba-aba.\n2. Gasing yang berputar paling lama dinyatakan sebagai pemenang.\n3. Dalam mode bertarung, gasing yang berhasil menjatuhkan gasing lawan keluar arena menang.\n4. Dilarang menyentuh gasing yang sedang berputar dengan tangan.\n5. Arena biasanya berupa papan kayu atau tanah lapang."
    },
    "sepak takraw": {
        "definisi": "Sepak takraw adalah permainan bola rotan yang dimainkan dengan kaki, kepala, dada, dan bahu. Tangan dilarang menyentuh bola. Permainan ini mirip dengan bola voli, tetapi menggunakan kaki untuk memukul bola. Sepak takraw sangat populer di Asia Tenggara, terutama Thailand, Malaysia, dan Indonesia.",
        "aturan": "1. Setiap tim terdiri dari 3 pemain.\n2. Bola rotan harus melewati net setinggi 1,52 meter untuk pria.\n3. Maksimal 3 kali sentuhan per tim sebelum bola dikembalikan.\n4. Pemain tidak boleh menyentuh bola dengan tangan sama sekali.\n5. Sistem rally point: setiap bola mati menghasilkan poin.\n6. Pertandingan dimenangkan oleh tim yang pertama mencapai 21 poin (selisih 2 poin)."
    },
    "patil lele": {
        "definisi": "Patil lele adalah permainan tradisional memukul tongkat kecil menggunakan tongkat yang lebih panjang. Tongkat kecil (anak) ditempatkan di tanah lalu dicungkil ke udara menggunakan tongkat besar. Saat di udara, harus dipukul sejauh mungkin. Permainan ini populer di daerah Jawa Barat dengan nama 'patok lele' atau 'sondah'.",
        "aturan": "1. Tongkat kecil diletakkan di tanah di atas dua batu penyangga.\n2. Pemain mencungkil tongkat kecil ke udara menggunakan tongkat panjang.\n3. Saat tongkat kecil di udara, pemain memukulnya sejauh mungkin.\n4. Lawan berusaha menangkap tongkat kecil sebelum menyentuh tanah.\n5. Jika tertangkap, pemukul dinyatakan mati dan bergantian giliran."
    },
    "bentengan": {
        "definisi": "Bentengan adalah permainan tradisional beregu yang mengandalkan strategi dan kecepatan lari. Setiap tim memiliki satu benteng (biasanya tiang atau tembok) yang harus dijaga sekaligus diincar oleh tim lawan. Permainan ini sangat populer pada tahun 90-an dan melatih kelincahan, kecepatan, serta kerja sama tim.",
        "aturan": "1. Setiap tim memiliki 4-8 pemain dan satu benteng.\n2. Pemain yang tertangkap lawan akan ditawan di area benteng lawan.\n3. Pemain yang menyentuh benteng lawan tanpa tersentuh dapat membebaskan satu tawanan.\n4. Tim dinyatakan menang jika semua anggota tim berhasil menyentuh benteng lawan.\n5. Dilarang keluar dari area permainan yang sudah disepakati."
    },
    "dagongan": {
        "definisi": "Dagongan adalah olahraga tradisional Sunda berupa saling dorong menggunakan bambu panjang. Dua tim berhadap-hadapan memegang satu bambu besar. Permainan ini menguji kekuatan fisik dan kekompakan. Biasa diadakan pada perayaan desa atau 17 Agustusan.",
        "aturan": "1. Dua tim berhadap-hadapan memegang bambu panjang yang sama.\n2. Tim yang berhasil mendorong lawan hingga melewati garis batas dinyatakan menang.\n3. Dilarang melepas bambu secara tiba-tiba.\n4. Setiap tim biasanya berisi 5-8 orang.\n5. Wasit memastikan tidak ada pelanggaran seperti mendorong dari samping."
    },
    "hadang": {
        "definisi": "Hadang atau Gobak Sodor adalah permainan tradisional yang menggunakan garis-garis lapangan sebagai pembatas. Satu tim bertugas menjadi penjaga garis, sementara tim lain berusaha melewati garis tersebut tanpa tersentuh. Permainan ini menguji kelincahan, kecepatan refleks, dan strategi.",
        "aturan": "1. Lapangan dibuat dengan garis-garis horizontal dan vertikal.\n2. Tim penjaga berbaris di garis horizontal, setiap orang menjaga satu ruas.\n3. Tim penyerang harus melewati semua garis hingga garis terakhir.\n4. Jika seorang penyerang tersentuh penjaga, dia berganti peran menjadi penjaga.\n5. Tim penyerang dinyatakan menang jika minimal satu orang mencapai garis akhir tanpa tersentuh."
    },
    "kasti": {
        "definisi": "Kasti adalah permainan bola kecil yang menggunakan pemukul kayu dan teknik berlari antar pos. Permainan ini mirip dengan baseball tetapi dengan aturan yang lebih sederhana. Satu tim bertugas memukul bola dan lari antar pos, sementara tim lain berusaha menangkap bola dan menyentuh pelari.",
        "aturan": "1. Tim pemukul mendapat giliran memukul bola yang dilempar oleh tim penjaga.\n2. Setelah memukul, pemukul harus lari ke pos-pos yang sudah ditentukan.\n3. Jika bola ditangkap langsung sebelum menyentuh tanah, pemukul dinyatakan mati.\n4. Pemukul mendapat poin jika berhasil kembali ke ruang bebas setelah memutari pos.\n5. Tim dengan poin terbanyak dinyatakan sebagai pemenang."
    },
    "bakiak": {
        "definisi": "Bakiak adalah permainan lari beregu menggunakan sandal panjang kayu yang diinjak oleh 3-5 orang dalam satu baris. Permainan ini melatih kekompakan dan koordinasi antar anggota tim. Bakiak sangat populer dalam lomba 17 Agustusan.",
        "aturan": "1. Semua anggota tim harus melangkah bersamaan dengan kaki kiri dan kanan yang sinkron.\n2. Tim yang paling cepat mencapai garis finish tanpa jatuh menjadi pemenang.\n3. Jika ada anggota yang terlepas dari sandal, tim harus berhenti dan memasang kembali.\n4. Dilarang melepas sandal di tengah jalan.\n5. Biasanya dilombakan untuk anak-anak hingga dewasa."
    },
    "engklek": {
        "definisi": "Engklek adalah permainan melompat dengan satu kaki di atas pola kotak-kotak yang digambar di tanah. Biasanya dimainkan dengan gaco (batu kecil) yang dilempar ke kotak tertentu. Permainan ini melatih keseimbangan dan ketepatan anak-anak.",
        "aturan": "1. Pemain melempar gaco ke kotak yang ditentukan.\n2. Pemain melompat dengan satu kaki melewati kotak yang berisi gaco.\n3. Dilarang menginjak garis batas kotak.\n4. Pemain boleh berhenti di kotak yang aman (biasanya kotak terakhir).\n5. Pemain yang berhasil menyelesaikan semua kotak dinyatakan sebagai pemenang."
    },
    
    # KEBUDAYAAN DAN SENI
    "reog": {
        "definisi": "Reog Ponorogo adalah seni pertunjukan tari topeng raksasa berkepala singa yang dihiasi bulu merak (dadak merak). Topeng ini memiliki berat hingga 50 kg dan digigit oleh penari (pembarong) menggunakan gigi asli. Pertunjukan Reog juga menampilkan warok (pendekar berambut panjang) dan penari kuda lumping. Reog melambangkan keberanian, kekuatan spiritual, dan keagungan.",
        "aturan": "1. Penari topeng singa (pembarong) harus menyangga topeng hingga 50 kg hanya dengan gigi.\n2. Dilarang menjatuhkan topeng saat menari.\n3. Pertunjukan biasanya berlangsung 30-60 menit.\n4. Warok harus menjaga kesucian diri sebelum tampil.\n5. Reog biasanya ditampilkan di acara pernikahan, khitanan, atau hari besar nasional."
    },
    "wayang": {
        "definisi": "Wayang kulit adalah seni pertunjukan bayangan boneka kulit kerbau yang dipimpin oleh seorang dalang. Dalang duduk di belakang layar putih yang disinari lampu blencong (lampu minyak), sehingga bayangan boneka terlihat oleh penonton. Wayang biasanya menceritakan epos Mahabharata dan Ramayana. UNESCO telah mengakui wayang sebagai Masterpiece of Oral and Intangible Heritage.",
        "aturan": "1. Dalang memainkan semua boneka, mengisi suara karakter, dan memimpin gamelan.\n2. Layar putih (kelir) dipasang dengan lampu blencong sebagai sumber bayangan.\n3. Pertunjukan biasanya digelar untuk upacara ruwatan atau selamatan.\n4. Durasi pertunjukan bisa 3-9 jam tergantung acara.\n5. Penonton duduk di kedua sisi layar (ada yang lihat boneka, ada yang lihat bayangan)."
    },
    "batik": {
        "definisi": "Batik adalah teknik pewarnaan kain dengan motif tradisional menggunakan lilin malam sebagai perintang warna. Proses pembuatan batik sangat panjang dan membutuhkan ketelitian tinggi. Batik tulis dibuat dengan canting, sedangkan batik cap menggunakan cap tembaga. UNESCO telah menetapkan batik sebagai Warisan Kemanusiaan untuk Budaya Lisan dan Nonbendawi.",
        "aturan": "1. Proses batik: nglowong (melukis motif), ngiseni (mengisi detail), mbironi (menutup area), pewarnaan, dan pelorodan.\n2. Setiap pewarnaan harus diikuti dengan pengeringan sempurna.\n3. Batik tulis lebih mahal daripada batik cap karena prosesnya lebih lama.\n4. Dilarang menggunakan zat pewarna kimia berbahaya untuk batik tradisional.\n5. Motif batik tertentu (seperti parang rusak) dulu hanya boleh dipakai oleh keraton."
    },
    "angklung": {
        "definisi": "Angklung adalah alat musik tradisional Sunda yang terbuat dari bambu dan dimainkan dengan cara digetarkan. Setiap angklung hanya menghasilkan satu nada, sehingga permainan angklung membutuhkan banyak pemain yang bekerja sama. Angklung melambangkan gotong royong dan kebersamaan. UNESCO telah mengakui angklung sebagai Warisan Budaya Dunia.",
        "aturan": "1. Setiap pemain memegang satu atau dua angklung dengan nada berbeda.\n2. Angklung digetarkan dengan cara digoyang-goyangkan.\n3. Pemain harus membaca notasi dan menggetarkan angklung sesuai nada yang dibutuhkan.\n4. Permainan angklung bisa dimainkan sendiri atau bersama-sama.\n5. Angklung biasanya dimainkan untuk mengiringi lagu daerah Sunda."
    },
    "tari kecak": {
        "definisi": "Tari Kecak adalah tarian massal dari Bali yang dibawakan oleh puluhan pria telanjang dada dengan suara khas 'cak-cak-cak' tanpa iringan musik. Tarian ini diciptakan oleh seniman Bali bernama Wayan Limbak pada tahun 1930-an. Tari Kecak menceritakan kisah Ramayana, khususnya adegan Dewi Shinta yang diculik Rahwana.",
        "aturan": "1. Penari duduk berbaris membentuk lingkaran, biasanya 3-4 baris konsentris.\n2. Semua penari mengeluarkan suara 'cak' secara serempak dengan ritme yang cepat.\n3. Tidak ada alat musik, hanya suara penari.\n4. Tari Kecak biasanya dipentaskan di panggung terbuka saat matahari terbenam.\n5. Durasi pertunjukan sekitar 1 jam."
    },
    "tari piring": {
        "definisi": "Tari Piring adalah tarian tradisional Minangkabau yang menampilkan gerakan lincah sambil membawa piring di kedua tangan. Penari membawa piring yang berisi lilin atau kue, dan di akhir tarian piring-piring tersebut dilempar ke lantai dan diinjak-injak. Tari Piring melambangkan rasa syukur atas hasil panen yang melimpah.",
        "aturan": "1. Penari membawa dua piring di masing-masing tangan.\n2. Piring bisa berisi lilin menyala atau potongan kue.\n3. Penari tidak boleh menjatuhkan piring sebelum waktunya.\n4. Di akhir tarian, piring dilempar ke lantai dengan gerakan khas.\n5. Penari kemudian menginjak pecahan piring dengan kaki telanjang."
    },
    "saman": {
        "definisi": "Tari Saman adalah tarian tradisional Aceh yang terkenal karena kecepatan dan kekompakan gerak tangan penarinya. Tarian ini dibawakan oleh 8-12 penari pria yang duduk berbaris berlutut sambil menyanyikan syair-syair berisi pesan agama dan kebersamaan. UNESCO telah mengakui Tari Saman sebagai Warisan Budaya Dunia tak benda.",
        "aturan": "1. Penari duduk berbaris berlutut, posisi badan tegap.\n2. Setiap penari harus hafal gerakan dan nyanyian tanpa komando.\n3. Kecepatan gerakan meningkat dari awal hingga akhir.\n4. Tidak ada alat musik, hanya suara mulut, tepuk tangan, tepuk dada, dan tepuk paha.\n5. Durasi tari Saman bisa 15-30 menit tergantung kebutuhan."
    },
    "gamelan": {
        "definisi": "Gamelan adalah ensembel musik tradisional yang menggunakan instrumen dari perunggu seperti gong, saron, bonang, kenong, dan kendang (drum). Gamelan memiliki dua sistem nada (laras), yaitu slendro (5 nada) dan pelog (7 nada). Gamelan mengiringi berbagai pertunjukan seni seperti wayang kulit, tari tradisional, dan upacara adat.",
        "aturan": "1. Setiap pemain gamelan (niyaga) memegang satu atau dua instrumen.\n2. Pemain harus mengikuti komando dari pengendang (pemain kendang).\n3. Gamelan tidak boleh dimainkan sembarangan, ada etika dan ritual tertentu.\n4. Instrumen gamelan dianggap sakral dan disimpan di tempat khusus.\n5. Gamelan biasanya dimainkan untuk mengiringi pertunjukan yang berlangsung semalam suntuk."
    },
    "keris": {
        "definisi": "Keris adalah senjata tradisional berbentuk belati bergelombang (berpamor) yang diyakini memiliki kekuatan spiritual. Keris dibuat oleh seorang empu (pandai besi) dengan proses ritual panjang, termasuk puasa dan tirakat. UNESCO telah mengakui keris sebagai Warisan Budaya Dunia. Keris bukan hanya senjata tetapi juga pusaka dan simbol status sosial.",
        "aturan": "1. Keris dibuat dengan bahan besi dan baja yang dicampur dengan nikel untuk menciptakan pamor.\n2. Proses pembuatan bisa memakan waktu berbulan-bulan hingga tahunan.\n3. Empu harus menjalani ritual khusus sebelum membuat keris.\n4. Keris disimpan di tempat yang dihormati, tidak boleh diletakkan sembarangan.\n5. Pemilik keris biasanya melakukan ritual tertentu pada malam Jumat Kliwon untuk merawat keris."
    },
    "ondel ondel": {
        "definisi": "Ondel-ondel adalah boneka raksasa setinggi sekitar 2,5 meter khas Betawi (Jakarta). Boneka ini dimainkan oleh satu orang yang masuk ke dalamnya. Ondel-ondel biasanya berpasangan: laki-laki (muka merah) dan perempuan (muka putih). Dulu, ondel-ondel digunakan sebagai tolak bala, sekarang menjadi maskot hiburan dan penyambutan tamu.",
        "aturan": "1. Boneka diangkat oleh satu orang dari dalam, dengan ikat pinggang di pinggang pemain.\n2. Pemain harus kuat karena boneka berat (sekitar 10-15 kg).\n3. Ondel-ondel berpasangan (laki-laki muka merah, perempuan muka putih).\n4. Diiringi musik tanjidor yang terdiri dari trompet, drum, dan gong.\n5. Penari ondel-ondel menari dengan gerakan gemulai mengikuti irama."
    },
    "sasando": {
        "definisi": "Sasando adalah alat musik petik tradisional dari Pulau Rote, Nusa Tenggara Timur. Bentuknya seperti tabung panjang yang terbuat dari bambu dengan bagian resonansi dari daun lontar yang dianyam melingkar. Bunyi sasando mirip dengan harpa dan kecapi. Sasando dimainkan dengan cara dipetik menggunakan jari.",
        "aturan": "1. Sasando dimainkan dengan cara dipetik menggunakan jari-jari tangan.\n2. Bagian resonansi dari daun lontar harus dalam kondisi baik agar suara optimal.\n3. Biasanya dimainkan untuk mengiringi lagu-lagu daerah Rote.\n4. Sasando bisa dimainkan solo atau bersama alat musik lain.\n5. Perawatan sasando harus rutin agar bambu tidak retak."
    },
    "tari pendet": {
        "definisi": "Tari Pendet adalah tari penyambutan khas Bali yang dibawakan oleh gadis-gadis membawa bokor (mangkuk) berisi bunga. Penari menyebarkan bunga ke penonton sebagai simbol persembahan dan selamat datang. Awalnya, tari Pendet adalah tarian pemujaan di pura, lalu berkembang menjadi tarian selamat datang untuk tamu kehormatan.",
        "aturan": "1. Penari membawa bokor berisi bunga di kedua tangan.\n2. Gerakan mata yang lincah (seledet) dan jari yang lentik menjadi ciri khas.\n3. Bunga disebarkan ke penonton dengan gerakan yang anggun.\n4. Biasanya dibawakan oleh 2-4 orang gadis.\n5. Diiringi musik gamelan Bali yang khas."
    },
    "kolintang": {
        "definisi": "Kolintang adalah alat musik perkusi bernada dari Sulawesi Utara (Minahasa) yang terbuat dari bilah kayu khusus. Bilah kayu disusun seperti gambang di atas resonator kayu. Kolintang dimainkan dengan dipukul menggunakan stik kayu, menghasilkan nada melodis yang mirip dengan gambang.",
        "aturan": "1. Dimainkan dengan dipukul menggunakan stik kayu (biasanya dua stik).\n2. Setiap bilah kayu menghasilkan nada yang berbeda.\n3. Biasanya dimainkan secara ensemble (bersama-sama).\n4. Kolintang bisa mengiringi lagu-lagu daerah Minahasa.\n5. Perawatan kolintang harus rutin agar kayu tidak lapuk."
    },
    "calung": {
        "definisi": "Calung adalah alat musik bambu dari Jawa Barat yang dimainkan dengan dipukul pada bagian pangkal dan ujung bambu. Beberapa bilah bambu diurut dari nada rendah ke tinggi, lalu diletakkan di pangkuan pemain. Calung paling terkenal dari Banyumas. Dahulu calung menjadi hiburan petani, sekarang sering tampil di panggung seni.",
        "aturan": "1. Bilah bambu diletakkan di pangkuan pemain.\n2. Dimainkan dengan dipukul menggunakan stik pendek (biasanya dari bambu juga).\n3. Setiap bilah bambu menghasilkan nada berbeda.\n4. Biasanya dimainkan bersama dengan alat musik bambu lain.\n5. Calung bisa dimainkan solo atau ensemble."
    },
    "loncat batu": {
        "definisi": "Loncat batu atau Hombo Batu adalah tradisi dari Pulau Nias, Sumatera Utara, di mana seorang pemuda melompati tumpukan batu setinggi 2 meter sebagai ujian kedewasaan. Tradisi ini melambangkan keberanian dan kekuatan fisik pria Nias sebelum dianggap dewasa dan boleh menikah. Sekarang menjadi atraksi wisata budaya.",
        "aturan": "1. Batu disusun vertikal setinggi 2 meter.\n2. Pelompat harus berlari dari jarak tertentu untuk ancang-ancang.\n3. Dinyatakan berhasil jika melewati batu tanpa menyentuh puncaknya.\n4. Dinyatakan gagal jika terjatuh atau menyentuh batu.\n5. Setelah berhasil, biasanya dilanjutkan dengan tarian perang."
    }
}

# =========================================================================
# FUNGSI LOGIKA CHATBOT
# =========================================================================
def cari_di_data(kata_kunci, mode):
    kunci = kata_kunci.lower().strip()
    if kunci in DATA_NUSA:
        return DATA_NUSA[kunci].get(mode, "Informasi belum tersedia.")
    return None

def respon_bot(user_text):
    pesan = user_text.lower().strip()
    
    ditemukan_kunci = None
    for kunci in DATA_NUSA.keys():
        if kunci in pesan:
            ditemukan_kunci = kunci
            break
    
    # Simpan last_topic hanya jika ada kata kunci yang ditemukan
    if ditemukan_kunci:
        st.session_state["last_topic"] = ditemukan_kunci
    
    # TARGET: hanya pakai last_topic jika input mengandung kata kunci pertanyaan
    target = ditemukan_kunci
    
    # Jika tidak ada kata kunci, jangan pakai last_topic
    if target is None:
        # Cek apakah ini pertanyaan (bukan input acak)
        if re.search(r'apa itu|jelaskan|aturan|cara main|kamu tau', pesan):
            target = st.session_state.get("last_topic", None)
        else:
            # Input acak tanpa kata kunci → reset last_topic
            st.session_state["last_topic"] = None
            return "Maaf, saya tidak mengerti. Coba tanyakan:\n- 'Apa itu reog?'\n- 'Aturan main sepak bola?'"
    
    
    # Ucapan terima kasih
    if re.search(r'(terima kasih|makasih|thanks|thank you|thx|tq)', pesan, re.IGNORECASE):
        return "Sama-sama. Senang bisa membantu Anda belajar tentang budaya dan olahraga Nusantara.\n\nAda yang ingin ditanyakan lagi?"
    
    # Salam perpisahan
    elif re.search(r'(dadah|bye|sampai jumpa|goodbye|see you|daag|dah)', pesan, re.IGNORECASE):
        return "Dadah. Sampai jumpa lagi ya. Jangan lupa terus lestarikan budaya Nusantara."
    
    # Pujian
    elif re.search(r'(keren|bagus|mantap|hebat|pintar|good|nice|awesome)', pesan, re.IGNORECASE):
        return "Terima kasih apresiasinya. Saya senang bisa membantu. Ada topik lain yang ingin Anda tanyakan seputar olahraga atau budaya Nusantara?"
    
    # Definisi
    elif re.search(r'apa itu|jelaskan|apa sih|definisi|penjelasan|kamu tau', pesan):
        hasil = cari_di_data(target, "definisi") if target else None
        if hasil:
            return f"Penjelasan:\n{hasil}"
        return "Maaf, sebutkan dulu apa yang ingin dijelaskan."
    
    # Aturan
    elif re.search(r'aturan|cara main|gimana cara|bagaimana aturan', pesan):
        hasil = cari_di_data(target, "aturan") if target else None
        if hasil:
            return f"Aturan atau Cara Main:\n{hasil}"
        return "Maaf, aturan untuk topik ini belum tersedia."
    
    # Greeting
    elif re.search(r'^(halo+|hai+|p+)$', pesan):
        return "Halo. Saya Nusantara Assistant.\n\nTanyakan tentang:\n- Olahraga Modern (sepak bola, basket, F1, MotoGP)\n- Olahraga Tradisional (pencak silat, egrang, gasing, karapan sapi)\n- Kebudayaan dan Seni (reog, wayang, batik, angklung, tari kecak)\n\nKetik misalnya:\n- 'Apa itu reog?'\n- 'Aturan main sepak bola?'"
    
    # Hanya nyebut topik
    elif target:
        definisi = cari_di_data(target, "definisi")
        if definisi:
            return f"{target.title()}\n\n{definisi}\n\nKetik 'aturan main {target}' untuk info lebih lanjut."
        return f"Maaf, saya tidak punya informasi tentang '{target}'."
    
    return "Maaf, saya tidak mengerti. Coba tanyakan:\n- 'Apa itu reog?'\n- 'Aturan main sepak bola?'"

# =========================================================================
# BACKEND Databse MySQL
# =========================================================================

#  xampp
# DB_CONFIG = {
#     'host': 'localhost',
#     'user': 'root',
#     'password': '',
#     'database': 'nusantara_hub',
#     'port': 3306
# }
# raiven
DB_CONFIG = {
    'host': 'acela.proxy.rlwy.net',
    'user': 'root',
    'password': 'HNGPptPNimJPJnHkUzExGAMRvPVrbMTw',
    'database': 'railway',
    'port': 21625
}
try:
    conn = mysql.connector.connect(**DB_CONFIG)
    print(" Koneksi BERHASIL!")
    conn.close()
except Exception as e:
    print(f" Koneksi Gagal: {e}")
# DB_CONFIG = {
#     'host': st.secrets["DB_HOST"],
#     'user': st.secrets["DB_USER"],
#     'password': st.secrets["DB_PASSWORD"],
#     'database': st.secrets["DB_NAME"],
#     'port': int(st.secrets["DB_PORT"])
# }

def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)

def init_db():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SET sql_mode = ''")
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INT AUTO_INCREMENT PRIMARY KEY,
                session_id VARCHAR(100) NOT NULL,
                chat_title VARCHAR(255) NOT NULL,
                sender VARCHAR(50) NOT NULL,
                text TEXT NOT NULL,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()
    except Error as e:
        st.error(f"Gagal inisialisasi database MySQL: {e}")
    finally:
        if 'conn' in locals() and conn.is_connected():
            cursor.close()
            conn.close()

def save_message(session_id, chat_title, sender, text):
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        query = "INSERT INTO messages (session_id, chat_title, sender, text) VALUES (%s, %s, %s, %s)"
        cursor.execute(query, (session_id, chat_title, sender, text))
        conn.commit()
    except Error as e:
        st.error(f"Gagal menyimpan data ke MySQL: {e}")
    finally:
        if 'conn' in locals() and conn.is_connected():
            cursor.close()
            conn.close()

def load_chat_history(session_id):
    history = []
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        query = "SELECT sender, text FROM messages WHERE session_id = %s ORDER BY timestamp ASC"
        cursor.execute(query, (session_id,))
        rows = cursor.fetchall()
        for row in rows:
            history.append({"sender": row[0], "text": row[1]})
    except Error as e:
        st.error(f"Gagal menarik data dari MySQL: {e}")
    finally:
        if 'conn' in locals() and conn.is_connected():
            cursor.close()
            conn.close()
    return history

def load_all_sessions():
    if "cached_sessions" in st.session_state:
        return st.session_state.cached_sessions
    
    sessions = []
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT session_id, MAX(chat_title) as chat_title 
            FROM messages 
            GROUP BY session_id 
            ORDER BY MIN(timestamp) DESC
        """)
        rows = cursor.fetchall()
        for row in rows:
            sessions.append({"session_id": row[0], "title": row[1]})
        
        st.session_state.cached_sessions = sessions
    except Error as e:
        st.error(f"Gagal memuat daftar sesi: {e}")
    finally:
        if 'conn' in locals() and conn.is_connected():
            cursor.close()
            conn.close()
    return sessions

def clear_db():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("TRUNCATE TABLE messages")
        conn.commit()
    except Error as e:
        st.error(f"Gagal menghapus data di MySQL: {e}")
    finally:
        if 'conn' in locals() and conn.is_connected():
            cursor.close()
            conn.close()

def delete_session(session_id):
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        query = "DELETE FROM messages WHERE session_id = %s"
        cursor.execute(query, (session_id,))
        conn.commit()
        return True
    except Error as e:
        st.error(f"Gagal menghapus sesi: {e}")
        return False
    finally:
        if 'conn' in locals() and conn.is_connected():
            cursor.close()
            conn.close()

# =========================================================================
# INTERFACE ROOM CHAT
# =========================================================================
def render_chat():
    with st.spinner("Memuat percakapan..."):
        init_db()
        all_sessions = load_all_sessions()
    
    if "current_session" not in st.session_state:
        st.session_state["current_session"] = str(uuid.uuid4())

    # CSS styling
    st.markdown("""
        <style>
        [data-testid="stSidebar"] {
            background-color: #FFFFFF !important;
            border-right: 4px solid #1E232A !important;
        }
        div[data-testid="stSidebarUserContent"] button[key^="open_"] {
            background-color: #FFFFFF !important;
            color: #1E232A !important;
            text-align: left !important;
            border: 2px solid #1E232A !important;
            box-shadow: 2px 2px 0px #1E232A !important;
            font-weight: normal !important;
            margin-bottom: -5px !important;
        }
        div[data-testid="stSidebarUserContent"] button[key^="del_"] {
            background-color: #FF6B35 !important;
            color: #1E232A !important;
            text-align: center !important;
            border: 2px solid #1E232A !important;
            box-shadow: 2px 2px 0px #1E232A !important;
            font-weight: bold !important;
            font-size: 14px !important;
        }
        textarea[data-testid="stChatInputTextArea"] {
            color: #FFFFFF !important;
            font-weight: 500 !important;
        }
        </style>
    """, unsafe_allow_html=True)

    # SIDEBAR
    with st.sidebar:
        st.markdown("<div style='margin-top: 40px;'></div>", unsafe_allow_html=True)
        
        if st.button("Percakapan Baru", use_container_width=True):
            st.session_state["current_session"] = str(uuid.uuid4())
            if "cached_sessions" in st.session_state:
                del st.session_state.cached_sessions
            st.rerun()
            
        st.markdown("<h3 style='color:#1E232A;'>Riwayat Chat</h3>", unsafe_allow_html=True)
        
        if all_sessions:
            for ses in all_sessions:
                col1, col2 = st.columns([0.8, 0.2])
                with col1:
                    prefix = "📌 " if ses["session_id"] == st.session_state["current_session"] else "💬 "
                    if st.button(f"{prefix}{ses['title']}", key=f"open_{ses['session_id']}", use_container_width=True):
                        st.session_state["current_session"] = ses["session_id"]
                        st.rerun()
                with col2:
                    if st.button("X", key=f"del_{ses['session_id']}", help="Hapus percakapan ini"):
                        delete_session(ses["session_id"])
                        if st.session_state["current_session"] == ses["session_id"]:
                            st.session_state["current_session"] = str(uuid.uuid4())
                        if "cached_sessions" in st.session_state:
                            del st.session_state.cached_sessions
                        st.rerun()
        else:
            st.markdown("<small style='color:gray;'>Belum ada riwayat chat</small>", unsafe_allow_html=True)
        
        st.write("") 
        if st.button("Hapus Semua Riwayat", use_container_width=True):
            clear_db()
            st.session_state["current_session"] = str(uuid.uuid4())
            if "cached_sessions" in st.session_state:
                del st.session_state.cached_sessions
            st.rerun()

    # AREA UTAMA
    st.markdown("<h2 style='margin-top:0; color:#1E232A;'>Nusantara Assistant</h2>", unsafe_allow_html=True)
    
    current_chat_history = load_chat_history(st.session_state["current_session"])
    
    if len(current_chat_history) == 0:
        current_chat_history = [{"sender": "bot", "text": "Halo. Saya asisten budaya dan olahraga Nusantara.\n\nCoba tanyakan:\n- Apa itu reog?\n- Aturan main sepak bola?\n- Apa itu pencak silat?\n\nAtau cukup sebut nama topik seperti wayang, angklung, atau basket."}]

    # Render chat bubble
    for chat in current_chat_history:
        if chat["sender"] == "user":
            st.markdown(f"""
                <div style="margin-left: 15%; padding: 15px; margin-bottom: 15px; background-color: #FF6B35; border-radius: 15px; border: 2px solid #1E232A; box-shadow: 3px 3px 0px #1E232A;">
                    <b>Anda:</b><br>{chat['text']}
                </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
                <div style="margin-right: 15%; padding: 15px; background-color: #FFFFFF; border-radius: 15px; margin-bottom: 15px; border: 2px solid #1E232A; box-shadow: 3px 3px 0px #1E232A;">
                    <b>Nusantara Bot:</b><br>{chat['text']}
                </div>
            """, unsafe_allow_html=True)
    
    # Input chat
    user_input = st.chat_input("Ketik kata kunci di sini (misal: reog, silat, batik, sepak bola)...")
    
    if user_input:
        # Cek apakah ini session baru (belum ada chat sama sekali)
        current_history = load_chat_history(st.session_state["current_session"])
        is_new_session = len(current_history) == 0
        
        if is_new_session:
            if len(user_input) < 3:
                session_title = user_input
            else:
                session_title = user_input[:30] + "..." if len(user_input) > 30 else user_input
        else:
            session_title = user_input[:25] + "..." if len(user_input) > 25 else user_input
            if all_sessions:
                for s in all_sessions:
                    if s["session_id"] == st.session_state["current_session"]:
                        session_title = s["title"]
                        break
        
        save_message(st.session_state["current_session"], session_title, "user", user_input)
        jawaban_bot = respon_bot(user_input)
        save_message(st.session_state["current_session"], session_title, "bot", jawaban_bot)
        
        # Hapus cache biar sidebar update
        if "cached_sessions" in st.session_state:
            del st.session_state.cached_sessions
        
        st.rerun()
