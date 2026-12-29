// Share blocks (.share): copy-link button + native share sheet where
// the browser offers one. The X/Facebook/WhatsApp/Telegram/email
// links are plain anchors and work without this script.
(function () {
  "use strict";
  document.querySelectorAll(".share").forEach(function (box) {
    var url = box.getAttribute("data-share-url") || location.href;
    var text = box.getAttribute("data-share-text") || document.title;
    var status = box.querySelector(".share-status");
    var copy = box.querySelector(".share-copy");
    if (copy) {
      copy.addEventListener("click", function () {
        function done() { if (status) status.textContent = "Link copied."; }
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(url).then(done, function () {
            if (status) status.textContent = url;
          });
        } else if (status) {
          status.textContent = url;
        }
      });
    }
    var native = box.querySelector(".share-native");
    if (native && navigator.share) {
      native.hidden = false;
      native.addEventListener("click", function () {
        navigator.share({ title: text, text: text, url: url }).catch(function () {});
      });
    }
  });
})();
