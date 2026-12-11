import os

file_path = r"c:\Users\ASUS\OneDrive\Documents\Antibiotik\frontend\index.html"
with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

start_marker = "            <!-- ========================================\n            <!-- 10.A: LOGIN GATE (BELUM TEROTENTIKASI) -->\n            <!-- ======================================== -->\n            <div x-show=\"!adminLoggedIn\" class=\"max-w-6xl mx-auto py-3 sm:py-8\">"
end_marker = "            </div>\n\n            <!-- ========================================\n            <!-- 10.B: ADMIN CRUD DASHBOARD (SUDAH LOGIN) -->"

if start_marker not in content:
    # Try with single line comment or flexible whitespace
    print("Start marker not found directly, checking variations...")

new_gate = """            <!-- ======================================== -->
            <!-- 10.A: GATE AKSES (BELUM TEROTENTIKASI ADMIN) -->
            <!-- ======================================== -->
            <div x-show="!adminLoggedIn" class="max-w-4xl mx-auto py-8 sm:py-16">

                <!-- 1. JIKA PENGGUNA MASUK SEBAGAI PASIEN (BUKAN ADMIN) -->
                <div x-show="userLoggedIn && userProfile?.role !== 'admin'" class="bg-white rounded-3xl sm:rounded-[36px] border border-amber-200/80 shadow-xl p-8 sm:p-12 text-center space-y-6">
                    <!-- Icon Badge -->
                    <div class="w-16 h-16 mx-auto rounded-3xl bg-amber-50 text-amber-600 border border-amber-200 flex items-center justify-center shadow-xs">
                        <svg class="w-8 h-8" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                            <path stroke-linecap="round" stroke-linejoin="round" d="M16.5 10.5V6.75a4.5 4.5 0 1 0-9 0v3.75m-.75 11.25h10.5a2.25 2.25 0 0 0 2.25-2.25v-6.75a2.25 2.25 0 0 0-2.25-2.25H6.75a2.25 2.25 0 0 0-2.25 2.25Z" />
                        </svg>
                    </div>

                    <div class="space-y-2 max-w-lg mx-auto">
                        <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full text-xs font-extrabold bg-amber-50 text-amber-800 border border-amber-200">
                            <span class="w-2 h-2 rounded-full bg-amber-500"></span>
                            <span>Akses Khusus Administrator</span>
                        </div>
                        <h2 class="text-2xl sm:text-3xl font-black text-slate-900 tracking-tight">
                            Akses Terbatas untuk Staf Farmasi
                        </h2>
                        <p class="text-xs sm:text-sm text-slate-600 leading-relaxed">
                            Halo, <span class="font-bold text-slate-900" x-text="userProfile?.name"></span>. Anda saat ini masuk dengan akun Pasien (<span class="text-[#0055D3] font-semibold" x-text="'@' + (userProfile?.username || 'pasien')"></span>). Penambahan, pengeditan, dan penghapusan data obat pada formularium hanya dapat dilakukan oleh staf apoteker dan administrator resmi.
                        </p>
                    </div>

                    <div class="flex flex-wrap items-center justify-center gap-3 pt-2">
                        <button @click="navigate('profil')" type="button"
                                class="px-6 py-3 rounded-full bg-[#0055D3] hover:bg-[#0047B3] text-white text-xs sm:text-sm font-bold transition shadow-xs flex items-center gap-2 cursor-pointer">
                            <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M10.5 19.5 3 12m0 0 7.5-7.5M3 12h18"/></svg>
                            <span>Kembali ke Profil Saya</span>
                        </button>
                        <button @click="logoutUser(); navigate('profil')" type="button"
                                class="px-6 py-3 rounded-full bg-slate-100 hover:bg-slate-200 text-slate-800 text-xs sm:text-sm font-bold transition border border-slate-200 flex items-center gap-2 cursor-pointer">
                            <svg class="w-4 h-4 text-slate-600" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M15.75 9V5.25A2.25 2.25 0 0 0 13.5 3h-6a2.25 2.25 0 0 0-2.25 2.25v13.5A2.25 2.25 0 0 0 7.5 21h6a2.25 2.25 0 0 0 2.25-2.25V15m3 0 3-3m0 0-3-3m3 3H9"/></svg>
                            <span>Ganti Akun / Masuk Sebagai Admin</span>
                        </button>
                    </div>
                </div>

                <!-- 2. JIKA PENGGUNA BELUM MASUK SAMA SEKALI (TAMU / GUEST) -->
                <div x-show="!userLoggedIn" class="bg-white rounded-3xl sm:rounded-[36px] border border-slate-200/90 shadow-xl p-8 sm:p-12 text-center space-y-6">
                    <!-- Icon / Brand Mark -->
                    <div class="w-16 h-16 mx-auto rounded-3xl bg-blue-50 text-[#0055D3] border border-blue-200 flex items-center justify-center shadow-xs">
                        <svg class="w-8 h-8" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                            <path stroke-linecap="round" stroke-linejoin="round" d="M16.5 10.5V6.75a4.5 4.5 0 1 0-9 0v3.75m-.75 11.25h10.5a2.25 2.25 0 0 0 2.25-2.25v-6.75a2.25 2.25 0 0 0-2.25-2.25H6.75a2.25 2.25 0 0 0-2.25 2.25Z" />
                        </svg>
                    </div>

                    <div class="space-y-2 max-w-lg mx-auto">
                        <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full text-xs font-extrabold bg-blue-50 text-[#0055D3] border border-blue-200">
                            <span class="w-2 h-2 rounded-full bg-[#0055D3]"></span>
                            <span>Portal Autentikasi Terpadu</span>
                        </div>
                        <h2 class="text-2xl sm:text-3xl font-black text-slate-900 tracking-tight">
                            Manajemen Formularium Obat
                        </h2>
                        <p class="text-xs sm:text-sm text-slate-600 leading-relaxed">
                            Panel ini memerlukan otentikasi akun resmi MediLens. Pengguna dan Administrator kini masuk melalui satu portal terpadu yang aman.
                        </p>
                    </div>

                    <div class="flex flex-wrap items-center justify-center gap-3 pt-2">
                        <button @click="navigate('profil')" type="button"
                                class="px-6 py-3 rounded-full bg-[#0055D3] hover:bg-[#0047B3] text-white text-xs sm:text-sm font-bold transition shadow-xs flex items-center gap-2 cursor-pointer">
                            <span>Buka Portal Masuk</span>
                            <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M13.5 4.5 21 12m0 0-7.5 7.5M21 12H3"/></svg>
                        </button>
                        <button @click="navigate('beranda')" type="button"
                                class="px-6 py-3 rounded-full bg-slate-100 hover:bg-slate-200 text-slate-800 text-xs sm:text-sm font-bold transition border border-slate-200 flex items-center gap-2 cursor-pointer">
                            <span>Kembali ke Beranda</span>
                        </button>
                    </div>
                </div>

            </div>"""

idx1 = content.find("<!-- 10.A: LOGIN GATE (BELUM TEROTENTIKASI) -->")
idx2 = content.find("<!-- 10.B: ADMIN CRUD DASHBOARD (SUDAH LOGIN) -->")

if idx1 != -1 and idx2 != -1:
    # Find the comment block start before idx1
    block_start = content.rfind("<!-- ======================================== -->", 0, idx1)
    # Find the closing div tag before idx2
    block_end = content.rfind("</div>", 0, idx2)
    # The div closing tag is 6 chars long
    full_block_end = block_end + 6
    
    updated_content = content[:block_start] + new_gate + "\n\n" + content[content.rfind("<!-- ======================================== -->", block_end, idx2):]
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(updated_content)
    print("SUCCESS: Admin gate replaced cleanly.")
else:
    print(f"FAILED: idx1={idx1}, idx2={idx2}")
