document.addEventListener('DOMContentLoaded', () => {
  const modal = document.getElementById('pdfModal');
  const frame = document.getElementById('pdfFrame');
  const titleEl = document.getElementById('pdfTitle');
  // const downloadLink = document.getElementById('pdfDownload');

  function openModal(src, titleText) {
    frame.src = src;
    titleEl.textContent = titleText || 'PDF Viewer';
    // downloadLink.href = src;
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

  document.querySelectorAll('.pdf-open').forEach(btn => {
    btn.addEventListener('click', async () => {
      const src = btn.getAttribute('data-pdf');
      const title = btn.querySelector('.title')?.textContent.trim();
      const desc = btn.getAttribute('data-desc') || '이 문서를 열기 전에 내용을 검토하시겠습니까?';

      const result = await Swal.fire({
        title: title,
        html: `<p style="color:#cfd8dc;">${desc}</p>`,
        icon: 'info',
        showCancelButton: true,
        confirmButtonText: '보기',
        cancelButtonText: '취소',
        background: '#1a1a1a',
        color: '#f5f5f5',
        confirmButtonColor: '#00ffe5',
        cancelButtonColor: '#555',
        reverseButtons: true,
      });

      if (result.isConfirmed) {
        openModal(src, title);
      }
    });
  });

  modal.addEventListener('click', (e) => {
    if (e.target.dataset.close === 'true') closeModal();
  });

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && modal.classList.contains('show')) closeModal();
  });
});
