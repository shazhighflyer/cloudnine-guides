document.addEventListener("DOMContentLoaded", function () {
  var box = document.getElementById("days");
  if (!box) return;
  var KEY = "ns-jan-2027", state = {};
  try { state = JSON.parse(localStorage.getItem(KEY) || "{}") || {}; } catch (e) { state = {}; }
  var count = document.getElementById("count");
  function update() {
    var n = 0;
    box.querySelectorAll("button").forEach(function (b) {
      var on = !!state[b.dataset.d];
      b.setAttribute("aria-pressed", on ? "true" : "false");
      if (on) n++;
    });
    count.textContent = n;
    try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) {}
  }
  box.addEventListener("click", function (e) {
    var b = e.target.closest("button");
    if (!b) return;
    state[b.dataset.d] = !state[b.dataset.d];
    update();
  });
  document.getElementById("reset").addEventListener("click", function () { state = {}; update(); });
  update();
});
