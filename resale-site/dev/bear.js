/* ===== Yidan’s own little bear (original art) ===== */
var Bear = (function () {
  function head(eyes, o) {
    o = o || {};
    var e;
    if (eyes === "happy") e = '<path class="b-ln" d="M37 56q6-8 12 0M71 56q6-8 12 0" fill="none" stroke-width="3.4"/>';
    else if (eyes === "sleep") e = '<path class="b-ln" d="M37 55q6 6 12 0M71 55q6 6 12 0" fill="none" stroke-width="3.4"/>';
    else e = '<g class="b-eye"><circle cx="43" cy="56" r="4.8" class="b-pupil"/><circle cx="44.7" cy="54.2" r="1.7" fill="#fff"/></g><g class="b-eye"><circle cx="77" cy="56" r="4.8" class="b-pupil"/><circle cx="78.7" cy="54.2" r="1.7" fill="#fff"/></g>';
    var mouth = eyes === "happy"
      ? '<path class="b-ln" d="M60 68.5v2.5" fill="none" stroke-width="2.8"/><path d="M50.5 71.5q9.5 1 19 0q-1 10-9.500 10t-9.500-10Z" fill="#c75b6e" stroke="#8a5d57" stroke-width="2.8" stroke-linejoin="round"/><path d="M55 77.500q5 3.500 10 0" fill="none" stroke="#ff9fb0" stroke-width="2.4" stroke-linecap="round"/>'
      : '<path class="b-ln" d="M60 68.5v3.5M60 72q-5 5-9.500 1M60 72q5 5 9.500 1" fill="none" stroke-width="2.8"/>';
    var bow = o.nobow ? "" : '<g class="b-bow"><path d="M98 14 85 6.500q-3 8 0 15Z" /><path d="M98 14l13-7.500q3 8 0 15Z"/><circle cx="98" cy="14" r="4.200"/></g>';
    return '<g class="b-head">' +
      '<circle cx="26" cy="26" r="15.500" class="b-f b-st"/><circle cx="26" cy="26" r="8" class="b-ear"/>' +
      '<circle cx="94" cy="26" r="15.500" class="b-f b-st"/><circle cx="94" cy="26" r="8" class="b-ear"/>' +
      '<ellipse cx="60" cy="58" rx="44" ry="36" class="b-f b-st"/>' +
      '<path d="M54 25q6 -7 12 0" class="b-ln" fill="none" stroke-width="3" opacity=".55"/>' +
      '<ellipse cx="60" cy="70" rx="17" ry="12.500" class="b-muz"/>' +
      '<ellipse cx="32" cy="68" rx="8" ry="5.200" class="b-cheek"/><ellipse cx="88" cy="68" rx="8" ry="5.200" class="b-cheek"/>' +
      e + '<ellipse cx="60" cy="64.500" rx="5.800" ry="4.200" class="b-pupil"/><ellipse cx="58.300" cy="63.200" rx="1.900" ry="1.100" fill="#fff" opacity=".8"/>' + mouth + bow + '</g>';
  }
  function limb(cx, cy, rx, ry, rot) { return '<ellipse cx="' + cx + '" cy="' + cy + '" rx="' + rx + '" ry="' + ry + '" transform="rotate(' + rot + ' ' + cx + ' ' + cy + ')" class="b-f b-st"/>'; }
  function body(arms) {
    return '<ellipse cx="46" cy="146" rx="14" ry="8.500" class="b-f b-st"/><ellipse cx="94" cy="146" rx="14" ry="8.500" class="b-f b-st"/>' +
      '<ellipse cx="70" cy="118" rx="33" ry="29" class="b-f b-st"/><ellipse cx="70" cy="124" rx="20" ry="18" class="b-muz"/>' + (arms || "");
  }
  var tee = '<path d="M-14 -12l-10 6 3 10 7-3V15h28V1l7 3 3-10-10-6q-4 5-10 5t-10-5Z" class="b-tee"/>';
  var hanger = '<path d="M0 -26v-6c0-4 6-5 6-10a6 6 0 1 0-12 0" class="b-hk"/><path d="M0 -26-26 -8q-3 2 1 3H25q4-1 1-3Z" class="b-hb"/>';
  function wrap(vb, inner, cls) {
    return '<svg class="bear ' + (cls || "") + '" viewBox="' + vb + '" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false">' + inner + '</svg>';
  }
  var K = {
    head: function () { return wrap("0 4 124 90", head("open", {})); },
    peek: function () { return wrap("0 4 124 90", head("open", {}), "peek"); },
    paws: function () { return wrap("0 0 120 40", limb(30, 20, 14, 10, 0) + limb(90, 20, 14, 10, 0), "paws"); },
    hold: function () {
      /* bear waving with one paw and holding a hanger+tee with the other */
      var wave = '<g class="b-wave">' + limb(28, 100, 9, 16, -36) + '</g>';
      var held = '<g class="b-held" transform="translate(126 122)">' + hanger + '<g transform="translate(0 8)">' + tee + '</g></g>';
      var paw = limb(121, 98, 9, 15, 24);
      return wrap("0 0 172 158", body("") + '<g transform="translate(10 0)">' + head("open", {}) + '</g>' + wave + held + paw, "hold");
    },
    happy: function () {
      var arms = limb(36, 96, 9, 17, -32) + limb(104, 96, 9, 17, 32);
      var fx = '<g class="b-conf"><path d="M12 20l3 6 6 1-5 4 2 6-6-3-6 3 2-6-5-4 6-1Z" class="b-s1"/><path d="M128 10l2.500 5 5 .8-4 3.500 1.200 5-4.700-2.700-4.700 2.700 1.200-5-4-3.500 5-.8Z" class="b-s2"/><circle cx="6" cy="64" r="3.500" class="b-s2"/><circle cx="134" cy="56" r="3.500" class="b-s1"/><rect x="118" y="86" width="8" height="8" rx="2" transform="rotate(25 122 90)" class="b-s2"/><rect x="14" y="88" width="8" height="8" rx="2" transform="rotate(-20 18 92)" class="b-s1"/></g>' +
        '<path class="b-heart h1" d="M20 60c-5-6-12 1-6 6l6 5 6-5c6-5-1-12-6-6Z"/><path class="b-heart h2" d="M122 36c-4-5-10 1-5 5l5 4 5-4c5-4-1-10-5-5Z"/>';
      return wrap("-10 0 160 160", fx + '<g class="b-hop">' + body("") + arms + head("happy", {}) .replace('class="b-head"', 'class="b-head" transform="translate(10 0)"') + '</g>', "happy");
    },
    sleep: function () {
      var held = '<g transform="translate(70 122) scale(.95)">' + tee + '</g>';
      var arms = limb(46, 124, 8.500, 15, -62) + limb(94, 124, 8.500, 15, 62);
      var z = '<g class="b-z"><text x="128" y="34" class="z1">z</text><text x="138" y="18" class="z2">Z</text><text x="116" y="48" class="z3">z</text></g>';
      return wrap("0 0 160 160", body("") + held + arms + '<g transform="translate(10 0) rotate(-6 60 90)">' + head("sleep", {}) + '</g>' + z, "sleep");
    }
  };
  return function (k) { return (K[k] || K.head)(); };
})();
