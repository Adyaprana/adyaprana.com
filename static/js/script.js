/* Adyaprana.com — shared site interactions */
(() => {
    'use strict';

    const root = document.documentElement;
    const $ = (selector, scope = document) => scope.querySelector(selector);
    const $$ = (selector, scope = document) => Array.from(scope.querySelectorAll(selector));
    const navbar = $('#navbar');
    const menu = $('#nav-menu');
    const menuToggle = $('#mobile-toggle');
    const themeToggle = $('#theme-toggle');
    const themeIcon = $('#theme-icon');
    const navLinks = menu ? $$('.nav-link', menu) : [];
    const motion = window.matchMedia('(prefers-reduced-motion: reduce)');
    const themeKey = 'adyaprana.theme';

    // 1. Theme — dark by default, explicit choice persists.
    function readTheme() {
        try {
            return localStorage.getItem(themeKey) === 'light' ? 'light' : 'dark';
        } catch (_) {
            return root.dataset.theme === 'light' ? 'light' : 'dark';
        }
    }

    function applyTheme(theme, persist = false) {
        const dark = theme !== 'light';
        const value = dark ? 'dark' : 'light';
        root.dataset.theme = value;
        root.style.colorScheme = value;
        if (themeIcon) themeIcon.className = dark ? 'fas fa-sun' : 'fas fa-moon';
        if (themeToggle) {
            const label = dark ? 'Switch to light mode' : 'Switch to dark mode';
            themeToggle.setAttribute('aria-label', label);
            themeToggle.title = label;
        }
        try {
            localStorage.setItem('darkMode', String(dark));
            if (persist) localStorage.setItem(themeKey, value);
        } catch (_) { /* Theme remains usable without storage. */ }
    }

    applyTheme(readTheme());
    themeToggle?.addEventListener('click', () => {
        applyTheme(root.dataset.theme === 'light' ? 'dark' : 'light', true);
    });
    window.addEventListener('storage', event => {
        if (event.key === themeKey || event.key === null) applyTheme(readTheme());
    });

    // 2. Active navigation, including legacy blog URLs.
    const normalizePath = path => path.replace(/\/+$/, '') || '/';
    const path = normalizePath(location.pathname);
    const home = path === '/';
    const sections = ['home', 'about', 'projects', 'education', 'future', 'contact']
        .map(id => document.getElementById(id)).filter(Boolean);

    function linkKey(link) {
        // Use existing data attributes; fall back to the actual link target.
        const url = new URL(link.href, location.href);
        const target = normalizePath(url.pathname);
        if (target === '/certificates') return 'certificates';
        if (target === '/social' || target === '/blog') return 'social';
        return link.dataset.section || link.dataset.page ||
            (target === '/' ? url.hash.slice(1) || 'home' : target.slice(1));
    }

    let activeKey;
    function markActive(key) {
        if (activeKey === key) return;
        activeKey = key;
        navLinks.forEach(link => {
            const active = linkKey(link) === key;
            link.classList.toggle('active', active);
            if (active) link.setAttribute('aria-current', home && key !== 'home' ? 'location' : 'page');
            else link.removeAttribute('aria-current');
        });
    }

    function syncNavigation() {
        if (path === '/certificates') return markActive('certificates');
        if (path === '/social' || path === '/blog' || path.startsWith('/blog/')) {
            return markActive('social');
        }
        if (path === '/projects' || path.startsWith('/project/')) return markActive('projects');
        if (!home || !sections.length) return markActive(null);

        const offset = (navbar?.getBoundingClientRect().bottom || 0) + 32;
        let current = sections[0].id;
        for (const section of sections) {
            if (section.getBoundingClientRect().top <= offset) current = section.id;
        }
        if (window.scrollY > 0 && window.scrollY + window.innerHeight >= root.scrollHeight - 4 &&
            sections.some(section => section.id === 'contact')) current = 'contact';
        markActive(current);
    }

    // 3. Accessible mobile menu. Native links keep normal browser behavior.
    function isMobileMenu() {
        return Boolean(menuToggle && getComputedStyle(menuToggle).display !== 'none');
    }

    function setMenu(open, restoreFocus = false) {
        if (!menu || !menuToggle) return;
        const mobile = isMobileMenu();
        open = mobile && open;
        if (!open && mobile && (restoreFocus || menu.contains(document.activeElement))) menuToggle.focus();
        menu.classList.toggle('active', open);
        menuToggle.classList.toggle('active', open);
        menuToggle.setAttribute('aria-expanded', String(open));
        menuToggle.setAttribute('aria-label', open ? 'Close navigation menu' : 'Open navigation menu');
        menu.inert = mobile && !open;
    }

    menuToggle?.addEventListener('click', () => setMenu(!menu?.classList.contains('active')));
    navLinks.forEach(link => link.addEventListener('click', () => {
        if (menu?.classList.contains('active')) setMenu(false);
    }));
    document.addEventListener('click', event => {
        if (menu?.classList.contains('active') && !navbar?.contains(event.target)) setMenu(false);
    });
    document.addEventListener('keydown', event => {
        if (event.key === 'Escape' && menu?.classList.contains('active')) setMenu(false, true);
    });

    // 4. Scroll handling and fixed navigation offset.
    let wasMobile = isMobileMenu();
    let frame = 0;
    function updateScrollOffset() {
        root.style.scrollPaddingTop = `${Math.max(0, navbar?.getBoundingClientRect().bottom || 0) + 16}px`;
    }
    function updateScroll() {
        navbar?.classList.toggle('scrolled', window.scrollY > 24);
        syncNavigation();
    }
    function scheduleScrollUpdate() {
        if (frame) return;
        frame = requestAnimationFrame(() => {
            frame = 0;
            updateScroll();
        });
    }
    function onResize() {
        const mobile = isMobileMenu();
        if (mobile !== wasMobile) {
            wasMobile = mobile;
            setMenu(false);
        }
        updateScrollOffset();
        scheduleScrollUpdate();
    }
    setMenu(false);
    updateScrollOffset();
    updateScroll();
    window.addEventListener('resize', onResize, { passive: true });
    window.addEventListener('scroll', scheduleScrollUpdate, { passive: true });
    window.addEventListener('hashchange', scheduleScrollUpdate);
    if (navbar && 'ResizeObserver' in window) {
        new ResizeObserver(() => { updateScrollOffset(); scheduleScrollUpdate(); }).observe(navbar);
    }
    window.addEventListener('pageshow', () => {
        applyTheme(readTheme());
        setMenu(false);
        onResize();
    });

    // 5. Compatibility for older related-project cards only.
    // New .project-showcase-card anchors already work without JavaScript.
    $$('.project-card:not(a)').forEach(card => {
        const detail = $('a[href*="/project/"]', card);
        if (!detail) return;
        card.addEventListener('click', event => {
            if (event.defaultPrevented || event.button !== 0 || event.ctrlKey || event.metaKey ||
                event.shiftKey || event.altKey || window.getSelection()?.toString() ||
                event.target.closest('a, button, input, select, textarea, label, [role="button"]')) return;
            location.assign(detail.href);
        });
    });

    // 6. Shared notification API retained for page-specific scripts.
    let notificationTimer;
    window.showNotification = function (message, type = 'info') {
        clearTimeout(notificationTimer);
        $('.notification')?.remove();
        const kind = ['success', 'error', 'info'].includes(type) ? type : 'info';
        const icons = { success: 'check-circle', error: 'exclamation-circle', info: 'info-circle' };
        const colors = { success: '#047857', error: '#b91c1c', info: '#1d4ed8' };
        const notification = document.createElement('div');
        notification.className = `notification notification-${kind}`;
        notification.setAttribute('role', kind === 'error' ? 'alert' : 'status');
        notification.style.cssText = `position:fixed;right:12px;bottom:max(12px,env(safe-area-inset-bottom));
            max-width:calc(100vw - 24px);z-index:3000;padding:12px 16px;box-sizing:border-box;
            border-radius:16px;color:white;background:var(--notification-${kind}-bg,${colors[kind]});
            box-shadow:0 4px 12px rgba(0,0,0,.14);`;
        const content = document.createElement('div');
        content.className = 'notification-content';
        content.style.cssText = 'display:flex;align-items:center;gap:12px;';
        const icon = document.createElement('i');
        icon.className = `fas fa-${icons[kind]}`;
        icon.setAttribute('aria-hidden', 'true');
        const text = document.createElement('span');
        text.className = 'notification-message';
        text.textContent = String(message);
        text.style.cssText = 'flex:1;min-width:0;overflow-wrap:anywhere;';
        const close = document.createElement('button');
        close.type = 'button';
        close.className = 'notification-close';
        close.textContent = '×';
        close.setAttribute('aria-label', 'Dismiss notification');
        close.style.cssText = 'background:none;border:0;color:inherit;font-size:24px;cursor:pointer;min-width:32px;min-height:32px;';
        const dismiss = () => { clearTimeout(notificationTimer); notification.remove(); };
        close.addEventListener('click', dismiss);
        content.append(icon, text, close);
        notification.append(content);
        document.body.append(notification);
        notificationTimer = setTimeout(dismiss, 6500);
    };

    // 7. Motion — graceful fallback when AOS is unavailable.
    function removeMotion() {
        $$('[data-aos]').forEach(element => element.removeAttribute('data-aos'));
    }
    function respectMotion() {
        if (motion.matches) {
            removeMotion();
            root.style.scrollBehavior = 'auto';
        } else {
            root.style.removeProperty('scroll-behavior');
        }
    }
    respectMotion();
    if (!motion.matches && window.AOS && $('[data-aos]')) {
        $$('[data-aos-duration]').forEach(el => {
            el.dataset.aosDuration = String(Math.min(600, Number(el.dataset.aosDuration) || 500));
        });
        $$('[data-aos-delay]').forEach(el => {
            el.dataset.aosDelay = String(Math.min(150, Number(el.dataset.aosDelay) || 0));
        });
        try { window.AOS.init({ duration: 500, easing: 'ease-out', once: true, offset: 32 }); }
        catch (_) { removeMotion(); }
    } else { removeMotion(); }
    motion.addEventListener?.('change', respectMotion);

    // 8. Copyright fallback for existing footer templates.
    const year = $('#current-year');
    if (year) year.textContent = String(new Date().getFullYear());
})();