const API_BASE = (typeof window !== 'undefined' && window.location.origin && window.location.origin !== 'null' && !window.location.origin.startsWith('file'))
    ? '/api'
    : 'http://127.0.0.1:8000/api';

function getAdminAuthHeaders(isFormData = false) {
    const headers = { 'Accept': 'application/json' };
    if (!isFormData) headers['Content-Type'] = 'application/json';
    try {
        let token = null;
        if (typeof window !== 'undefined' && window.MediLensStorage && typeof window.MediLensStorage.getAdminToken === 'function') {
            token = window.MediLensStorage.getAdminToken();
        } else if (typeof localStorage !== 'undefined') {
            token = localStorage.getItem('medilens_admin_token');
        }
        if (!token) {
            if (typeof window !== 'undefined' && window.MediLensStorage && typeof window.MediLensStorage.getUserToken === 'function') {
                token = window.MediLensStorage.getUserToken();
            } else if (typeof localStorage !== 'undefined') {
                token = localStorage.getItem('medilens_user_token');
            }
        }
        if (token) {
            headers['Authorization'] = `Bearer ${token}`;
        }
    } catch (e) {}
    return headers;
}

function getUserAuthHeaders() {
    const headers = { 'Accept': 'application/json', 'Content-Type': 'application/json' };
    try {
        let token = null;
        if (typeof window !== 'undefined' && window.MediLensStorage && typeof window.MediLensStorage.getUserToken === 'function') {
            token = window.MediLensStorage.getUserToken();
        } else if (typeof localStorage !== 'undefined') {
            token = localStorage.getItem('medilens_user_token');
        }
        if (token) {
            headers['Authorization'] = `Bearer ${token}`;
        }
    } catch (e) {}
    return headers;
}

