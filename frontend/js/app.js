/**
 * MediLens - Main Client-side Application (Alpine.js Data Model & Hash Router)
 * Fully resilient, offline-ready, anti-slop clinical reference SPA.
 */
(function() {
    'use strict';

    function getStorage() {
        if (typeof window !== 'undefined' && window.MediLensStorage) return window.MediLensStorage;
        if (typeof MediLensStorage !== 'undefined') return MediLensStorage;
        return {
            getFavorites: function() { return ['amoxicillin', 'azithromycin']; },
            toggleFavorite: function() { return []; },
            isFavorite: function() { return false; },
            getHistory: function() { return []; },
            addHistory: function() { return []; },
            clearHistory: function() { return []; },
            getNotes: function() { return ''; },
            saveNotes: function() { return ''; },
            getAdminToken: function() { return null; },
            setAdminToken: function() {},
            removeAdminToken: function() {},
            getAdminUser: function() { return null; },
            setAdminUser: function() {},
            removeAdminUser: function() {}
        };
    }

    function getApi() {
        if (typeof window !== 'undefined' && window.MediLensApi) return window.MediLensApi;
        if (typeof MediLensApi !== 'undefined') return MediLensApi;
        return {
            getHome: async function() { return { popular_medicines: [], dosage_forms: [], stats: {} }; },
            getMedicines: async function() { return { total: 0, data: [], filter_options: { dosage_forms: [], drug_classes: [] } }; },
            getMedicine: async function() { return null; },
            getDosageForms: async function() { return { total: 0, data: [] }; },
            adminLogin: async function() { return {}; },
            adminMe: async function() { return {}; },
            adminLogout: async function() { return {}; },
            createMedicine: async function() { return {}; },
            updateMedicine: async function() { return {}; },
            deleteMedicine: async function() { return {}; },
            uploadImage: async function() { return {}; }
        };
    }

    function safeScrollTop() {
        try {
            if (typeof window !== 'undefined' && typeof window.scrollTo === 'function') {
                window.scrollTo({ top: 0, behavior: 'smooth' });
            }
        } catch (e) {
            try {
                window.scrollTo(0, 0);
            } catch (ignored) {}
        }
    }

    function medilensAppDefinition() {
        var storage = getStorage();

        return {
            currentRoute: 'beranda',
            routeParams: {},
            mobileNav: false,

            // Data Home
            homeData: null,
            loadingHome: true,

            // Data Pencarian & Katalog
            searchQuery: '',
            filterSediaan: 'semua',
            filterGolongan: 'semua',
            filterOrgan: 'semua',
            filterCategoryTab: 'semua',
            medicinesList: [],
            filterOptions: { dosage_forms: [], drug_classes: [] },
            loadingSearch: false,

            // Kategori Organ & Lokasi Infeksi Klinis (Sidebar Medis)
            organCategories: [
                { id: 'semua', name: 'Semua Indikasi', name_en: 'All Indications', icon: 'stethoscope', badge: 'Semua Organ' },
                { id: 'pernapasan', name: 'Saluran Napas & Paru', name_en: 'Respiratory & Lungs', icon: 'lungs', badge: 'Pneumonia / Bronkitis' },
                { id: 'tht', name: 'Telinga, Hidung & THT', name_en: 'Ear, Nose & Throat (ENT)', icon: 'ear', badge: 'Otitis / Sinusitis' },
                { id: 'gigi', name: 'Gigi & Rongga Mulut', name_en: 'Teeth & Oral Cavity', icon: 'tooth', badge: 'Abses & Infeksi Gusi' },
                { id: 'kemih', name: 'Saluran Kemih & Ginjal', name_en: 'Urinary & Kidneys', icon: 'droplet', badge: 'ISK & Pielonefritis' },
                { id: 'pencernaan', name: 'Saluran Cerna & Perut', name_en: 'Digestive & Stomach', icon: 'stomach', badge: 'Tifoid & Kuman Usus' },
                { id: 'kulit', name: 'Kulit & Jaringan Lunak', name_en: 'Skin & Soft Tissue', icon: 'shield', badge: 'Selulitis & Jerawat' },
                { id: 'tulang', name: 'Tulang & Persendian', name_en: 'Bones & Joints', icon: 'bone', badge: 'Osteomielitis Bakterial' }
            ],

            organKeywords: {
                pernapasan: ['pernapasan', 'faringitis', 'tonsilitis', 'bronkitis', 'pneumonia'],
                tht: ['otitis', 'sinusitis', 'telinga', 'tonsilitis'],
                gigi: ['gigi', 'mulut', 'abses'],
                kemih: ['kemih', 'pielonefritis', 'prostatitis', 'saluran kemih'],
                pencernaan: ['cerna', 'perut', 'tifoid', 'usus', 'amebiasis'],
                kulit: ['kulit', 'selulitis', 'impetigo', 'jerawat', 'abses', 'pioderma'],
                tulang: ['tulang', 'sendi', 'osteomielitis']
            },

            // Data Sediaan & Edukasi
            dosageFormsList: [],
            antibioticClasses: [
                {
                    name: 'Penicillin',
                    type: 'Bakterisid',
                    type_en: 'Bactericidal',
                    badge: 'Beta-Laktam',
                    badge_en: 'Beta-Lactam',
                    mechanism: 'Merusak pembentukan dinding sel bakteri peptidoglikan saat membelah aktif',
                    mechanism_en: 'Disrupts bacterial peptidoglycan cell wall synthesis during active division',
                    examples: 'Amoxicillin, Ampicillin, Penicillin V'
                },
                {
                    name: 'Cephalosporin',
                    type: 'Bakterisid',
                    type_en: 'Bactericidal',
                    badge: 'Beta-Laktam Spektrum Luas',
                    badge_en: 'Broad-Spectrum Beta-Lactam',
                    mechanism: 'Menghambat sintesis peptidoglikan dinding sel bakteri dengan ketahanan tinggi terhadap enzim',
                    mechanism_en: 'Inhibits bacterial cell wall peptidoglycan synthesis with high enzymatic resistance',
                    examples: 'Cefixime, Cefadroxil, Ceftriaxone'
                },
                {
                    name: 'Macrolide',
                    type: 'Bakteriostatik',
                    type_en: 'Bacteriostatic',
                    badge: 'Inhibitor Ribosom 50S',
                    badge_en: 'Ribosomal 50S Inhibitor',
                    mechanism: 'Menghambat sintesis rantai protein bakteri pada subunit ribosom 50S',
                    mechanism_en: 'Inhibits bacterial protein chain synthesis at the 50S ribosomal subunit',
                    examples: 'Azithromycin, Erythromycin, Clarithromycin'
                },
                {
                    name: 'Fluoroquinolone',
                    type: 'Bakterisid',
                    type_en: 'Bactericidal',
                    badge: 'Inhibitor Replikasi DNA',
                    badge_en: 'DNA Replication Inhibitor',
                    mechanism: 'Menghambat enzim DNA gyrase & topoisomerase IV sehingga replikasi kuman terhenti',
                    mechanism_en: 'Inhibits bacterial DNA gyrase and topoisomerase IV arresting DNA replication',
                    examples: 'Ciprofloxacin, Levofloxacin, Moxifloxacin'
                },
                {
                    name: 'Tetracycline',
                    type: 'Bakteriostatik',
                    type_en: 'Bacteriostatic',
                    badge: 'Inhibitor Ribosom 30S',
                    badge_en: 'Ribosomal 30S Inhibitor',
                    mechanism: 'Mengikat subunit ribosom 30S untuk mencegah translasi rantai protein bakteri',
                    mechanism_en: 'Binds to the 30S ribosomal subunit preventing bacterial protein translation',
                    examples: 'Doxycycline, Tetracycline, Minocycline'
                },
                {
                    name: 'Aminoglycoside',
                    type: 'Bakterisid',
                    type_en: 'Bactericidal',
                    badge: 'Infeksi Kuman Gram-Negatif',
                    badge_en: 'Gram-Negative Specialist',
                    mechanism: 'Mengikat ribosom 30S dan menyebabkan salah baca mRNA serta kerusakan membran luar kuman',
                    mechanism_en: 'Binds to 30S ribosomes causing mRNA misreading and outer membrane disruption',
                    examples: 'Gentamicin, Amikacin, Tobramycin'
                }
            ],

            // Storage State
            favorites: storage.getFavorites() || [],
            history: storage.getHistory() || [],
            allergyNotes: storage.getNotes() || '',
            savedNotice: false,

            // Modal Detail Obat
            activeModal: null,

            // Admin Panel State, Authentication & CRUD
            adminToken: storage.getAdminToken(),
            adminUser: storage.getAdminUser(),
            adminLoggedIn: !!storage.getAdminToken(),
            adminLoginForm: {
                username: '',
                password: '',
                showPassword: false,
                loading: false,
                error: ''
            },
            adminSearch: '',
            adminFilterClass: 'semua',
            adminFilterForm: 'semua',
            adminModalOpen: false,
            adminModalMode: 'create', // 'create' or 'edit'
            adminLoading: false,
            adminSubmitting: false,
            adminForm: {
                id: null,
                name: '',
                generic_name: '',
                drug_class: 'Penicillin',
                action_type: 'Bakterisid (Membasmi Dinding Sel)',
                indications: '',
                mechanism_summary: '',
                dosage_guide: '',
                usage_instructions: '',
                precautions: '',
                contraindications: '',
                side_effects: '',
                dosage_forms: ['Tablet'],
                image_path: 'tablet.svg',
                is_popular: false,
                prescription_required: true
            },
            adminImageFile: null,
            adminImagePreview: '',
            adminDeleteModal: { open: false, item: null, loading: false },
            toast: { show: false, message: '', type: 'success' },

            // User / Patient Authentication State & Profile
            userToken: (storage.getUserToken && typeof storage.getUserToken === 'function') ? storage.getUserToken() : null,
            userProfile: (storage.getUserProfile && typeof storage.getUserProfile === 'function') ? storage.getUserProfile() : null,
            userLoggedIn: !!((storage.getUserToken && typeof storage.getUserToken === 'function') ? storage.getUserToken() : null),
            userAuthTab: 'login', // 'login' or 'register'
            userLoginForm: {
                username: '',
                password: '',
                showPassword: false,
                loading: false,
                error: ''
            },
            userForgotPasswordModal: false,
            userForgotPasswordForm: {
                identifier: '',
                newPassword: '',
                confirmPassword: '',
                showPassword: false,
                loading: false,
                error: '',
                success: ''
            },
            userRegisterForm: {
                name: '',
                username: '',
                email: '',
                password: '',
                confirmPassword: '',
                showPassword: false,
                avatar: 'avatar-patient-1.svg',
                customAvatarPreview: '',
                phone: '',
                blood_type: 'Belum Cek',
                allergy_notes: '',
                special_condition: 'Dewasa Sehat',
                emergency_contact: '',
                loading: false,
                uploadingAvatar: false,
                error: ''
            },
            profileEditModal: false,
            editProfileForm: {
                name: '',
                username: '',
                email: '',
                phone: '',
                blood_type: 'Belum Cek',
                allergy_notes: '',
                special_condition: 'Dewasa Sehat',
                emergency_contact: '',
                avatar: 'avatar-patient-1.svg',
                customAvatarPreview: '',
                loading: false,
                uploadingAvatar: false,
                error: ''
            },
            avatarOptions: [
                { id: 'avatar-patient-1.svg', name: 'Pasien Kacamata (Biru)', role: 'Pasien' },
                { id: 'avatar-patient-2.svg', name: 'Pasien Berhijab (Toska)', role: 'Pasien' },
                { id: 'avatar-patient-3.svg', name: 'Pasien Santai (Oranye)', role: 'Pasien' },
                { id: 'avatar-patient-4.svg', name: 'Pasien Feminin (Ungu)', role: 'Pasien' },
                { id: 'avatar-admin.svg', name: 'Apoteker / Tenaga Medis', role: 'Praktisi' }
            ],

            // Multi-Language Support (i18n)
            lang: (storage.getLanguage && typeof storage.getLanguage === 'function') ? storage.getLanguage() : 'id',
            openLangDropdown: false,

            // Patient Consultation & Complaints State
            consultationsList: [],
            loadingConsultations: false,
            consultationTab: 'form', // 'form' or 'history'
            consultationForm: {
                subject: '',
                category: 'Konsultasi Aturan Pakai & Dosis',
                medicine_name: '',
                message: '',
                loading: false,
                error: '',
                success: ''
            },
            consultationCategories: [
                'Konsultasi Aturan Pakai & Dosis',
                'Keluhan Efek Samping Obat',
                'Konsultasi Interaksi Obat',
                'Pengaduan Mutu / Sediaan Fisik Obat',
                'Pertanyaan Umum Antibiotik'
            ],

            // Admin Panel Consultations Management State
            adminTab: 'catalog', // 'catalog' or 'consultations'
            adminConsultationsList: [],
            adminConsultationFilter: 'all', // 'all', 'pending', 'replied'
            adminConsultationLoading: false,
            adminPendingConsultationCount: 0,
            adminActiveConsultationId: null,
            adminReplyText: '',
            adminReplyStatus: 'replied',
            adminSubmittingReply: false,

            async init() {
                try {
                    this.handleHashChange();
                    if (typeof window !== 'undefined') {
                        window.addEventListener('hashchange', () => this.handleHashChange());
                    }

                    // Load initial home data
                    var api = getApi();
                    this.homeData = await api.getHome();
                    this.loadingHome = false;

                    // Load initial dosage forms
                    var dfRes = await api.getDosageForms();
                    this.dosageFormsList = (dfRes && dfRes.data) ? dfRes.data : [];

                    // Preload all medicines for instant modal, favorites, and search lookup
                    var medRes = await api.getMedicines('', 'semua', 'semua');
                    if (medRes && medRes.data) {
                        this.medicinesList = medRes.data;
                        this.filterOptions = medRes.filter_options || { dosage_forms: [], drug_classes: [] };
                    }

                    // Sync role and admin session on initialization
                    if (this.userProfile && this.userProfile.role === 'admin') {
                        this.adminLoggedIn = true;
                        this.adminToken = this.userToken;
                        this.adminUser = this.userProfile;
                    }

                    // Sync user profile from server if token exists
                    if (this.userLoggedIn && api.getUserProfile) {
                        api.getUserProfile().then((res) => {
                            if (res && res.user) {
                                this.userProfile = res.user;
                                storage.setUserProfile(res.user);
                                if (res.user.role === 'admin') {
                                    this.adminLoggedIn = true;
                                    this.adminToken = this.userToken;
                                    this.adminUser = res.user;
                                    storage.setAdminToken(this.userToken);
                                    storage.setAdminUser(res.user);
                                } else {
                                    this.adminLoggedIn = false;
                                    this.adminToken = null;
                                    this.adminUser = null;
                                    storage.removeAdminToken();
                                    storage.removeAdminUser();
                                }
                                if (res.user.allergy_notes) {
                                    this.allergyNotes = res.user.allergy_notes;
                                    storage.saveNotes(res.user.allergy_notes);
                                }
                            }
                        }).catch(() => {});
                    }

                    if (this.userLoggedIn) {
                        this.loadUserConsultations();
                    }
                    if (this.adminLoggedIn) {
                        this.loadAdminConsultations();
                    }
                } catch (err) {
                    console.error('[MediLens] Init error:', err);
                    this.loadingHome = false;
                }
            },

            handleHashChange() {
                var rawHash = (typeof window !== 'undefined' && window.location.hash) ? window.location.hash.slice(1) : '/beranda';
                if (!rawHash) rawHash = '/beranda';
                var parts = rawHash.split('?');
                var path = parts[0];
                var queryString = parts[1] || '';
                var cleanPath = path.replace(/^\//, '') || 'beranda';

                this.currentRoute = cleanPath;
                this.mobileNav = false;
                safeScrollTop();

                // Parse URL parameters if any
                if (queryString) {
                    try {
                        var params = new URLSearchParams(queryString);
                        if (params.has('q')) this.searchQuery = params.get('q');
                        if (params.has('sediaan')) this.filterSediaan = params.get('sediaan');
                        if (params.has('golongan')) this.filterGolongan = params.get('golongan');
                        if (params.has('lang')) this.setLanguage(params.get('lang'));
                        if (params.has('tab')) {
                            if (this.currentRoute === 'profil') {
                                this.userAuthTab = params.get('tab');
                            } else {
                                this.consultationTab = params.get('tab');
                            }
                        }
                        if (params.has('auth_tab')) this.userAuthTab = params.get('auth_tab');
                        if (params.has('admin_tab')) this.adminTab = params.get('admin_tab');
                        if (params.has('token')) {
                            var tkn = params.get('token');
                            this.userToken = tkn;
                            storage.setUserToken(tkn);
                            this.userLoggedIn = true;
                            var self = this;
                            var api = getApi();
                            if (api.getUserProfile) {
                                api.getUserProfile().then(function(res) {
                                    if (res && res.user) {
                                        self.userProfile = res.user;
                                        storage.setUserProfile(res.user);
                                        if (res.user.role === 'admin') {
                                            self.adminLoggedIn = true;
                                            self.adminToken = tkn;
                                            self.adminUser = res.user;
                                            storage.setAdminToken(tkn);
                                            storage.setAdminUser(res.user);
                                        }
                                        if (self.currentRoute === 'konsultasi') {
                                            if (self.adminLoggedIn) {
                                                self.navigate('admin');
                                                return;
                                            }
                                            self.loadUserConsultations();
                                        }
                                        if (self.currentRoute === 'admin') {
                                            self.loadAdminConsultations();
                                        }
                                    }
                                });
                            }
                        }
                    } catch (e) {}
                }

                if (this.currentRoute === 'pencarian') {
                    this.executeSearch();
                } else if (this.currentRoute === 'konsultasi') {
                    if (this.adminLoggedIn) {
                        this.navigate('admin');
                        return;
                    }
                    if (this.userLoggedIn) {
                        this.loadUserConsultations();
                    }
                } else if (this.currentRoute === 'admin') {
                    if (this.adminLoggedIn) {
                        this.loadAdminData();
                        this.loadAdminConsultations();
                    } else {
                        this.adminLoginForm.error = '';
                    }
                }
            },

            navigate(route, params) {
                if (route === 'konsultasi' && this.adminLoggedIn) {
                    route = 'admin';
                }
                params = params || {};
                var hash = '#/' + route;
                try {
                    var query = new URLSearchParams(params).toString();
                    if (query) hash += '?' + query;
                } catch (e) {}
                if (typeof window !== 'undefined') {
                    window.location.hash = hash;
                }
            },

            async executeSearch() {
                this.loadingSearch = true;
                var storage = getStorage();
                var api = getApi();

                if (this.searchQuery && this.searchQuery.trim()) {
                    this.history = storage.addHistory(this.searchQuery.trim());
                }

                try {
                    var res = await api.getMedicines(this.searchQuery, this.filterSediaan, this.filterGolongan);
                    this.medicinesList = (res && res.data) ? res.data : [];
                    this.filterOptions = (res && res.filter_options) ? res.filter_options : { dosage_forms: [], drug_classes: [] };
                } catch (e) {
                    console.error('[MediLens] Search error:', e);
                }
                this.loadingSearch = false;
            },

            triggerPopularSearch(drugName) {
                this.searchQuery = drugName;
                this.filterSediaan = 'semua';
                this.filterGolongan = 'semua';
                this.navigate('pencarian', { q: drugName });
            },

            applySediaanFilter(sediaanName) {
                this.filterSediaan = sediaanName;
                this.navigate('pencarian', { q: this.searchQuery, sediaan: sediaanName, golongan: this.filterGolongan });
            },

            getFilteredMedicines() {
                var list = this.medicinesList || [];
                var tab = (this.filterCategoryTab || 'semua').toLowerCase();
                var organ = (this.filterOrgan || 'semua').toLowerCase();
                var organMap = this.organKeywords || {};

                return list.filter(function(m) {
                    // Filter Tab
                    if (tab !== 'semua') {
                        if (tab === 'populer') {
                            if (!m.is_popular) return false;
                        } else {
                            var forms = Array.isArray(m.dosage_forms) ? m.dosage_forms : [];
                            var hasForm = forms.some(function(f) {
                                return f.toLowerCase().indexOf(tab) !== -1;
                            });
                            if (!hasForm) return false;
                        }
                    }

                    // Filter Organ
                    if (organ !== 'semua' && organMap[organ]) {
                        var kws = organMap[organ];
                        var text = ((m.indications || '') + ' ' + (m.name || '')).toLowerCase();
                        var hasKw = kws.some(function(kw) {
                            return text.indexOf(kw.toLowerCase()) !== -1;
                        });
                        if (!hasKw) return false;
                    }

                    return true;
                });
            },

            getOrganCount(organId) {
                if (organId === 'semua') return (this.medicinesList || []).length;
                var kws = (this.organKeywords && this.organKeywords[organId]) ? this.organKeywords[organId] : [];
                return (this.medicinesList || []).filter(function(m) {
                    var text = ((m.indications || '') + ' ' + (m.name || '')).toLowerCase();
                    return kws.some(function(kw) {
                        return text.indexOf(kw.toLowerCase()) !== -1;
                    });
                }).length;
            },

            applyOrganFilter(organId) {
                this.filterOrgan = organId;
            },

            applyCategoryTab(tabId) {
                this.filterCategoryTab = tabId;
            },

            resetFilters() {
                this.searchQuery = '';
                this.filterSediaan = 'semua';
                this.filterGolongan = 'semua';
                this.filterOrgan = 'semua';
                this.filterCategoryTab = 'semua';
                this.navigate('pencarian');
            },

            toggleFav(slug) {
                var storage = getStorage();
                this.favorites = storage.toggleFavorite(slug);
            },

            isFav(slug) {
                return Array.isArray(this.favorites) && this.favorites.indexOf(slug) !== -1;
            },

            clearAllHistory() {
                var storage = getStorage();
                this.history = storage.clearHistory();
            },

            saveAllergyNotes() {
                var storage = getStorage();
                storage.saveNotes(this.allergyNotes);
                this.savedNotice = true;
                setTimeout(() => this.savedNotice = false, 2500);
            },

            openModal(med) {
                this.activeModal = med;
            },

            closeModal() {
                this.activeModal = null;
            },

            getMedImage(med) {
                if (!med) return 'img/tablet.svg';
                var path = med.image_path;
                if (!path || typeof path !== 'string' || path.trim() === '') {
                    var forms = Array.isArray(med.dosage_forms) ? med.dosage_forms : [];
                    var firstForm = (forms[0] || '').toLowerCase();
                    if (firstForm.includes('kapsul')) return 'img/kapsul.svg';
                    if (firstForm.includes('sirup')) return 'img/sirup.svg';
                    if (firstForm.includes('suspensi')) return 'img/suspensi.svg';
                    if (firstForm.includes('injeksi')) return 'img/injeksi.svg';
                    if (firstForm.includes('salep') || firstForm.includes('krim')) return 'img/salep.svg';
                    return 'img/tablet.svg';
                }
                if (path.startsWith('http://') || path.startsWith('https://') || path.startsWith('data:') || path.startsWith('/')) {
                    return path;
                }
                if (path.startsWith('img/')) {
                    return path;
                }
                return 'img/' + path;
            },

            getFormImage(form) {
                if (!form) return 'img/tablet.svg';
                var path = form.image_path || (form.slug ? form.slug + '.svg' : 'tablet.svg');
                if (typeof path !== 'string' || path.trim() === '') return 'img/tablet.svg';
                if (path.startsWith('http://') || path.startsWith('https://') || path.startsWith('data:') || path.startsWith('/')) {
                    return path;
                }
                if (path.startsWith('img/')) {
                    return path;
                }
                return 'img/' + path;
            },

            getDosageFormField(form, field) {
                if (!form) return '';
                if (this.lang === 'en') {
                    var enData = (window.MediLensI18n && window.MediLensI18n.I18N && window.MediLensI18n.I18N.en && window.MediLensI18n.I18N.en.dosage_forms_data) ? window.MediLensI18n.I18N.en.dosage_forms_data[form.slug] : null;
                    if (enData && enData[field]) return enData[field];
                }
                return form[field] || '';
            },

            getDosageFormExamples(form) {
                if (!form) return [];
                if (this.lang === 'en') {
                    var enData = (window.MediLensI18n && window.MediLensI18n.I18N && window.MediLensI18n.I18N.en && window.MediLensI18n.I18N.en.dosage_forms_data) ? window.MediLensI18n.I18N.en.dosage_forms_data[form.slug] : null;
                    if (enData && enData.common_examples) return enData.common_examples;
                }
                return form.common_examples || [];
            },

            getMedicineBySlug(slug) {
                if (!slug) return null;
                var list = this.medicinesList || [];
                for (var i = 0; i < list.length; i++) {
                    if (list[i] && list[i].slug === slug) return list[i];
                }
                var pop = (this.homeData && this.homeData.popular_medicines) ? this.homeData.popular_medicines : [];
                for (var j = 0; j < pop.length; j++) {
                    if (pop[j] && pop[j].slug === slug) return pop[j];
                }
                var capitalName = slug.charAt(0).toUpperCase() + slug.slice(1);
                return {
                    name: capitalName,
                    generic_name: capitalName,
                    slug: slug,
                    drug_class: 'Antibiotik Terdaftar',
                    image_path: slug + '.svg',
                    dosage_forms: ['Tablet']
                };
            },

            // --- USER / PATIENT AUTHENTICATION & PROFILE METHODS ---
            setUserAuthTab(tab) {
                this.userAuthTab = tab;
                this.userLoginForm.error = '';
                this.userRegisterForm.error = '';
            },

            openForgotPassword() {
                this.userForgotPasswordForm = {
                    identifier: (this.userLoginForm.username || '').trim(),
                    newPassword: '',
                    confirmPassword: '',
                    showPassword: false,
                    loading: false,
                    error: '',
                    success: ''
                };
                this.userForgotPasswordModal = true;
            },

            closeForgotPassword() {
                this.userForgotPasswordModal = false;
            },

            async submitForgotPassword() {
                var f = this.userForgotPasswordForm;
                var id = (f.identifier || '').trim();
                var p = (f.newPassword || '').trim();
                var cp = (f.confirmPassword || '').trim();

                if (!id || !p) {
                    f.error = 'Mohon masukkan nama pengguna/email dan kata sandi baru.';
                    return;
                }
                if (p.length < 6) {
                    f.error = 'Kata sandi baru minimal harus 6 karakter.';
                    return;
                }
                if (p !== cp) {
                    f.error = 'Konfirmasi kata sandi baru tidak cocok.';
                    return;
                }

                f.loading = true;
                f.error = '';
                var api = getApi();
                try {
                    var res = await api.userResetPassword(id, p);
                    this.triggerToast(res.message || 'Kata sandi berhasil diatur ulang!');
                    this.userLoginForm.username = id;
                    this.userLoginForm.password = '';
                    this.userForgotPasswordModal = false;
                } catch (err) {
                    console.error('[MediLens User] Reset password error:', err);
                    f.error = err.message || 'Gagal mengatur ulang kata sandi.';
                    this.triggerToast(f.error, 'error');
                } finally {
                    f.loading = false;
                }
            },

            async handleUserAvatarUpload(event, targetType) {
                var file = event.target.files && event.target.files[0];
                if (!file) return;

                var target = (targetType === 'edit') ? this.editProfileForm : this.userRegisterForm;
                target.uploadingAvatar = true;

                // Local preview immediately
                var reader = new FileReader();
                reader.onload = (e) => {
                    target.customAvatarPreview = e.target.result;
                };
                reader.readAsDataURL(file);

                var api = getApi();
                var storage = getStorage();
                try {
                    var res = await api.userUploadAvatar(file);
                    if (res && res.avatar) {
                        target.avatar = res.avatar;
                        target.customAvatarPreview = 'img/' + res.avatar;
                        if (targetType === 'edit' && this.userProfile) {
                            this.userProfile.avatar = res.avatar;
                            storage.setUserProfile(this.userProfile);
                        }
                        this.triggerToast('Foto profil berhasil diunggah!');
                    }
                } catch (err) {
                    console.error('[MediLens Avatar] Upload error:', err);
                    this.triggerToast(err.message || 'Gagal mengunggah foto profil.', 'error');
                } finally {
                    target.uploadingAvatar = false;
                }
            },

            async submitUserLogin() {
                var u = (this.userLoginForm.username || '').trim();
                var p = (this.userLoginForm.password || '').trim();
                if (!u || !p) {
                    this.userLoginForm.error = 'Mohon masukkan email/nama pengguna dan kata sandi.';
                    return;
                }

                this.userLoginForm.loading = true;
                this.userLoginForm.error = '';
                var api = getApi();
                var storage = getStorage();

                try {
                    var res = await api.userLogin(u, p);
                    if (res && res.token && res.user) {
                        this.userToken = res.token;
                        this.userProfile = res.user;
                        this.userLoggedIn = true;
                        storage.setUserToken(res.token);
                        storage.setUserProfile(res.user);

                        if (res.user.role === 'admin') {
                            this.adminLoggedIn = true;
                            this.adminToken = res.token;
                            this.adminUser = res.user;
                            storage.setAdminToken(res.token);
                            storage.setAdminUser(res.user);
                        } else {
                            this.adminLoggedIn = false;
                            this.adminToken = null;
                            this.adminUser = null;
                            storage.removeAdminToken();
                            storage.removeAdminUser();
                        }

                        if (res.user.allergy_notes) {
                            this.allergyNotes = res.user.allergy_notes;
                            storage.saveNotes(res.user.allergy_notes);
                        }
                        this.userLoginForm.password = '';

                        if (res.user.role === 'admin') {
                            this.triggerToast('Login berhasil! Selamat datang, Administrator ' + (res.user.name || 'Apoteker') + '.');
                            this.navigate('admin');
                            await this.loadAdminData();
                        } else {
                            this.triggerToast(res.message || ('Login berhasil! Selamat datang kembali, ' + (res.user.name || '') + '.'));
                            this.navigate('profil');
                        }
                    } else {
                        throw new Error(res.message || 'Gagal melakukan login akun.');
                    }
                } catch (err) {
                    console.error('[MediLens User] Login error:', err);
                    this.userLoginForm.error = err.message || 'Email/nama pengguna atau kata sandi tidak cocok.';
                    this.triggerToast(this.userLoginForm.error, 'error');
                } finally {
                    this.userLoginForm.loading = false;
                }
            },

            async submitUserRegister() {
                var f = this.userRegisterForm;
                var name = (f.name || '').trim();
                var username = (f.username || '').trim();
                var email = (f.email || '').trim();
                var pass = (f.password || '').trim();
                var confirmPass = (f.confirmPassword || '').trim();

                if (!name || !username || !email || !pass) {
                    f.error = 'Mohon lengkapi semua kolom wajib bertanda bintang.';
                    return;
                }

                if (pass.length < 6) {
                    f.error = 'Kata sandi minimal harus terdiri dari 6 karakter.';
                    return;
                }

                if (pass !== confirmPass) {
                    f.error = 'Konfirmasi kata sandi tidak cocok dengan kata sandi.';
                    return;
                }

                f.loading = true;
                f.error = '';
                var api = getApi();
                var storage = getStorage();

                try {
                    var payload = {
                        name: name,
                        username: username,
                        email: email,
                        password: pass,
                        avatar: f.avatar || 'avatar-patient-1.svg',
                        phone: (f.phone || '').trim(),
                        blood_type: f.blood_type || '-',
                        allergy_notes: (f.allergy_notes || '').trim(),
                        emergency_contact: (f.emergency_contact || '').trim(),
                        special_condition: f.special_condition || 'Dewasa Sehat'
                    };

                    var res = await api.userRegister(payload);
                    if (res && res.token && res.user) {
                        this.userToken = res.token;
                        this.userProfile = res.user;
                        this.userLoggedIn = true;
                        storage.setUserToken(res.token);
                        storage.setUserProfile(res.user);
                        if (res.user.allergy_notes) {
                            this.allergyNotes = res.user.allergy_notes;
                            storage.saveNotes(res.user.allergy_notes);
                        }
                        f.password = '';
                        f.confirmPassword = '';
                        this.triggerToast(res.message || 'Akun berhasil dibuat! Selamat datang di MediLens.');
                    } else {
                        throw new Error(res.message || 'Gagal mendaftarkan akun baru.');
                    }
                } catch (err) {
                    console.error('[MediLens User] Register error:', err);
                    f.error = err.message || 'Gagal mendaftar. Pastikan email dan username belum digunakan.';
                    this.triggerToast(f.error, 'error');
                } finally {
                    f.loading = false;
                }
            },

            async logoutUser() {
                var api = getApi();
                var storage = getStorage();
                try {
                    await api.userLogout();
                } catch (e) {}

                try {
                    await api.adminLogout();
                } catch (e) {}

                storage.removeUserToken();
                storage.removeUserProfile();
                storage.removeAdminToken();
                storage.removeAdminUser();

                this.userToken = null;
                this.userProfile = null;
                this.userLoggedIn = false;
                this.adminToken = null;
                this.adminUser = null;
                this.adminLoggedIn = false;

                this.userLoginForm.username = '';
                this.userLoginForm.password = '';
                this.userLoginForm.error = '';

                this.triggerToast('Sesi akun Anda telah berhasil keluar.');
                if (this.currentRoute === 'admin') {
                    this.navigate('profil');
                }
            },

            openEditProfile() {
                var p = this.userProfile || {};
                var currentAvatar = p.avatar || 'avatar-patient-1.svg';
                var isCustom = currentAvatar.startsWith('avatar_user_') || currentAvatar.startsWith('http') || currentAvatar.startsWith('data:');
                this.editProfileForm = {
                    name: p.name || '',
                    username: p.username || '',
                    email: p.email || '',
                    phone: p.phone || '',
                    blood_type: p.blood_type || 'Belum Cek',
                    allergy_notes: p.allergy_notes || this.allergyNotes || '',
                    special_condition: p.special_condition || 'Dewasa Sehat',
                    emergency_contact: p.emergency_contact || '',
                    avatar: currentAvatar,
                    customAvatarPreview: isCustom ? (currentAvatar.startsWith('avatar_user_') ? 'img/' + currentAvatar : currentAvatar) : '',
                    uploadingAvatar: false,
                    loading: false,
                    error: ''
                };
                this.profileEditModal = true;
            },

            closeEditProfile() {
                this.profileEditModal = false;
            },

            async saveProfileChanges() {
                var f = this.editProfileForm;
                if (!f.name || !f.username || !f.email) {
                    f.error = 'Nama lengkap, username, dan email wajib diisi.';
                    return;
                }

                f.loading = true;
                f.error = '';
                var api = getApi();
                var storage = getStorage();

                try {
                    var res = await api.updateUserProfile({
                        name: f.name.trim(),
                        username: f.username.trim(),
                        email: f.email.trim(),
                        phone: (f.phone || '').trim(),
                        blood_type: f.blood_type,
                        allergy_notes: (f.allergy_notes || '').trim(),
                        special_condition: f.special_condition,
                        emergency_contact: (f.emergency_contact || '').trim(),
                        avatar: f.avatar
                    });

                    if (res && res.user) {
                        this.userProfile = res.user;
                        storage.setUserProfile(res.user);
                        if (res.user.allergy_notes) {
                            this.allergyNotes = res.user.allergy_notes;
                            storage.saveNotes(res.user.allergy_notes);
                        }
                        this.profileEditModal = false;
                        this.triggerToast('Profil kesehatan Anda berhasil diperbarui!');
                    } else {
                        throw new Error(res.message || 'Gagal menyimpan perubahan.');
                    }
                } catch (err) {
                    console.error('[MediLens User] Save profile error:', err);
                    f.error = err.message || 'Gagal menyimpan profil.';
                    this.triggerToast(f.error, 'error');
                } finally {
                    f.loading = false;
                }
            },

            getUserAvatar(profile) {
                var p = profile || this.userProfile;
                if (!p || !p.avatar) return 'img/avatar-patient-1.svg';
                var av = p.avatar;
                if (av.startsWith('http://') || av.startsWith('https://') || av.startsWith('data:') || av.startsWith('/')) {
                    return av;
                }
                if (av.startsWith('img/')) return av;
                return 'img/' + av;
            },

            // --- ADMIN AUTHENTICATION METHODS ---
            async submitAdminLogin() {
                var u = (this.adminLoginForm.username || '').trim();
                var p = (this.adminLoginForm.password || '').trim();
                if (!u || !p) {
                    this.adminLoginForm.error = 'Mohon masukkan nama pengguna dan kata sandi.';
                    return;
                }

                this.adminLoginForm.loading = true;
                this.adminLoginForm.error = '';
                var api = getApi();
                var storage = getStorage();

                try {
                    var res = await api.adminLogin(u, p);
                    if (res && res.token) {
                        this.adminToken = res.token;
                        this.adminUser = res.user || { name: 'Apoteker Administrator', email: u };
                        this.adminLoggedIn = true;
                        storage.setAdminToken(res.token);
                        storage.setAdminUser(this.adminUser);
                        this.adminLoginForm.password = '';
                        this.triggerToast(res.message || 'Login berhasil! Selamat bertugas.');
                        await this.loadAdminData();
                    } else {
                        throw new Error(res.message || 'Gagal melakukan otentikasi administrator.');
                    }
                } catch (err) {
                    console.error('[MediLens Admin] Login error:', err);
                    this.adminLoginForm.error = err.message || 'Nama pengguna atau kata sandi tidak cocok.';
                    this.triggerToast(this.adminLoginForm.error, 'error');
                } finally {
                    this.adminLoginForm.loading = false;
                }
            },

            async logoutAdmin() {
                await this.logoutUser();
            },

            // --- ADMIN PANEL CRUD METHODS ---
            async loadAdminData() {
                this.adminLoading = true;
                var api = getApi();
                try {
                    var res = await api.getMedicines('', 'semua', 'semua');
                    this.medicinesList = (res && res.data) ? res.data : [];
                    this.filterOptions = (res && res.filter_options) ? res.filter_options : { dosage_forms: [], drug_classes: [] };
                } catch (e) {
                    console.error('[MediLens] Admin load error:', e);
                }
                this.adminLoading = false;
            },

            openAdminCreate() {
                this.adminModalMode = 'create';
                this.adminForm = {
                    id: null,
                    name: '',
                    generic_name: '',
                    drug_class: 'Penicillin',
                    action_type: 'Bakterisid (Membasmi Dinding Sel)',
                    indications: '',
                    mechanism_summary: '',
                    dosage_guide: '',
                    usage_instructions: '',
                    precautions: '',
                    contraindications: '',
                    side_effects: '',
                    dosage_forms: ['Tablet'],
                    image_path: 'tablet.svg',
                    is_popular: false,
                    prescription_required: true
                };
                this.adminImageFile = null;
                this.adminImagePreview = '';
                this.adminModalOpen = true;
            },

            openAdminEdit(med) {
                this.adminModalMode = 'edit';
                this.adminForm = {
                    id: med.id || med.slug,
                    name: med.name || '',
                    generic_name: med.generic_name || '',
                    drug_class: med.drug_class || 'Penicillin',
                    action_type: med.action_type || 'Bakterisid (Membasmi Dinding Sel)',
                    indications: med.indications || '',
                    mechanism_summary: med.mechanism_summary || '',
                    dosage_guide: med.dosage_guide || '',
                    usage_instructions: med.usage_instructions || '',
                    precautions: med.precautions || '',
                    contraindications: med.contraindications || '',
                    side_effects: med.side_effects || '',
                    dosage_forms: Array.isArray(med.dosage_forms) ? [...med.dosage_forms] : ['Tablet'],
                    image_path: med.image_path || 'tablet.svg',
                    is_popular: !!med.is_popular,
                    prescription_required: med.prescription_required !== false
                };
                this.adminImageFile = null;
                this.adminImagePreview = med.image_path ? (med.image_path.startsWith('http') || med.image_path.startsWith('/') ? med.image_path : 'img/' + med.image_path) : '';
                this.adminModalOpen = true;
            },

            closeAdminModal() {
                this.adminModalOpen = false;
                this.adminImageFile = null;
                this.adminImagePreview = '';
            },

            toggleAdminDosageForm(formName) {
                if (!Array.isArray(this.adminForm.dosage_forms)) {
                    this.adminForm.dosage_forms = [];
                }
                var idx = this.adminForm.dosage_forms.indexOf(formName);
                if (idx > -1) {
                    if (this.adminForm.dosage_forms.length > 1) {
                        this.adminForm.dosage_forms.splice(idx, 1);
                    }
                } else {
                    this.adminForm.dosage_forms.push(formName);
                }
            },

            handleAdminImageSelect(event) {
                var file = event.target.files && event.target.files[0];
                if (!file) return;
                this.adminImageFile = file;
                var reader = new FileReader();
                reader.onload = (e) => {
                    this.adminImagePreview = e.target.result;
                };
                reader.readAsDataURL(file);
            },

            async saveAdminMedicine() {
                if (!this.adminForm.name || !this.adminForm.generic_name || !this.adminForm.indications) {
                    this.triggerToast('Mohon lengkapi nama obat, nama generik, dan indikasi.', 'error');
                    return;
                }
                if (!this.adminForm.dosage_forms || this.adminForm.dosage_forms.length === 0) {
                    this.triggerToast('Pilih minimal satu bentuk sediaan.', 'error');
                    return;
                }

                this.adminSubmitting = true;
                var api = getApi();

                try {
                    var formData = new FormData();
                    formData.append('name', this.adminForm.name);
                    formData.append('generic_name', this.adminForm.generic_name);
                    formData.append('drug_class', this.adminForm.drug_class);
                    formData.append('action_type', this.adminForm.action_type);
                    formData.append('indications', this.adminForm.indications);
                    formData.append('mechanism_summary', this.adminForm.mechanism_summary || 'Mekanisme kerja terstandar farmakope.');
                    formData.append('dosage_guide', this.adminForm.dosage_guide || 'Sesuai resep dokter.');
                    formData.append('usage_instructions', this.adminForm.usage_instructions || 'Habiskan antibiotik sesuai durasi terapi.');
                    formData.append('precautions', this.adminForm.precautions || 'Hati-hati pada gangguan ginjal/hati.');
                    formData.append('contraindications', this.adminForm.contraindications || 'Hipersensitivitas terhadap zat aktif.');
                    formData.append('side_effects', this.adminForm.side_effects || 'Mual ringan, diare ringan.');
                    formData.append('is_popular', this.adminForm.is_popular ? '1' : '0');
                    formData.append('prescription_required', this.adminForm.prescription_required ? '1' : '0');

                    this.adminForm.dosage_forms.forEach(function(f) {
                        formData.append('dosage_forms[]', f);
                    });

                    if (this.adminImageFile) {
                        formData.append('image_file', this.adminImageFile);
                    } else if (this.adminForm.image_path) {
                        formData.append('image_path', this.adminForm.image_path);
                    }

                    var res;
                    if (this.adminModalMode === 'create') {
                        res = await api.createMedicine(formData, true);
                        this.triggerToast(res.message || 'Obat baru berhasil ditambahkan!');
                    } else {
                        res = await api.updateMedicine(this.adminForm.id, formData, true);
                        this.triggerToast(res.message || 'Data obat berhasil diperbarui!');
                    }

                    this.closeAdminModal();
                    await this.loadAdminData();
                    // Refresh home in background
                    api.getHome().then(h => this.homeData = h);
                } catch (err) {
                    console.error('[MediLens Admin] Save error:', err);
                    if (err.message && (err.message.includes('Akses ditolak') || err.message.includes('401') || err.message.includes('kedaluwarsa'))) {
                        this.adminLoggedIn = false;
                        storage.removeAdminToken();
                        storage.removeAdminUser();
                    }
                    this.triggerToast(err.message || 'Gagal menyimpan data obat.', 'error');
                }
                this.adminSubmitting = false;
            },

            confirmDeleteMedicine(med) {
                this.adminDeleteModal = { open: true, item: med, loading: false };
            },

            async executeDeleteMedicine() {
                if (!this.adminDeleteModal.item) return;
                this.adminDeleteModal.loading = true;
                var api = getApi();
                var storage = getStorage();
                var med = this.adminDeleteModal.item;

                try {
                    var id = med.id || med.slug;
                    var res = await api.deleteMedicine(id);
                    this.triggerToast(res.message || 'Obat berhasil dihapus!');
                    this.adminDeleteModal = { open: false, item: null, loading: false };
                    await this.loadAdminData();
                    // Refresh home
                    api.getHome().then(h => this.homeData = h);
                } catch (err) {
                    console.error('[MediLens Admin] Delete error:', err);
                    if (err.message && (err.message.includes('Akses ditolak') || err.message.includes('401') || err.message.includes('kedaluwarsa'))) {
                        this.adminLoggedIn = false;
                        storage.removeAdminToken();
                        storage.removeAdminUser();
                    }
                    this.triggerToast(err.message || 'Gagal menghapus obat.', 'error');
                    this.adminDeleteModal.loading = false;
                }
            },

            getAdminFilteredMedicines() {
                var list = this.medicinesList || [];
                var q = (this.adminSearch || '').toLowerCase().trim();
                var cls = (this.adminFilterClass || 'semua').toLowerCase();
                var form = (this.adminFilterForm || 'semua').toLowerCase();

                return list.filter(function(m) {
                    if (q) {
                        var matchQ = (m.name || '').toLowerCase().includes(q) ||
                                     (m.generic_name || '').toLowerCase().includes(q) ||
                                     (m.indications || '').toLowerCase().includes(q);
                        if (!matchQ) return false;
                    }
                    if (cls !== 'semua') {
                        if ((m.drug_class || '').toLowerCase() !== cls) return false;
                    }
                    if (form !== 'semua') {
                        var forms = Array.isArray(m.dosage_forms) ? m.dosage_forms : [];
                        var hasForm = forms.some(function(f) {
                            return f.toLowerCase().includes(form);
                        });
                        if (!hasForm) return false;
                    }
                    return true;
                });
            },

            // --- i18n METHODS ---
            t(path) {
                if (typeof window !== 'undefined' && window.MediLensI18n && typeof window.MediLensI18n.t === 'function') {
                    return window.MediLensI18n.t(path, this.lang);
                }
                return path;
            },

            setLanguage(langCode) {
                this.lang = (langCode === 'en') ? 'en' : 'id';
                var storage = getStorage();
                if (storage.setLanguage) storage.setLanguage(this.lang);
                this.openLangDropdown = false;
                var msg = (this.lang === 'en') ? 'Language switched to English.' : 'Bahasa dialihkan ke Bahasa Indonesia.';
                this.triggerToast(msg);
            },

            // --- PATIENT CONSULTATION & COMPLAINT METHODS ---
            async loadUserConsultations() {
                if (!this.userLoggedIn) return;
                this.loadingConsultations = true;
                var api = getApi();
                try {
                    var res = await api.getUserConsultations();
                    if (res && res.data) {
                        this.consultationsList = res.data;
                    }
                } catch (e) {
                    console.error('[MediLens] Error loading user consultations:', e);
                } finally {
                    this.loadingConsultations = false;
                }
            },

            async submitConsultation() {
                if (!this.userLoggedIn) {
                    this.navigate('profil');
                    this.triggerToast(this.t('consultation.login_gate_desc'), 'error');
                    return;
                }

                var f = this.consultationForm;
                if (!f.subject.trim() || !f.message.trim()) {
                    f.error = (this.lang === 'en')
                        ? 'Please enter the subject and details of your consultation/complaint.'
                        : 'Mohon lengkapi judul dan detail pertanyaan konsultasi Anda.';
                    return;
                }

                if (f.message.trim().length < 10) {
                    f.error = (this.lang === 'en')
                        ? 'Complaint details must be at least 10 characters.'
                        : 'Detail pertanyaan atau pengaduan minimal 10 karakter.';
                    return;
                }

                f.loading = true;
                f.error = '';
                var api = getApi();
                try {
                    var res = await api.createConsultation({
                        subject: f.subject.trim(),
                        category: f.category,
                        medicine_name: f.medicine_name.trim(),
                        message: f.message.trim()
                    });

                    if (res && res.success) {
                        this.triggerToast(this.t('consultation.success_toast'));
                        f.subject = '';
                        f.message = '';
                        f.medicine_name = '';
                        this.consultationTab = 'history';
                        await this.loadUserConsultations();
                    }
                } catch (err) {
                    console.error('[MediLens] Submit consultation error:', err);
                    f.error = err.message || 'Gagal mengirimkan konsultasi.';
                    this.triggerToast(f.error, 'error');
                } finally {
                    f.loading = false;
                }
            },

            // --- ADMIN CONSULTATION MANAGEMENT METHODS ---
            async loadAdminConsultations() {
                if (!this.adminLoggedIn) return;
                this.adminConsultationLoading = true;
                var api = getApi();
                try {
                    var res = await api.getAdminConsultations(this.adminConsultationFilter);
                    if (res && res.data) {
                        this.adminConsultationsList = res.data;
                        if (res.stats) {
                            this.adminPendingConsultationCount = res.stats.pending || 0;
                        }
                    }
                } catch (e) {
                    console.error('[MediLens] Error loading admin consultations:', e);
                } finally {
                    this.adminConsultationLoading = false;
                }
            },

            getAdminFilteredConsultations() {
                var list = this.adminConsultationsList || [];
                var filter = this.adminConsultationFilter || 'all';
                if (filter === 'all') return list;
                if (filter === 'pending') {
                    return list.filter(function(item) {
                        return item.status === 'pending';
                    });
                }
                if (filter === 'replied') {
                    return list.filter(function(item) {
                        return item.status === 'replied' || item.status === 'closed';
                    });
                }
                return list;
            },

            openAdminConsultationReply(item) {
                this.adminActiveConsultationId = item.id;
                this.adminReplyText = item.admin_reply || '';
                this.adminReplyStatus = (item.status === 'closed') ? 'closed' : 'replied';
            },

            closeAdminConsultationReply() {
                this.adminActiveConsultationId = null;
                this.adminReplyText = '';
            },

            async submitAdminConsultationReply(id) {
                if (!this.adminReplyText.trim()) {
                    this.triggerToast(this.lang === 'en' ? 'Please enter clinical recommendation advice for the patient.' : 'Mohon masukkan teks saran klinis apoteker untuk pasien.', 'error');
                    return;
                }

                this.adminSubmittingReply = true;
                var api = getApi();
                try {
                    var res = await api.adminReplyConsultation(id, this.adminReplyText.trim(), this.adminReplyStatus);
                    if (res && res.success) {
                        this.triggerToast(this.t('admin.success_reply'));
                        this.adminActiveConsultationId = null;
                        this.adminReplyText = '';
                        await this.loadAdminConsultations();
                    }
                } catch (err) {
                    console.error('[MediLens Admin] Reply error:', err);
                    this.triggerToast(err.message || 'Gagal mengirimkan tanggapan.', 'error');
                } finally {
                    this.adminSubmittingReply = false;
                }
            },

            async deleteAdminConsultation(id) {
                if (!confirm(this.t('admin.delete_confirm'))) return;
                var api = getApi();
                try {
                    var res = await api.adminDeleteConsultation(id);
                    if (res && res.success) {
                        this.triggerToast(this.lang === 'en' ? 'Consultation ticket deleted successfully.' : 'Tiket konsultasi berhasil dihapus.');
                        await this.loadAdminConsultations();
                    }
                } catch (err) {
                    console.error('[MediLens Admin] Delete consultation error:', err);
                    this.triggerToast(err.message || 'Gagal menghapus tiket.', 'error');
                }
            },

            triggerToast(message, type = 'success') {
                this.toast = { show: true, message: message, type: type };
                if (this._toastTimer) clearTimeout(this._toastTimer);
                this._toastTimer = setTimeout(() => {
                    this.toast.show = false;
                }, 3500);
            }
        };
    }

    // Expose medilensApp to global window
    if (typeof window !== 'undefined') {
        window.medilensApp = medilensAppDefinition;
    }
    if (typeof global !== 'undefined') {
        global.medilensApp = medilensAppDefinition;
    }

    // Alpine.data registration
    function registerWithAlpine() {
        if (typeof window !== 'undefined' && window.Alpine && typeof window.Alpine.data === 'function') {
            window.Alpine.data('medilensApp', medilensAppDefinition);
        }
    }

    if (typeof window !== 'undefined') {
        if (window.Alpine) {
            registerWithAlpine();
        } else {
            document.addEventListener('alpine:init', registerWithAlpine);
        }
    }
})();
