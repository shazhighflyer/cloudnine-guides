/* Mileage estimate: threshold miles at rate1 pence, the rest at rate2 pence. Estimate only. */
function mileageEstimate(miles, rate1, threshold, rate2) {
  miles = Math.max(0, Number(miles) || 0);
  var first = Math.min(miles, threshold);
  var rest = Math.max(miles - threshold, 0);
  return Math.round(first * rate1 + rest * rate2) / 100;
}
if (typeof module !== "undefined") { module.exports = mileageEstimate; }
if (typeof document !== "undefined") {
  document.addEventListener("DOMContentLoaded", function () {
    var f = document.getElementById("calc");
    if (!f) return;
    var out = document.getElementById("calc-out");
    function run() {
      var v = function (id) { return Number(f.elements[id].value); };
      var total = mileageEstimate(v("miles"), v("rate1"), v("threshold"), v("rate2"));
      out.textContent = "£" + total.toLocaleString("en-GB", {minimumFractionDigits: 2, maximumFractionDigits: 2});
    }
    f.addEventListener("input", run);
    f.addEventListener("submit", function (e) { e.preventDefault(); run(); });
    run();
  });
}
