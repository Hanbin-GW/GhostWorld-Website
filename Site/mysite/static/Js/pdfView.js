document.addEventListener('DOMContentLoaded', () => {
  const modal = document.getElementById('pdfModal');
  const frame = document.getElementById('pdfFrame');
  const titleEl = document.getElementById('pdfTitle');
  const downloadLink = document.getElementById('pdfDownload');

  function openModal(src, titleText) {
    frame.src = src;
    titleEl.textContent = titleText || 'PDF Viewer';
    downloadLink.href = src;
    modal.classList.add('show');
    modal.setAttribute('aria-hidden', 'false');
    document.body.classList.add('modal-open');
  }

  function closeModal() {
    modal.classList.remove('show');
    modal.setAttribute('aria-hidden', 'true');
    frame.src = '';
    document.body.classList.remove('modal-open');
  }

  // 버튼 -> 열기
  document.querySelectorAll('.pdf-open').forEach(btn => {
    btn.addEventListener('click', () => {
      const src = btn.getAttribute('data-pdf');
      const title =
        btn.querySelector('.title')?.textContent?.trim() ||
        btn.textContent.trim();
      openModal(src, title);
    });
  });

  // 배경/닫기 버튼 클릭
  modal.addEventListener('click', e => {
    if (e.target.dataset.close === 'true') closeModal();
  });

  // ESC 키로 닫기
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && modal.classList.contains('show')) closeModal();
  });
});
