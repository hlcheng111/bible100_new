(function () {
  var body = document.body;
  var sidebar = document.getElementById('globalSidebar');
  var backdrop = document.getElementById('drawerBackdrop');
  var collapseBtn = document.getElementById('sidebarCollapseBtn');
  var showBtn = document.getElementById('showSidebarBtn');
  var langBtn = document.getElementById('langToggleBtn');

  // Restore bilingual preference
  try {
    if (localStorage.getItem('hymnology_hide_en') === '1') {
      body.classList.add('hide-en');
    }
    var currentSlug = body.getAttribute('data-lesson-slug');
    if (currentSlug) {
      localStorage.setItem('hymnology_last_lesson', currentSlug);
    }
  } catch (e) {}

  function updateLangBtn() {
    if (!langBtn) return;
    var hidden = body.classList.contains('hide-en');
    langBtn.textContent = hidden ? '顯示英文副標' : '隱藏英文副標';
    langBtn.setAttribute('aria-pressed', hidden ? 'true' : 'false');
  }
  updateLangBtn();

  if (langBtn) {
    langBtn.addEventListener('click', function () {
      body.classList.toggle('hide-en');
      updateLangBtn();
      try {
        localStorage.setItem(
          'hymnology_hide_en',
          body.classList.contains('hide-en') ? '1' : '0'
        );
      } catch (e) {}
    });
  }

  function closeMobileDrawer() {
    if (!sidebar || !backdrop) return;
    sidebar.classList.remove('mobile-open');
    backdrop.classList.remove('open');
  }

  if (collapseBtn) {
    collapseBtn.addEventListener('click', function () {
      body.classList.add('sidebar-collapsed');
    });
  }

  if (showBtn) {
    showBtn.addEventListener('click', function () {
      if (window.innerWidth < 1024) {
        var opening = !sidebar.classList.contains('mobile-open');
        sidebar.classList.toggle('mobile-open', opening);
        backdrop.classList.toggle('open', opening);
      } else {
        body.classList.remove('sidebar-collapsed');
      }
    });
  }

  if (backdrop) {
    backdrop.addEventListener('click', closeMobileDrawer);
  }

  if (sidebar) {
    sidebar.querySelectorAll('a').forEach(function (link) {
      link.addEventListener('click', function () {
        if (window.innerWidth < 1024) closeMobileDrawer();
      });
    });
  }

  // Round 2 topbar jump row: Appendix dropdown & Scroll-Spy
  var appBtn = document.getElementById('topbarAppBtn');
  var appMenu = document.getElementById('topbarAppMenu');
  if (appBtn && appMenu) {
    appBtn.addEventListener('click', function (e) {
      e.stopPropagation();
      var opening = appMenu.hidden;
      appMenu.hidden = !opening;
      appBtn.setAttribute('aria-expanded', opening ? 'true' : 'false');
    });
    appMenu.querySelectorAll('a').forEach(function (a) {
      a.addEventListener('click', function () {
        appMenu.hidden = true;
        appBtn.setAttribute('aria-expanded', 'false');
      });
    });
    document.addEventListener('click', function (e) {
      if (!appMenu.hidden && !appMenu.contains(e.target) && e.target !== appBtn) {
        appMenu.hidden = true;
        appBtn.setAttribute('aria-expanded', 'false');
      }
    });
  }

  var jumpLinks = document.querySelectorAll('.topbar-jump-row a.jump-link[href^="#"]');
  if (jumpLinks.length > 0 && 'IntersectionObserver' in window) {
    var secIds = [];
    var linkById = {};
    jumpLinks.forEach(function (a) {
      var id = a.getAttribute('href').slice(1);
      if (id) {
        secIds.push(id);
        linkById[id] = a;
      }
    });
    var appIds = ['appendix-comparison', 'appendix-multiuse', 'appendix-ai-checklist', 'appendix-lesson-plan'];
    var observer = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            var id = entry.target.id;
            jumpLinks.forEach(function (l) { l.classList.remove('is-current'); });
            if (appBtn) appBtn.classList.remove('is-current');
            if (linkById[id]) {
              linkById[id].classList.add('is-current');
            } else if (appIds.indexOf(id) !== -1 && appBtn) {
              appBtn.classList.add('is-current');
            }
          }
        });
      },
      { rootMargin: '-120px 0px -65% 0px', threshold: 0.01 }
    );
    secIds.concat(appIds).forEach(function (id) {
      var target = document.getElementById(id);
      if (target) observer.observe(target);
    });
  }
})();