const FALLBACK_MEDICINES = [
    {
        name: 'Amoxicillin',
        generic_name: 'Amoxicillin Trihydrate',
        slug: 'amoxicillin',
        drug_class: 'Penicillin',
        action_type: 'Bakterisid (Membasmi Dinding Sel)',
        mechanism_summary: 'Menghambat sintesis peptidoglikan pada dinding sel bakteri yang sedang membelah aktif, mengakibatkan dinding sel lisis.',
        indications: 'Infeksi saluran pernapasan atas (faringitis, tonsilitis), otitis media akut, bronkitis bakterial, infeksi gigi, dan infeksi kulit.',
        dosage_guide: 'Dewasa: 250 - 500 mg setiap 8 jam, atau 500 - 875 mg setiap 12 jam tergantung keparahan infeksi.',
        usage_instructions: 'Dapat diminum bersama atau tanpa makanan. Wajib dihabiskan seluruhnya sesuai instruksi resep dokter meskipun gejala sudah hilang.',
        precautions: 'Waspadai riwayat alergi terhadap Penisilin. Jika timbul ruam kemerahan atau sesak napas, segera hubungi dokter.',
        contraindications: 'Hipersensitivitas atau alergi terhadap penisilin dan golongan beta-laktam.',
        side_effects: 'Diare ringan, mual, sakit perut ringan, dan ruam kulit.',
        dosage_forms: ['Tablet', 'Kapsul', 'Sirup', 'Suspensi', 'Injeksi'],
        image_path: 'amoxicillin.svg',
        is_popular: true,
        prescription_required: true
    },
    {
        name: 'Azithromycin',
        generic_name: 'Azithromycin Dihydrate',
        slug: 'azithromycin',
        drug_class: 'Macrolide',
        action_type: 'Bakteriostatik (Menghambat Sintesis Protein)',
        mechanism_summary: 'Berikatan secara reversibel dengan subunit ribosom 50S bakteri, mencegah translasi rantai protein vital.',
        indications: 'Pneumonia komunitas ringan-sedang, eksaserbasi bronkitis kronis, sinusitis bakterial akut, infeksi klamidia.',
        dosage_guide: 'Dewasa: 500 mg dosis tunggal pada hari ke-1, dilanjutkan 250 mg sekali sehari pada hari ke-2 hingga ke-5.',
        usage_instructions: 'Sebaiknya diminum saat perut kosong (1 jam sebelum makan atau 2 jam sesudah makan) dengan segelas air.',
        precautions: 'Perhatikan pada pasien dengan riwayat aritmia jantung (pemanjangan interval QT) dan gangguan fungsi hati berat.',
        contraindications: 'Hipersensitivitas terhadap azitromisin, eritromisin, atau kelompok makrolida.',
        side_effects: 'Kram perut, mual, kembung, dan pusing ringan.',
        dosage_forms: ['Tablet', 'Kapsul', 'Suspensi'],
        image_path: 'azithromycin.svg',
        is_popular: true,
        prescription_required: true
    },
    {
        name: 'Cefixime',
        generic_name: 'Cefixime Trihydrate',
        slug: 'cefixime',
        drug_class: 'Cephalosporin (Generasi ke-3)',
        action_type: 'Bakterisid (Spektrum Luas)',
        mechanism_summary: 'Mengikat penicillin-binding proteins (PBPs) untuk menghambat sintesis peptidoglikan dinding sel bakteri.',
        indications: 'Infeksi saluran kemih tanpa komplikasi, otitis media bakterial, faringitis dan tonsilitis.',
        dosage_guide: 'Dewasa & Anak > 30 kg: 200 - 400 mg per hari, dapat diminum sebagai dosis tunggal atau dibagi 2 kali per 12 jam.',
        usage_instructions: 'Dapat diminum bersama makanan untuk mengurangi rasa tidak nyaman di lambung. Suspensi wajib dikocok.',
        precautions: 'Gunakan hati-hati pada pasien yang memiliki riwayat alergi berat terhadap penisilin.',
        contraindications: 'Riwayat alergi hipersensitif terhadap golongan sefalosporin.',
        side_effects: 'Diare, feses lembek, sakit perut, sakit kepala.',
        dosage_forms: ['Kapsul', 'Suspensi'],
        image_path: 'cefixime.svg',
        is_popular: true,
        prescription_required: true
    },
    {
        name: 'Ciprofloxacin',
        generic_name: 'Ciprofloxacin Hydrochloride',
        slug: 'ciprofloxacin',
        drug_class: 'Fluoroquinolone',
        action_type: 'Bakterisid (Penghambat Sintesis DNA)',
        mechanism_summary: 'Menghambat enzim DNA gyrase (topoisomerase II) dan topoisomerase IV bakteri, menghentikan replikasi DNA.',
        indications: 'Infeksi saluran kemih kompleks (pielonefritis), infeksi saluran cerna (demam tifoid), prostatitis, infeksi tulang.',
        dosage_guide: 'Dewasa: 250 - 750 mg setiap 12 jam selama 7 hingga 14 hari tergantung keparahan infeksi.',
        usage_instructions: 'Minum dengan banyak air putih. JANGAN diminum bersamaan dengan susu, yogurt, suplemen zat besi, atau antasida (jeda 2 jam).',
        precautions: 'Hindari paparan sinar matahari terik (risiko fotosensitivitas). Waspadai nyeri sendi atau tendon.',
        contraindications: 'Ibu hamil, menyusui, anak usia < 18 tahun, dan pasien myasthenia gravis.',
        side_effects: 'Mual, gangguan pencernaan, pusing, fotosensitivitas kulit.',
        dosage_forms: ['Tablet', 'Injeksi'],
        image_path: 'ciprofloxacin.svg',
        is_popular: true,
        prescription_required: true
    },
    {
        name: 'Cefadroxil',
        generic_name: 'Cefadroxil Monohydrate',
        slug: 'cefadroxil',
        drug_class: 'Cephalosporin (Generasi ke-1)',
        action_type: 'Bakterisid (Gram Positif Unggul)',
        mechanism_summary: 'Menghancurkan pembentukan dinding sel bakteri gram-positif seperti Staphylococcus dan Streptococcus.',
        indications: 'Infeksi kulit dan struktur kulit (abses, selulitis), radang amandel (tonsilitis), faringitis, dan infeksi saluran kemih.',
        dosage_guide: 'Dewasa: 1 - 2 gram per hari dibagi dalam 1 atau 2 dosis (tiap 12 jam atau 24 jam).',
        usage_instructions: 'Dapat diminum bersama makanan untuk meminimalkan potensi mual lambung. Habiskan obat sesuai resep.',
        precautions: 'Penyesuaian dosis diperlukan pada pasien dengan gangguan fungsi ginjal.',
        contraindications: 'Riwayat alergi hipersensitif terhadap antibiotik sefalosporin.',
        side_effects: 'Mual, muntah, diare, ruam kulit.',
        dosage_forms: ['Tablet', 'Kapsul', 'Sirup'],
        image_path: 'cefadroxil.svg',
        is_popular: false,
        prescription_required: true
    },
    {
        name: 'Metronidazole',
        generic_name: 'Metronidazole',
        slug: 'metronidazole',
        drug_class: 'Nitroimidazole',
        action_type: 'Bakterisid & Antiprotozoa',
        mechanism_summary: 'Membentuk metabolit radikal bebas yang merusak rantai heliks DNA kuman anaerob.',
        indications: 'Infeksi bakteri anaerob (infeksi rongga perut, abses gigi berat), amebiasis, dan trikomoniasis.',
        dosage_guide: 'Dewasa: 250 - 500 mg setiap 8 jam selama 7 - 10 hari.',
        usage_instructions: 'DILARANG KERAS mengonsumsi alkohol selama masa pengobatan dan minimal 48 jam setelahnya (dapat memicu mual hebat).',
        precautions: 'Hindari pada trimester pertama kehamilan. Sering meninggalkan rasa logam sementara di lidah.',
        contraindications: 'Trimester pertama kehamilan dan hipersensitivitas nitroimidazol.',
        side_effects: 'Rasa pahit/logam di mulut, urin berwarna kecokelatan, mual.',
        dosage_forms: ['Tablet', 'Suspensi', 'Injeksi'],
        image_path: 'metronidazole.svg',
        is_popular: false,
        prescription_required: true
    },
    {
        name: 'Gentamicin',
        generic_name: 'Gentamicin Sulfate',
        slug: 'gentamicin',
        drug_class: 'Aminoglycoside',
        action_type: 'Bakterisid (Gram Negatif Kuat)',
        mechanism_summary: 'Berikatan pada subunit ribosom 30S bakteri, memicu salah baca mRNA dan merusak membran.',
        indications: 'Salep kulit: Impetigo, pioderma, luka terinfeksi. Injeksi: Sepsis berat di rumah sakit.',
        dosage_guide: 'Salep Kulit: Oleskan tipis 3-4 kali sehari pada area yang dibersihkan.',
        usage_instructions: 'Hanya untuk pemakaian luar pada kulit. Cuci tangan sebelum dan setelah mengoleskan.',
        precautions: 'Untuk bentuk injeksi faskes, memerlukan pemantauan fungsi ginjal dan pendengaran.',
        contraindications: 'Hipersensitivitas terhadap gentamisin atau aminoglikosida lain.',
        side_effects: 'Iritasi kulit lokal ringan, kemerahan, gatal ringan.',
        dosage_forms: ['Salep atau Krim', 'Injeksi'],
        image_path: 'gentamicin.svg',
        is_popular: false,
        prescription_required: true
    },
    {
        name: 'Doxycycline',
        generic_name: 'Doxycycline Hyclate',
        slug: 'doxycycline',
        drug_class: 'Tetracycline',
        action_type: 'Bakteriostatik (Spektrum Luas)',
        mechanism_summary: 'Menghambat sintesis protein bakteri dengan memblokir pengikatan aminoasil-tRNA ke ribosom 30S.',
        indications: 'Jerawat parah (acne vulgaris inflamasi), infeksi saluran kemih non-gonokokus, penyakit rickettsia, profilaksis malaria.',
        dosage_guide: 'Dewasa: 100 mg tiap 12 jam pada hari pertama, dilanjutkan 100 mg satu kali sehari.',
        usage_instructions: 'Minum dalam posisi tegak dengan satu gelas penuh air. Jangan langsung berbaring minimal 30 menit setelahnya.',
        precautions: 'Dapat menyebabkan pewarnaan permanen gigi pada janin dan anak-anak usia tumbuh.',
        contraindications: 'Wanita hamil, ibu menyusui, dan anak usia di bawah 8 tahun.',
        side_effects: 'Sensitif terhadap sinar matahari, mual, iritasi kerongkongan bila kurang minum.',
        dosage_forms: ['Kapsul', 'Tablet'],
        image_path: 'doxycycline.svg',
        is_popular: false,
        prescription_required: true
    }
];

