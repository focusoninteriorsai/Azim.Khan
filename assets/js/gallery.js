/* One viewer for project galleries; navigation never leaves the current collection. */
(function () {
  'use strict';
  var galleries = document.querySelectorAll('.photo-grid, .gallery');
  if (!galleries.length) return;
  var viewer = document.createElement('dialog');
  viewer.className = 'gallery-viewer';
  viewer.setAttribute('aria-label', 'Project image viewer');
  viewer.innerHTML = '<div class="gallery-viewer__bar"><span class="gallery-viewer__count" aria-live="polite"></span><button type="button" class="gallery-viewer__button gallery-viewer__close" aria-label="Close image viewer">&times;</button></div><div class="gallery-viewer__stage"><button type="button" class="gallery-viewer__button gallery-viewer__prev" aria-label="Previous image">&#8249;</button><img class="gallery-viewer__image" alt=""><button type="button" class="gallery-viewer__button gallery-viewer__next" aria-label="Next image">&#8250;</button></div><p class="gallery-viewer__caption"></p>';
  document.body.appendChild(viewer);
  var image = viewer.querySelector('.gallery-viewer__image');
  var caption = viewer.querySelector('.gallery-viewer__caption');
  var count = viewer.querySelector('.gallery-viewer__count');
  var closeButton = viewer.querySelector('.gallery-viewer__close');
  var previous = viewer.querySelector('.gallery-viewer__prev');
  var next = viewer.querySelector('.gallery-viewer__next');
  var items = [], index = 0, opener = null, touch = null;

  function show(i) {
    index = (i + items.length) % items.length;
    var item = items[index], thumb = item.querySelector('img');
    image.src = item.getAttribute('data-full') || thumb.getAttribute('src');
    image.decoding = 'async';
    [items[(index + 1) % items.length], items[(index - 1 + items.length) % items.length]].forEach(function (n) { var t2 = n.querySelector('img'), full = n.getAttribute('data-full') || (t2 && t2.getAttribute('src')); if (full) { var pre = new Image(); pre.decoding = 'async'; pre.src = full; } });
    image.alt = item.getAttribute('data-alt') || thumb.alt;
    caption.textContent = image.alt;
    count.textContent = (index + 1) + ' / ' + items.length;
    previous.hidden = next.hidden = items.length < 2;
  }
  Array.prototype.forEach.call(galleries, function (gallery) {
    var group = Array.prototype.slice.call(gallery.querySelectorAll('.g-item, .photo-grid button'));
    group.forEach(function (item, i) {
      item.disabled = false;
      item.addEventListener('click', function () {
        items = group;
        opener = item;
        show(i);
        document.body.classList.add('gallery-open');
        viewer.showModal();
        closeButton.focus();
      });
    });
  });
  closeButton.addEventListener('click', function () { viewer.close(); });
  viewer.addEventListener('close', function () {
    document.body.classList.remove('gallery-open');
    if (opener) opener.focus();
  });
  previous.addEventListener('click', function () { show(index - 1); });
  next.addEventListener('click', function () { show(index + 1); });
  viewer.addEventListener('keydown', function (event) {
    if (event.key === 'ArrowLeft') { event.preventDefault(); show(index - 1); }
    if (event.key === 'ArrowRight') { event.preventDefault(); show(index + 1); }
  });
  var stage = viewer.querySelector('.gallery-viewer__stage');
  stage.addEventListener('touchstart', function (event) {
    if (event.touches.length === 1) touch = {x: event.touches[0].clientX, y: event.touches[0].clientY};
  }, {passive: true});
  stage.addEventListener('touchend', function (event) {
    if (!touch || !event.changedTouches.length) return;
    var dx = event.changedTouches[0].clientX - touch.x;
    var dy = event.changedTouches[0].clientY - touch.y;
    if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy)) show(index + (dx < 0 ? 1 : -1));
    touch = null;
  }, {passive: true});
  stage.addEventListener('touchcancel', function () { touch = null; });
})();
