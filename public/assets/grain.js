/* Animated film grain over the homepage hero, like the Squarespace "film grain" background effect. */
(function () {
  var c = document.querySelector('.hero-grain');
  if (!c || !c.getContext) return;
  var ctx = c.getContext('2d'), T = 256, tiles = [];
  for (var k = 0; k < 6; k++) {
    var t = document.createElement('canvas'); t.width = t.height = T;
    var tc = t.getContext('2d'), img = tc.createImageData(T, T), d = img.data;
    for (var i = 0; i < d.length; i += 4) { var v = (Math.random() * 255) | 0; d[i] = d[i + 1] = d[i + 2] = v; d[i + 3] = 255; }
    tc.putImageData(img, 0, 0); tiles.push(ctx.createPattern(t, 'repeat'));
  }
  var dpr = 1;
  function size() { dpr = innerWidth < 768 ? 1 : Math.min(2, Math.max(1.5, window.devicePixelRatio || 1)); c.width = Math.round(c.offsetWidth * dpr); c.height = Math.round(c.offsetHeight * dpr); }
  var f = 0, last = 0, visible = true;
  function draw() {
    var p = tiles[f++ % tiles.length], x = (Math.random() * T) | 0, y = (Math.random() * T) | 0;
    ctx.setTransform(1, 0, 0, 1, -x, -y); ctx.fillStyle = p; ctx.fillRect(x, y, c.width, c.height);
  }
  size(); draw();
  window.addEventListener('resize', function () { size(); draw(); });
  if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  if ('IntersectionObserver' in window) new IntersectionObserver(function (e) { visible = e[0].isIntersecting; }).observe(c);
  (function loop(now) {
    if (visible && !document.hidden && now - last > 70) { last = now; draw(); }
    requestAnimationFrame(loop);
  })(0);
})();
