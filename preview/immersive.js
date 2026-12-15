/* 몰입형 시안: 스크롤에 따라 3D 공간에 놓인 게임 캐릭터·스프라이트·게임 화면 사이를 지나간다. 라이브러리 없이 WebGL 로 그린다. */
(function () {
  'use strict';
  var root = document.documentElement;
  var stage = document.getElementById('stage'), pin = document.getElementById('pin'), canvas = document.getElementById('gl');
  if (!stage || !canvas) return;
  var scenes = [].slice.call(document.querySelectorAll('.scene'));
  var intro = document.querySelector('.intro'), rail = document.getElementById('rail'), ghost = document.getElementById('ghost');
  var N = scenes.length;
  var calm = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ── 언어 ── */
  var KEY = 'site-lang', lang = null, langBtns = document.querySelectorAll('.langs button');
  try { lang = localStorage.getItem(KEY); } catch (e) {}
  if (lang !== 'ko' && lang !== 'en') lang = (navigator.language || '').toLowerCase().indexOf('ko') === 0 ? 'ko' : 'en';
  function setLang(l, save) {
    lang = l; root.setAttribute('data-lang', l); root.lang = l;
    langBtns.forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.l === l); });
    document.querySelectorAll('.game .links a:not(.store)').forEach(function (a) { a.hash = l; });
    if (save) try { localStorage.setItem(KEY, l); } catch (e) {}
  }
  langBtns.forEach(function (b) { b.addEventListener('click', function () { setLang(b.dataset.l, true); }); });
  setLang(lang, false);

  /* ── 장르 필터 ── */
  (function () {
    var box = document.getElementById('filter'); if (!box) return;
    var btns = box.querySelectorAll('button'), cards = document.querySelectorAll('.games .game');
    btns.forEach(function (b) {
      b.addEventListener('click', function () {
        var c = b.dataset.cat;
        btns.forEach(function (x) { var on = x === b; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on); });
        cards.forEach(function (g) { g.hidden = c !== 'all' && g.dataset.cat !== c; });
      });
    });
    document.querySelectorAll('.scene .cta').forEach(function (a) { a.addEventListener('click', function () { btns[0].click(); }); });
  })();

  /* ── WebGL 준비 (안 되면 정적 화면으로 둔다) ── */
  var gl = null;
  if (!calm) { try { gl = canvas.getContext('webgl', { alpha: true, antialias: true, premultipliedAlpha: true, depth: false }); } catch (e) {} }
  if (!gl) { root.classList.add('nogl'); return; }

  function shader(type, src) { var s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s)); return s; }
  function program(vs, fs) { var p = gl.createProgram(); gl.attachShader(p, shader(gl.VERTEX_SHADER, vs)); gl.attachShader(p, shader(gl.FRAGMENT_SHADER, fs)); gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p)); return p; }
  var plateProg, sprProg, dotProg;
  try {
    /* 게임 화면: 모서리가 둥근 판 + 테두리 빛 */
    plateProg = program(
      'attribute vec2 a;uniform mat4 uM;uniform mediump vec2 uSize;varying vec2 vP;void main(){vP=a*uSize*1.3;gl_Position=uM*vec4(vP,0.,1.);}',
      'precision mediump float;varying vec2 vP;uniform vec2 uSize;uniform sampler2D uT;uniform vec3 uC;uniform float uA,uR,uGlow;' +
      'void main(){vec2 b=uSize-uR;float d=length(max(abs(vP)-b,0.))-uR;float e=uSize.y*.008;float inside=1.-smoothstep(-e,e,d);' +
      'vec2 uv=vP/uSize*.5+.5;vec3 t=texture2D(uT,vec2(uv.x,1.-uv.y)).rgb;' +
      'float rim=1.-smoothstep(0.,e*3.,abs(d+e*2.));vec3 col=mix(t,uC,rim*.8)*inside;' +
      'float g=exp(-max(d,0.)*(7./uSize.y))*(1.-inside)*uGlow;col+=uC*g;float al=max(inside,g*.9)*uA;gl_FragColor=vec4(col*uA,al);}');
    /* 캐릭터·스프라이트: 배경이 투명한 그림 */
    sprProg = program(
      'attribute vec2 a;uniform mat4 uM;uniform vec2 uSize;varying vec2 vU;void main(){vU=a*.5+.5;gl_Position=uM*vec4(a*uSize,0.,1.);}',
      'precision mediump float;varying vec2 vU;uniform sampler2D uT;uniform float uA;void main(){gl_FragColor=texture2D(uT,vec2(vU.x,1.-vU.y))*uA;}');
    dotProg = program(
      'attribute vec4 a;uniform mat4 uVP;uniform vec3 uCam;uniform float uRange,uPx;varying float vA;' +
      'void main(){float rel=mod(a.z-uCam.z,uRange)-uRange;vec3 p=vec3(a.x+uCam.x*.35,a.y+uCam.y*.35,uCam.z+rel);gl_Position=uVP*vec4(p,1.);' +
      'gl_PointSize=uPx*a.w/max(gl_Position.w,.1);vA=smoothstep(-uRange,-uRange*.75,rel)*(1.-smoothstep(-2.5,-.4,rel));}',
      'precision mediump float;varying float vA;uniform vec3 uC;void main(){vec2 q=gl_PointCoord-.5;float m=1.-smoothstep(.12,.5,length(q));float al=m*vA*.8;gl_FragColor=vec4(mix(vec3(1.),uC,.6)*al,al);}');
  } catch (e) { if (window.console) console.warn('3D 장면을 켜지 못해 정적 화면으로 표시합니다.', e); root.classList.add('nogl'); return; }
  root.classList.add('gl');

  var quad = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, quad);
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW);
  function locs(p, names) { var o = {}; names.forEach(function (n) { o[n] = gl.getUniformLocation(p, n); }); return o; }
  var pu = locs(plateProg, ['uM', 'uSize', 'uT', 'uC', 'uA', 'uR', 'uGlow']), su = locs(sprProg, ['uM', 'uSize', 'uT', 'uA']), du = locs(dotProg, ['uVP', 'uCam', 'uRange', 'uPx', 'uC']);
  var plateA = gl.getAttribLocation(plateProg, 'a'), sprA = gl.getAttribLocation(sprProg, 'a'), dotA = gl.getAttribLocation(dotProg, 'a');

  /* 그림은 필요한 장면에 가까워질 때 불러온다 */
  function texture(url, alpha, pix) { return { url: url, alpha: alpha, pix: pix, tex: null, ready: false }; }
  function ensure(t) {
    if (t.tex) return; t.tex = gl.createTexture();
    var im = new Image();
    im.onload = function () {
      gl.bindTexture(gl.TEXTURE_2D, t.tex);
      gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, !!t.alpha);
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, im);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, t.pix ? gl.NEAREST : gl.LINEAR);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
      t.ready = true; dirty = true;
    };
    im.src = t.url;
  }
  function hex(h) { return [parseInt(h.slice(1, 3), 16) / 255, parseInt(h.slice(3, 5), 16) / 255, parseInt(h.slice(5, 7), 16) / 255]; }

  /* 장면마다 놓을 물체: {t:'spr'|'plate', src, a(가로/세로 비), x, y, z, h(높이), ry, pix} — 위치는 장면 중심 기준 */
  var seed = 7; function rnd() { seed = (seed * 16807) % 2147483647; return seed / 2147483647; }
  var games = scenes.map(function (s, i) {
    var objs = JSON.parse(s.dataset.layers || '[]').map(function (o, k) {
      o.tex = texture(o.src, o.t === 'spr', o.pix); o.ph = rnd() * 6.28; o.k = k;
      o.dx = Math.abs(o.x) < .35 ? (k % 2 ? 1 : -1) : (o.x > 0 ? 1 : -1); o.dy = o.y >= 0 ? 1 : -1;
      return o;
    });
    return { i: i, color: hex(s.dataset.color), objs: objs, ax: Math.sin(i * 1.9 + .6) * .7, ay: Math.cos(i * 1.3) * .3 };
  });
  var DOTS = 520, dots = new Float32Array(DOTS * 4);
  for (var k = 0; k < DOTS; k++) { dots[k * 4] = (rnd() - .5) * 30; dots[k * 4 + 1] = (rnd() - .5) * 17; dots[k * 4 + 2] = -rnd() * 60; dots[k * 4 + 3] = .5 + rnd() * 1.6; }
  var dotBuf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, dotBuf); gl.bufferData(gl.ARRAY_BUFFER, dots, gl.STATIC_DRAW);

  /* ── 행렬 ── */
  function mul(a, b) { var o = new Float32Array(16); for (var c = 0; c < 4; c++) for (var r = 0; r < 4; r++) o[c * 4 + r] = a[r] * b[c * 4] + a[4 + r] * b[c * 4 + 1] + a[8 + r] * b[c * 4 + 2] + a[12 + r] * b[c * 4 + 3]; return o; }
  function persp(f, asp, n, fa) { var t = 1 / Math.tan(f / 2), o = new Float32Array(16); o[0] = t / asp; o[5] = t; o[10] = (fa + n) / (n - fa); o[11] = -1; o[14] = 2 * fa * n / (n - fa); return o; }
  function trans(x, y, z) { return new Float32Array([1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, x, y, z, 1]); }
  function rotY(a) { var c = Math.cos(a), s = Math.sin(a); return new Float32Array([c, 0, -s, 0, 0, 1, 0, 0, s, 0, c, 0, 0, 0, 0, 1]); }
  function rotX(a) { var c = Math.cos(a), s = Math.sin(a); return new Float32Array([1, 0, 0, 0, 0, c, s, 0, 0, -s, c, 0, 0, 0, 0, 1]); }
  function rotZ(a) { var c = Math.cos(a), s = Math.sin(a); return new Float32Array([c, s, 0, 0, -s, c, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]); }
  function sstep(a, b, x) { x = Math.min(1, Math.max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x); }
  function mix(a, b, t) { return a + (b - a) * t; }

  /* ── 화면 크기에 따른 배치 ── */
  var FOV = 40 * Math.PI / 180, W = 1, H = 1, dpr = 1, asp = 1, dist = 10, D = 16, shiftX = 0, shiftY = 0, xs = 1, ys = 1, P, wide = true;
  function resize() {
    dpr = Math.min(window.devicePixelRatio || 1, 1.75);
    W = pin.clientWidth; H = pin.clientHeight; asp = W / H;
    canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
    gl.viewport(0, 0, canvas.width, canvas.height);
    wide = asp > 1.05;
    var visH1 = 2 * Math.tan(FOV / 2), frame = wide ? 16 : 5.6;   // 장면 중심 깊이에서 화면에 담기는 가로 폭
    dist = frame / (asp * visH1);
    D = Math.max(dist * 1.5, 13);
    xs = wide ? 1 : .46; ys = wide ? 1 : 1.12;
    shiftX = wide ? .15 * frame : 0;                       // 넓은 화면: 그림은 오른쪽, 글자는 왼쪽
    shiftY = wide ? .02 * visH1 * dist : .19 * visH1 * dist; // 좁은 화면: 그림은 위쪽, 글자는 아래
    P = persp(FOV, asp, .1, D * 6);
    dirty = true;
  }
  function anchor(i) { var g = games[i]; return [g.ax * xs, g.ay, -i * D]; }
  function camAt(i) { var p = anchor(i); return [p[0] - shiftX, p[1] - shiftY, p[2] + dist]; }
  function camera(t) {
    if (t < 0) { var a = camAt(0), e = sstep(0, 1, t + 1); return [mix(a[0] * .3, a[0], e), mix(a[1] + 1, a[1], e), mix(a[2] + D * 1.2, a[2], e)]; }
    var i = Math.min(N - 1, Math.floor(t)), u = t - i, j = Math.min(N - 1, i + 1), m = sstep(.4, 1, u), A = camAt(i), B = camAt(j);
    return [mix(A[0], B[0], m), mix(A[1], B[1], m), mix(A[2], B[2], m)];
  }

  /* ── 스크롤 상태 ── */
  var target = -1, cur = -1, dirty = true, visible = true, px = 0, py = 0, sx = 0, sy = 0, last = 0, tint = [1, .6, .3];
  function readScroll() {
    var r = stage.getBoundingClientRect(), vh = pin.clientHeight || window.innerHeight;
    target = Math.max(-1, Math.min(N - 1, -r.top / vh - 1));
    visible = r.bottom > 0 && r.top < window.innerHeight;
  }
  window.addEventListener('scroll', function () { readScroll(); dirty = true; }, { passive: true });
  window.addEventListener('resize', function () { resize(); readScroll(); });
  window.addEventListener('pointermove', function (e) { if (e.pointerType === 'touch') return; px = e.clientX / window.innerWidth - .5; py = e.clientY / window.innerHeight - .5; dirty = true; }, { passive: true });
  function goScene(i) { var vh = pin.clientHeight || window.innerHeight; window.scrollTo({ top: stage.offsetTop + (i + 1) * vh, behavior: 'smooth' }); }
  if (rail) rail.querySelectorAll('button').forEach(function (b, i) { b.addEventListener('click', function () { goScene(i); }); });
  var hint = document.getElementById('hint'); if (hint) hint.addEventListener('click', function () { goScene(0); });
  window.addEventListener('keydown', function (e) {
    if (!visible || e.altKey || e.ctrlKey || e.metaKey) return;
    var i = Math.round(cur);
    if (e.key === 'ArrowRight' || e.key === 'PageDown') { if (i < N - 1) { goScene(i + 1); e.preventDefault(); } }
    if (e.key === 'ArrowLeft' || e.key === 'PageUp') { if (i >= 0) { goScene(i - 1); e.preventDefault(); } }
  });

  /* ── 글자·표시 갱신 ── */
  var lastActive = -9;
  function updateDom(t) {
    var io = 1 - sstep(-.75, -.4, t);
    intro.style.opacity = io; intro.style.transform = 'translate3d(0,' + ((t + 1) * -60) + 'px,0)'; intro.style.visibility = io < .01 ? 'hidden' : 'visible';
    scenes.forEach(function (s, i) {
      var u = t - i, o = sstep(-.42, -.12, u) * (1 - sstep(.3, .52, u));
      if (i === N - 1) o = sstep(-.42, -.12, u);
      s.style.opacity = o; s.style.visibility = o < .01 ? 'hidden' : 'visible';
      s.style.transform = 'translate3d(0,' + (-u * 46) + 'px,0)';
      s.classList.toggle('live', o > .6);
    });
    var act = t < -.5 ? -1 : Math.max(0, Math.min(N - 1, Math.round(t)));
    if (act !== lastActive) {
      lastActive = act;
      if (rail) rail.querySelectorAll('button').forEach(function (b, i) { b.classList.toggle('on', i === act); if (i === act) b.setAttribute('aria-current', 'true'); else b.removeAttribute('aria-current'); });
      pin.classList.toggle('started', act >= 0);
      if (ghost) ghost.textContent = act >= 0 ? scenes[act].dataset.en : 'strophicgames';
      for (var q = Math.max(0, act - 1); q <= Math.min(N - 1, act + 2); q++) games[q].objs.forEach(function (o) { ensure(o.tex); });
    }
    if (ghost) ghost.style.transform = 'translate3d(' + (-(t + 1) * 9) + 'vw,0,0)';
    var i0 = Math.max(0, Math.min(N - 1, Math.floor(Math.max(0, t)))), i1 = Math.min(N - 1, i0 + 1), f = sstep(.4, 1, Math.max(0, t) - i0);
    var a = games[i0].color, b = games[i1].color, k = t < 0 ? sstep(-1, 0, t) * .7 + .3 : 1;
    tint = [mix(a[0], b[0], f), mix(a[1], b[1], f), mix(a[2], b[2], f)];
    pin.style.setProperty('--tint', 'rgb(' + Math.round(tint[0] * 255) + ',' + Math.round(tint[1] * 255) + ',' + Math.round(tint[2] * 255) + ')');
    pin.style.setProperty('--tk', k.toFixed(3));
  }

  /* ── 그리기 ── */
  function render(time) {
    var t = cur, cam = camera(t);
    sx += (px - sx) * .06; sy += (py - sy) * .06;
    var cx = cam[0] + sx * dist * .09, cy = cam[1] - sy * dist * .05, cz = cam[2];   // 마우스에 따라 시점을 살짝 옮긴다
    var V = mul(mul(rotX(sy * .02), rotY(sx * .035)), trans(-cx, -cy, -cz)), VP = mul(P, V);
    gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT);
    gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
    gl.activeTexture(gl.TEXTURE0);

    gl.useProgram(dotProg); gl.bindBuffer(gl.ARRAY_BUFFER, dotBuf); gl.enableVertexAttribArray(dotA); gl.vertexAttribPointer(dotA, 4, gl.FLOAT, false, 0, 0);
    gl.uniformMatrix4fv(du.uVP, false, VP); gl.uniform3f(du.uCam, cx, cy, cz); gl.uniform1f(du.uRange, 60); gl.uniform1f(du.uPx, H * dpr * .012); gl.uniform3fv(du.uC, tint);
    gl.drawArrays(gl.POINTS, 0, DOTS);

    /* 보이는 물체를 모아 먼 것부터 그린다 */
    var list = [];
    for (var i = Math.max(0, Math.floor(t) - 1); i <= Math.min(N - 1, Math.floor(t) + 2); i++) {
      var g = games[i], A = anchor(i), u = t - i;
      var gather = 1 - sstep(-1.05, -.2, u);                         // 다가오기 전에는 흩어져 있다가 모인다
      for (var n = 0; n < g.objs.length; n++) {
        var o = g.objs[n], z = A[2] + o.z, dz = cz - z;
        if (dz < .35 || dz > D * 2.1 || !o.tex.ready) continue;
        var part = i < N - 1 || u < 0 ? 1 - sstep(dist * .16, dist * .62, dz) : 0;   // 카메라가 가까워지면 옆으로 비켜난다
        var spread = gather * 2.2 + part * 5.5;
        var x = A[0] + o.x * xs + o.dx * spread * (wide ? 1 : .55);
        var y = A[1] + o.y * ys + o.dy * (gather * .9 + part * 1.6) + Math.sin(time * .0008 + o.ph) * .07;
        var al = (1 - sstep(D * 1.15, D * 2.1, dz)) * sstep(.35, dist * .22, dz) * (1 - gather * .55);
        if (t < 0 && i === 0) al *= .5 + .5 * sstep(-1, -.3, t);
        if (al < .01) continue;
        list.push({ o: o, g: g, x: x, y: y, z: z, al: al, sc: 1 - gather * .25, ry: (o.ry || 0) + o.dx * part * .5, rz: Math.sin(time * .0006 + o.ph) * .02 + o.dx * gather * .12 });
      }
    }
    list.sort(function (a, b) { return a.z - b.z; });
    gl.bindBuffer(gl.ARRAY_BUFFER, quad);
    var curProg = null;
    list.forEach(function (it) {
      var o = it.o, hh = o.h * .5 * it.sc * (wide ? 1 : .86), hw = hh * o.a;
      var M = mul(VP, mul(trans(it.x, it.y, it.z), mul(rotY(it.ry), rotZ(it.rz))));
      if (o.t === 'plate') {
        if (curProg !== plateProg) { curProg = plateProg; gl.useProgram(plateProg); gl.enableVertexAttribArray(plateA); gl.vertexAttribPointer(plateA, 2, gl.FLOAT, false, 0, 0); gl.uniform1i(pu.uT, 0); }
        gl.uniformMatrix4fv(pu.uM, false, M); gl.uniform2f(pu.uSize, hw, hh); gl.uniform3fv(pu.uC, it.g.color);
        gl.uniform1f(pu.uA, it.al); gl.uniform1f(pu.uR, Math.min(hw, hh) * .11); gl.uniform1f(pu.uGlow, .55);
      } else {
        if (curProg !== sprProg) { curProg = sprProg; gl.useProgram(sprProg); gl.enableVertexAttribArray(sprA); gl.vertexAttribPointer(sprA, 2, gl.FLOAT, false, 0, 0); gl.uniform1i(su.uT, 0); }
        gl.uniformMatrix4fv(su.uM, false, M); gl.uniform2f(su.uSize, hw, hh); gl.uniform1f(su.uA, it.al);
      }
      gl.bindTexture(gl.TEXTURE_2D, o.tex.tex); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    });
  }

  function frame(time) {
    requestAnimationFrame(frame);
    if (!visible) return;
    var d = target - cur;
    if (Math.abs(d) > .0004) { cur += d * .12; dirty = true; } else if (cur !== target) { cur = target; dirty = true; }
    if (!dirty && time - last < 33) return;           // 멈춰 있을 때는 초당 30장만 (떠다니는 움직임 유지)
    last = time; dirty = false;
    updateDom(cur); render(time);
  }
  resize(); readScroll(); cur = target; updateDom(cur);
  requestAnimationFrame(frame);
})();
