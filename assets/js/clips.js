/* Clip pairs (_includes/clip-pair.html): both videos start together when scrolled into view and
   pause when out of view. Nothing starts by itself under prefers-reduced-motion, or once the
   visitor has paused. */
(function () {
  var calm = window.matchMedia('(prefers-reduced-motion: reduce)');

  document.querySelectorAll('[data-clip-pair]').forEach(function (pair) {
    var vids = Array.prototype.slice.call(pair.querySelectorAll('video'));
    var btn = pair.querySelector('.clip-pair__toggle');
    var wanted = false, stopped = false, tries = 0;

    function label() {
      btn.textContent = vids.some(function (v) { return !v.paused; }) ? 'Pause both' : 'Play both';
    }
    /* resolves when the clip can start, or could not be loaded */
    function ready(v) {
      if (v.readyState >= 3 || v.error) return Promise.resolve();
      return new Promise(function (done) {
        v.addEventListener('canplay', done, { once: true });
        v.addEventListener('error', done, { once: true });
        v.preload = 'auto';
        v.load();
      });
    }
    function play() {
      var id = ++tries;
      wanted = true;
      Promise.all(vids.map(ready)).then(function () {
        if (!wanted || id !== tries) return;
        vids[1].currentTime = vids[0].currentTime;
        vids.forEach(function (v) { v.play().catch(label); });
      });
    }
    function pause() {
      wanted = false;
      vids.forEach(function (v) { v.pause(); });
    }

    vids.forEach(function (v) {
      v.addEventListener('play', label);
      v.addEventListener('pause', function () {
        if (wanted) stopped = true;       /* paused with the video's own controls */
        label();
      });
    });
    btn.hidden = false;
    btn.addEventListener('click', function () {
      if (vids.some(function (v) { return !v.paused; })) { stopped = true; pause(); }
      else { stopped = false; play(); }
    });

    if (!window.IntersectionObserver) return;
    new IntersectionObserver(function (entries) {
      var seen = entries[entries.length - 1].isIntersecting;
      if (!seen) pause();
      else if (!calm.matches && !stopped) play();
    }, { threshold: 0.35 }).observe(pair.querySelector('.clip-pair__row'));
  });
})();
