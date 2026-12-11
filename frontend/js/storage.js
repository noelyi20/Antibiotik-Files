/**
 * MediLens - Client-side Storage Manager (Safe LocalStorage Wrapper)
 * Handles Favorites, Search History, and Allergy Notes with in-memory fallback.
 */
(function() {
    'use strict';

    var memoryStore = {};

    function safeGet(key, fallback) {
        try {
            if (typeof window !== 'undefined' && window.localStorage) {
                var item = window.localStorage.getItem(key);
                return item !== null ? item : fallback;
            }
        } catch (e) {
            console.warn('[MediLensStorage] localStorage get error, using fallback:', e);
        }
        return memoryStore[key] !== undefined ? memoryStore[key] : fallback;
    }

    function safeSet(key, val) {
        try {
            if (typeof window !== 'undefined' && window.localStorage) {
                window.localStorage.setItem(key, val);
                return;
            }
        } catch (e) {
            console.warn('[MediLensStorage] localStorage set error, using memory:', e);
        }
        memoryStore[key] = val;
    }

    function safeRemove(key) {
        try {
            if (typeof window !== 'undefined' && window.localStorage) {
                window.localStorage.removeItem(key);
            }
        } catch (e) {}
        delete memoryStore[key];
    }

    var MediLensStorage = {
        getFavorites: function() {
            try {
                return JSON.parse(safeGet('medilens_favs', '["amoxicillin", "azithromycin"]'));
            } catch (e) {
                return ["amoxicillin", "azithromycin"];
            }
        },

        toggleFavorite: function(slug) {
            var favs = this.getFavorites();
            var index = favs.indexOf(slug);
            if (index > -1) {
                favs.splice(index, 1);
            } else {
                favs.push(slug);
            }
            safeSet('medilens_favs', JSON.stringify(favs));
            return favs;
        },

        isFavorite: function(slug) {
            return this.getFavorites().indexOf(slug) !== -1;
        },

        getHistory: function() {
            try {
                return JSON.parse(safeGet('medilens_history', '[{"term":"Amoxicillin","time":"Hari ini"},{"term":"Resistensi","time":"Kemarin"}]'));
            } catch (e) {
                return [];
            }
        },

        addHistory: function(term) {
            if (!term || typeof term !== 'string' || !term.trim()) return this.getHistory();
            term = term.trim();
            var now = new Date();
            var timeStr = now.toLocaleDateString('id-ID', { day: 'numeric', month: 'short' }) + ' ' +
                          now.toLocaleTimeString('id-ID', { hour: '2-digit', minute: '2-digit' });
            var hist = this.getHistory();
            var filtered = hist.filter(function(h) {
                return h.term.toLowerCase() !== term.toLowerCase();
            });
            filtered.unshift({ term: term, time: timeStr });
            var trimmed = filtered.slice(0, 15);
            safeSet('medilens_history', JSON.stringify(trimmed));
            return trimmed;
        },

        clearHistory: function() {
            safeRemove('medilens_history');
            return [];
        },

        getNotes: function() {
            return safeGet('medilens_notes', '');
        },

        saveNotes: function(text) {
            safeSet('medilens_notes', text || '');
            return text || '';
        },

        // --- Admin Authentication Storage ---
        getAdminToken: function() {
            var token = safeGet('medilens_admin_token', null);
            return (token && token !== 'null' && token !== 'undefined') ? token : null;
        },

        setAdminToken: function(token) {
            if (token) {
                safeSet('medilens_admin_token', token);
            } else {
                safeRemove('medilens_admin_token');
            }
        },

        removeAdminToken: function() {
            safeRemove('medilens_admin_token');
        },

        getAdminUser: function() {
            try {
                var raw = safeGet('medilens_admin_user', null);
                if (!raw || raw === 'null' || raw === 'undefined') return null;
                return JSON.parse(raw);
            } catch (e) {
                return null;
            }
        },

        setAdminUser: function(user) {
            if (user) {
                safeSet('medilens_admin_user', JSON.stringify(user));
            } else {
                safeRemove('medilens_admin_user');
            }
        },

        removeAdminUser: function() {
            safeRemove('medilens_admin_user');
        },

        // --- User/Patient Authentication Storage ---
        getUserToken: function() {
            var token = safeGet('medilens_user_token', null);
            return (token && token !== 'null' && token !== 'undefined') ? token : null;
        },

        setUserToken: function(token) {
            if (token) {
                safeSet('medilens_user_token', token);
            } else {
                safeRemove('medilens_user_token');
            }
        },

        removeUserToken: function() {
            safeRemove('medilens_user_token');
        },

        getUserProfile: function() {
            try {
                var raw = safeGet('medilens_user_profile', null);
                if (!raw || raw === 'null' || raw === 'undefined') return null;
                return JSON.parse(raw);
            } catch (e) {
                return null;
            }
        },

        setUserProfile: function(profile) {
            if (profile) {
                safeSet('medilens_user_profile', JSON.stringify(profile));
            } else {
                safeRemove('medilens_user_profile');
            }
        },

        removeUserProfile: function() {
            safeRemove('medilens_user_profile');
        },

        // --- Language Preference Storage (id / en) ---
        getLanguage: function() {
            return safeGet('medilens_lang', 'id');
        },

        setLanguage: function(lang) {
            safeSet('medilens_lang', lang === 'en' ? 'en' : 'id');
        }
    };

    // Expose both globally and on window
    if (typeof window !== 'undefined') {
        window.MediLensStorage = MediLensStorage;
    }
    if (typeof global !== 'undefined') {
        global.MediLensStorage = MediLensStorage;
    }
})();
