// 注入到模板 IIFE 内部、「6. 启动」之前的运行时覆盖层
// 依赖同作用域内已有：DIM_DEFS、PLAIN_LINES、PLAIN_DET、PLAIN_DRILLS、RISK_CARDS、PLAIN_TAG、ANGLES、
// jdRows、factList、plainGapList（由 angleCore 间接调用，angleCore 直接读 PLAIN_DET/PLAIN_DRILLS/RISK_CARDS）
(function applyReportData(){
  var R = __REPORT_DATA__;

  // 把挤在一行里的 ① ② ③ 拆成独立一行（悬挂缩进，保留原文字与 HTML 加粗）
  function nlItems(s){
    if (typeof s !== 'string' || !/[①②③④]/.test(s)) return s;
    if (/<(div|ol|ul|p)\b/i.test(s)) return s;
    var raw = s.split(/(?=[①②③④])/);
    var parts = [];
    for (var i = 0; i < raw.length; i++) {
      var t = raw[i].replace(/^\s+|\s+$/g, '');
      if (t) parts.push(t);
    }
    if (parts.length < 2) return s;
    for (var j = 0; j < parts.length - 1; j++) parts[j] = parts[j].replace(/；$/, '');
    return parts.map(function(p){ return '<span class="nl-it">' + p + '</span>'; }).join('');
  }
  var nlStyle = document.createElement('style');
  nlStyle.textContent = '.nl-it{display:block;padding-left:1.55em;text-indent:-1.55em;margin-top:6px}.nl-it:first-child{margin-top:0}';
  document.head.appendChild(nlStyle);

  DIM_DEFS = R.dims.map(function(d){ return { k:d.k, v:d.v }; });

  PLAIN_LINES = {};
  PLAIN_DET = {};
  PLAIN_DRILLS = {};
  R.angleOrder.forEach(function(id){
    var a = R.angles[id];
    PLAIN_LINES[id] = a.line;
    PLAIN_DET[id] = {
      facts: (a.facts || []).map(function(f){ return [f[0], nlItems(f[1])]; }),
      ask: nlItems(a.ask),
      gaps: (a.gaps || []).map(function(g){ return { n:g.n, q:nlItems(g.q) }; })
    };
    PLAIN_DRILLS[id] = (a.drills || []).map(function(x){ return { q:x.q, a:nlItems(x.a), src:x.src }; });
  });
  R.angleOrder.forEach(function(id){
    for (var i = 0; i < ANGLES.length; i++) {
      if (ANGLES[i].id === id) {
        ANGLES[i].sub = R.angles[id].sub;
        ANGLES[i].viz = R.angles[id].viz || '';
      }
    }
  });

  if (R.riskCards && R.riskCards.length) {
    RISK_CARDS = '<div class="d-risks">' + R.riskCards.map(function(c, i){
      return '<div class="d-risk"><span class="g">' + (i + 1) + '</span><b>' + c[0] + '</b><p>' + nlItems(c[1]) + '</p></div>';
    }).join('') + '</div>';
  }

  // ---- 动态五轴雷达（含 0.40–0.60 中间分段环带） ----
  function buildRadarSVG(){
    var cx = 260, cy = 232, rad = 164;
    function pt(i, v){
      var a = (-90 + 72 * i) * Math.PI / 180;
      return [cx + Math.cos(a) * rad * v, cy + Math.sin(a) * rad * v];
    }
    function poly(v){
      return [0,1,2,3,4].map(function(i){ var p = pt(i, v); return p[0].toFixed(1) + ',' + p[1].toFixed(1); }).join(' ');
    }
    var dataPoly = DIM_DEFS.map(function(d, i){
      var p = pt(i, parseFloat(d.v));
      return p[0].toFixed(1) + ',' + p[1].toFixed(1);
    }).join(' ');
    var spokes = '', dots = '', labels = '';
    DIM_DEFS.forEach(function(d, i){
      var p1 = pt(i, 1), pd = pt(i, parseFloat(d.v));
      spokes += '<line class="rd-spoke" x1="' + cx + '" y1="' + cy + '" x2="' + p1[0].toFixed(1) + '" y2="' + p1[1].toFixed(1) + '"/>';
      dots += '<circle class="rd-dot" cx="' + pd[0].toFixed(1) + '" cy="' + pd[1].toFixed(1) + '" r="4.6"/>';
      var a = (-90 + 72 * i) * Math.PI / 180;
      var lx = cx + Math.cos(a) * (rad + 34), ly = cy + Math.sin(a) * (rad + 34);
      var anchor = (i === 0) ? 'middle' : (Math.cos(a) > 0.1 ? 'start' : (Math.cos(a) < -0.1 ? 'end' : 'middle'));
      var tx = anchor === 'start' ? lx + 8 : (anchor === 'end' ? lx - 8 : lx);
      var ny = (i === 0) ? ly - 4 : ly - 2;
      labels += '<text class="rd-name" x="' + tx.toFixed(1) + '" y="' + ny.toFixed(1) + '" text-anchor="' + anchor + '">' + d.k + '</text>'
        + '<text class="rd-score" x="' + tx.toFixed(1) + '" y="' + (ny + 24).toFixed(1) + '" text-anchor="' + anchor + '">' + d.v + '</text>';
    });
    var ticks = [0.25, 0.5, 0.75, 1].map(function(f){
      var y = cy - rad * f + 3.6;
      var tx = cx - (f === 0.5 ? 36 : 15);
      return '<text class="rd-tick' + (f === 0.5 ? ' half' : '') + '" x="' + tx + '" y="' + y.toFixed(1) + '" text-anchor="end">'
        + (f === 1 ? '1.0' : String(f)) + '</text>';
    }).join('');
    return '<svg viewBox="0 0 520 424" role="img" aria-label="五维评分雷达图：每轴 0 到 1 分，红线 0.5 分">'
      + '<polygon class="rd-ring" points="' + poly(1) + '"/>'
      + '<polygon class="rd-ring thin" points="' + poly(0.75) + '"/>'
      + '<polygon class="rd-ring thin" points="' + poly(0.25) + '"/>'
      + '<polygon class="rd-band" points="' + poly(0.6) + '"/>'
      + '<polygon class="rd-band-hole" points="' + poly(0.4) + '"/>'
      + spokes
      + '<polygon class="rd-base" points="' + poly(0.5) + '"/>'
      + '<text class="rd-tick" x="' + (cx + 8) + '" y="' + (cy + 15) + '">0</text>'
      + ticks
      + '<polygon class="rd-area" points="' + dataPoly + '"/>'
      + dots + labels + '</svg>';
  }

  renderScore = function(){
    var s = R.score;
    var items = s.ledger.map(function(d){
      return '<details class="sb-item"><summary><div class="sb-top"><b>' + d.k + '</b><span class="q">' + d.q + '</span></div>'
        + '<div class="sb-score">' + (d.cap ? '<span class="sb-cap">' + d.cap + '</span>' : '') + '<i>' + d.v + '</i></div>'
        + '<div class="sb-one"><span>' + nlItems(d.one) + '</span><span class="more">打分依据 ＋</span></div></summary>'
        + '<div class="sb-full">' + nlItems(d.full) + '</div></details>';
    }).join('');
    var gaps = s.gaps.map(function(g, i){
      return '<div class="sb-gap-c"><div class="sb-gt"><span class="sb-gi">' + (i + 1) + '</span>' + nlItems(g[0]) + '</div><p>' + nlItems(g[1]) + '</p></div>';
    }).join('');
    var qas = s.qas.map(function(q){
      return '<details class="sb-qa"><summary><span class="sb-qm">?</span>' + q.q + '<span class="sb-chev">＋</span></summary>'
        + '<div class="sb-qa-body">' + nlItems(q.a) + '<div class="sb-srcnote">' + q.src + '</div></div></details>';
    }).join('');

    return '<div class="sb">'
      + '<div class="sb-eyebrow"><span class="sb-dot"></span><span class="sb-pill">综合评估</span><b>综合评分板</b><em>这家公司值不值得去，分数怎么来的</em></div>'
      + '<div class="sb-hero"><div class="sb-hs"><div class="v">' + s.heroVerdict + '</div><div class="sub">' + s.heroSub + '</div></div>'
      + '<div class="sb-hm"><h2>' + s.headline + '</h2><div class="sb-why">' + s.why + '</div><div class="sb-calc">' + s.calc + '</div></div>'
      + '<div class="sb-hc"><div class="t">这个结论的分量</div><div class="v2">' + s.confTitle + '</div><div class="gate">' + s.confNote + '</div></div></div>'
      + '<div class="sb-sec"><div class="sb-sec-h"><b>每一分是怎么来的</b><span class="sb-hint">图里浅色环带是中间分段（0.40–0.60）；点开任意一行，看这项怎么打分、查了哪些材料</span></div>'
      + '<div class="sb-ledger"><div class="sb-radar">' + buildRadarSVG()
      + '<div class="sb-legend"><span><i class="sb-lg-band"></i>中间分段 0.40–0.60</span><span><i class="sb-lg-red"></i>0.5 分参考线</span><span><i class="sb-lg-dot"></i>该项得分</span></div></div>'
      + '<div class="sb-list">' + items + '</div></div></div>'
      + '<div class="sb-sec"><div class="sb-sec-h"><b>' + s.sec3Title + '</b><span class="sb-hint">' + s.sec3Hint + '</span></div>'
      + '<div class="sb-gaps">' + gaps + '</div>'
      + '<div class="sb-caveat">' + nlItems(s.caveat) + '</div>'
      + '<div class="sb-act"><div class="sb-lead">' + nlItems(s.actLead) + '</div><div class="sb-q"><span class="sb-tag">' + s.hrTag + '</span><b>' + nlItems(s.hrQ) + '</b></div></div>'
      + qas
      + '<div class="sb-foot"><span>想知道某个没查到的事具体怎么问，回到前面六个部分去看。</span><span>' + s.footSrc + '</span></div>'
      + '</div>';
  };

  // ---- JD 一句句翻译 ----
  JD_DUTY = R.jd.duty;
  JD_REQ = R.jd.req;
  JD_HTML = function(){
    return '<p class="d-note"><b>一句话说清：</b>' + R.jd.note + '</p>'
      + '<div class="d-viz">' + R.angles.role.viz + '</div>'
      + '<div class="d-subnav slim" data-sub="jd">'
      + '<button type="button" class="active" data-dtab="jd" data-val="duty">' + R.jd.dutyTab + '</button>'
      + '<button type="button" data-dtab="jd" data-val="req">' + R.jd.reqTab + '</button></div>'
      + '<div data-dgroup="jd" data-dval="duty">' + jdRows(JD_DUTY, '职责')
      + '<div class="d-ask"><span class="lab">读完记住</span><p>' + nlItems(R.jd.dutyFoot) + '</p></div></div>'
      + '<div data-dgroup="jd" data-dval="req" hidden>' + jdRows(JD_REQ, '要求')
      + '<div class="d-ask"><span class="lab">读完记住</span><p>' + nlItems(R.jd.reqFoot) + '</p></div></div>'
      + '<p class="d-src">' + R.jd.src + '</p>';
  };

  // ---- 岗位的一天 ----
  SIX = R.day.six;
  DAY_HTML = function(){
    var d = R.day;
    var tiles = d.six.map(function(s, i){
      var no = (i + 1 < 10 ? '0' : '') + (i + 1);
      return '<div class="d-tile"><i>' + no + '</i><b>' + s[0] + '</b><p>' + nlItems(s[1]) + '</p></div>';
    }).join('');
    var slots = d.slots.map(function(s){ return '<div class="d-slot"><b>' + s[0] + '</b><span>' + s[1] + '</span></div>'; }).join('');
    var chain = d.chain.map(function(c, i){ return '<li><span class="n">' + (i + 1) + '</span><p>' + nlItems(c) + '</p></li>'; }).join('');
    return '<p class="d-note"><b>' + d.lead + '</b>' + nlItems(d.note) + '</p>'
      + '<div class="d-slots">' + slots + '</div>'
      + '<div class="d-sec"><div class="d-h"><b>为什么会招这个岗</b><span>' + d.whySub + '</span></div><ol class="d-chain">' + chain + '</ol></div>'
      + '<div class="d-sec"><div class="d-h"><b>' + d.sixTitle + '</b><span>' + d.sixSub + '</span></div><div class="d-six">' + tiles + '</div></div>'
      + '<div class="d-sec"><div class="d-h"><b>' + d.paceTitle + '</b><span>' + d.paceSub + '</span></div>'
      + '<p class="d-note">' + nlItems(d.paceText) + '</p>'
      + '<div class="d-ask"><span class="lab">面试反问</span><p>' + nlItems(d.ask) + '</p></div></div>'
      + '<p class="d-src">' + d.src + '</p>';
  };

  // ---- 首页球心与品牌（与静态 HTML 同步，双保险） ----
  document.title = R.pageTitle;
  var brand = document.querySelector('.brand');
  if (brand) brand.innerHTML = '<span class="brand-dot"></span>' + R.brandText + '<span class="brand-sep">/</span><span class="brand-sub">反向尽调 · 立体视角</span>';
  var core = document.getElementById('core');
  if (core) {
    core.setAttribute('aria-label', '综合评分 ' + R.homeScore + ' · ' + R.homeVerdict + '，点击查看综合评分板');
    core.querySelector('.core-score').textContent = R.homeScore;
    core.querySelector('.core-verdict').textContent = R.homeVerdict;
  }
  var cn = document.getElementById('coreNote');
  if (cn) cn.textContent = R.homeNote;
})();
