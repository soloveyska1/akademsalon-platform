(() => {
  'use strict';
  function excluded() {
    const url = new URL(location.href);
    if (url.origin !== 'https://akademsalon.ru' || url.searchParams.get('desktop-preview') === '1' ||
        ['welcome', 'retention'].includes(url.searchParams.get('offer_preview'))) return true;
    try {
      return window.Salon?.store?.get('salon_analytics_owner_device_v1', null)?.v === 1 ||
        sessionStorage.getItem('salon_analytics_qa_session_v1') === '1' ||
        sessionStorage.getItem('salon_imp') === '1';
    } catch {
      return true;
    }
  }
  function mountChoice() {
    const consent = window.Salon?.consent;
    const footer = document.querySelector('.site-footer .footer-links');
    const anchor = document.querySelector('.hv-hint, .doc-meta, .svx-facts, .sen-included, .order-heading');
    if (!consent || !footer || !anchor || excluded() || document.querySelector('#metrics-choice, #search-consent-choice')) return;
    const panel = document.createElement('section');
    panel.id = 'search-consent-choice';
    panel.className = 'search-consent-choice';
    panel.setAttribute('aria-label', 'Аналитика посещений');
    panel.setAttribute('data-nosnippet', '');
    panel.innerHTML = '<p>По желанию можно включить аналитику посещений, в том числе Яндекс Метрику. <a href="/consent-analytics.html">Какие данные учитываются</a></p>' +
      '<div><button type="button" data-choice="yes">Разрешить аналитику</button><button type="button" data-choice="no">Только необходимые</button></div>';
    anchor.after(panel);
    panel.hidden = !!consent.read();
    let settings = footer.querySelector('button.cookie-settings');
    let openedFromFooter = false;
    if (!settings) {
      settings = document.createElement('button');
      settings.type = 'button';
      settings.className = 'search-cookie-settings';
      settings.textContent = 'Настройки cookie';
      settings.setAttribute('aria-controls', panel.id);
      footer.append(settings);
      settings.addEventListener('click', () => {
        if (excluded()) return;
        openedFromFooter = true;
        panel.hidden = false;
        panel.querySelector('button').focus();
      });
    }
    function syncChoice() {
      panel.hidden = excluded() || !!consent.read();
    }
    document.addEventListener('salon:consent', syncChoice);
    window.addEventListener('salon:analytics-exclusion', syncChoice);
    panel.addEventListener('click', event => {
      const button = event.target.closest('button[data-choice]');
      if (!button || excluded()) return;
      consent.save(button.dataset.choice === 'yes', openedFromFooter ? 'settings' : 'banner');
      panel.hidden = true;
      if (openedFromFooter) settings.focus();
      else {
        const controls = document.querySelectorAll('a[href],button:not(:disabled),input:not(:disabled),select:not(:disabled),textarea:not(:disabled),[tabindex="0"]');
        for (const element of controls) {
          if (panel.contains(element) || !(panel.compareDocumentPosition(element) & Node.DOCUMENT_POSITION_FOLLOWING) ||
              element.tabIndex < 0 || element.closest('[inert]') || !element.getClientRects().length) continue;
          element.focus({preventScroll:true});
          if (document.activeElement === element) break;
        }
        if (document.activeElement === document.body || panel.contains(document.activeElement)) {
          settings.focus({preventScroll:true});
        }
      }
      openedFromFooter = false;
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', mountChoice, {once:true});
  else mountChoice();
})();
