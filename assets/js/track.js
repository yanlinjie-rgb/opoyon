/* OPOYON 流量埋点
   每页加载后发一次。用 text/plain 送 JSON，故意避开 CORS 预检（省一次往返）。
   后台页面、预览目录不统计。
   部署后把 API 常量换成 Worker 的地址（或页面里先定义 window.OPOYON_API）。 */
(function () {
  var API = window.OPOYON_API || 'https://opoyon-api.603779789.workers.dev';
  if (!API) return;

  var p = location.pathname;
  if (p.indexOf('/admin') === 0 || p.indexOf('/product/demo') === 0) return;
  if (/bot|crawler|spider|headless/i.test(navigator.userAgent)) return;

  function sid() {
    try {
      var k = 'opoyon_sid', v = sessionStorage.getItem(k);
      if (!v) {
        v = Math.random().toString(36).slice(2, 10) + Date.now().toString(36).slice(-6);
        sessionStorage.setItem(k, v);
      }
      return v;
    } catch (e) { return ''; }
  }

  function utm(name) {
    var m = location.search.match(new RegExp('[?&]' + name + '=([^&]*)'));
    return m ? decodeURIComponent(m[1]) : '';
  }

  function send() {
    var payload = JSON.stringify({
      p: p + location.search,
      r: document.referrer || '',
      s: sid(),
      c: [utm('utm_source'), utm('utm_medium'), utm('utm_campaign')].filter(Boolean).join('/')
    });
    var url = API + '/api/track';
    try {
      if (navigator.sendBeacon) {
        navigator.sendBeacon(url, new Blob([payload], { type: 'text/plain;charset=UTF-8' }));
        return;
      }
    } catch (e) { /* 落回 fetch */ }
    fetch(url, { method: 'POST', mode: 'cors', keepalive: true,
      headers: { 'content-type': 'text/plain;charset=UTF-8' }, body: payload }).catch(function () {});
  }

  if (document.readyState === 'complete') send();
  else window.addEventListener('load', send);
})();
