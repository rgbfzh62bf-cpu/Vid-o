<template>
  <style>
    #abdos { position: absolute; inset: 0; overflow: hidden; font-family: "Archivo Black", sans-serif; color: #fff;
      background: radial-gradient(ellipse 80% 55% at 50% 52%, #1d1f24 0%, #0b0b0d 70%); }
    #abdos .full { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
    .ttl { position: absolute; left: 150px; width: 780px; text-align: center; line-height: 0.95; text-transform: uppercase; }
    .ttl .a { color: #c8ff2e; }
    .big { font-size: 72px; letter-spacing: -0.02em; }
    .mid { font-size: 76px; }
    .num { display: block; font-size: 44px; color: #c8ff2e; letter-spacing: 0.12em; margin-bottom: 14px; }
    .chips { position: absolute; left: 150px; width: 780px; top: 548px; display: flex; justify-content: center; flex-wrap: wrap; gap: 16px; }
    .chip { font-family: "Montserrat", sans-serif; font-weight: 800; font-size: 34px; padding: 12px 26px; border-radius: 999px;
      background: rgba(200,255,46,0.14); border: 3px solid #c8ff2e; color: #c8ff2e; letter-spacing: 0.04em; }
    .inset-lbl { font-family: "Montserrat", sans-serif; font-weight: 800; font-size: 28px; fill: #c4c4cc; letter-spacing: 2px; }
    .grid5 { position: absolute; left: 170px; width: 740px; top: 590px; display: grid; gap: 12px; }
    .row { display: flex; align-items: center; gap: 24px; font-size: 40px; padding: 8px 22px; border-radius: 22px; background: #17181c; border: 3px solid #2a2c33; }
    .row b { color: #0b0b0d; background: #c8ff2e; border-radius: 14px; width: 52px; height: 52px; display: flex; align-items: center; justify-content: center; font-size: 34px; }
    .save { position: absolute; left: 150px; width: 780px; top: 1040px; text-align: center; }
    .save span { display: inline-block; font-family: "Montserrat", sans-serif; font-weight: 800; font-size: 34px; color: #0b0b0d; background: #c8ff2e; border-radius: 999px; padding: 14px 30px; }
    #flash { background: #fff; opacity: 0; }
    .prog { position: absolute; left: 190px; width: 700px; top: 292px; height: 14px; display: flex; gap: 10px; }
    .prog .seg { flex: 1; height: 14px; border-radius: 7px; background: #2a2c33; overflow: hidden; }
    .prog .seg i { display: block; width: 100%; height: 100%; background: #c8ff2e; transform-origin: 0 50%; transform: scaleX(0); }
    .poll { position: absolute; left: 70px; width: 330px; top: 700px; text-align: center; }
    .poll .pq { font-size: 46px; line-height: 1.05; color: #fff; }
    .poll .pr { margin-top: 18px; display: flex; flex-direction: column; align-items: center; gap: 14px; }
    .poll .pr span { font-family: "Montserrat", sans-serif; font-weight: 800; font-size: 40px; padding: 12px 40px; border-radius: 999px; border: 4px solid #c8ff2e; color: #c8ff2e; }
    .poll .pr span:last-child { border-color: #ff3b3b; color: #ff3b3b; }
    .lr { position: absolute; left: 150px; width: 780px; top: 1360px; display: flex; justify-content: center; gap: 40px; }
    .lr span { display: inline-block; font-family: "Montserrat", sans-serif; font-weight: 800; font-size: 40px; color: #c8ff2e; padding: 12px 28px; border-radius: 999px; border: 3px solid #c8ff2e; opacity: 0.3; }
    .tease { position: absolute; left: 150px; width: 780px; top: 640px; text-align: center; }
    .tease .tk { font-family: "Montserrat", sans-serif; font-weight: 800; font-size: 36px; color: #c8ff2e; letter-spacing: 0.14em; }
    .tease .tt { margin-top: 16px; font-size: 96px; line-height: 0.95; }
    .tease .a { color: #c8ff2e; }
  </style>
  <div id="abdos" data-composition-id="abdos" data-width="1080" data-height="1920" data-layout-allow-overlap>
    <div id="figclip" class="clip full" data-start="0" data-duration="/*D*/" data-track-index="0">
    <svg id="fig-svg" class="full" viewBox="0 0 1080 1920">
      <defs>
        <radialGradient id="sh"><stop offset="0" stop-color="#000" stop-opacity="0.75" /><stop offset="1" stop-color="#000" stop-opacity="0" /></radialGradient>
        <filter id="bodyglow" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur in="SourceAlpha" stdDeviation="7" result="b" /><feFlood flood-color="#c8ff2e" flood-opacity="0.28" /><feComposite in2="b" operator="in" result="g" /><feMerge><feMergeNode in="g" /><feMergeNode in="SourceGraphic" /></feMerge></filter>
        <filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="9" result="b" /><feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge></filter>
      </defs>
      <g id="figwrap" transform="matrix(1.4,0,0,1.4,-216,-390)">
        <g id="fig">
          <line x1="180" y1="1200" x2="900" y2="1200" stroke="#2d2f36" stroke-width="4" />
          <ellipse id="shadow" cx="540" cy="1206" rx="160" ry="14" fill="url(#sh)" />
          <rect id="mat" x="250" y="1188" width="620" height="12" rx="6" fill="#26323a" />
          <g id="wheel" opacity="0"><circle id="wh" r="30" fill="#15161a" stroke="#8a8d96" stroke-width="8" /><circle id="wa" r="7" fill="#c8ff2e" /></g>
          <g id="body" stroke-linecap="round" stroke-linejoin="round" fill="none" filter="url(#bodyglow)">
            <polyline id="arm-far" stroke="#6d6f78" stroke-width="16" />
            <polyline id="leg-far" stroke="#6d6f78" stroke-width="22" />
            <polyline id="leg" stroke="#fff" stroke-width="25" />
            <line id="torso" stroke="#fff" stroke-width="32" />
            <line id="m-deep" stroke="#c8ff2e" stroke-width="30" opacity="0" filter="url(#glow)" />
            <line id="m-up" stroke="#c8ff2e" stroke-width="18" opacity="0" filter="url(#glow)" />
            <line id="m-low" stroke="#c8ff2e" stroke-width="18" opacity="0" filter="url(#glow)" />
            <line id="m-obl" stroke="#c8ff2e" stroke-width="16" opacity="0" filter="url(#glow)" />
            <polyline id="arm" stroke="#fff" stroke-width="18" />
            <circle id="head" r="31" fill="#fff" stroke="none" />
          </g>
          <g id="front" opacity="0" stroke-linecap="round" stroke-linejoin="round" fill="none" filter="url(#bodyglow)">
            <path d="M430 895 Q540 845 650 895 M430 895 l8 -26 M430 895 l26 6 M650 895 l-8 -26 M650 895 l-26 6" stroke="#c8ff2e" stroke-width="7" opacity="0.8" />
            <line id="f-torso" stroke="#fff" stroke-width="40" />
            <line id="f-oblL" stroke="#c8ff2e" stroke-width="16" opacity="0" filter="url(#glow)" />
            <line id="f-oblR" stroke="#c8ff2e" stroke-width="16" opacity="0" filter="url(#glow)" />
            <line id="f-sh" stroke="#fff" stroke-width="28" />
            <circle id="f-head" r="31" fill="#fff" stroke="none" />
            <polyline id="f-legL" stroke="#d6d7dd" stroke-width="24" />
            <polyline id="f-legR" stroke="#d6d7dd" stroke-width="24" />
            <polyline id="f-armL" stroke="#fff" stroke-width="17" />
            <polyline id="f-armR" stroke="#fff" stroke-width="17" />
            <circle id="f-hand" r="17" fill="#c8ff2e" stroke="none" />
          </g>
        </g>
      </g>
    </svg>
    </div>
    /*CLIPS*/
    <div id="flash" class="clip full" data-start="0" data-duration="/*D*/" data-track-index="9"></div>
  </div>
  <script>
    (function () {
      var G = 1200, Y = G - 30, UA = 82, FA = 78, TORSO = 150, THIGH = 125, SHIN = 120, R = Math.PI / 180;
      var P = { d: 0, mode: "crunch", show: 1 };
      var A = { up: 0, low: 0, obl: 0, deep: 0 };
      function $(id) { return document.getElementById(id); }
      function ik(h, a, l1, l2, dir) {
        var dx = a[0] - h[0], dy = a[1] - h[1], dd = Math.min(Math.hypot(dx, dy), l1 + l2 - 0.01);
        var base = Math.atan2(dy, dx), c = (l1 * l1 + dd * dd - l2 * l2) / (2 * l1 * dd);
        var ang = Math.acos(Math.max(-1, Math.min(1, c)));
        return [h[0] + l1 * Math.cos(base - dir * ang), h[1] + l1 * Math.sin(base - dir * ang)];
      }
      function up(p, l1, l2, a) { var k1 = ik(p, a, l1, l2, 1), k2 = ik(p, a, l1, l2, -1); return k1[1] < k2[1] ? k1 : k2; }
      function pts(a) { return a.map(function (p) { return p[0].toFixed(1) + "," + p[1].toFixed(1); }).join(" "); }
      function lerp(p, q, t) { return [p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t]; }
      function pol(p, l, a) { return [p[0] + l * Math.cos(a * R), p[1] - l * Math.sin(a * R)]; }
      function L2(id, p, q) { var e = $(id); e.setAttribute("x1", p[0]); e.setAttribute("y1", p[1]); e.setAttribute("x2", q[0]); e.setAttribute("y2", q[1]); }
      function render() {
        var m = P.mode, d = P.d, sh, hip, knee, ank, toe, el, hand, el2, hand2, F = -1, wc = null;
        if (m === "crunch" || m === "bad") {
          hip = [600, Y]; sh = pol(hip, TORSO, 180 - (m === "bad" ? 14 : 38) * d);
          ank = [770, G - 22]; knee = up(hip, THIGH, SHIN, ank); toe = [ank[0] + 30, G - 10];
          hand = pol(sh, 150, 25 - 30 * (1 - d) + (m === "bad" ? 0 : 0)); hand = [Math.max(hand[0], sh[0] + 40), Math.min(hand[1], G - 16)];
          el = lerp(sh, hand, 0.5);
        } else if (m === "legs") {
          hip = [600, Y]; sh = [450, Y]; var b = 8 + 80 * d;
          knee = pol(hip, THIGH, b); ank = pol(hip, THIGH + SHIN, b); toe = pol(ank, 26, b + 90);
          hand = [585, G - 16]; el = lerp(sh, hand, 0.5);
        } else if (m === "plank") {
          el = [430, G - 12]; hand = [350, G - 12]; sh = [432, G - 12 - UA + 3 * d];
          ank = [818, G - 26]; var u = [(ank[0] - sh[0]) / 395, (ank[1] - sh[1]) / 395];
          hip = [sh[0] + u[0] * TORSO, sh[1] + u[1] * TORSO + 5 * d]; knee = [sh[0] + u[0] * 275, sh[1] + u[1] * 275 + 3 * d];
          toe = [ank[0] - 4, G - 4]; F = 1;
        } else if (m === "twist") {
          hip = [560, G - 32]; sh = pol(hip, TORSO, 125); knee = [665, G - 150]; ank = [780, G - 112]; toe = [800, G - 132];
          var s = d; hand = lerp([622, 1000], [618, G - 70], 0.75 * Math.abs(s));
          el = lerp(sh, hand, 0.5);
        } else {
          knee = [700, G - 14]; ank = [815, G - 12]; toe = [835, G - 8];
          hip = pol(knee, THIGH, 90 + 72 * d); sh = pol(hip, TORSO, 160 + 8 * d);
          var hy = G - 42, dyy = hy - sh[1], AL = UA + FA - 5;
          hand = [sh[0] - Math.sqrt(Math.max(0, AL * AL - dyy * dyy)), hy]; wc = [hand[0], G - 30];
          el = lerp(sh, hand, 0.5); F = 1;
        }
        var fr = false;
        $("body").setAttribute("opacity", fr ? 0 : 1); $("front").setAttribute("opacity", fr ? 1 : 0);
        if (fr) {
          var s2 = d, as = Math.abs(d), Pv = [540, G - 34], N = [540 + 40 * s2, G - 196], w = 78 * (1 - 0.45 * as);
          var sL = [N[0] - w, N[1] + 8 * s2], sR = [N[0] + w, N[1] - 8 * s2], hn = [540 + 160 * s2, G - 155 + 110 * as];
          L2("f-torso", Pv, N); L2("f-sh", sL, sR);
          $("f-head").setAttribute("cx", N[0] + 20 * s2); $("f-head").setAttribute("cy", N[1] - 48);
          $("f-armL").setAttribute("points", pts([sL, lerp(sL, hn, 0.5), hn])); $("f-armR").setAttribute("points", pts([sR, lerp(sR, hn, 0.5), hn]));
          $("f-hand").setAttribute("cx", hn[0]); $("f-hand").setAttribute("cy", hn[1]);
          $("f-legL").setAttribute("points", pts([[515, G - 34], [492, G - 122], [474, G - 80]]));
          $("f-legR").setAttribute("points", pts([[565, G - 34], [588, G - 122], [606, G - 80]]));
          L2("f-oblL", [Pv[0] - 22, Pv[1] - 24], [lerp(Pv, N, 0.7)[0] - 24, lerp(Pv, N, 0.7)[1]]);
          L2("f-oblR", [Pv[0] + 22, Pv[1] - 24], [lerp(Pv, N, 0.7)[0] + 24, lerp(Pv, N, 0.7)[1]]);
          $("f-oblL").setAttribute("opacity", A.obl * (0.35 + 0.65 * Math.max(0, -s2)));
          $("f-oblR").setAttribute("opacity", A.obl * (0.35 + 0.65 * Math.max(0, s2)));
          $("wheel").setAttribute("opacity", 0); $("fig").setAttribute("opacity", P.show);
          return;
        }
        $("leg").setAttribute("points", pts([toe, ank, knee, hip]));
        $("leg-far").setAttribute("points", pts([[toe[0] - 6, toe[1]], [ank[0] - 6, ank[1]], [knee[0] - 6, knee[1]], [hip[0] - 4, hip[1]]]));
        L2("torso", hip, sh);
        if (m === "twist" && $("lr-l")) { var on = d >= 0; $("lr-l").style.opacity = on ? 1 : 0.3; $("lr-r").style.opacity = on ? 0.3 : 1; }
        var far = 1;
        if (m === "twist" && P.d < 0) { far = -1; }
        $("arm").setAttribute("points", pts([sh, el, hand]));
        $("arm-far").setAttribute("points", pts([[sh[0] - 6, sh[1] + 2], [el[0] - 8, el[1]], [hand[0] - 8, hand[1]]]));
        $("arm").setAttribute("stroke", far < 0 ? "#9a9ca5" : "#fff");
        var dx = sh[0] - hip[0], dy = sh[1] - hip[1], n = Math.hypot(dx, dy), ux = dx / n, uy = dy / n;
        var hd = [sh[0] + ux * 46, sh[1] + uy * 46];
        if (m === "plank" || m === "wheel") hd = [hd[0] - 4, hd[1] + 8];
        $("head").setAttribute("cx", hd[0]); $("head").setAttribute("cy", hd[1]);
        var nx = -uy, ny = ux; if ((ny < 0 ? -1 : 1) !== F) { nx = -nx; ny = -ny; }
        function band(id, a, b, o) { var p = lerp(hip, sh, a), q = lerp(hip, sh, b); L2(id, [p[0] + nx * o, p[1] + ny * o], [q[0] + nx * o, q[1] + ny * o]); }
        band("m-up", 0.5, 0.88, 15); band("m-low", 0.1, 0.5, 15); band("m-obl", 0.2, 0.75, 2); band("m-deep", 0.06, 0.92, 0);
        var k = m === "plank" ? 0.85 + 0.15 * d : 0.35 + 0.65 * Math.abs(d);
        ["up", "low", "obl", "deep"].forEach(function (x) { $("m-" + x).setAttribute("opacity", A[x] * k * (x === "deep" ? 0.55 : 1)); });
        $("wheel").setAttribute("opacity", wc ? 1 : 0);
        if (wc) { $("wh").setAttribute("cx", wc[0]); $("wh").setAttribute("cy", wc[1]); $("wa").setAttribute("cx", wc[0]); $("wa").setAttribute("cy", wc[1]); }
        $("fig").setAttribute("opacity", P.show);
      }
      var tl = gsap.timeline({ paused: true, onUpdate: render });
      function reps(t0, t1, mode, per) {
        tl.set(P, { mode: mode, d: 0 }, t0);
        for (var t = t0 + 0.2; t + per * 0.9 < t1; t += per + 0.1) {
          if (mode === "twist") {
            tl.to(P, { d: 1, duration: per * 0.45, ease: "power2.inOut" }, t);
            tl.to(P, { d: -1, duration: per * 0.45, ease: "power2.inOut" }, t + per * 0.5);
          } else if (mode === "wheel") {
            tl.to(P, { d: 1, duration: per * 0.5, ease: "power1.inOut" }, t);
            tl.to(P, { d: 0, duration: per * 0.4, ease: "power2.inOut" }, t + per * 0.55);
          } else if (mode === "plank") {
            tl.to(P, { d: 1, duration: per * 0.45, ease: "sine.inOut" }, t);
            tl.to(P, { d: 0, duration: per * 0.45, ease: "sine.inOut" }, t + per * 0.5);
          } else {
            tl.to(P, { d: 1, duration: per * 0.45, ease: "power2.out" }, t);
            tl.to(P, { d: 0, duration: per * 0.45, ease: "power2.inOut" }, t + per * 0.5);
          }
        }
      }
      function lights(t, list) {
        tl.set(A, { up: 0, low: 0, obl: 0, deep: 0 }, t);
        var o = { duration: 0.3 }; list.forEach(function (x) { o[x] = 1; });
        tl.to(A, o, t + 0.6);
      }
      /*JS*/
      tl.set({}, {}, /*D*/);
      render();
      window.__timelines["abdos"] = tl;
    })();
  </script>
</template>
