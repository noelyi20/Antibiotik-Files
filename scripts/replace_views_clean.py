import os

with open('frontend/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# -----------------------------------------------------------------------------
# VIEW 2: PENGERTIAN
# -----------------------------------------------------------------------------
v2_code = '''<div x-show="currentRoute === 'pengertian'" x-cloak class="w-full px-4 sm:px-8 lg:px-10 py-10 space-y-8">
            <div class="border-b border-slate-200 pb-6 flex flex-col sm:flex-row sm:items-end justify-between gap-4">
                <div>
                    <div class="inline-flex items-center gap-2 text-xs font-bold text-[#0055D3] bg-blue-50 border border-blue-200/70 px-3 py-1 rounded-full uppercase tracking-wider mb-2">
                        <span class="w-2 h-2 rounded-full bg-[#0055D3]"></span>
                        <span x-text="t('education_pages.mod1_badge')">Modul Farmakologi Dasar</span>
                    </div>
                    <h1 class="text-2xl sm:text-4xl font-extrabold text-slate-950 tracking-tight mt-1" x-text="t('education_pages.mod1_title')">Pengertian dan Fungsi Antibiotik</h1>
                    <p class="text-xs sm:text-sm text-slate-600 mt-1" x-text="t('education_pages.mod1_desc')">Dasar ilmiah dan mekanisme molekuler antibiotik dalam melumpuhkan infeksi bakteri.</p>
                </div>
                <button @click="navigate('aturan')" class="px-5 py-2.5 bg-[#0055D3] hover:bg-[#0047B3] text-white rounded-full text-xs font-bold shrink-0 cursor-pointer transition shadow-xs">
                    <span x-text="t('education_pages.mod1_next')">Lanjut: Aturan Penggunaan Benar →</span>
                </button>
            </div>

            <!-- Content Grid ID -->
            <div x-show="lang === 'id'" class="grid grid-cols-1 lg:grid-cols-12 gap-8">
                <!-- Main Article (8 cols) -->
                <div class="lg:col-span-8 space-y-8">
                    <!-- Section 1 -->
                    <div class="bg-white p-6 sm:p-8 rounded-3xl border border-slate-200/90 space-y-4 shadow-2xs">
                        <h2 class="text-xl font-bold text-slate-950 border-b border-slate-100 pb-3">1. Definisi dan Fungsi Terapeutik</h2>
                        <p class="text-sm text-slate-700 leading-relaxed">
                            Secara terminologi farmakologi, <strong>antibiotik</strong> merupakan senyawa metabolit sekunder yang dihasilkan oleh mikroorganisme tertentu, atau turunan sintetisnya, yang mempunyai daya menghambat atau mematikan pertumbuhan mikroorganisme lain (terutama bakteri patogen) pada konsentrasi rendah.
                        </p>
                        <div class="p-4 bg-blue-50/60 rounded-2xl border-l-4 border-[#0055D3] text-xs sm:text-sm text-slate-800 space-y-1">
                            <span class="font-bold block text-slate-950">Prinsip Batasan Klinis:</span>
                            <p>Antibiotik dirancang khusus menargetkan struktur biologis sel prokariotik bakteri (seperti dinding sel peptidoglikan atau ribosom 70S). Oleh karena itu, antibiotik <strong>tidak efektif sama sekali</strong> terhadap virus yang tidak memiliki struktur sel mandiri.</p>
                        </div>
                    </div>

                    <!-- Section 2: Bakterisid vs Bakteriostatik -->
                    <div class="bg-white p-6 sm:p-8 rounded-3xl border border-slate-200/90 space-y-6 shadow-2xs">
                        <h2 class="text-xl font-bold text-slate-950 border-b border-slate-100 pb-3">2. Dua Cara Kerja Utama: Bakterisid vs Bakteriostatik</h2>

                        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                            <div class="p-5 bg-emerald-50/70 rounded-2xl border border-emerald-200 space-y-2">
                                <span class="text-xs font-bold text-emerald-900 uppercase tracking-wider block">Mekanisme 1: Bakterisid</span>
                                <h3 class="font-bold text-base text-slate-950">Membunuh Bakteri Langsung</h3>
                                <p class="text-xs text-slate-700 leading-relaxed">
                                    Bekerja aktif merusak integritas dinding sel bakteri saat membelah atau menghancurkan membran sitoplasma. Akibatnya terjadi lisis osmosis dan kuman musnah seketika.
                                </p>
                                <div class="pt-2 text-[11px] text-emerald-950 font-medium">
                                    <strong>Contoh Golongan:</strong> Penicillin (Amoxicillin), Cephalosporin (Cefixime, Ceftriaxone), Aminoglycoside (Gentamicin).
                                </div>
                            </div>

                            <div class="p-5 bg-blue-50/70 rounded-2xl border border-blue-200 space-y-2">
                                <span class="text-xs font-bold text-[#0055D3] uppercase tracking-wider block">Mekanisme 2: Bakteriostatik</span>
                                <h3 class="font-bold text-base text-slate-950">Menghambat Perbanyakan Kuman</h3>
                                <p class="text-xs text-slate-700 leading-relaxed">
                                    Bekerja memutus rantai sintesis protein bakteri pada subunit ribosom atau menghambat sintesis asam folat. Bakteri lumpuh dan tidak bertambah banyak, lalu dimusnahkan oleh fagosit sel darah putih.
                                </p>
                                <div class="pt-2 text-[11px] text-blue-950 font-medium">
                                    <strong>Contoh Golongan:</strong> Macrolide (Azithromycin), Tetracycline (Doxycycline), Clindamycin.
                                </div>
                            </div>
                        </div>
                    </div>

                    <!-- Section 3: Klasifikasi Golongan -->
                    <div class="bg-white p-6 sm:p-8 rounded-3xl border border-slate-200/90 space-y-4 shadow-2xs">
                        <h2 class="text-xl font-bold text-slate-950 border-b border-slate-100 pb-3">3. Tabel Penggolongan Antibiotik Resmi</h2>
                        <div class="overflow-x-auto">
                            <table class="w-full text-left text-xs border-collapse">
                                <thead>
                                    <tr class="bg-slate-50 text-slate-800 border-b border-slate-200 font-bold uppercase tracking-wider">
                                        <th class="p-3">Golongan</th>
                                        <th class="p-3">Sifat Kerja</th>
                                        <th class="p-3">Target / Mekanisme</th>
                                        <th class="p-3">Contoh Molekul Obat</th>
                                    </tr>
                                </thead>
                                <tbody class="divide-y divide-slate-100">
                                    <template x-for="item in antibioticClasses" :key="item.name">
                                        <tr class="hover:bg-slate-50">
                                            <td class="p-3 font-bold text-slate-900" x-text="item.name"></td>
                                            <td class="p-3 font-semibold text-[#0055D3]" x-text="item.type"></td>
                                            <td class="p-3 text-slate-600" x-text="item.mechanism"></td>
                                            <td class="p-3 font-medium text-slate-900" x-text="item.examples"></td>
                                        </tr>
                                    </template>
                                </tbody>
                            </table>
                        </div>
                    </div>
                </div>

                <!-- Side Summary (4 cols) -->
                <div class="lg:col-span-4 space-y-6">
                    <div class="bg-white p-6 rounded-3xl border border-slate-200/90 space-y-4 shadow-2xs">
                        <h3 class="text-sm font-extrabold text-slate-900 border-b border-slate-100 pb-2">Rangkuman Kunci</h3>
                        <ul class="space-y-3 text-xs text-slate-700">
                            <li class="flex items-start gap-2">
                                <span class="text-[#0055D3] font-bold">•</span>
                                <span>Antibiotik hanya bekerja untuk infeksi bakteri, bukan virus atau parasit jamur.</span>
                            </li>
                            <li class="flex items-start gap-2">
                                <span class="text-[#0055D3] font-bold">•</span>
                                <span>Pemilihan bakterisid vs bakteriostatik ditentukan dokter berdasarkan kondisi daya tahan imun pasien.</span>
                            </li>
                            <li class="flex items-start gap-2">
                                <span class="text-[#0055D3] font-bold">•</span>
                                <span>Setiap golongan antibiotik memiliki struktur kimia berbeda yang menyerang bagian spesifik sel kuman.</span>
                            </li>
                        </ul>
                    </div>

                    <div class="bg-[#0B1727] text-white p-6 rounded-3xl space-y-4 shadow-sm">
                        <h3 class="text-sm font-bold text-white uppercase tracking-wider">Cari Obat Berdasarkan Golongan</h3>
                        <p class="text-xs text-slate-300">Ingin melihat daftar obat dari golongan tertentu? Buka katalog pencarian terfilter.</p>
                        <button @click="navigate('pencarian')" class="w-full py-2.5 bg-[#FFD200] hover:bg-[#F5B700] text-slate-950 font-bold rounded-full text-xs transition cursor-pointer shadow-xs">
                            Buka Katalog Pencarian →
                        </button>
                    </div>
                </div>
            </div>

            <!-- Content Grid EN -->
            <div x-show="lang === 'en'" class="grid grid-cols-1 lg:grid-cols-12 gap-8">
                <!-- Main Article (8 cols) -->
                <div class="lg:col-span-8 space-y-8">
                    <!-- Section 1 -->
                    <div class="bg-white p-6 sm:p-8 rounded-3xl border border-slate-200/90 space-y-4 shadow-2xs">
                        <h2 class="text-xl font-bold text-slate-950 border-b border-slate-100 pb-3">1. Definition and Therapeutic Function</h2>
                        <p class="text-sm text-slate-700 leading-relaxed">
                            In clinical pharmacology, <strong>antibiotics</strong> are secondary metabolite compounds produced by specific microorganisms, or their synthetic derivatives, that inhibit or destroy the growth of other microorganisms (principally pathogenic bacteria) at low concentrations.
                        </p>
                        <div class="p-4 bg-blue-50/60 rounded-2xl border-l-4 border-[#0055D3] text-xs sm:text-sm text-slate-800 space-y-1">
                            <span class="font-bold block text-slate-950">Clinical Boundary Principle:</span>
                            <p>Antibiotics are specifically engineered to target biological structures of bacterial prokaryotic cells (such as peptidoglycan cell walls or 70S ribosomes). Therefore, antibiotics are <strong>completely ineffective</strong> against viruses, which lack independent cellular structure.</p>
                        </div>
                    </div>

                    <!-- Section 2: Bactericidal vs Bacteriostatic -->
                    <div class="bg-white p-6 sm:p-8 rounded-3xl border border-slate-200/90 space-y-6 shadow-2xs">
                        <h2 class="text-xl font-bold text-slate-950 border-b border-slate-100 pb-3">2. Two Primary Mechanisms: Bactericidal vs Bacteriostatic</h2>

                        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                            <div class="p-5 bg-emerald-50/70 rounded-2xl border border-emerald-200 space-y-2">
                                <span class="text-xs font-bold text-emerald-900 uppercase tracking-wider block">Mechanism 1: Bactericidal</span>
                                <h3 class="font-bold text-base text-slate-950">Kills Bacteria Directly</h3>
                                <p class="text-xs text-slate-700 leading-relaxed">
                                    Actively disrupts bacterial cell wall integrity during division or destroys cytoplasmic membranes. This causes rapid osmotic lysis and immediate bacterial death.
                                </p>
                                <div class="pt-2 text-[11px] text-emerald-950 font-medium">
                                    <strong>Example Classes:</strong> Penicillin (Amoxicillin), Cephalosporin (Cefixime, Ceftriaxone), Aminoglycoside (Gentamicin).
                                </div>
                            </div>

                            <div class="p-5 bg-blue-50/70 rounded-2xl border border-blue-200 space-y-2">
                                <span class="text-xs font-bold text-[#0055D3] uppercase tracking-wider block">Mechanism 2: Bacteriostatic</span>
                                <h3 class="font-bold text-base text-slate-950">Inhibits Bacterial Proliferation</h3>
                                <p class="text-xs text-slate-700 leading-relaxed">
                                    Halts bacterial protein synthesis chains at ribosomal subunits or disrupts folic acid synthesis. Bacteria are rendered dormant, allowing host white blood cell phagocytes to eliminate them.
                                </p>
                                <div class="pt-2 text-[11px] text-blue-950 font-medium">
                                    <strong>Example Classes:</strong> Macrolide (Azithromycin), Tetracycline (Doxycycline), Clindamycin.
                                </div>
                            </div>
                        </div>
                    </div>

                    <!-- Section 3: Official Classification Table -->
                    <div class="bg-white p-6 sm:p-8 rounded-3xl border border-slate-200/90 space-y-4 shadow-2xs">
                        <h2 class="text-xl font-bold text-slate-950 border-b border-slate-100 pb-3">3. Official Antibiotic Classification Table</h2>
                        <div class="overflow-x-auto">
                            <table class="w-full text-left text-xs border-collapse">
                                <thead>
                                    <tr class="bg-slate-50 text-slate-800 border-b border-slate-200 font-bold uppercase tracking-wider">
                                        <th class="p-3">Drug Class</th>
                                        <th class="p-3">Action Type</th>
                                        <th class="p-3">Target / Mechanism</th>
                                        <th class="p-3">Example Molecules</th>
                                    </tr>
                                </thead>
                                <tbody class="divide-y divide-slate-100">
                                    <template x-for="item in antibioticClasses" :key="item.name">
                                        <tr class="hover:bg-slate-50">
                                            <td class="p-3 font-bold text-slate-900" x-text="item.name"></td>
                                            <td class="p-3 font-semibold text-[#0055D3]" x-text="item.type_en || item.type"></td>
                                            <td class="p-3 text-slate-600" x-text="item.mechanism_en || item.mechanism"></td>
                                            <td class="p-3 font-medium text-slate-900" x-text="item.examples"></td>
                                        </tr>
                                    </template>
                                </tbody>
                            </table>
                        </div>
                    </div>
                </div>

                <!-- Side Summary (4 cols) -->
                <div class="lg:col-span-4 space-y-6">
                    <div class="bg-white p-6 rounded-3xl border border-slate-200/90 space-y-4 shadow-2xs">
                        <h3 class="text-sm font-extrabold text-slate-900 border-b border-slate-100 pb-2">Key Takeaways</h3>
                        <ul class="space-y-3 text-xs text-slate-700">
                            <li class="flex items-start gap-2">
                                <span class="text-[#0055D3] font-bold">•</span>
                                <span>Antibiotics only target bacterial infections, not viral or fungal diseases.</span>
                            </li>
                            <li class="flex items-start gap-2">
                                <span class="text-[#0055D3] font-bold">•</span>
                                <span>The choice between bactericidal vs bacteriostatic agents is clinically tailored to patient immune competence.</span>
                            </li>
                            <li class="flex items-start gap-2">
                                <span class="text-[#0055D3] font-bold">•</span>
                                <span>Each antibiotic family features specific biochemical structures aimed at distinct bacterial cell targets.</span>
                            </li>
                        </ul>
                    </div>

                    <div class="bg-[#0B1727] text-white p-6 rounded-3xl space-y-4 shadow-sm">
                        <h3 class="text-sm font-bold text-white uppercase tracking-wider">Search by Drug Class</h3>
                        <p class="text-xs text-slate-300">Looking to browse molecules from a specific pharmacological family? Open the filtered directory.</p>
                        <button @click="navigate('pencarian')" class="w-full py-2.5 bg-[#FFD200] hover:bg-[#F5B700] text-slate-950 font-bold rounded-full text-xs transition cursor-pointer shadow-xs">
                            Open Search Catalog →
                        </button>
                    </div>
                </div>
            </div>
        </div>\n\n        '''

# -----------------------------------------------------------------------------
# VIEW 3: ATURAN PENGGUNAAN
# -----------------------------------------------------------------------------
v3_code = '''<div x-show="currentRoute === 'aturan'" x-cloak class="w-full px-4 sm:px-8 lg:px-10 py-10 space-y-8">
            <div class="border-b border-slate-200 pb-6 flex flex-col sm:flex-row sm:items-end justify-between gap-4">
                <div>
                    <div class="inline-flex items-center gap-2 text-xs font-bold text-[#0055D3] bg-blue-50 border border-blue-200/70 px-3 py-1 rounded-full uppercase tracking-wider mb-2">
                        <span class="w-2 h-2 rounded-full bg-[#0055D3]"></span>
                        <span x-text="t('education_pages.mod2_badge')">Pedoman Kepatuhan Klinis</span>
                    </div>
                    <h1 class="text-2xl sm:text-4xl font-extrabold text-slate-950 tracking-tight mt-1" x-text="t('education_pages.mod2_title')">Aturan Penggunaan Antibiotik yang Benar</h1>
                    <p class="text-xs sm:text-sm text-slate-600 mt-1" x-text="t('education_pages.mod2_desc')">Panduan praktis jadwal waktu dosis, bahaya penghentian mandiri, dan pantangan makanan.</p>
                </div>
                <button @click="navigate('resistensi')" class="px-5 py-2.5 bg-[#0055D3] hover:bg-[#0047B3] text-white rounded-full text-xs font-bold shrink-0 cursor-pointer transition shadow-xs">
                    <span x-text="t('education_pages.mod2_next')">Lanjut: Resistensi Antibiotik →</span>
                </button>
            </div>

            <!-- Aturan ID Content -->
            <div x-show="lang === 'id'" class="grid grid-cols-1 lg:grid-cols-12 gap-8">
                <div class="lg:col-span-8 space-y-8">
                    <!-- 3 Golden Rules -->
                    <div class="bg-white p-6 sm:p-8 rounded-3xl border border-slate-200/90 space-y-6 shadow-2xs">
                        <h2 class="text-xl font-bold text-slate-950 border-b border-slate-100 pb-3">Tiga Prinsip Utama Konsumsi Antibiotik</h2>

                        <div class="space-y-4">
                            <div class="flex items-start gap-4 p-4 bg-[#F8FAFC] rounded-2xl border border-slate-200">
                                <div class="w-8 h-8 rounded-full bg-slate-900 text-white font-bold text-sm flex items-center justify-center shrink-0">1</div>
                                <div>
                                    <h3 class="font-bold text-slate-950 text-sm">Mutlak Mengikuti Resep Dokter Resmi</h3>
                                    <p class="text-xs text-slate-600 mt-1 leading-relaxed">
                                        Jangan pernah membeli antibiotik secara mandiri atau meminta tanpa resep di apotek. Hanya dokter yang berwenang menentukan indikasi infeksi bakteri dan memilih molekul obat yang sesuai.
                                    </p>
                                </div>
                            </div>

                            <div class="flex items-start gap-4 p-4 bg-blue-50/60 rounded-2xl border border-blue-200/80">
                                <div class="w-8 h-8 rounded-full bg-[#0055D3] text-white font-bold text-sm flex items-center justify-center shrink-0 shadow-xs">2</div>
                                <div>
                                    <h3 class="font-bold text-slate-950 text-sm">Disiplin Terhadap Interval Jam (Bukan Waktu Makan)</h3>
                                    <p class="text-xs text-slate-600 mt-1 leading-relaxed">
                                        Aturan 3 kali sehari berarti diminum setiap 8 jam secara teratur dalam 24 jam. Hal ini wajib dijaga agar kadar zat aktif obat di dalam peredaran darah tidak pernah turun di bawah batas bunuh kuman.
                                    </p>
                                </div>
                            </div>

                            <div class="flex items-start gap-4 p-4 bg-rose-50/60 rounded-2xl border border-rose-200/80">
                                <div class="w-8 h-8 rounded-full bg-rose-600 text-white font-bold text-sm flex items-center justify-center shrink-0 shadow-xs">3</div>
                                <div>
                                    <h3 class="font-bold text-slate-950 text-sm">Habiskan Seluruh Paket Obat Tanpa Sisa</h3>
                                    <p class="text-xs text-slate-600 mt-1 leading-relaxed">
                                        Walaupun demam telah reda atau rasa nyeri hilang pada hari ke-2, antibiotik harus tetap dihabiskan sesuai durasi resep (misal 5 atau 7 hari). Menghentikan di tengah jalan melatih kuman menjadi kebal.
                                    </p>
                                </div>
                            </div>
                        </div>
                    </div>

                    <!-- 24-Hour Schedule Matrix -->
                    <div class="bg-white p-6 sm:p-8 rounded-3xl border border-slate-200/90 space-y-4 shadow-2xs">
                        <h2 class="text-xl font-bold text-slate-950 border-b border-slate-100 pb-3">Simulasi Jadwal Dosis Presisi (24 Jam)</h2>
                        <div class="grid grid-cols-1 md:grid-cols-3 gap-3 text-center">
                            <div class="p-4 bg-[#F8FAFC] rounded-2xl border border-slate-200">
                                <span class="text-[11px] font-bold text-[#0055D3] uppercase tracking-wider block">Dosis Pertama</span>
                                <div class="text-2xl font-black text-slate-950 my-1">06:00 WIB</div>
                                <span class="text-xs text-slate-500">Pagi hari saat bangun tidur</span>
                            </div>
                            <div class="p-4 bg-[#F8FAFC] rounded-2xl border border-slate-200">
                                <span class="text-[11px] font-bold text-[#0055D3] uppercase tracking-wider block">Dosis Kedua</span>
                                <div class="text-2xl font-black text-slate-950 my-1">14:00 WIB</div>
                                <span class="text-xs text-slate-500">Tepat 8 jam setelah Dosis 1</span>
                            </div>
                            <div class="p-4 bg-[#F8FAFC] rounded-2xl border border-slate-200">
                                <span class="text-[11px] font-bold text-[#0055D3] uppercase tracking-wider block">Dosis Ketiga</span>
                                <div class="text-2xl font-black text-slate-950 my-1">22:00 WIB</div>
                                <span class="text-xs text-slate-500">Tepat 8 jam setelah Dosis 2</span>
                            </div>
                        </div>
                    </div>

                    <!-- Precautions & Interactions -->
                    <div class="bg-white p-6 sm:p-8 rounded-3xl border border-slate-200/90 space-y-4 shadow-2xs">
                        <h2 class="text-xl font-bold text-slate-950 border-b border-slate-100 pb-3">Hal Penting yang Wajib Diperhatikan</h2>
                        <div class="space-y-3 text-xs text-slate-700">
                            <div class="p-3.5 bg-[#F8FAFC] rounded-2xl border border-slate-200">
                                <strong class="text-slate-950 block mb-0.5">1. Interaksi Kalsium, Susu, dan Obat Maag (Antasida):</strong>
                                Kalsium pada susu dan magnesium/aluminium pada antasida dapat mengikat beberapa molekul antibiotik (seperti Ciprofloxacin dan Tetrasiklin) membentuk senyawa khelat yang tidak bisa diserap tubuh. Beri jarak minimal 2 jam.
                            </div>
                            <div class="p-3.5 bg-[#F8FAFC] rounded-2xl border border-slate-200">
                                <strong class="text-slate-950 block mb-0.5">2. Pantangan Alkohol pada Metronidazole:</strong>
                                Mengonsumsi alkohol bersamaan dengan Metronidazole memicu efek disulfiram berat: mual muntah hebat, sakit kepala berdenyut, dan palpitasi dada.
                            </div>
                            <div class="p-3.5 bg-[#F8FAFC] rounded-2xl border border-slate-200">
                                <strong class="text-slate-950 block mb-0.5">3. Riwayat Alergi Penisilin:</strong>
                                Bila pernah mengalami ruam bentol gatal atau sesak napas setelah minum Amoxicillin, sampaikan kepada dokter sebelum peresepan dilakukan.
                            </div>
                        </div>
                    </div>
                </div>

                <!-- Sidebar Warning -->
                <div class="lg:col-span-4 space-y-6">
                    <div class="bg-rose-50/80 border border-rose-200 p-6 rounded-3xl space-y-4 shadow-2xs">
                        <div class="flex items-center gap-2">
                            <span class="w-6 h-6 rounded-full bg-rose-600 text-white font-bold text-xs flex items-center justify-center">!</span>
                            <h3 class="text-sm font-bold text-rose-950 uppercase tracking-wider">Bahaya Swamedikasi Bebas</h3>
                        </div>
                        <ul class="space-y-2 text-xs text-rose-900 leading-relaxed">
                            <li>• Menggunakan antibiotik sisa di kotak obat masa lalu berisiko salah dosis dan obat kedaluwarsa.</li>
                            <li>• Membagikan antibiotik ke keluarga tanpa pemeriksaan dokter dapat memicu reaksi syok anafilaksis fatal.</li>
                            <li>• Mematikan flora bakteri baik dalam usus sehingga menurunkan imunitas saluran cerna.</li>
                        </ul>
                    </div>
                </div>
            </div>

            <!-- Aturan EN Content -->
            <div x-show="lang === 'en'" class="grid grid-cols-1 lg:grid-cols-12 gap-8">
                <div class="lg:col-span-8 space-y-8">
                    <!-- 3 Golden Rules -->
                    <div class="bg-white p-6 sm:p-8 rounded-3xl border border-slate-200/90 space-y-6 shadow-2xs">
                        <h2 class="text-xl font-bold text-slate-950 border-b border-slate-100 pb-3">Three Core Rules for Antibiotic Use</h2>

                        <div class="space-y-4">
                            <div class="flex items-start gap-4 p-4 bg-[#F8FAFC] rounded-2xl border border-slate-200">
                                <div class="w-8 h-8 rounded-full bg-slate-900 text-white font-bold text-sm flex items-center justify-center shrink-0">1</div>
                                <div>
                                    <h3 class="font-bold text-slate-950 text-sm">Strictly Follow an Official Prescription</h3>
                                    <p class="text-xs text-slate-600 mt-1 leading-relaxed">
                                        Never self-purchase antibiotics or request them over the counter without a prescription. Only licensed medical professionals can diagnose bacterial infections and choose the appropriate therapeutic molecule.
                                    </p>
                                </div>
                            </div>

                            <div class="flex items-start gap-4 p-4 bg-blue-50/60 rounded-2xl border border-blue-200/80">
                                <div class="w-8 h-8 rounded-full bg-[#0055D3] text-white font-bold text-sm flex items-center justify-center shrink-0 shadow-xs">2</div>
                                <div>
                                    <h3 class="font-bold text-slate-950 text-sm">Strict Adherence to Hour Intervals (Not Meal Times)</h3>
                                    <p class="text-xs text-slate-600 mt-1 leading-relaxed">
                                        A 3-times-daily order requires taking doses precisely every 8 hours across a 24-hour cycle. This maintains therapeutic blood levels continuously above the minimum inhibitory concentration (MIC).
                                    </p>
                                </div>
                            </div>

                            <div class="flex items-start gap-4 p-4 bg-rose-50/60 rounded-2xl border border-rose-200/80">
                                <div class="w-8 h-8 rounded-full bg-rose-600 text-white font-bold text-sm flex items-center justify-center shrink-0 shadow-xs">3</div>
                                <div>
                                    <h3 class="font-bold text-slate-950 text-sm">Finish the Entire Course Without Exception</h3>
                                    <p class="text-xs text-slate-600 mt-1 leading-relaxed">
                                        Even if fever subsides or symptoms vanish on day 2, the full prescribed regimen must be finished (e.g., 5 or 7 full days). Stopping prematurely allows surviving resistant bacteria to proliferate.
                                    </p>
                                </div>
                            </div>
                        </div>
                    </div>

                    <!-- 24-Hour Schedule Matrix -->
                    <div class="bg-white p-6 sm:p-8 rounded-3xl border border-slate-200/90 space-y-4 shadow-2xs">
                        <h2 class="text-xl font-bold text-slate-950 border-b border-slate-100 pb-3">24-Hour Dosing Interval Matrix (8-Hour Cycle)</h2>
                        <div class="grid grid-cols-1 md:grid-cols-3 gap-3 text-center">
                            <div class="p-4 bg-[#F8FAFC] rounded-2xl border border-slate-200">
                                <span class="text-[11px] font-bold text-[#0055D3] uppercase tracking-wider block">First Dose</span>
                                <div class="text-2xl font-black text-slate-950 my-1">06:00 AM</div>
                                <span class="text-xs text-slate-500">Morning upon waking up</span>
                            </div>
                            <div class="p-4 bg-[#F8FAFC] rounded-2xl border border-slate-200">
                                <span class="text-[11px] font-bold text-[#0055D3] uppercase tracking-wider block">Second Dose</span>
                                <div class="text-2xl font-black text-slate-950 my-1">02:00 PM</div>
                                <span class="text-xs text-slate-500">Exactly 8 hours after Dose 1</span>
                            </div>
                            <div class="p-4 bg-[#F8FAFC] rounded-2xl border border-slate-200">
                                <span class="text-[11px] font-bold text-[#0055D3] uppercase tracking-wider block">Third Dose</span>
                                <div class="text-2xl font-black text-slate-950 my-1">10:00 PM</div>
                                <span class="text-xs text-slate-500">Exactly 8 hours after Dose 2</span>
                            </div>
                        </div>
                    </div>

                    <!-- Precautions & Interactions -->
                    <div class="bg-white p-6 sm:p-8 rounded-3xl border border-slate-200/90 space-y-4 shadow-2xs">
                        <h2 class="text-xl font-bold text-slate-950 border-b border-slate-100 pb-3">Critical Precautions and Food Interactions</h2>
                        <div class="space-y-3 text-xs text-slate-700">
                            <div class="p-3.5 bg-[#F8FAFC] rounded-2xl border border-slate-200">
                                <strong class="text-slate-950 block mb-0.5">1. Calcium, Dairy, and Antacids Interaction:</strong>
                                Calcium in milk and aluminum/magnesium in antacids bind to antibiotics like Ciprofloxacin and Tetracycline, forming unabsorbable chelate complexes. Separate intake by at least 2 hours.
                            </div>
                            <div class="p-3.5 bg-[#F8FAFC] rounded-2xl border border-slate-200">
                                <strong class="text-slate-950 block mb-0.5">2. Alcohol Prohibition with Metronidazole:</strong>
                                Consuming alcohol with Metronidazole triggers a severe disulfiram reaction: violent nausea, vomiting, throbbing headache, and palpitations.
                            </div>
                            <div class="p-3.5 bg-[#F8FAFC] rounded-2xl border border-slate-200">
                                <strong class="text-slate-950 block mb-0.5">3. Penicillin Allergy History:</strong>
                                If you have ever experienced itchy hives, facial swelling, or breathing distress after taking Amoxicillin, always inform your physician before any antibiotic prescription.
                            </div>
                        </div>
                    </div>
                </div>

                <!-- Sidebar Warning -->
                <div class="lg:col-span-4 space-y-6">
                    <div class="bg-rose-50/80 border border-rose-200 p-6 rounded-3xl space-y-4 shadow-2xs">
                        <div class="flex items-center gap-2">
                            <span class="w-6 h-6 rounded-full bg-rose-600 text-white font-bold text-xs flex items-center justify-center">!</span>
                            <h3 class="text-sm font-bold text-rose-950 uppercase tracking-wider">Dangers of Self-Medication</h3>
                        </div>
                        <ul class="space-y-2 text-xs text-rose-900 leading-relaxed">
                            <li>• Using leftover antibiotics from past illnesses risks expired potency and incorrect dosages.</li>
                            <li>• Sharing antibiotics with family members can cause fatal anaphylactic shock reactions.</li>
                            <li>• Wipes out beneficial gut microbiota, impairing systemic and digestive immune defenses.</li>
                        </ul>
                    </div>
                </div>
            </div>
        </div>\n\n        '''

# -----------------------------------------------------------------------------
# VIEW 4: RESISTENSI
# -----------------------------------------------------------------------------
v4_code = '''<div x-show="currentRoute === 'resistensi'" x-cloak class="w-full px-4 sm:px-8 lg:px-10 py-10 space-y-8">
            <div class="border-b border-slate-200 pb-6 flex flex-col sm:flex-row sm:items-end justify-between gap-4">
                <div>
                    <div class="inline-flex items-center gap-2 text-xs font-bold text-rose-700 bg-rose-50 border border-rose-200 px-3 py-1 rounded-full uppercase tracking-wider mb-2">
                        <span class="w-2 h-2 rounded-full bg-rose-600"></span>
                        <span x-text="t('education_pages.mod3_badge')">Krisis Kesehatan Global</span>
                    </div>
                    <h1 class="text-2xl sm:text-4xl font-extrabold text-slate-950 tracking-tight mt-1" x-text="t('education_pages.mod3_title')">Resistensi Antibiotik (Antimicrobial Resistance)</h1>
                    <p class="text-xs sm:text-sm text-slate-600 mt-1" x-text="t('education_pages.mod3_desc')">Mekanisme terbentuknya kuman kebal obat, dampak fatal bagi sistem medis, dan langkah pencegahannya.</p>
                </div>
                <button @click="navigate('sediaan')" class="px-5 py-2.5 bg-[#0055D3] hover:bg-[#0047B3] text-white rounded-full text-xs font-bold shrink-0 cursor-pointer transition shadow-xs">
                    <span x-text="t('education_pages.mod3_next')">Lanjut: 6 Bentuk Sediaan →</span>
                </button>
            </div>

            <!-- Resistensi ID Content -->
            <div x-show="lang === 'id'" class="grid grid-cols-1 lg:grid-cols-12 gap-8">
                <div class="lg:col-span-8 space-y-8">
                    <!-- Pengertian Resistensi -->
                    <div class="bg-white p-6 sm:p-8 rounded-3xl border border-slate-200/90 space-y-4 shadow-2xs">
                        <h2 class="text-xl font-bold text-slate-950 border-b border-slate-100 pb-3">Apa Itu Resistensi Antibiotik?</h2>
                        <p class="text-sm text-slate-700 leading-relaxed">
                            <strong>Resistensi Antibiotik</strong> terjadi ketika bakteri bermutasi secara genetik sehingga kebal terhadap obat yang sebelumnya mampu membasminya. Kondisi ini mengubah infeksi bakteri yang awalnya mudah diobati menjadi ancaman penyakit yang sulit atau bahkan mustahil disembuhkan.
                        </p>
                        <div class="p-4 bg-slate-100 rounded-2xl text-xs text-slate-800 border-l-4 border-slate-900">
                            <strong>Catatan Penting:</strong> Yang menjadi kebal terhadap obat adalah <strong>bakterinya</strong>, bukan tubuh manusia. Bakteri kebal (sering disebut <em>Superbugs</em>) dapat menular antar manusia dan hewan di masyarakat.
                        </div>
                    </div>

                    <!-- Alur 4 Tahap Terjadinya Resistensi -->
                    <div class="bg-white p-6 sm:p-8 rounded-3xl border border-slate-200/90 space-y-6 shadow-2xs">
                        <h2 class="text-xl font-bold text-slate-950 border-b border-slate-100 pb-3">Alur 4 Tahap Pembentukan Bakteri Kebal</h2>

                        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 text-xs">
                            <div class="p-4 bg-[#F8FAFC] rounded-2xl border border-slate-200 space-y-2">
                                <span class="font-bold text-slate-500 text-[10px]">TAHAP 01</span>
                                <h4 class="font-bold text-slate-900">Infeksi Awal</h4>
                                <p class="text-slate-600 leading-relaxed">Terdapat jutaan bakteri dalam tubuh, sebagian kecil di antaranya membawa gen mutasi kekebalan alami.</p>
                            </div>

                            <div class="p-4 bg-amber-50/70 rounded-2xl border border-amber-200 space-y-2">
                                <span class="font-bold text-amber-800 text-[10px]">TAHAP 02</span>
                                <h4 class="font-bold text-slate-900">Dosis Terputus</h4>
                                <p class="text-slate-600 leading-relaxed">Pasien berhenti minum obat di hari ke-2 karena sudah merasa baikan. Bakteri lemah mati, namun bakteri kuat bertahan.</p>
                            </div>

                            <div class="p-4 bg-orange-50/70 rounded-2xl border border-orange-200 space-y-2">
                                <span class="font-bold text-orange-800 text-[10px]">TAHAP 03</span>
                                <h4 class="font-bold text-slate-900">Perbanyakan Mutan</h4>
                                <p class="text-slate-600 leading-relaxed">Bakteri kebal yang selamat leluasa bereproduksi dan mewariskan sifat resistensi ke generasi berikutnya.</p>
                            </div>

                            <div class="p-4 bg-rose-50/80 rounded-2xl border border-rose-200 space-y-2">
                                <span class="font-bold text-rose-700 text-[10px]">TAHAP 04</span>
                                <h4 class="font-bold text-rose-950">Superbug Tercipta</h4>
                                <p class="text-rose-900 leading-relaxed">Infeksi kambuh kembali. Antibiotik lini pertama tidak lagi berefek dan memerlukan obat lini lanjut yang berisiko tinggi.</p>
                            </div>
                        </div>
                    </div>

                    <!-- 5 Pilar Pencegahan -->
                    <div class="bg-white p-6 sm:p-8 rounded-3xl border border-slate-200/90 space-y-4 shadow-2xs">
                        <h2 class="text-xl font-bold text-slate-950 border-b border-slate-100 pb-3">Lima Langkah Pencegahan Bagi Pasien dan Masyarakat</h2>
                        <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 text-xs text-slate-800">
                            <div class="p-3.5 bg-[#F8FAFC] rounded-2xl border border-slate-200">
                                <strong>1. Hanya dengan Resep Dokter:</strong> Jangan pernah membeli antibiotik tanpa evaluasi medis profesional.
                            </div>
                            <div class="p-3.5 bg-[#F8FAFC] rounded-2xl border border-slate-200">
                                <strong>2. Habiskan Sesuai Instruksi:</strong> Tuntaskan seluruh antibiotik sampai hari terakhir peresepan.
                            </div>
                            <div class="p-3.5 bg-[#F8FAFC] rounded-2xl border border-slate-200">
                                <strong>3. Jangan Pakai Obat Sisa:</strong> Jangan pernah menyimpan sisa obat atau membagikannya ke orang lain.
                            </div>
                            <div class="p-3.5 bg-[#F8FAFC] rounded-2xl border border-slate-200">
                                <strong>4. Higienitas Cuci Tangan:</strong> Cegah infeksi primer dengan rajin mencuci tangan menggunakan sabun.
                            </div>
                        </div>
                    </div>
                </div>

                <!-- Side Impact Stats -->
                <div class="lg:col-span-4 space-y-6">
                    <div class="bg-[#0B1727] text-white p-6 rounded-3xl space-y-4 shadow-sm">
                        <span class="text-xs font-bold text-rose-400 uppercase tracking-wider block">Dampak Fatal</span>
                        <h3 class="text-base font-bold text-white">Akibat Klinis Kegagalan Terapi</h3>
                        <p class="text-xs text-slate-300 leading-relaxed">
                            Resistensi antibiotik menyebabkan luka operasi kecil atau radang paru biasa menjadi sulit diobati, masa rawat inap di rumah sakit menjadi berkali-kali lipat lebih lama, dan biaya perawatan melonjak drastis karena membutuhkan obat lini ketiga.
                        </p>
                    </div>
                </div>
            </div>

            <!-- Resistensi EN Content -->
            <div x-show="lang === 'en'" class="grid grid-cols-1 lg:grid-cols-12 gap-8">
                <div class="lg:col-span-8 space-y-8">
                    <!-- Understanding AMR -->
                    <div class="bg-white p-6 sm:p-8 rounded-3xl border border-slate-200/90 space-y-4 shadow-2xs">
                        <h2 class="text-xl font-bold text-slate-950 border-b border-slate-100 pb-3">What is Antimicrobial Resistance (AMR)?</h2>
                        <p class="text-sm text-slate-700 leading-relaxed">
                            <strong>Antimicrobial Resistance</strong> occurs when bacteria mutate genetically and no longer respond to medicines designed to destroy them. This transforms standard treatable bacterial infections into life-threatening conditions that are exceedingly difficult or impossible to cure.
                        </p>
                        <div class="p-4 bg-slate-100 rounded-2xl text-xs text-slate-800 border-l-4 border-slate-900">
                            <strong>Crucial Medical Fact:</strong> It is the <strong>bacteria</strong> that develop drug resistance, not the human body. Resistant bacteria (commonly known as <em>Superbugs</em>) spread between individuals, food systems, and communities.
                        </div>
                    </div>

                    <!-- 4-Stage Pathway of Resistance -->
                    <div class="bg-white p-6 sm:p-8 rounded-3xl border border-slate-200/90 space-y-6 shadow-2xs">
                        <h2 class="text-xl font-bold text-slate-950 border-b border-slate-100 pb-3">4-Stage Evolution of Resistant Superbugs</h2>

                        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 text-xs">
                            <div class="p-4 bg-[#F8FAFC] rounded-2xl border border-slate-200 space-y-2">
                                <span class="font-bold text-slate-500 text-[10px]">STAGE 01</span>
                                <h4 class="font-bold text-slate-900">Initial Infection</h4>
                                <p class="text-slate-600 leading-relaxed">Millions of bacteria infect tissue; a minuscule fraction naturally carries random drug resistance genes.</p>
                            </div>

                            <div class="p-4 bg-amber-50/70 rounded-2xl border border-amber-200 space-y-2">
                                <span class="font-bold text-amber-800 text-[10px]">STAGE 02</span>
                                <h4 class="font-bold text-slate-900">Premature Cessation</h4>
                                <p class="text-slate-600 leading-relaxed">The patient stops taking medicine early after feeling better. Vulnerable germs die, but hardy mutants survive.</p>
                            </div>

                            <div class="p-4 bg-orange-50/70 rounded-2xl border border-orange-200 space-y-2">
                                <span class="font-bold text-orange-800 text-[10px]">STAGE 03</span>
                                <h4 class="font-bold text-slate-900">Mutant Multiplication</h4>
                                <p class="text-slate-600 leading-relaxed">Surviving resistant bacteria freely replicate and pass resistance plasmids to subsequent generations.</p>
                            </div>

                            <div class="p-4 bg-rose-50/80 rounded-2xl border border-rose-200 space-y-2">
                                <span class="font-bold text-rose-700 text-[10px]">STAGE 04</span>
                                <h4 class="font-bold text-rose-950">Superbug Established</h4>
                                <p class="text-rose-900 leading-relaxed">Infection relapses severely. First-line antibiotics completely fail, necessitating toxic last-resort reserve agents.</p>
                            </div>
                        </div>
                    </div>

                    <!-- 4 Prevention Pillars -->
                    <div class="bg-white p-6 sm:p-8 rounded-3xl border border-slate-200/90 space-y-4 shadow-2xs">
                        <h2 class="text-xl font-bold text-slate-950 border-b border-slate-100 pb-3">Action Steps for Patients and the Public</h2>
                        <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 text-xs text-slate-800">
                            <div class="p-3.5 bg-[#F8FAFC] rounded-2xl border border-slate-200">
                                <strong>1. Prescription Only:</strong> Never purchase or take antibiotics without professional medical evaluation.
                            </div>
                            <div class="p-3.5 bg-[#F8FAFC] rounded-2xl border border-slate-200">
                                <strong>2. Complete the Full Course:</strong> Finish every dose through the prescribed duration, even when symptoms improve.
                            </div>
                            <div class="p-3.5 bg-[#F8FAFC] rounded-2xl border border-slate-200">
                                <strong>3. Never Share Leftovers:</strong> Do not store leftover antibiotics or pass them on to friends or family members.
                            </div>
                            <div class="p-3.5 bg-[#F8FAFC] rounded-2xl border border-slate-200">
                                <strong>4. Rigorous Hand Hygiene:</strong> Prevent primary bacterial transmission by washing hands thoroughly with soap.
                            </div>
                        </div>
                    </div>
                </div>

                <!-- Side Impact Stats -->
                <div class="lg:col-span-4 space-y-6">
                    <div class="bg-[#0B1727] text-white p-6 rounded-3xl space-y-4 shadow-sm">
                        <span class="text-xs font-bold text-rose-400 uppercase tracking-wider block">Clinical Impact</span>
                        <h3 class="text-base font-bold text-white">Consequences of Therapeutic Failure</h3>
                        <p class="text-xs text-slate-300 leading-relaxed">
                            Bacterial resistance turns routine minor surgical incisions and standard pneumonia into complex medical emergencies, prolonging hospital stays significantly and skyrocketing healthcare costs.
                        </p>
                    </div>
                </div>
            </div>
        </div>\n\n        '''

# -----------------------------------------------------------------------------
# VIEW 5: SEDIAAN
# -----------------------------------------------------------------------------
v5_code = '''<div x-show="currentRoute === 'sediaan'" x-cloak class="w-full px-4 sm:px-8 lg:px-10 py-10 space-y-8">
            <div class="border-b border-slate-200 pb-6 flex flex-col sm:flex-row sm:items-end justify-between gap-4">
                <div>
                    <div class="inline-flex items-center gap-2 text-xs font-bold text-[#0055D3] bg-blue-50 border border-blue-200/70 px-3 py-1 rounded-full uppercase tracking-wider mb-2">
                        <span class="w-2 h-2 rounded-full bg-[#0055D3]"></span>
                        <span x-text="t('education_pages.mod4_badge')">Katalog Farmasetika</span>
                    </div>
                    <h1 class="text-2xl sm:text-4xl font-extrabold text-slate-950 tracking-tight mt-1" x-text="t('education_pages.mod4_title')">6 Bentuk Sediaan Antibiotik</h1>
                    <p class="text-xs sm:text-sm text-slate-600 mt-1" x-text="t('education_pages.mod4_desc')">Spesifikasi teknis, rute pemberian, tips penyimpanan, dan contoh sediaan farmasi.</p>
                </div>
                <button @click="navigate('pencarian')" class="px-5 py-2.5 bg-[#0055D3] hover:bg-[#0047B3] text-white rounded-full text-xs font-bold shrink-0 cursor-pointer transition shadow-xs">
                    <span x-text="t('education_pages.mod4_next')">Buka Katalog Pencarian Terfilter →</span>
                </button>
            </div>

            <!-- 6 Sediaan Detailed Cards (Full Width Grid) -->
            <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                <template x-for="form in dosageFormsList" :key="form.slug">
                    <div class="bg-white rounded-3xl border border-slate-200/90 p-6 flex flex-col justify-between space-y-4 shadow-2xs hover:border-[#0055D3] hover:shadow-xl transition-all duration-300">
                        <div class="space-y-3">
                            <div class="flex items-center justify-between text-xs border-b border-slate-100 pb-2">
                                <span class="font-bold text-slate-400 uppercase text-[10px]" x-text="t('education_pages.dosage_no_prefix') + form.sort_order"></span>
                                <span class="font-bold text-[#0055D3] bg-blue-50 px-2.5 py-0.5 rounded-full text-[11px]" x-text="getDosageFormField(form, 'badge')"></span>
                            </div>

                            <!-- Gambar Ilustrasi Bentuk Sediaan -->
                            <div class="h-36 w-full bg-[#F8FAFC] rounded-2xl p-2 flex items-center justify-center border border-slate-100 overflow-hidden">
                                <img :src="getFormImage(form)" :alt="form.name" class="h-32 max-w-full object-contain" onerror="this.onerror=null;this.src='img/tablet.svg';">
                            </div>

                            <h3 class="text-xl font-bold text-slate-950" x-text="getDosageFormField(form, 'name')"></h3>

                            <p class="text-xs text-slate-600 leading-relaxed" x-text="getDosageFormField(form, 'definition')"></p>

                            <div class="p-3 bg-[#F8FAFC] rounded-2xl border border-slate-200 text-xs space-y-2">
                                <div>
                                    <strong class="text-slate-900 block text-[11px]" x-text="t('education_pages.dosage_route_label')">Rute & Cara Pemberian:</strong>
                                    <span class="text-slate-600" x-text="getDosageFormField(form, 'administration_guide')"></span>
                                </div>
                                <div>
                                    <strong class="text-slate-900 block text-[11px]" x-text="t('education_pages.dosage_storage_label')">Penyimpanan Khusus:</strong>
                                    <span class="text-slate-600" x-text="getDosageFormField(form, 'storage_tips')"></span>
                                </div>
                            </div>

                            <div>
                                <span class="text-[11px] font-bold text-slate-700 block mb-1" x-text="t('education_pages.dosage_examples_label')">Contoh Sediaan Terdaftar:</span>
                                <div class="flex flex-wrap gap-1">
                                    <template x-for="ex in getDosageFormExamples(form)" :key="ex">
                                        <span class="px-2 py-0.5 bg-slate-100 text-slate-800 text-[11px] rounded-full border border-slate-200" x-text="ex"></span>
                                    </template>
                                </div>
                            </div>
                        </div>

                        <div class="pt-4 border-t border-slate-100">
                            <button @click="applySediaanFilter(form.name)" class="w-full py-2.5 bg-[#0055D3] hover:bg-[#0047B3] text-white rounded-full text-xs font-bold transition cursor-pointer shadow-xs">
                                <span x-text="t('education_pages.dosage_filter_btn')">Saring Obat Sediaan Ini →</span>
                            </button>
                        </div>
                    </div>
                </template>
            </div>
        </div>\n\n        '''

# Find positions again
v2_start = html.find("<div x-show=\"currentRoute === 'pengertian'\"")
v3_marker = html.find("<!-- VIEW 3: ATURAN PENGGUNAAN")

v3_start = html.find("<div x-show=\"currentRoute === 'aturan'\"")
v4_marker = html.find("<!-- VIEW 4: RESISTENSI ANTIBIOTIK")

v4_start = html.find("<div x-show=\"currentRoute === 'resistensi'\"")
v5_marker = html.find("<!-- VIEW 5: BENTUK SEDIAAN")

v5_start = html.find("<div x-show=\"currentRoute === 'sediaan'\"")
v6_marker = html.find("<!-- VIEW 6: KATALOG")

# Replace in reverse order (v5, v4, v3, v2) so indices stay valid!
print("Patching View 5...")
html = html[:v5_start] + v5_code + html[v6_marker:]

v4_start = html.find("<div x-show=\"currentRoute === 'resistensi'\"")
v5_marker = html.find("<!-- VIEW 5: BENTUK SEDIAAN")
print("Patching View 4...")
html = html[:v4_start] + v4_code + html[v5_marker:]

v3_start = html.find("<div x-show=\"currentRoute === 'aturan'\"")
v4_marker = html.find("<!-- VIEW 4: RESISTENSI ANTIBIOTIK")
print("Patching View 3...")
html = html[:v3_start] + v3_code + html[v4_marker:]

v2_start = html.find("<div x-show=\"currentRoute === 'pengertian'\"")
v3_marker = html.find("<!-- VIEW 3: ATURAN PENGGUNAAN")
print("Patching View 2...")
html = html[:v2_start] + v2_code + html[v3_marker:]

assert html.count('\u2014') == 0, 'Em-dash detected!'

with open('frontend/index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("All 4 educational modules successfully patched with dual ID/EN contents!")