const FALLBACK_DOSAGE_FORMS = [
    {
        name: 'Tablet',
        slug: 'tablet',
        badge: 'Padat Terkempa',
        icon: 'pill',
        sort_order: 1,
        definition: 'Sediaan padat obat yang dibuat melalui proses kempa cetak mekanis, berbentuk cakram pipih atau silinder. Merupakan bentuk sediaan antibiotik yang paling umum digunakan karena kestabilannya tinggi dan takaran dosisnya sangat presisi.',
        administration_guide: 'Ditelan langsung secara utuh dengan bantuan segelas air putih. Tidak boleh digerus atau dibelah sembarangan kecuali terdapat garis bagi resmi.',
        storage_tips: 'Simpan pada suhu ruang di bawah 30°C di tempat kering, terlindung dari paparan cahaya matahari langsung.',
        common_examples: ['Amoxicillin 500 mg', 'Ciprofloxacin 500 mg', 'Metronidazole 500 mg']
    },
    {
        name: 'Kapsul',
        slug: 'kapsul',
        badge: 'Cangkang Gelatin',
        icon: 'capsule',
        sort_order: 2,
        definition: 'Sediaan padat di mana serbuk, butiran granul, atau cairan obat terbungkus rapat di dalam cangkang larut air yang terbuat dari gelatin keras atau gelatin lunak.',
        administration_guide: 'Ditelan utuh dengan segelas air dalam posisi duduk atau berdiri tegak. Hindari membuka cangkang kapsul.',
        storage_tips: 'Jauhkan dari tempat lembap karena cangkang gelatin dapat melunak atau saling menempel.',
        common_examples: ['Cefadroxil 500 mg', 'Doxycycline 100 mg', 'Clindamycin 300 mg']
    },
    {
        name: 'Sirup',
        slug: 'sirup',
        badge: 'Cair Homogen',
        icon: 'flask',
        sort_order: 3,
        definition: 'Sediaan cair yang mengandung zat aktif obat yang larut sempurna secara homogen dalam cairan berkonsentrasi pemanis tinggi yang diberi perisa buah.',
        administration_guide: 'Diminum menggunakan sendok takar berskala atau pipet tetes resmi kemasan. Jangan menggunakan sendok makan dapur.',
        storage_tips: 'Tutup rapat botol setelah digunakan. Simpan pada suhu sejuk terhindar dari panas.',
        common_examples: ['Amoxicillin Sirup 125mg/5ml', 'Erythromycin Sirup', 'Cotrimoxazole Sirup']
    },
    {
        name: 'Suspensi',
        slug: 'suspensi',
        badge: 'Rekonstitusi Kering',
        icon: 'test-tube',
        sort_order: 4,
        definition: 'Sediaan serbuk kering khusus (Dry Syrup) yang mengandung partikel antibiotik yang harus dilarutkan terlebih dahulu dengan air matang dingin sebelum pertama kali dikonsumsi.',
        administration_guide: 'Wajib dikocok kuat-kuat sebelum setiap kali diminum agar partikel obat tersebar merata.',
        storage_tips: 'Perhatian khusus: Setelah dilarutkan air, suspensi antibiotik hanya bertahan efektif selama 7 hingga 14 hari. Simpan di kulkas atau tempat sejuk.',
        common_examples: ['Cefixime Dry Syrup', 'Amoxicillin-Clavulanate Forte', 'Azithromycin Suspensi']
    },
    {
        name: 'Injeksi',
        slug: 'injeksi',
        badge: 'Steril Parenteral',
        icon: 'syringe',
        sort_order: 5,
        definition: 'Sediaan cair atau serbuk steril terstandar tinggi yang disuntikkan langsung menembus lapisan kulit atau jaringan mukosa ke dalam pembuluh darah (intravena) atau otot.',
        administration_guide: 'Prosedur pemberian hanya boleh dilakukan oleh dokter atau tenaga perawat berwenang di fasilitas kesehatan resmi.',
        storage_tips: 'Simpan vial steril dalam suhu terkontrol sesuai petunjuk pabrik (biasanya 2-8°C).',
        common_examples: ['Ceftriaxone Vial 1g', 'Meropenem Injeksi 1g', 'Gentamicin Ampul 80mg']
    },
    {
        name: 'Salep atau Krim',
        slug: 'salep',
        badge: 'Topikal Luar',
        icon: 'sparkles',
        sort_order: 6,
        definition: 'Sediaan setengah padat (semi-solid) yang diformulasikan untuk aplikasi lokal pada permukaan kulit atau mukosa mata yang terinfeksi bakteri.',
        administration_guide: 'Bersihkan area kulit yang sakit, keringkan, lalu oleskan salep atau krim tipis-tipis secara merata pada area terinfeksi.',
        storage_tips: 'Tutup rapat penutup tube setelah digunakan untuk mencegah kontaminasi udara. Simpan di bawah 25°C.',
        common_examples: ['Gentamicin Salep Kulit 0.1%', 'Chloramphenicol Salep Mata 1%', 'Mupirocin Krim 2%']
    }
];

