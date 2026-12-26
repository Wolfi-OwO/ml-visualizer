// Hero figure: the same gradient-descent recurrence the app computes
// (src/views/gradient-descent.py, f(x) = 0.5 x², x0 = 8), as a small
// instrument. The learning rate goes past 1 here so overshooting can be seen;
// the app stops at 0.95.
(function () {
  "use strict";

  var canvas = document.getElementById("hero-canvas");
  if (!canvas || !canvas.getContext) return;

  var ctx = canvas.getContext("2d");
  var playButton = document.getElementById("hero-play");
  var stepInput = document.getElementById("hero-step");
  var rateInput = document.getElementById("hero-rate");

  var X0 = 8;
  var STEPS = 20;
  var STEP_MS = 190;
  var DOMAIN = 9;
  var PAD = { top: 16, right: 16, bottom: 30, left: 16 };

  var rate = Number(rateInput.value);
  var position = 0; // fractional step while playing
  var playing = false;
  var startStamp = null;
  var frameId = 0;
  var width = 0;
  var height = 0;
  var colors = {};

  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

  function f(x) {
    return 0.5 * x * x;
  }
  function xAt(step) {
    return X0 * Math.pow(1 - rate, step);
  }
  function px(x) {
    return PAD.left + ((x + DOMAIN) / (2 * DOMAIN)) * (width - PAD.left - PAD.right);
  }
  function py(y) {
    var plot = height - PAD.top - PAD.bottom;
    return PAD.top + plot - (y / f(DOMAIN)) * plot;
  }
  var lang = document.documentElement.lang;
  var WORDS = {
    de: ["Schritt", "von", "Abspielen", "Anhalten"],
    en: ["Step", "of", "Play", "Pause"],
    fr: ["Étape", "sur", "Lecture", "Pause"],
    es: ["Paso", "de", "Reproducir", "Pausar"],
    it: ["Passo", "di", "Avvia", "Pausa"],
  }[lang];

  function number(value, digits) {
    return value.toFixed(digits).replace("-", "\u2212").replace(".", lang === "en" ? "." : ",");
  }

  function readColors() {
    var style = getComputedStyle(document.documentElement);
    ["rule", "muted", "signal", "contrast", "panel"].forEach(function (name) {
      colors[name] = style.getPropertyValue("--" + name).trim();
    });
  }

  function resize() {
    var box = canvas.getBoundingClientRect();
    if (!box.width) return;
    var ratio = window.devicePixelRatio || 1;
    width = box.width;
    height = box.height;
    canvas.width = Math.round(width * ratio);
    canvas.height = Math.round(height * ratio);
    ctx.setTransform(ratio, 0, 0, ratio, 0, 0);
    draw();
  }

  function line(x1, y1, x2, y2) {
    ctx.beginPath();
    ctx.moveTo(x1, y1);
    ctx.lineTo(x2, y2);
    ctx.stroke();
  }

  function circle(x, y, radius, fill) {
    ctx.beginPath();
    ctx.fillStyle = fill;
    ctx.arc(x, y, radius, 0, Math.PI * 2);
    ctx.fill();
  }

  function draw() {
    if (!width) return;
    ctx.clearRect(0, 0, width, height);

    // axis, ticks and the minimum
    ctx.lineWidth = 1;
    ctx.strokeStyle = colors.rule;
    ctx.setLineDash([]);
    line(PAD.left, py(0), width - PAD.right, py(0));
    ctx.fillStyle = colors.muted;
    ctx.font = '12px "Source Code Pro", ui-monospace, monospace';
    ctx.textAlign = "center";
    [-8, -4, 0, 4, 8].forEach(function (tick) {
      line(px(tick), py(0), px(tick), py(0) + 4);
      ctx.fillText(number(tick, 0), px(tick), py(0) + 18);
    });
    ctx.setLineDash([3, 5]);
    line(px(0), PAD.top, px(0), py(0));
    ctx.setLineDash([]);

    ctx.beginPath();
    ctx.strokeStyle = colors.muted;
    ctx.lineWidth = 1.5;
    for (var i = 0; i <= 120; i++) {
      var cx = -DOMAIN + (i / 120) * 2 * DOMAIN;
      if (i === 0) ctx.moveTo(px(cx), py(f(cx)));
      else ctx.lineTo(px(cx), py(f(cx)));
    }
    ctx.stroke();

    // steps already taken
    var done = Math.floor(position);
    ctx.strokeStyle = colors.contrast;
    ctx.lineWidth = 1.25;
    ctx.globalAlpha = 0.55;
    for (var s = 1; s <= done; s++) {
      line(px(xAt(s - 1)), py(f(xAt(s - 1))), px(xAt(s)), py(f(xAt(s))));
    }
    ctx.globalAlpha = 1;
    for (var d = 0; d <= done; d++) {
      circle(px(xAt(d)), py(f(xAt(d))), 3, colors.contrast);
    }

    // between two steps the point travels along the curve, easing in and out
    var t = position - done;
    var eased = t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2;
    var x = done >= STEPS ? xAt(STEPS) : xAt(done) + (xAt(done + 1) - xAt(done)) * eased;

    // tangent: the slope the next step follows
    var slopeX = 56 / (px(1) - px(0));
    ctx.strokeStyle = colors.signal;
    ctx.setLineDash([5, 4]);
    line(px(x - slopeX), py(f(x) - x * slopeX), px(x + slopeX), py(f(x) + x * slopeX));
    ctx.setLineDash([]);

    circle(px(x), py(f(x)), 9, colors.panel);
    circle(px(x), py(f(x)), 6.5, colors.signal);
  }

  function readout() {
    var step = Math.floor(position);
    document.getElementById("hero-caption-x").textContent = "x = " + number(xAt(step), 3);
    document.getElementById("hero-caption-step").textContent = WORDS[0] + " " + step + "/" + STEPS;
    document.getElementById("hero-rate-value").textContent = number(rate, 2);
    stepInput.value = String(step);
    stepInput.setAttribute("aria-valuetext", WORDS[0] + " " + step + " " + WORDS[1] + " " + STEPS);
  }

  function setPlaying(on) {
    playing = on;
    startStamp = null;
    cancelAnimationFrame(frameId);
    playButton.setAttribute("aria-pressed", on ? "true" : "false");
    playButton.querySelector("span").textContent = on ? WORDS[3] : WORDS[2];
    if (on) frameId = requestAnimationFrame(frame);
  }

  function frame(stamp) {
    if (startStamp === null) startStamp = stamp - position * STEP_MS;
    position = Math.min((stamp - startStamp) / STEP_MS, STEPS);
    // Reduced motion: the point jumps from step to step instead of gliding.
    if (reduceMotion.matches) position = Math.floor(position);
    draw();
    readout();
    if (position < STEPS) frameId = requestAnimationFrame(frame);
    else setPlaying(false);
  }

  playButton.addEventListener("click", function () {
    if (playing) {
      setPlaying(false);
      return;
    }
    if (position >= STEPS) position = 0;
    setPlaying(true);
  });

  stepInput.addEventListener("input", function () {
    setPlaying(false);
    position = Number(stepInput.value);
    draw();
    readout();
  });

  rateInput.addEventListener("input", function () {
    rate = Number(rateInput.value);
    draw();
    readout();
  });

  document.addEventListener("themechange", function () {
    readColors();
    draw();
  });

  document.documentElement.classList.add("has-figure");
  readColors();
  if (reduceMotion.matches) position = STEPS;
  readout();
  if (window.ResizeObserver) new ResizeObserver(resize).observe(canvas);
  else window.addEventListener("resize", resize);
  resize();
  if (!reduceMotion.matches) {
    setTimeout(function () {
      if (position === 0 && !playing) setPlaying(true);
    }, 600);
  }
})();
