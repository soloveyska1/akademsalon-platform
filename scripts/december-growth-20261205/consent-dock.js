(() => {
  'use strict';

  function excluded() {
    try {
      const url = new URL(location.href);
      if (url.origin !== 'https://akademsalon.ru' ||
          url.searchParams.get('desktop-preview') === '1' ||
          ['welcome', 'retention'].includes(url.searchParams.get('offer_preview'))) {
        return true;
      }
      if (/^\/(?:zayavka|admin|admin-analytics|admin-covers)\.html$/i.test(url.pathname)) {
        return true;
      }
      return window.Salon?.store?.get('salon_analytics_owner_device_v1', null)?.v === 1 ||
        sessionStorage.getItem('salon_analytics_qa_session_v1') === '1' ||
        sessionStorage.getItem('salon_imp') === '1';
    } catch {
      return true;
    }
  }

  function hasVisibleMobileDock() {
    try {
      if (!window.matchMedia || !window.matchMedia('(max-width: 640px)').matches) return false;
      const dock = document.querySelector('.hv-dock, .mobile-dock, .svc-mobile-bar, [data-mobile-dock]');
      if (!dock) return false;
      const st = getComputedStyle(dock);
      if (st.display === 'none' || st.visibility === 'hidden' || parseFloat(st.opacity) === 0) return false;
      const r = dock.getBoundingClientRect();
      return r.height > 12 && r.bottom > window.innerHeight - 120;
    } catch {
      return false;
    }
  }

  function mountConsent() {
    const consent = window.Salon?.consent;
    if (!consent || excluded()) return;
    if (document.querySelector('#dg-consent, #metrics-choice')) return;

    const panel = document.createElement('section');
    panel.id = 'dg-consent';
    panel.className = 'dg-consent';
    panel.setAttribute('role', 'region');
    panel.setAttribute('aria-label', 'Аналитика посещений');
    panel.setAttribute('data-nosnippet', '');
    panel.innerHTML =
      '<p>Помогаем улучшать сайт с помощью статистики посещений (включая Яндекс Метрику). ' +
      '<a href="/consent-analytics.html">Какие данные учитываются</a></p>' +
      '<div class="dg-consent-actions">' +
      '<button type="button" class="dg-consent-btn dg-consent-btn--allow" data-choice="yes">Разрешить</button>' +
      '<button type="button" class="dg-consent-btn dg-consent-btn--deny" data-choice="no">Только необходимые</button>' +
      '</div>';

    document.body.append(panel);

    function syncPosition() {
      panel.classList.toggle('dg-consent--lifted', hasVisibleMobileDock());
    }

    function syncVisibility() {
      const hide = excluded() || !!consent.read();
      panel.hidden = hide;
      if (!hide) syncPosition();
    }

    syncVisibility();
    window.addEventListener('scroll', () => {
      if (!panel.hidden) syncPosition();
    }, { passive: true });
    window.addEventListener('resize', () => {
      if (!panel.hidden) syncPosition();
    }, { passive: true });

    const footerLinks = document.querySelector('.site-footer .footer-links');
    let settingsBtn = footerLinks?.querySelector('button.cookie-settings, button.dg-cookie-settings, button.search-cookie-settings') || null;
    let openedFromFooter = false;

    if (footerLinks && !settingsBtn) {
      settingsBtn = document.createElement('button');
      settingsBtn.type = 'button';
      settingsBtn.className = 'dg-cookie-settings';
      settingsBtn.textContent = 'Настройки cookie';
      settingsBtn.setAttribute('aria-controls', panel.id);
      footerLinks.append(settingsBtn);
      settingsBtn.addEventListener('click', () => {
        if (excluded()) return;
        openedFromFooter = true;
        panel.hidden = false;
        syncPosition();
        panel.querySelector('button')?.focus();
      });
    }

    document.addEventListener('salon:consent', syncVisibility);
    window.addEventListener('salon:analytics-exclusion', syncVisibility);

    panel.addEventListener('keydown', (event) => {
      if (event.key === 'Escape' && !panel.hidden) {
        panel.hidden = true;
        if (openedFromFooter && settingsBtn) settingsBtn.focus();
        openedFromFooter = false;
      }
    });

    panel.addEventListener('click', (event) => {
      const btn = event.target.closest('button[data-choice]');
      if (!btn || excluded()) return;
      consent.save(btn.dataset.choice === 'yes', openedFromFooter ? 'settings' : 'banner');
      panel.hidden = true;
      if (openedFromFooter && settingsBtn) {
        settingsBtn.focus();
      }
      openedFromFooter = false;
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', mountConsent, { once: true });
  } else {
    mountConsent();
  }
})();