var MediLensApi = {
    async getHome() {
        try {
            const res = await fetch(`${API_BASE}/home`, { headers: { 'Accept': 'application/json' } });
            if (!res.ok) throw new Error('API offline');
            return await res.json();
        } catch {
            return {
                popular_medicines: FALLBACK_MEDICINES.filter(m => m.is_popular),
                dosage_forms: FALLBACK_DOSAGE_FORMS,
                stats: {
                    total_medicines: FALLBACK_MEDICINES.length,
                    total_dosage_forms: FALLBACK_DOSAGE_FORMS.length
                }
            };
        }
    },

    async getMedicines(query = '', sediaan = '', golongan = '') {
        try {
            const params = new URLSearchParams();
            if (query) params.append('q', query);
            if (sediaan && sediaan.toLowerCase() !== 'semua') params.append('sediaan', sediaan);
            if (golongan && golongan.toLowerCase() !== 'semua') params.append('golongan', golongan);

            const res = await fetch(`${API_BASE}/medicines?${params.toString()}`, { headers: { 'Accept': 'application/json' } });
            if (!res.ok) throw new Error('API offline');
            return await res.json();
        } catch {
            let filtered = [...FALLBACK_MEDICINES];
            if (query) {
                const q = query.toLowerCase();
                filtered = filtered.filter(m =>
                    m.name.toLowerCase().includes(q) ||
                    m.generic_name.toLowerCase().includes(q) ||
                    m.drug_class.toLowerCase().includes(q) ||
                    m.indications.toLowerCase().includes(q)
                );
            }
            if (sediaan && sediaan.toLowerCase() !== 'semua') {
                filtered = filtered.filter(m => m.dosage_forms.some(f => f.toLowerCase().includes(sediaan.toLowerCase())));
            }
            if (golongan && golongan.toLowerCase() !== 'semua') {
                filtered = filtered.filter(m => m.drug_class.toLowerCase().includes(golongan.toLowerCase()));
            }

            const classes = [...new Set(FALLBACK_MEDICINES.map(m => m.drug_class))];
            return {
                total: filtered.length,
                data: filtered,
                filter_options: {
                    dosage_forms: FALLBACK_DOSAGE_FORMS.map(f => ({ name: f.name, slug: f.slug, badge: f.badge })),
                    drug_classes: classes
                }
            };
        }
    },

    async getMedicine(slug) {
        try {
            const res = await fetch(`${API_BASE}/medicines/${slug}`, { headers: { 'Accept': 'application/json' } });
            if (!res.ok) throw new Error('API offline');
            return await res.json();
        } catch {
            const med = FALLBACK_MEDICINES.find(m => m.slug === slug);
            if (!med) return null;
            const related = FALLBACK_MEDICINES.filter(m => m.drug_class === med.drug_class && m.slug !== med.slug).slice(0, 3);
            return { medicine: med, related_medicines: related };
        }
    },

    async getDosageForms() {
        try {
            const res = await fetch(`${API_BASE}/dosage-forms`, { headers: { 'Accept': 'application/json' } });
            if (!res.ok) throw new Error('API offline');
            return await res.json();
        } catch {
            return { total: FALLBACK_DOSAGE_FORMS.length, data: FALLBACK_DOSAGE_FORMS };
        }
    },

    // --- Admin Authentication API ---
    async adminLogin(username, password) {
        const res = await fetch(`${API_BASE}/admin/login`, {
            method: 'POST',
            headers: {
                'Accept': 'application/json',
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ username, password })
        });
        const json = await res.json();
        if (!res.ok) {
            throw new Error(json.message || 'Login gagal. Periksa kembali username dan password.');
        }
        return json;
    },

    async adminMe() {
        const headers = getAdminAuthHeaders(false);
        const res = await fetch(`${API_BASE}/admin/me`, {
            method: 'GET',
            headers
        });
        const json = await res.json();
        if (!res.ok) {
            throw new Error(json.message || 'Sesi administrator tidak valid.');
        }
        return json;
    },

    async adminLogout() {
        try {
            const headers = getAdminAuthHeaders(false);
            const res = await fetch(`${API_BASE}/admin/logout`, {
                method: 'POST',
                headers
            });
            return await res.json();
        } catch (e) {
            return { success: true };
        }
    },

    async createMedicine(data, isFormData = false) {
        const headers = getAdminAuthHeaders(isFormData);
        try {
            const res = await fetch(`${API_BASE}/medicines`, {
                method: 'POST',
                headers,
                body: isFormData ? data : JSON.stringify(data)
            });

            const json = await res.json();
            if (!res.ok) {
                if (res.status === 401) {
                    throw new Error(json.message || 'Akses ditolak: Silakan login sebagai administrator.');
                }
                throw new Error(json.message || 'Gagal menambahkan obat');
            }
            return json;
        } catch (err) {
            if (err.message && err.message.includes('Akses ditolak')) {
                throw err;
            }
            console.warn('[MediLensApi] Backend create error, falling back locally:', err);
            const raw = isFormData ? Object.fromEntries(data.entries()) : data;
            const newMed = {
                id: Date.now(),
                name: raw.name || 'Obat Baru',
                generic_name: raw.generic_name || raw.name,
                slug: (raw.name || 'obat-baru').toLowerCase().replace(/[^a-z0-9]+/g, '-'),
                drug_class: raw.drug_class || 'Lainnya',
                action_type: raw.action_type || 'Bakterisid',
                indications: raw.indications || '-',
                mechanism_summary: raw.mechanism_summary || '-',
                dosage_guide: raw.dosage_guide || '-',
                usage_instructions: raw.usage_instructions || '-',
                precautions: raw.precautions || '-',
                contraindications: raw.contraindications || '-',
                side_effects: raw.side_effects || '-',
                dosage_forms: Array.isArray(raw.dosage_forms) ? raw.dosage_forms : [raw.dosage_forms || 'Tablet'],
                image_path: raw.image_path || 'tablet.svg',
                is_popular: raw.is_popular === true || raw.is_popular === '1',
                prescription_required: true
            };
            FALLBACK_MEDICINES.unshift(newMed);
            return { message: 'Obat berhasil ditambahkan (Mode Lokal)', data: newMed };
        }
    },

    async updateMedicine(id, data, isFormData = false) {
        const headers = getAdminAuthHeaders(isFormData);
        try {
            const res = await fetch(`${API_BASE}/medicines/${id}`, {
                method: 'POST', // POST with _method or direct POST for multipart compatibility
                headers,
                body: isFormData ? data : JSON.stringify(data)
            });

            const json = await res.json();
            if (!res.ok) {
                if (res.status === 401) {
                    throw new Error(json.message || 'Akses ditolak: Silakan login sebagai administrator.');
                }
                throw new Error(json.message || 'Gagal memperbarui obat');
            }
            return json;
        } catch (err) {
            if (err.message && err.message.includes('Akses ditolak')) {
                throw err;
            }
            console.warn('[MediLensApi] Backend update error, falling back locally:', err);
            const idx = FALLBACK_MEDICINES.findIndex(m => m.id === id || m.slug === id);
            if (idx !== -1) {
                const raw = isFormData ? Object.fromEntries(data.entries()) : data;
                Object.assign(FALLBACK_MEDICINES[idx], raw);
                return { message: 'Obat berhasil diperbarui (Mode Lokal)', data: FALLBACK_MEDICINES[idx] };
            }
            throw err;
        }
    },

    async deleteMedicine(id) {
        const headers = getAdminAuthHeaders(false);
        try {
            const res = await fetch(`${API_BASE}/medicines/${id}`, {
                method: 'DELETE',
                headers
            });

            const json = await res.json();
            if (!res.ok) {
                if (res.status === 401) {
                    throw new Error(json.message || 'Akses ditolak: Silakan login sebagai administrator.');
                }
                throw new Error(json.message || 'Gagal menghapus obat');
            }
            return json;
        } catch (err) {
            if (err.message && err.message.includes('Akses ditolak')) {
                throw err;
            }
            console.warn('[MediLensApi] Backend delete error, falling back locally:', err);
            const idx = FALLBACK_MEDICINES.findIndex(m => m.id === id || m.slug === id);
            if (idx !== -1) {
                FALLBACK_MEDICINES.splice(idx, 1);
                return { message: 'Obat berhasil dihapus (Mode Lokal)' };
            }
            throw err;
        }
    },

    async uploadImage(file) {
        const headers = getAdminAuthHeaders(true);
        const formData = new FormData();
        formData.append('image', file);
        const res = await fetch(`${API_BASE}/medicines/upload-image`, {
            method: 'POST',
            headers,
            body: formData
        });
        const json = await res.json();
        if (!res.ok) {
            if (res.status === 401) {
                throw new Error(json.message || 'Akses ditolak: Silakan login sebagai administrator.');
            }
            throw new Error(json.message || 'Gagal mengunggah gambar');
        }
        return json;
    },

    // --- User/Patient Authentication API ---
    async userRegister(userData) {
        const res = await fetch(`${API_BASE}/user/register`, {
            method: 'POST',
            headers: { 'Accept': 'application/json', 'Content-Type': 'application/json' },
            body: JSON.stringify(userData)
        });
        const json = await res.json();
        if (!res.ok) {
            var msg = json.message || 'Registrasi gagal diproses.';
            if (json.errors) {
                var firstErr = Object.values(json.errors)[0];
                if (Array.isArray(firstErr)) msg = firstErr[0];
            }
            throw new Error(msg);
        }
        return json;
    },

    async userLogin(username, password) {
        const res = await fetch(`${API_BASE}/user/login`, {
            method: 'POST',
            headers: { 'Accept': 'application/json', 'Content-Type': 'application/json' },
            body: JSON.stringify({ username, password })
        });
        const json = await res.json();
        if (!res.ok) {
            throw new Error(json.message || 'Nama pengguna/email atau kata sandi tidak cocok.');
        }
        return json;
    },

    async userResetPassword(usernameOrEmail, newPassword) {
        const res = await fetch(`${API_BASE}/user/reset-password`, {
            method: 'POST',
            headers: { 'Accept': 'application/json', 'Content-Type': 'application/json' },
            body: JSON.stringify({ username_or_email: usernameOrEmail, new_password: newPassword })
        });
        const json = await res.json();
        if (!res.ok) {
            var msg = json.message || 'Gagal mengatur ulang kata sandi.';
            if (json.errors) {
                var firstErr = Object.values(json.errors)[0];
                if (Array.isArray(firstErr)) msg = firstErr[0];
            }
            throw new Error(msg);
        }
        return json;
    },

    async userUploadAvatar(file) {
        const headers = getUserAuthHeaders();
        delete headers['Content-Type']; // Let browser set multipart boundary
        const formData = new FormData();
        formData.append('avatar_file', file);
        const res = await fetch(`${API_BASE}/user/upload-avatar`, {
            method: 'POST',
            headers,
            body: formData
        });
        const json = await res.json();
        if (!res.ok) {
            var msg = json.message || 'Gagal mengunggah foto profil.';
            if (json.errors) {
                var firstErr = Object.values(json.errors)[0];
                if (Array.isArray(firstErr)) msg = firstErr[0];
            }
            throw new Error(msg);
        }
        return json;
    },

    async getUserProfile() {
        const headers = getUserAuthHeaders();
        const res = await fetch(`${API_BASE}/user/profile`, {
            method: 'GET',
            headers
        });
        const json = await res.json();
        if (!res.ok) {
            throw new Error(json.message || 'Gagal memuat profil pengguna.');
        }
        return json;
    },

    async updateUserProfile(profileData) {
        const headers = getUserAuthHeaders();
        const res = await fetch(`${API_BASE}/user/profile`, {
            method: 'POST',
            headers,
            body: JSON.stringify(profileData)
        });
        const json = await res.json();
        if (!res.ok) {
            var msg = json.message || 'Gagal memperbarui profil.';
            if (json.errors) {
                var firstErr = Object.values(json.errors)[0];
                if (Array.isArray(firstErr)) msg = firstErr[0];
            }
            throw new Error(msg);
        }
        return json;
    },

    async userLogout() {
        const headers = getUserAuthHeaders();
        try {
            const res = await fetch(`${API_BASE}/user/logout`, {
                method: 'POST',
                headers
            });
            return await res.json();
        } catch (e) {
            return { success: true };
        }
    },

    // --- User Consultation & Complaint API ---
    async getUserConsultations() {
        const headers = getUserAuthHeaders();
        const res = await fetch(`${API_BASE}/consultations`, {
            method: 'GET',
            headers
        });
        const json = await res.json();
        if (!res.ok) {
            throw new Error(json.message || 'Gagal memuat riwayat konsultasi.');
        }
        return json;
    },

    async createConsultation(data) {
        const headers = getUserAuthHeaders();
        const res = await fetch(`${API_BASE}/consultations`, {
            method: 'POST',
            headers,
            body: JSON.stringify(data)
        });
        const json = await res.json();
        if (!res.ok) {
            var msg = json.message || 'Gagal mengirimkan konsultasi.';
            if (json.errors) {
                var firstErr = Object.values(json.errors)[0];
                if (Array.isArray(firstErr)) msg = firstErr[0];
            }
            throw new Error(msg);
        }
        return json;
    },

    // --- Admin Consultation Management API ---
    async getAdminConsultations(status = 'all') {
        const headers = getAdminAuthHeaders(false);
        const query = status && status !== 'all' ? `?status=${encodeURIComponent(status)}` : '';
        const res = await fetch(`${API_BASE}/admin/consultations${query}`, {
            method: 'GET',
            headers
        });
        const json = await res.json();
        if (!res.ok) {
            throw new Error(json.message || 'Gagal memuat daftar konsultasi pasien.');
        }
        return json;
    },

    async adminReplyConsultation(id, replyText, status = 'replied') {
        const headers = getAdminAuthHeaders(false);
        const res = await fetch(`${API_BASE}/admin/consultations/${id}/reply`, {
            method: 'POST',
            headers,
            body: JSON.stringify({ admin_reply: replyText, status })
        });
        const json = await res.json();
        if (!res.ok) {
            throw new Error(json.message || 'Gagal mengirimkan tanggapan apoteker.');
        }
        return json;
    },

    async adminDeleteConsultation(id) {
        const headers = getAdminAuthHeaders(false);
        const res = await fetch(`${API_BASE}/admin/consultations/${id}`, {
            method: 'DELETE',
            headers
        });
        const json = await res.json();
        if (!res.ok) {
            throw new Error(json.message || 'Gagal menghapus tiket konsultasi.');
        }
        return json;
    }
};

if (typeof window !== 'undefined') {
    window.MediLensApi = MediLensApi;
}
if (typeof global !== 'undefined') {
    global.MediLensApi = MediLensApi;
}
