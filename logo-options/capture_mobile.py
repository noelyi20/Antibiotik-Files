import subprocess

html = """<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
    <script src="https://cdn.tailwindcss.com"></script>
    <script>
        tailwind.config = {
            theme: {
                extend: {
                    fontFamily: {
                        sans: ['"Plus Jakarta Sans"', 'sans-serif'],
                    }
                }
            }
        }
    </script>
</head>
<body class="bg-slate-900/60 p-3 min-h-screen flex items-center justify-center font-sans antialiased">

    <div class="relative bg-white rounded-2xl max-w-sm w-full p-4 shadow-2xl border border-slate-200 space-y-4 max-h-[92vh] overflow-y-auto">
        
        <!-- Floating Close Button -->
        <button type="button"
                class="absolute top-3.5 right-3.5 p-2 rounded-full bg-slate-100 text-slate-500 hover:text-slate-800 transition cursor-pointer z-10">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M6 18L18 6M6 6l12 12"/></svg>
        </button>

        <!-- Header: Badges & Title -->
        <div class="border-b border-slate-200/90 pb-3 pr-10 space-y-2">
            <!-- Badges (Clean Wrap, No Word Breaking) -->
            <div class="flex flex-wrap items-center gap-1.5">
                <span class="inline-block px-2.5 py-0.5 rounded-full text-[11px] font-bold bg-blue-50 text-[#0055D3] border border-blue-200/70 whitespace-nowrap shadow-2xs">
                    Penicillin
                </span>

                <span class="inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full text-[11px] font-extrabold bg-rose-50 text-rose-700 border border-rose-200 whitespace-nowrap shadow-2xs">
                    <span class="w-3.5 h-3.5 rounded-full bg-rose-600 border border-slate-900 text-slate-900 text-[8px] font-black flex items-center justify-center shrink-0">K</span>
                    <span>Resep Dokter</span>
                </span>

                <span class="inline-block px-2.5 py-0.5 rounded-full text-[11px] font-medium bg-slate-100 text-slate-700 border border-slate-200/80 whitespace-nowrap shadow-2xs">
                    Bakterisid
                </span>
            </div>

            <div>
                <h2 class="text-xl font-black text-slate-950 uppercase tracking-tight leading-tight">Amoxicillin</h2>
                <span class="text-xs text-slate-500 italic block mt-0.5">Amoxicillin Trihydrate</span>
            </div>
        </div>

        <!-- Product Photo Stage -->
        <div class="bg-[#F8FAFC] rounded-2xl p-4 flex items-center justify-center border border-slate-100">
            <img src="c:/Users/ASUS/OneDrive/Documents/Antibiotik/frontend/img/amoxicillin.svg"
                 alt="Amoxicillin"
                 class="h-32 max-w-full object-contain drop-shadow-sm">
        </div>

        <div class="space-y-3 text-xs">
            <div>
                <strong class="text-slate-800 block mb-1 uppercase tracking-wider text-[10px] font-bold">Bentuk Sediaan Terdaftar:</strong>
                <div class="flex flex-wrap gap-1.5">
                    <span class="px-2.5 py-1 bg-slate-100 text-slate-800 rounded-lg font-semibold text-[11px] border border-slate-200/70">Tablet</span>
                    <span class="px-2.5 py-1 bg-slate-100 text-slate-800 rounded-lg font-semibold text-[11px] border border-slate-200/70">Kapsul</span>
                    <span class="px-2.5 py-1 bg-slate-100 text-slate-800 rounded-lg font-semibold text-[11px] border border-slate-200/70">Sirup</span>
                    <span class="px-2.5 py-1 bg-slate-100 text-slate-800 rounded-lg font-semibold text-[11px] border border-slate-200/70">Suspensi</span>
                    <span class="px-2.5 py-1 bg-slate-100 text-slate-800 rounded-lg font-semibold text-[11px] border border-slate-200/70">Injeksi</span>
                </div>
            </div>

            <div class="p-3.5 bg-[#F8FAFC] rounded-xl border border-slate-200">
                <strong class="text-slate-950 block mb-1 font-extrabold text-xs">Indikasi Terapeutik:</strong>
                <p class="text-slate-700 leading-relaxed">Infeksi saluran pernapasan atas (faringitis, tonsilitis), otitis media akut, bronkitis bakterial, infeksi gigi, dan kulit.</p>
            </div>

            <div class="p-3.5 bg-blue-50/70 rounded-xl border border-blue-200">
                <strong class="text-[#0055D3] block mb-1 font-extrabold text-xs">Aturan Penggunaan dan Jadwal Dosis:</strong>
                <p class="text-slate-800 leading-relaxed">Dapat diminum bersama atau tanpa makanan. Wajib dihabiskan seluruhnya sesuai instruksi resep dokter meskipun gejala sudah hilang.</p>
                <p class="mt-1.5 font-bold text-[#0055D3]">Pedoman Dosis Acuan: <span class="text-slate-800 font-semibold">Dewasa: 250 - 500 mg setiap 8 jam.</span></p>
            </div>
        </div>

        <!-- Footer Buttons -->
        <div class="pt-3 border-t border-slate-200 flex flex-col gap-2">
            <button type="button" class="w-full py-2.5 bg-[#0055D3] text-white rounded-full text-xs font-bold shadow-xs text-center cursor-pointer">
                Tutup Jendela Monograf
            </button>
            <button type="button" class="w-full py-2 rounded-full border border-slate-200 text-xs font-bold text-slate-700 hover:bg-slate-50 transition text-center cursor-pointer">
                Simpan ke Favorit ☆
            </button>
        </div>

    </div>

</body>
</html>
"""

with open(r"c:\Users\ASUS\OneDrive\Documents\Antibiotik\logo-options\modal-preview.html", "w", encoding="utf-8") as f:
    f.write(html)

edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
cmd = [
    edge_path,
    "--headless=new",
    "--disable-gpu",
    "--window-size=390,844",
    r"--screenshot=c:\Users\ASUS\OneDrive\Documents\Antibiotik\logo-options\mobile-monograf-preview.png",
    r"c:\Users\ASUS\OneDrive\Documents\Antibiotik\logo-options\modal-preview.html"
]
subprocess.run(cmd, check=True)
print("Mobile monograf preview generated.")
